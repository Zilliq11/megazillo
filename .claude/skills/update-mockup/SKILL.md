---
name: update-mockup
description: "Updates the Megazillo 3D mockup (design/mockup/: model megazillo.glb and the three.js assembled / exploded page, French and English) from the Fusion design \"megazillo\" (parts export), through the Blender scene enclosure-d.blend rebuilt from that export, checks it and republishes the standalone page. Use after any new version of the Fusion design or change of build_enclosure_d.py, of the page parts (parts.json) or of the page itself, when the hook reminder asks for it, when the Git hook refuses a commit, or when asked to update the 3D mockup or its page."
---

# 3D mockup (assembled / exploded page)

```
Fusion "megazillo" ──export_mockup_parts.py──► design/blender/fusion_export/ (parts.json, meshes.bin.gz)
                              │ build_enclosure_d.py (no modelling: sorting, colours, screen, exploded copy)
                              ▼
                         enclosure-d.blend (Blender, collection D_assembly)
                              │ export_mockup.py + design/mockup/parts.json
                              ▼
                     design/mockup/megazillo.glb  (parts, exploded offsets, FR/EN texts, fingerprint)
                              │ tools/standalone_page.py
                              ▼
              megazillo-exploded.html ──► published page (maintainer's link in ARTIFACTS.md, not in git)
```

Settings and files: `design/mockup/README.md`. A change of `main.js`, `index.html` or `style.css` alone does not need
Blender: go to step 3.

Since 2026-12-09 the enclosure is designed in Fusion only: the Blender mockup and the page derive from it and are
updated together. Never model in Blender.

## 0. Export the Fusion design (MCP `fusion360`)

`<repo>` in the snippets below: the repository as Windows sees it (Fusion and Blender run on Windows); the
maintainer's value is in `CLAUDE.local.md` and `.env` (`MZ_REPO_WINDOWS`).

After any new version of the "megazillo" design (saved: the export records the version), or when
`fusion_export/parts.json` does not give the latest version:

```python
p = r'<repo>\design\fusion\scripts\export_mockup_parts.py'
ns = {'__file__': p, '__name__': 'export_mockup_parts'}; exec(compile(open(p, encoding='utf-8').read(), p, 'exec'), ns)
ns['run'](None)
```

Same version, same time: the published archive `design/fusion/megazillo.f3z` (skill `update-fusion-archive`: export by
hand, cleaning, check). The Git hook refuses an archive older than this export.

A few seconds; it writes into the repository (≈ 0.5 MB). Only visible parts are exported: a plate or a component
hidden in Fusion does not show on the page.

## 1. Is a rebuild needed?

```bash
python3 design/mockup/tools/check_mockup.py
```

It compares the fingerprint written in the GLB with the input files (Fusion export, `build_enclosure_d.py`,
`parts.json`, `export_mockup.py`). It cannot see a Fusion design changed since the last export: do step 0 first.
"up to date": go to step 3 if the page changed, otherwise nothing to do.

## 2. Rebuild and export (Blender open, MCP `blender`)

The maintainer wants to see the build: use the open Blender, never a background run without saying so. First check
that `bpy.data.filepath` is `...\design\blender\enclosure-d.blend` (otherwise open it, after checking that the open
file has no unsaved changes).

```python
import bpy
d = r"<repo>\design\blender\scripts"
for name in ("build_enclosure_d", "export_mockup"):
    p = d + "\\" + name + ".py"
    ns = {"__name__": name, "__file__": p}
    exec(compile(open(p, encoding="utf-8").read(), p, "exec"), ns)
bpy.ops.wm.save_mainfile()
result = ns["result"]
```

The build takes a few seconds. A Fusion part that `place()` in `build_enclosure_d.py` cannot sort stops the script:
give it its collection (and, for a new group, add it to `KEYS` and to `parts.json`). `export_mockup.py` refuses a
scene built by another version of the script or from another Fusion export, and any part that `parts.json` puts in
no group: add the group or widen it (`prefixes`, `collections`), with its French and English texts. The result gives
the GLB size (~4 MB), the parts per group, the dimensions and the hardware count.

Without an open Blender, and only if the maintainer agrees: `blender.exe -b enclosure-d.blend --python ...`
(Blender 5.2 on Windows, paths through `wslpath -w`) with a small script doing the two `exec` above.

## 3. Build and check the standalone page

`W`: a scratchpad folder. Chromium is a snap: its screenshots go to the home folder, not to `/tmp`.

```bash
python3 design/mockup/tools/standalone_page.py "$W"
(nohup python3 design/mockup/tools/serve_csp.py "$W" >/dev/null 2>&1 &)
mkdir -p ~/mz-shot-tmp
capture() {  # name, page parameters, window size
  timeout 100 chromium-browser --headless=new --no-sandbox --use-angle=swiftshader --use-gl=angle \
    --enable-unsafe-swiftshader --hide-scrollbars --user-data-dir=$HOME/mz-shot-tmp/p$1 --window-size=${3:-1500,1000} \
    --virtual-time-budget=40000 --enable-logging=stderr --v=0 --screenshot=$HOME/mz-shot-tmp/$1.png \
    "http://127.0.0.1:8931/test.html?$2" 2>&1 | grep -E "CONSOLE|Refused|Error|error:" \
    | grep -vE "dbus|gpu_|vaapi|ALSA|gcm|fontconfig|Fontconfig|Vulkan"
}
capture iso "lang=fr&explode=0"
capture exploded "lang=en&explode=100"
capture phone "lang=fr&explode=60" 390,1500
```

The console must stay empty. Look at each screenshot: model present, screen lit, parts list complete and in the
right language, no overflow on the phone. Then tidy up:

```bash
mv ~/mz-shot-tmp/*.png "$W"/ ; rm -rf ~/mz-shot-tmp ; fuser -k 8931/tcp
```

## 4. Publish

GitHub Pages follows by itself: the workflow `.github/workflows/pages.yml` deploys the page on the next push to
`main`. The private artifact: only when the maintainer asks. The page's link is in `ARTIFACTS.md` (local, not in git). With the artifact tools:
read the artifact first (current version), then republish `$W/megazillo-exploded.html` to it as its `index.html`,
keeping its title and icon.

## 5. Finish

`python3 design/mockup/tools/check_mockup.py` must say "up to date". Commit only when asked: the
`.githooks/pre-commit` hook refuses a commit touching the design with a stale GLB or a Fusion archive that is older
than the export or holds personal data (enabled by
`git config core.hooksPath .githooks`).
