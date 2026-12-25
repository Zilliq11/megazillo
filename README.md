# Megazillo

**English** | [Français](README.fr.md)

[![3D mockup](https://img.shields.io/badge/3D_mockup-live-f2a93b)](https://docteurzoidberg.github.io/megazillo/?lang=en)
[![Zilloscope](https://img.shields.io/badge/Zilloscope-project-887f53)](https://docteurzoidberg.github.io/zilloscope-docs/)
[![ESPHome](https://img.shields.io/badge/ESPHome-hub75-18bcf2)](https://esphome.io/components/display/hub75/)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs_%26_design-CC_BY_4.0-lightgrey)](LICENSE-CC-BY-4.0.md)

*A [Zilloscope](https://docteurzoidberg.github.io/zilloscope-docs/) project.* LED wall display: 6 HUB75 64×32 P2.5 panels (192 × 64 pixels, 480 × 160 mm),
driven by an ESP32-S3 running ESPHome, integrated with Home Assistant. Enclosure printed on a Snapmaker U1,
retro / military style, khaki frame, smoked acrylic front.

<a href="https://docteurzoidberg.github.io/megazillo/?lang=en"><img src="docs/images/render-hero.webp" alt="Megazillo on a wall: khaki frame, smoked front, the screen showing the time and a spectrum" width="100%"></a>

<sub>Blender render of the Fusion design. **[Open the interactive 3D mockup](https://docteurzoidberg.github.io/megazillo/?lang=en)**: assembled or exploded, every part named.</sub>

## At a glance

| | |
|---|---|
| **Screen** | 192 × 64 RGB pixels (12,288 LEDs), 480 × 160 mm, 6 HUB75 P2.5 64×32 panels |
| **Enclosure** | 502 × 182 × 48 mm, hung on the wall by 2 keyholes |
| **Controller** | Waveshare ESP32-S3-RGB-Matrix, 16 MB octal PSRAM |
| **Firmware** | ESPHome `hub75`, 8-bit double buffer, 30-50 fps, from [zilloscope-sdk](https://github.com/docteurzoidberg/zilloscope-sdk) |
| **Power** | 5 V from the PC power supply, 4-pole LP-16 inlet, ~40 W realistic worst case |
| **Printing** | Snapmaker U1: khaki PETG frame in 4 pieces, black PETG back cover in 3, no visible screw on the front |

<table>
<tr>
<td width="33%"><img src="docs/images/effect-clock.webp" alt="Clock screen"></td>
<td width="33%"><img src="docs/images/effect-weather.webp" alt="Weather screen"></td>
<td width="33%"><img src="docs/images/effect-aliens.webp" alt="Aliens effect"></td>
</tr>
</table>

<sub>A few screens and effects of the firmware, captured on its simulator (zilloscope-sdk).</sub>

**Status (2026-12-10)**: 3 MuenLed panels and the Waveshare controller received and measured; enclosure designed in
Fusion (technical description: [`docs/enclosure.md`](docs/enclosure.md)), panel links and drilling template ready
to print, enclosure parts not printed yet; the other 3 panels will be ordered once the first ones are validated.
The zilloscope-sdk firmware is flashed on the Waveshare board and runs on the 3 panels received (top row).

This repository covers the hardware: studies, component sheets, enclosure, assembly. The software lives elsewhere
(below). Every document is in English, with its French version (`docs/fr/`, `README.fr.md`).

## Software

The ESPHome firmware, the WebAssembly simulator, the Home Assistant card `zilloscope-card` and the
"Zilloscope Cast" add-on (E1.31 relay, DLNA casting) are in the zilloscope core:
[**zilloscope-sdk**](https://github.com/docteurzoidberg/zilloscope-sdk), documented at [**Zilloscope docs**](https://docteurzoidberg.github.io/zilloscope-docs/). Megazillo is its project
[`projects/megazillo/`](https://github.com/docteurzoidberg/zilloscope-sdk/tree/main/projects/megazillo):

| In `zilloscope-sdk` | Content |
|---|---|
| [`projects/megazillo/esphome/devices/megazillo-waveshare.yaml`](https://github.com/docteurzoidberg/zilloscope-sdk/blob/main/projects/megazillo/esphome/devices/megazillo-waveshare.yaml) | device configuration (Waveshare board, `hub75`, PSRAM) |
| [`projects/megazillo/esphome/devices/megazillo.yaml`](https://github.com/docteurzoidberg/zilloscope-sdk/blob/main/projects/megazillo/esphome/devices/megazillo.yaml) | screens, modes and effects, also read by the simulator |
| [`projects/megazillo/esphome/components/`](https://github.com/docteurzoidberg/zilloscope-sdk/tree/main/projects/megazillo/esphome/components) | screens (`megazillo_screens`) and effects (`megazillo_effects`) at 192 × 64 |
| [`projects/megazillo/home-assistant/`](https://github.com/docteurzoidberg/zilloscope-sdk/tree/main/projects/megazillo/home-assistant) | Home Assistant dashboard |
| `components/`, `sim/`, `web/`, `addon/`, `tools/` | shared code: core, simulator, card, add-on, tools |

Useful pages of the documentation: [what Zilloscope is](https://docteurzoidberg.github.io/zilloscope-docs/user/start/what-is-zilloscope),
[flashing the firmware](https://docteurzoidberg.github.io/zilloscope-docs/user/firmware/flash), [Home Assistant](https://docteurzoidberg.github.io/zilloscope-docs/user/home-assistant/overview),
[the Zilloscope Cast add-on](https://docteurzoidberg.github.io/zilloscope-docs/user/home-assistant/cast-addon), [developer guide](https://docteurzoidberg.github.io/zilloscope-docs/dev/start/overview).

Only `firmware/devices/radar-test.yaml` stays here: a standalone test of the LD6004 radar
(`docs/presence-radar-test.md`).

## Repository layout

```
docs/            studies, hardware sheets (docs/hardware/*), presence radar, optional features; docs/fr: French
design/          Fusion scripts of the enclosure (design/fusion), Blender mockup and 3D page derived from it, animations
print/           print files (3MF) and their recipes or generators
enclosures/      other enclosures for the same screen: 1960s radio, style mock-ups
firmware/        README.md (where the firmware lives), devices/radar-test.yaml: standalone radar test
media/           animation GIFs, ignored by git
```

## Documents

| File | Content |
|---|---|
| `docs/feasibility-study.md` | the study: controller, memory, fps, panels, power, enclosure |
| `docs/enclosure.md` | **technical description of the enclosure**: dimensions, parts, joints, back cover, side plates, wall mounting, hardware, assembly, files |
| `enclosures/README.md` | other enclosures for the same screen: a 1960s radio with its print files, six style mock-ups |
| `docs/optional-features.md` | optional features: sensors on a secondary ESP, LD6004 presence radar |
| `docs/presence-radar-test.md` | test of the LD6004 presence radar |
| `docs/hardware/waveshare-esp32-s3-rgb-matrix/specs.md` | the controller: module, HUB75 pinout, power, dimensions |
| `docs/hardware/panel-p2.5-64x32/specs.md` | panel dimensions (Waveshare) and mounting of the Adafruit 5036 model |
| `docs/hardware/hlk-ld6004/specs.md` | HLK-LD6004 60 GHz presence radar |
| `docs/hardware/insert-m3-hangtife/specs.md` | Hangtife M3 heat-set inserts: hole rule for their seats |
| `docs/hardware/fuse-holder-5x20/specs.md` | 5 × 20 panel fuse holder of the fuse side plate |

Each document in `docs/` has its French version under `docs/fr/`, same path. Each `docs/hardware/*/sources/` folder has a `README.md` listing the original documents (schematics, drawings, 3D
models, pages) with the URL of each one; the documents themselves are third-party and not in this repository.

## Design

<img src="docs/images/render-exploded.webp" alt="Exploded view: back cover with its wells, panels, frame in 4 pieces, smoked acrylic, side plates, LP-16 inlet and hardware" width="100%">

<sub>Exploded view, from the back: back cover, panels and their links, frame in 4 pieces, smoked acrylic; side plates and LP-16 inlet on the sides.</sub>

The enclosure is designed in Fusion only; everything else derives from it:

```mermaid
flowchart LR
  F["Fusion design<br/>megazillo"] -->|export_mockup_parts.py| E["Fusion export<br/>meshes + parts"]
  E -->|build_enclosure_d.py| B["Blender mockup<br/>enclosure-d.blend"]
  B -->|export_mockup.py| G["megazillo.glb"]
  G -->|GitHub Actions| P["3D page<br/>GitHub Pages"]
  B -->|render_readme.py| R["README renders"]
  F -->|3MF| S["print recipes"] -->|impression-3d| M["3MF for the U1"]
```

Power wiring (star distribution, one WAGO 221-415 per polarity):

```mermaid
flowchart LR
  PSU["PC power supply<br/>2 × Molex 5 V"] -->|"2 pairs +5 V / GND"| LP["LP-16 inlet<br/>4-pole"]
  LP -->|"1 fuse per pair, then a Y"| W["2 × WAGO 221-415<br/>+5 V and GND"]
  W -->|3 Y cables| PN["6 panels<br/>(2 per cable)"]
  W --> C["Waveshare controller"]
  C -->|HUB75| PN
```

| File | Content |
|---|---|
| `design/blender/fusion_export/` | export of the parts of the Fusion design (`export_mockup_parts.py`): source of the Blender mockup |
| `design/blender/enclosure-d.blend` | Blender mockup of the enclosure, assembled and exploded, rebuilt from the Fusion export |
| `design/blender/scripts/build_enclosure_d.py` | script that rebuilds the mockup from the Fusion export |
| `design/blender/scripts/export_mockup.py` | export of the mockup to the 3D page (`design/mockup/megazillo.glb`) |
| `design/blender/scripts/render_readme.py` | renders of this README (`docs/images/`), made in Blender from the mockup |
| `design/fusion/megazillo.f3z` | Fusion archive of the enclosure design (version 39), with its timeline, its parameters and the external models it uses (hardware, panel, controller…) |
| `design/fusion/scripts/controller_model.py` | Fusion script of the space model of the Waveshare controller (2D drawing + photos) |
| `design/fusion/scripts/*.py` | scripts of the Fusion designs `megazillo` (enclosure) and `megazillo-test-coupons` (test coupons, drilling template): frame and its cut into 4 pieces, side plates and LP-16, acrylic, panels and controller, back cover, panel links, hardware; role of each in `docs/enclosure.md` § 13 |
| `print/` | print files: panel links and drilling template (`print/fit-coupons/`); see `print/README.md` |
| `design/mockup/` | 3D page, assembled / exploded, French and English (three.js), [online](https://docteurzoidberg.github.io/megazillo/); see its `README.md` |
| `design/blender/models/lp16/` | LP-16 meshes exported from Fusion (former mockup; the socket now comes from the Fusion export) |

## Main choices

- **Controller**: Waveshare ESP32-S3-RGB-Matrix (16 MB octal PSRAM).
- **Firmware**: ESPHome `hub75`, `esp-hub75` driver ≥ 0.4.0, 8 bits double buffered in PSRAM, 30-50 fps.
  Screens and effects in `projects/megazillo/` of the zilloscope core, also compiled to WebAssembly for the
  simulator and the HA card.
- **Display in HA**: the `zilloscope-card` card recomputes the device's frames from its state (no image is sent),
  except in stream mode where the relay serves it the E1.31 stream.
- **Power**: 5 V from 2 Molex cables of the PC power supply, 4-pole LP-16 inlet on the right side, ~40 W realistic
  worst case, brightness capped by the firmware.
- **Enclosure**: 502 × 182 × 48, khaki PETG frame in 4 pieces (cuts at ±96, tongues and dovetail keys, no screw on
  the front), smoked acrylic against the LEDs, panels held by 4 screws each on a 3-piece back cover screwed to the
  frame, LP-16 on the right side, hung on the wall by 2 keyholes. Details: `docs/enclosure.md`.

## Licence

Scripts and the code of the 3D page: MIT (`LICENSE`). Documents, design files and print files: CC BY 4.0
(`LICENSE-CC-BY-4.0.md`). Third-party 3D models in the design keep their own licences (listed in that file).
