#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["zstandard"]
# ///
"""Remove the Windows user name from a Fusion archive exported by hand (.f3z), and check the result.

Fusion writes local paths (C:/Users/<name>/...) into the .f3d files of the archive, inside zstd entries that unzip and
zipfile cannot read: a plain grep of the archive finds nothing. Every <name> is replaced by a placeholder of the same
length, so that no size inside the entries changes; the other entries are copied as they are.

Usage: uv run --script clean_f3z.py EXPORT.f3z OUTPUT.f3z    clean, check, then write OUTPUT
       uv run --script clean_f3z.py --check ARCHIVE.f3z [PARTS.json]
           read only: exit 1 if something personal is left, or if the archive is older than the mockup export PARTS.json
"""
import collections
import io
import json
import os
import re
import struct
import sys
import zipfile
import zlib

import zstandard

ZSTD = 93
SKIP = {'public', 'default', 'all users'}
# C:/Users/<name>/ in UTF-16 (what Fusion writes) and in 8-bit text, both slashes
PATH16 = re.compile(rb'(?i)(U\0s\0e\0r\0s\0[\\/]\0)((?:(?![\\/]\0|\0\0)[^\0-\x1f].){1,64})(?=[\\/]\0)', re.S)
PATH8 = re.compile(rb'(?i)(Users[\\/]{1,2})([^\\/\x00-\x1f"<>|:*?]{1,64})(?=[\\/])')
MAIL = re.compile(rb'[A-Za-z0-9._%+-]{2,}@[A-Za-z0-9-]{2,}\.[A-Za-z]{2,}')
WSL = re.compile(rb'(?i)wsl(?:\.localhost|\$)[ -~]{0,40}|/home/[a-z0-9_-]+')


def placeholder(n):
    return ('user' + '_' * n)[:n]


def personal(name):
    return name.lower() not in SKIP and name != placeholder(len(name))


def data_start(b, info):
    name, extra = struct.unpack('<HH', b[info.header_offset + 26:info.header_offset + 30])
    return info.header_offset + 30 + name + extra


def entries(b):
    """(info, content) of each file of a zip given as bytes, zstd included, sizes and CRC checked."""
    z = zipfile.ZipFile(io.BytesIO(b))
    for i in z.infolist():
        if i.is_dir():
            continue
        if i.compress_type == ZSTD:
            s = data_start(b, i)
            d = zstandard.ZstdDecompressor().decompressobj().decompress(b[s:s + i.compress_size])
            assert len(d) == i.file_size and zlib.crc32(d) == i.CRC, 'damaged entry: ' + i.filename
        else:
            d = z.read(i)
        yield i, d


def clean_data(d, names):
    def sub16(m):
        name = m[2].decode('utf-16-le', 'replace')
        if not personal(name):
            return m[0]
        names[name] += 1
        return m[1] + placeholder(len(m[2]) // 2).encode('utf-16-le')

    def sub8(m):
        name = m[2].decode('utf-8', 'replace')
        if not personal(name):
            return m[0]
        names[name] += 1
        return m[1] + placeholder(len(m[2])).encode()

    return PATH8.sub(sub8, PATH16.sub(sub16, d))


def clean_f3d(b, names):
    """The same .f3d with its changed entries compressed again and the offsets of the zip rebuilt."""
    changed = {}
    for i, d in entries(b):
        new = clean_data(d, names)
        if new != d:
            assert i.compress_type == ZSTD and len(new) == len(d), i.filename
            changed[i.header_offset] = (zstandard.ZstdCompressor(level=3).compress(new), zlib.crc32(new), len(new))
    if not changed:
        return b
    z = zipfile.ZipFile(io.BytesIO(b))
    infos = sorted(z.infolist(), key=lambda i: i.header_offset)
    out, moved = bytearray(), {}
    for k, i in enumerate(infos):
        end = infos[k + 1].header_offset if k + 1 < len(infos) else z.start_dir
        s = data_start(b, i)
        head, body, tail = bytearray(b[i.header_offset:s]), b[s:s + i.compress_size], b[s + i.compress_size:end]
        crc = i.CRC
        if i.header_offset in changed:
            body, crc, size = changed[i.header_offset]
            if i.flag_bits & 8:     # sizes in a data descriptor after the content
                assert len(tail) == 16 and tail[:4] == b'PK\x07\x08', i.filename
                tail = tail[:4] + struct.pack('<III', crc, len(body), size)
            else:
                assert not tail, i.filename
                head[14:22] = struct.pack('<II', crc, len(body))
        moved[i.header_offset] = (len(out), crc, len(body))
        out += head + body + tail
    directory, q = bytearray(b[z.start_dir:]), 0
    while directory[q:q + 4] == b'PK\x01\x02':
        offset, crc, size = moved[struct.unpack('<I', directory[q + 42:q + 46])[0]]
        directory[q + 16:q + 24] = struct.pack('<II', crc, size)
        directory[q + 42:q + 46] = struct.pack('<I', offset)
        q += 46 + sum(struct.unpack('<HHH', directory[q + 28:q + 34]))
    assert directory[q:q + 4] == b'PK\x05\x06', 'unexpected zip structure (zip64?)'
    directory[q + 16:q + 20] = struct.pack('<I', len(out))
    return bytes(out + directory)


def clean(b):
    names, buf = collections.Counter(), io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(b)) as zin, zipfile.ZipFile(buf, 'w') as zout:
        for i in zin.infolist():
            d = zin.read(i)
            d = clean_f3d(d, names) if i.filename.endswith('.f3d') else clean_data(d, names)
            zout.writestr(i, d, compress_type=i.compress_type)
    return buf.getvalue(), names


