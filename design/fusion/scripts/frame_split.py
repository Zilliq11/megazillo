# Frame in three pieces (study of 2026-12-09): the acrylic (488) cannot pass the
# panel pocket (480.4), so the frame is closed around it. Cuts at x = +-frame_cut (96: 16 off the panel and back cover
# joints at +-80, so that no hinge line runs through all the layers; a multiple of the flute pitch; keys clear of the
# cover columns at +-40 and +-130):
# - the frame body is split into frame_left, frame_right (C shapes) and frame_top, frame_bottom: between the cuts the
#   frame is only the two borders around the window, so the middle splits into two bars (4 pieces: 155 / 192 / 155);
# - the top and bottom bars carry a tongue at each end (front part of the solid band, top and bottom borders), running
#   along the depth so that it prints without support (pieces printed front face down); the side pieces get the groove;
# - a V groove on the front face hides each cut;
# - 4 dovetail (bow tie) keys, pushed from the back into pockets across each cut in the back face of the band, clamp
#   the pieces together; the keys are bodies of the frame component (key_*), with a fit to set from a coupon.
#
# Run in Fusion (MCP fusion360), document megazillo, after frame.py, side_interface and back_cover.frame_bosses:
#   p = r'<repo>\design\fusion\scripts\frame_split.py'
#   (<repo>: this repository as Windows sees it, e.g. its \\wsl.localhost\... path)
#   ns = {'__file__': p, '__name__': 'frame_split'}; exec(compile(open(p, encoding='utf-8').read(), p, 'exec'), ns)
#   ns['run'](None)
import adsk.core, adsk.fusion, os

LIB = os.path.join(os.path.dirname(__file__), 'lib.py')
exec(compile(open(LIB, encoding='utf-8').read(), LIB, 'exec'))

SPLIT_PARAMS = [
    ('frame_cut', '96 mm', 'Frame pieces: cuts at +-frame_cut, 16 off the panel joints (155 / 192 / 155 with 10 mm borders)'),
    ('key_l', '24 mm', 'Frame keys: bow tie length across the cut'),
    ('key_h', '6 mm', 'Frame keys: bow tie height at the ends'),
    ('key_neck', '3 mm', 'Frame keys: bow tie height at the neck (on the cut)'),
    ('key_d', '6 mm', 'Frame keys: depth of the pockets and keys, from the back face of the band'),
    ('key_z', '( pocket_h / 2 + out_h / 2 - wall ) / 2', 'Frame keys: centre height, between the panel pocket and the wall'),
    ('key_fit', '-0.05 mm', 'Frame keys: clearance per side of the key in its pocket (to set from a coupon) (favourite)'),
    ('tongue_h', '3 mm', 'Frame pieces: tongue height (z), middle piece into the side pieces'),
    ('tongue_l', '4 mm', 'Frame pieces: groove depth along x (the tongue is tongue_fit shorter)'),
    ('tongue_y0', 'lip_t + slot_t + 1 mm', 'Frame pieces: tongue start along the depth'),
    ('tongue_y1', 'band_d - key_d - 1 mm', 'Frame pieces: tongue end along the depth, before the key pockets'),
    ('tongue_z', '( pocket_h / 2 + out_h / 2 ) / 2', 'Frame pieces: tongue centre height, middle of the border band'),
    ('tongue_fit', '0.15 mm', 'Frame pieces: tongue clearance per side'),
    ('vgroove_w', '2 mm', 'Frame pieces: V groove width on the front face, at each cut'),
    ('vgroove_d', '1 mm', 'Frame pieces: V groove depth'),
]

def direction_to(sk, sign):
    """Extent direction along model x with the given sign, for a sketch on a plane parallel to YZ."""
    n = sk.xDirection.crossProduct(sk.yDirection)
    return POS if n.x * sign > 0 else NEG


def bow(sk, x, y, z, l, h, neck):
    pts = [(-l / 2, -h / 2), (-l / 2, h / 2), (0, neck / 2), (l / 2, h / 2), (l / 2, -h / 2), (0, -neck / 2)]
    p = [sk.modelToSketchSpace(P3(x + a, y, z + b)) for a, b in pts]
    lines = sk.sketchCurves.sketchLines
    for i in range(len(p)):
        lines.addByTwoPoints(p[i], p[(i + 1) % len(p)])


