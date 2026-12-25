**English** | [Français](README.fr.md)

# Other enclosures for Megazillo

Enclosure ideas around the same screen (6 HUB75 panels, 480 × 160 mm). They are contributed by [Zilliq11](https://github.com/Zilliq11) and independent of the main enclosure, which is described in `docs/enclosure.md`.

- `concepts/`: six style mock-ups, not printable as they are.
- `radio/`: the 1960s radio, cut into parts for a 250 mm print bed. **Nothing has been printed or assembled yet.**

![Six styles](concepts/preview.png)

## Radio

3D page, assembled or exploded: https://zilliq11.github.io/megazillo/ (files in `radio/page/`, adapted from `design/mockup/`). It is served by the `gh-pages` branch of the [Zilliq11/megazillo](https://github.com/Zilliq11/megazillo) fork. To update it there: export one STL per body from the CAD tool, run `radio/page/build_glb.py` in Blender, commit, then `git subtree push --prefix enclosures/radio/page origin gh-pages`.

![Radio](radio/preview.png)

576 × 300 × 122 mm with the legs and knobs. Sizes of the panels, acrylic, controller and inserts come from the documents and the Fusion export of this repository.

| Part | Pieces | Material |
|---|---|---|
| Box | 4 (left, top, bottom, right) | cream PETG |
| Panel holders | 2 | dark PETG |
| Back | 3 | dark PETG |
| Grille | 2 | cream PETG |
| "Megazillo" script name | 1 | brass-look PLA |
| Cheeks | 2 | wood-look PLA, or 18 mm oak |
| Legs | 4 | wood-look PLA |
| Trim, knobs | 2 + 2 | brass-look PLA |

Hardware: 60 M3 × 5 × 4 heat-set inserts; M3 screws: 8 × 12 mm (box joints), 20 × 10 mm (cheeks, legs), 56 × 8 mm (panels, holders, back, speaker); acrylic 488 × 168 × 3 (optional); LP-16 inlet and 5 × 20 fuse holder at the back.

Staggered joints: the panels meet at x = ±80 mm, the box is cut at ±100, the panel holders at 0 and the back at ±68, so a screwed part runs unbroken across every panel and box joint.

The smoked acrylic is optional: the panels are screwed to their holders and do not rest on it. Without it the screen is much brighter, but the unlit LEDs and the panel joints show, the panels sit about 6 mm behind the front with a 1 mm gap around them, and the LEDs are not protected. It can be added later by taking out the back and the panel holders.

Assembly: join the box from inside, put the acrylic (optional) then the panels in from the back, screw the holders, wire, close. Grille and trim are glued; the script name is glued on the plain half of the grille. Its outlines (`radio/name.svg`) come from the font [Damion](https://github.com/googlefonts/damionFont) (SIL Open Font License), with the letters joined.

Checked in CAD: no overlap, walls of at least 1.6 mm on the box, holders and grille, and no support needed for any piece in its given position. Strength was not calculated. To check on test prints first: insert holes, knob bore (6 mm D shaft), fuse holder thread, speaker columns.

Not solved: holders for the WAGO connectors, and the two knobs. The controller has only two free pins, so rotary encoders need an I²C board or a second ESP.

Print files: `radio/print/`; choose the filaments in the slicer. `generate.py` writes the CAD source (Partdown, for the 3D Builds artifact): `python3 enclosures/radio/generate.py <folder>`.