def scan(b, names, where='', found=None):
    """Personal data left, nested zips included: paths, the names removed (anywhere), e-mail addresses, WSL paths."""
    found = collections.Counter() if found is None else found
    for i, d in entries(b):
        label = where + i.filename[-50:]
        if d[:4] == b'PK\x03\x04':
            scan(d, names, label + ' > ', found)
            continue
        for rx, enc in ((PATH16, 'utf-16-le'), (PATH8, 'utf-8')):
            for m in rx.finditer(d):
                if personal(m[2].decode(enc, 'replace')):
                    found[label, 'path ' + m[0].decode(enc, 'replace')] += 1
        narrow = d.replace(b'\0', b'')
        for rx in (MAIL, WSL):
            for m in set(rx.findall(d)) | set(rx.findall(narrow)):
                found[label, 'text ' + m.decode('latin-1')] += 1
        for n in names:
            if d.count(n.encode('utf-16-le')) or re.search(rb'(?<![A-Za-z])' + re.escape(n.encode()) + rb'(?![A-Za-z])', d):
                found[label, 'name ' + n] += 1
    return found


def describe(b):
    """Design, version and external models; fails when a referenced model is missing from the archive."""
    z = zipfile.ZipFile(io.BytesIO(b))
    files = set(z.namelist())
    if 'DesignDescription.json' not in files:
        sys.exit('no DesignDescription.json: not a .f3z with its external models')
    root = json.loads(z.read('Manifest.json'))['root']
    objects = [o for g in json.loads(z.read('DesignDescription.json'))['designDescription']['designGraphs']
               for o in g['designObjects']]
    ids = {o['id'] for o in objects}
    missing = [o['friendlyName'] for o in objects if o['relativePath'] not in files]
    for o in objects:
        missing += [str(r) for ref in o['references'] for r in ref['ids'] if r not in ids]
    if missing:
        sys.exit('models missing from the archive: %s' % missing)
    top = next(o for o in objects if o['relativePath'] == root)
    print('design %s v%s, %d external models: %s' % (top['friendlyName'], top['version'], len(objects) - 1, ', '.join(
        sorted(o['friendlyName'] for o in objects if o is not top))))
    return int(top['version'])


def main(args):
    check = args[:1] == ['--check']
    if len(args) != 2 and not (check and len(args) == 3):
        sys.exit(__doc__)
    with open(args[1] if check else args[0], 'rb') as f:
        b = f.read()
    version = describe(b)
    if len(args) == 3:
        with open(args[2], encoding='utf-8') as f:
            exported = json.load(f)['source']['version']
        if version < exported:
            sys.exit('archive v%d older than the mockup export v%d' % (version, exported))
    names = collections.Counter()
    if not check:
        b, names = clean(b)
        print('replaced', dict(names) or 'nothing')
    found = scan(b, names)
    for (label, what), n in sorted(found.items()):
        print('LEFT %dx %s in %s' % (n, what, label), file=sys.stderr)
    if found:
        sys.exit('personal data left' + ('' if check else ', nothing written'))
    if not check:
        with open(args[1], 'wb') as f:
            f.write(b)
        print('written', args[1], os.path.getsize(args[1]), 'bytes')
    print('clean')


if __name__ == '__main__':
    main(sys.argv[1:])