def run(ctx):
    check_doc()
    d = design()
    set_params(SPLIT_PARAMS)
    d.userParameters.itemByName('key_fit').isFavorite = True
    occ = [o for o in d.rootComponent.occurrences if o.component.name == 'frame'][0]
    comp = occ.component
    assert comp.bRepBodies.itemByName('frame'), 'run on the one-piece frame'
    occ.activate()
    body = comp.bRepBodies.itemByName('frame')
    cut = ev('frame_cut')

    # split at +-frame_cut
    for k, sx in (('left', -1), ('right', 1)):
        pl = comp.constructionPlanes.itemByName('plane_cut_' + k) or offset_plane(
            comp, comp.yZConstructionPlane, ('-' if sx < 0 else '') + 'frame_cut', 'plane_cut_' + k)
        bodies = [b for b in comp.bRepBodies if b.name.startswith('frame')]
        tgt = [b for b in bodies if b.boundingBox.minPoint.x < sx * cut < b.boundingBox.maxPoint.x][0]
        si = comp.features.splitBodyFeatures.createInput(tgt, pl, True)
        comp.features.splitBodyFeatures.add(si).name = 'split_' + k
    pieces = [b for b in comp.bRepBodies if b.name.startswith('frame')]
    assert len(pieces) == 4, len(pieces)
    cx = lambda b: (b.boundingBox.minPoint.x + b.boundingBox.maxPoint.x) / 2
    cz = lambda b: (b.boundingBox.minPoint.z + b.boundingBox.maxPoint.z) / 2
    for b in pieces:
        b.name = 'frame_left' if cx(b) < -cut else 'frame_right' if cx(b) > cut else 'frame_top' if cz(b) > 0 else 'frame_bottom'
    left, right, top, bottom = (comp.bRepBodies.itemByName(n) for n in ('frame_left', 'frame_right', 'frame_top', 'frame_bottom'))

    # groove in the side pieces, tongue on the middle piece, top and bottom borders
    y0, y1, zc, th = ev('tongue_y0'), ev('tongue_y1'), ev('tongue_z'), ev('tongue_h')
    fit = ev('tongue_fit')
    for k, sx, side in (('left', -1, left), ('right', 1, right)):
        pl = comp.constructionPlanes.itemByName('plane_cut_' + k)
        sk = sketch(comp, pl, 'groove_' + k)
        for sz in (1, -1):
            a = sk.modelToSketchSpace(P3(sx * cut, y0, sz * (zc - th / 2)))
            b = sk.modelToSketchSpace(P3(sx * cut, y1, sz * (zc + th / 2)))
            sk.sketchCurves.sketchLines.addTwoPointRectangle(a, b)
        extrude(comp, profiles(sk), CUT, 'tongue_l', direction_to(sk, sx), 'groove_' + k, [side])
        for sz, bar, kk in ((1, top, 'top'), (-1, bottom, 'bottom')):
            sk = sketch(comp, pl, 'tongue_%s_%s' % (kk, k))
            a = sk.modelToSketchSpace(P3(sx * cut, y0 + fit, sz * (zc - th / 2 + fit)))
            b = sk.modelToSketchSpace(P3(sx * cut, y1 - fit, sz * (zc + th / 2 - fit)))
            sk.sketchCurves.sketchLines.addTwoPointRectangle(a, b)
            extrude(comp, sk.profiles.item(0), JOIN, 'tongue_l - tongue_fit', direction_to(sk, sx),
                    'tongue_%s_%s' % (kk, k), [bar])

    # V groove on the front face at each cut, through the whole height
    for k, sx in (('left', -1), ('right', 1)):
        sk = sketch(comp, comp.xYConstructionPlane, 'vgroove_' + k)
        w, dd, x = ev('vgroove_w'), ev('vgroove_d'), sx * cut
        e = 0.05                                               # start in front of the face for a clean cut
        p = [sk.modelToSketchSpace(P3(*q)) for q in ((x - w / 2 - e, -e, 0), (x + w / 2 + e, -e, 0), (x, dd, 0))]
        for i in range(3):
            sk.sketchCurves.sketchLines.addByTwoPoints(p[i], p[(i + 1) % 3])
        ext = comp.features.extrudeFeatures
        inp = ext.createInput(sk.profiles.item(0), CUT)
        inp.setSymmetricExtent(VI('out_h'), True)
        inp.participantBodies = [left if sx < 0 else right, top, bottom]
        ext.add(inp).name = 'vgroove_' + k

    # key pockets across each cut, from the back face of the band, and the keys
    band = comp.constructionPlanes.itemByName('plane_cavity')
    yb, kz = ev('band_d'), ev('key_z')
    l, h, n, f = ev('key_l'), ev('key_h'), ev('key_neck'), ev('key_fit')
    toward_front = NEG if toward_wall(comp) == POS else POS
    sk = sketch(comp, band, 'key_pockets')
    for sx in (-1, 1):
        for sz in (1, -1):
            bow(sk, sx * cut, yb, sz * kz, l, h, n)
    extrude(comp, profiles(sk), CUT, 'key_d', toward_front, 'key_pockets', [left, right, top, bottom])
    sk = sketch(comp, band, 'keys')
    for sx in (-1, 1):
        for sz in (1, -1):
            bow(sk, sx * cut, yb, sz * kz, l - 2 * f, h - 2 * f, n - 2 * f)
    keys = extrude(comp, profiles(sk), NEW, 'key_d - key_fit', toward_front, 'keys')
    for i, b in enumerate(sorted(keys.bodies, key=lambda b: (b.boundingBox.minPoint.x, -b.boundingBox.minPoint.z))):
        b.name = 'key_%d' % (i + 1)
        b.appearance = appearance('black_oxide')
    d.activateRootComponent()
    print('pieces', [(b.name, round(b.volume, 1)) for b in comp.bRepBodies if b.name.startswith('frame')],
          'keys', [b.name for b in comp.bRepBodies if b.name.startswith('key')], 'warnings', unhealthy())


