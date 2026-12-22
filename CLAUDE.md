# Megazillo: instructions for Claude

HUB75 wall display (6 × 64×32 P2.5 panels) running ESPHome, enclosure printed on a Snapmaker U1. Overview in
`README.md` (English) and `README.fr.md` (French), study in `docs/feasibility-study.md`, enclosure in
`docs/enclosure.md`. Personal preferences and local working files of the maintainer, replies language included, are
in `CLAUDE.local.md` when it exists (not in git).

**This repository is about the hardware**: choice of components, sheets, enclosure design, printing, assembly.

## Language

- Code, identifiers, comments, file and folder names, scripts, YAML, commit messages: **English**.
- **Every published Markdown file exists in English and in French**, with a language switch at the top of each
  (`**English** | [Français](…)` / `[English](…) | **Français**`); every change goes into both. Documents: English
  in `docs/`, French in `docs/fr/` (same relative path). READMEs: `README.md` English, `README.fr.md` French next to
  it (root, `firmware/`, `print/`, `design/mockup/`, `docs/hardware/*/sources/`). Exceptions, English only: the
  Claude/agent files (`CLAUDE.md`, `.claude/skills/`) and the licences.
- Source paths: an English sheet `docs/hardware/<part>/specs.md` writes them `sources/…`; its French version writes
  them in full, `docs/hardware/<part>/sources/…`.

## Method

- The project is at the design stage: **never compile or flash firmware unless explicitly asked**.
- Dimensions and specifications come from the sources in `docs/hardware/*/sources/` (index `README.md` in each
  folder): cite the source, flag what is deduced or estimated, add any new document to the index with its URL. Only
  the indexes are in git (`.gitignore`): the third-party documents stay local.
- A new hardware fact goes into the relevant `specs.md` sheet, not only into the conversation.

## Software (firmware, simulator, card, add-on)

- It lives in the zilloscope core, [zilloscope-sdk](https://github.com/docteurzoidberg/zilloscope-sdk), project
  `projects/megazillo/`: device configuration `esphome/devices/megazillo-waveshare.yaml`, screens and effects
  `esphome/devices/megazillo.yaml` and `esphome/components/`, HA dashboard `home-assistant/`; shared code (core,
  simulator, `zilloscope-card`, "Zilloscope Cast" add-on) at the root of the core. Documentation:
  https://docteurzoidberg.github.io/zilloscope-docs/.
- **Software or firmware work needs a session started in the core**, with its `CLAUDE.md` and skills, **not here**:
  never change the core's code from this repository. If a software request comes here, say so and suggest a session
  in the core. Only exception: `firmware/devices/radar-test.yaml` (standalone radar test, the only YAML of this
  repository); load the `esphome` skill before touching it. No other ESPHome work here.
- Skills used here are design ones only: Fusion 360, Blender, mockups, 3D printing, indicators.

## Enclosure, Blender mockup and 3D page

- **Chain since 2026-12-09: Fusion → Blender → 3D page.** The enclosure is designed in Fusion only (design
  "megazillo", test coupons in "megazillo-test-coupons", scripts in `design/fusion/scripts/`, units in cm in the API).
  The Blender mockup and the 3D page derive from it and are updated together:

  ```
  Fusion "megazillo" ──export_mockup_parts.py──► design/blender/fusion_export/ (parts.json, meshes.bin.gz)
        ──build_enclosure_d.py──► enclosure-d.blend ──export_mockup.py + parts.json──► design/mockup/megazillo.glb
        ──standalone_page.py──► standalone page (published by the maintainer)
  Fusion "megazillo" ──File > Export, by hand──► .f3z ──clean_f3z.py──► design/fusion/megazillo.f3z
  ```

  Never model in Blender: a new or changed part comes from Fusion, through a new export. Steps: skill
  `update-mockup` (`.claude/skills/`), details in `design/mockup/README.md`.
- Fusion archive `design/fusion/megazillo.f3z`: **never commit an export as it comes out of Fusion** (it holds the
  Windows user name in compressed entries); skill `update-fusion-archive`.
- **Publishing a version of the design**: skill `publish-design`, which runs `update-fusion-archive` and
  `update-mockup` on the same version, then docs, commit, push and check of the page.
- `design/blender/enclosure-d.blend` is rebuilt entirely by `design/blender/scripts/build_enclosure_d.py` (exec it in
  Blender with `__file__` set: it writes its fingerprint and the Fusion export's into the scene, which the page
  export checks). Change the script, never the objects by hand. It sorts the parts into the page collections (one
  per group of `design/mockup/parts.json`), overrides a few colours (`LOOKS`), adds the lit screen (image
  `led_content`, the only thing it needs from the file) and the exploded copy, with the hardware pulled out of its
  holes.
- Fusion and Blender run on Windows: script headers and the skill write the repository path as `<repo>` (the
  repository as Windows sees it); the maintainer's value is in `CLAUDE.local.md`.
- The 3D page is deployed on GitHub Pages (https://docteurzoidberg.github.io/megazillo/) by
  `.github/workflows/pages.yml` on every push to `main` that changes `design/mockup/` page files or the GLB.
- README images (`docs/images/`): renders by `design/blender/scripts/render_readme.py` (separate scene, nothing
  modelled, file not saved) and effect captures from the simulator, all WebP; redo the renders when the enclosure
  changes visibly.
- Never change a `.blend` file of another project: check `bpy.data.filepath` first.
- Units: 1 Blender unit = 1 m; the Fusion export is in mm, Fusion frame (x right, y towards the wall, z up).
- Hooks: `.claude/hooks/mockup-reminder.sh` flags a stale 3D page after a change of its inputs; `.githooks/pre-commit`
  refuses a design commit with a stale GLB, or a Fusion archive older than the export or with personal data (needs
  `uv`; `git config core.hooksPath .githooks` once per clone).

## Design constraints

- Printed parts ≤ 250 × 250 mm (Snapmaker U1).
- M3 (or M4) assembly, heat-set inserts where needed (hole rule in `docs/hardware/insert-m3-hangtife/specs.md`),
  countersunk or socket head screws. Retro / military style, but no visible screws that clash (4-screw fishplates
  were rejected): hidden frame joints.
- Power inlet: 4-pole LP-16 socket on the right side (2-pole model used, same outside), no plug or cable in the
  model.
- Design panel: Adafruit 5036 (3D model in `docs/hardware/panel-p2.5-64x32/sources/`), screwed to the back cover by
  its 4 corner M3 inserts.
- 3MF files for the U1: never embed a filament profile nor a `project_settings.config`; the printer, process and
  filaments are chosen in the slicer.