def write_stl(path, coords, idx, title):
    import struct
    n = len(idx) // 3
    with open(path, 'wb') as f:
        f.write(title.encode('ascii').ljust(80, b' ')[:80])
        f.write(struct.pack('<I', n))
        for t in range(n):
            p = [[v * 10 for v in coords[3 * idx[3 * t + k]:3 * idx[3 * t + k] + 3]] for k in range(3)]
            u = [p[1][i] - p[0][i] for i in range(3)]
            w = [p[2][i] - p[0][i] for i in range(3)]
            nrm = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
            ln = sum(c * c for c in nrm) ** 0.5 or 1.0
            f.write(struct.pack('<3f', *[c / ln for c in nrm]))
            for q in p:
                f.write(struct.pack('<3f', *q))
            f.write(b'\0\0')


def export_print(ctx):
    """Parts for printing, as 3MF files written by Fusion (high refinement, export_3mf of lib.py; parts leave Fusion
    as 3MF, not STL, rule of 2026-12-18): the 4 frame pieces, the 4 keys, the left side plate, the LP-16 plates
    (without the fuse, with the fuse centred or low; shown or hidden) and the 3 back cover pieces, in
    %TEMP%\\megazillo\\export\\enclosure (+ enclosure.json). Each file is in the frame of the part's component: the
    model frame for the frame, keys and back cover, the plate frame of side_plates.py for the side plates. Recipes:
    print/enclosure/*.recipe.json."""
    import json
    check_doc()
    doc = app.activeDocument
    root = design().rootComponent
    out = os.path.join(os.environ['TEMP'], 'megazillo', 'export', 'enclosure')
    os.makedirs(out, exist_ok=True)
    info = {'version': doc.dataFile.latestVersionNumber, 'modified': doc.isModified, 'parts': {}}
    for o in root.occurrences:
        cname = o.component.name
        lp16 = cname.startswith('side_plate_lp16')     # all exported, shown or hidden
        if cname not in ('frame', 'side_plate', 'back_cover') and not lp16 or not (o.isLightBulbOn or lp16):
            continue
        for b in o.bRepBodies:
            if not b.isLightBulbOn:
                continue
            name = b.name if cname != 'side_plate' else 'side_plate_left'
            export_3mf(b, os.path.join(out, name + '.3mf'))
            info['parts'][name] = {'3mf': name + '.3mf', 'volume': round(b.volume * 1000, 2)}
    with open(os.path.join(out, 'enclosure.json'), 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=1)
    print(out, {n: p['volume'] for n, p in info['parts'].items()},
          'version', info['version'], 'modified', info['modified'])


def export(ctx):
    """STL (mm, model frame) of the parts shown on the assembly page: frame pieces, keys, acrylic, back cover pieces,
    side plates, in %TEMP%\\megazillo\\export\\assembly (+ assembly.json)."""
    import json
    check_doc()
    root = design().rootComponent
    out = os.path.join(os.environ['TEMP'], 'megazillo', 'export', 'assembly')
    os.makedirs(out, exist_ok=True)
    want = {'frame': None, 'acrylic': None, 'back_cover': None, 'side_plate_lp16': 'side_plate_lp16', 'side_plate': None}
    info = {'version': app.activeDocument.dataFile.latestVersionNumber, 'modified': app.activeDocument.isModified, 'parts': {}}
    for o in root.occurrences:
        cname = o.component.name
        if cname not in want:
            continue
        if cname == 'side_plate' and not o.isLightBulbOn:
            continue
        for b in o.bRepBodies:
            if not b.isLightBulbOn and cname != 'acrylic':
                continue
            name = b.name if cname != 'side_plate' else 'side_plate_left'
            mc = b.meshManager.createMeshCalculator()
            mc.setQuality(adsk.fusion.TriangleMeshQualityOptions.NormalQualityTriangleMesh)
            m = mc.calculate()
            write_stl(os.path.join(out, name + '.stl'), m.nodeCoordinatesAsDouble, m.nodeIndices, 'megazillo ' + name)
            info['parts'][name] = {'component': cname, 'triangles': m.triangleCount}
    with open(os.path.join(out, 'assembly.json'), 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=1)
    print(out, {n: p['triangles'] for n, p in info['parts'].items()})
