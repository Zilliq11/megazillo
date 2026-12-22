# Printing

**English** | [Français](README.fr.md)

Files ready to print on the Snapmaker U1 (Snorca), and their generators. No 3MF embeds a filament profile or a
`project_settings.config`: printer, process and filaments are the ones chosen in Snorca. Open with
**File → Open project**.

| Folder / file | Content |
|---|---|
| `fit-coupons/links_final.3mf`, `links_final.recipe.json` | 12 final panel links (pitch 15, Ø 7.2 press-fit pegs; 10 + 2 spares), black PETG (head 3): 8.8 g, 29 min |
| `fit-coupons/wall_template_left.3mf`, `_middle`, `_right` (+ recipes) | wall drilling template in 3 dovetailed pieces: outline of the hung enclosure, Ø 3 holes on the screw axis (x ±180, z 60.3), 1 mm, black PETG (head 3): 3 × 12 g, 3 × 23 min |
| `fit-coupons/flute_coupon.3mf`, `flute_coupon.recipe.json` | flute coupon: 39 mm slice of the top border around the cut x = −80 (frame_left, frame_top), copied with its flutes (4 × 0.9 at 16 mm pitch, 3 on the coupon) down to the window; front lip, flutes on the R5 edge, cut hidden in a flute. 6 keys numbered 1 to 6, clearance per side 0.20 / 0.15 / 0.10 / 0.05 / 0 / −0.05 mm, to choose `key_fit` (light press). Frame pieces front face on the bed with a 5 mm brim, khaki PETG (head 2); keys flat, black PETG (head 3): 13.1 g, 1 h 08 |
| `fit-coupons/speaker_coupon.3mf`, `speaker_coupon.recipe.json` | speaker mount coupon: 55 × 110 × 4 plate like the back cover, with the mount planned in `cover_right` for the Waveshare kit's 8 Ω 5 W speaker: 2 mm pocket in the shape of the membrane face (+0.3 per side) with a square notch at each corner, tangent to the column and rounded on it, 2 grilles of slots, 4 columns Ø 8.5 × 7.5 under the ears (36 × 91), FHC M4 × 20 countersunk on the wall side (Ø 4.5 holes, Ø 9 countersinks), M4 nut on the ear; tried on 2026-12-12, the speaker fits (the cover has the same notches and columns, through a window). Wall side on the bed, columns up, no support, black PETG (head 3): 14.6 g, 37 min |
| `enclosure/frame_left.3mf`, `frame_right.3mf` (+ recipes) | frame side pieces (C shapes, 155 × 182 × 48, cuts at x = ±96), Fusion design "megazillo" v25, front face on the bed with a 5 mm brim, khaki PETG (head 2); tree supports enforced only outside the flank, under the plate rebate and the side window: 100% infill in a 10.3 cylinder around each M3 insert (cover columns, side plate): 2 × 87 g, 2 × 3 h 40 |
| `enclosure/frame_{left,right,bars}_front_up.3mf` (+ recipes) | variant of the three frame files **front face up** (back edges of the walls on the bed, 5 mm brim), automatic normal supports (ledge of the front band, side rebate and window, key pockets), same insert modifiers: sides 2 × 111 g, 2 × 3 h 56; bars, keys and plate 97 g + 20 g, 4 h 14 (before 2026-12-18, with tree supports: 2 × 109 g but 2 × 5 h 45; 94 g + 19 g, 5 h 35) |
| `enclosure/frame_bars.3mf`, `frame_bars.recipe.json` | frame top and bottom bars (199.7 × 15.3 × 48), front face on the bed with a 5 mm brim, khaki PETG (head 2); 4 dovetail keys (`key_fit` −0.05) and left side plate (fins, inner face down), black PETG (head 3); no support; 100% infill around the column inserts: 74 g + 18 g, 3 h 28 |
| `enclosure/cover_left.3mf`, `cover_middle.3mf`, `cover_right.3mf` (+ recipes) | back cover pieces (2 panels each; keyholes on the left and right ones, WAGO holders and the speaker mount on the right one), outer face on the bed, black PETG (head 2 for the left one, head 4 for the others), gyroid infill and the maintainer's bridge settings, no support, no vents yet: 89 g, 86 g, 84 g; 3 h 05, 3 h 00, 3 h 10 |
| `enclosure/wall_feet.3mf`, `wall_feet.recipe.json` | the 6 wall feet (2 per back cover piece), glued on its wall side (cone Ø 24 → 16 × 6, Ø 7 bore to the panel screw, Ø 12.4 × 2 recess for InLine 12 × 3.6 pads), and the gluing aids (2 centring pins, 1 jig). Wide base on the bed, no support, black PETG (head 3): 18 g, 40 min |
| `enclosure/side_plate_lp16_fuse.3mf` (+ recipe) | LP-16 side plate with the fuse holder and 6 fins (design v28), seating face on the bed, khaki PETG (head 2); tree supports (auto) only in the hollow behind the LP-16, removed from the back; support blocker in the fuse bore (its 45° walls print alone); 100 % infill around the 4 inserts of the LP-16: 21 g, 56 min |
| `enclosure/side_plate_lp16_fuse_low.3mf` (+ recipe) | the same plate, shape moved 26 mm towards the bottom edge (`side_plate_lp16_fuse_low`, design v39), 7 fins; same supports, blocker and insert modifiers: 21 g, 57 min |

Parts leave Fusion as 3MF files written by Fusion, not STL (rule of 2026-12-18), each in the frame of its component:
the recipes give their shapes and pose in that frame (for the enclosure: the model frame, except the side plates, in
the plate frame of `side_plates.py`). The coupons below still read STL files. The parts come from the Fusion export folder (`%TEMP%\megazillo\export` on Windows), given by `MZ_FUSION_EXPORT`
in `.env` (template: `.env.example`). Load `.env` before the commands below:

```bash
set -a; . ./.env; set +a
```

## Regenerate the panel links and the drilling template

The press-fit and pitch test coupons (`fit_coupons.py`, functions `run` and `run_pitch`) are validated: their
print files are no longer kept here.

Final panel links: in Fusion (design "megazillo-test-coupons"), `run_final` then
`export(None, 'link_final', 'links_final')` of `design/fusion/scripts/fit_coupons.py`, then:

```bash
impression-3d projet print/fit-coupons/links_final.recipe.json --stl-dir "$MZ_FUSION_EXPORT/links_final" -o print/fit-coupons/links_final.3mf
```

Drilling template: in Fusion, `wall_template.py` (`run`, reads the dimensions of the "megazillo" design) then
`export(None, 'wall_template', 'wall_template')` from `fit_coupons.py`, then for each piece:

```bash
for p in left middle right; do impression-3d projet print/fit-coupons/wall_template_$p.recipe.json --stl-dir "$MZ_FUSION_EXPORT/wall_template" -o print/fit-coupons/wall_template_$p.3mf; done
```

## Regenerate the frame, keys, left plate, back cover, fuse plates and wall feet

In Fusion (design "megazillo"), `export_print` of `design/fusion/scripts/frame_split.py` (high quality meshes in
`export/enclosure`, 3MF written by Fusion); for the wall feet, `export` of `design/fusion/scripts/wall_feet.py`
(design "megazillo") and `export_tools` (design "megazillo-test-coupons", gluing aids), in `export/wall_feet`; then:

```bash
for r in frame_left frame_right frame_bars frame_left_front_up frame_right_front_up frame_bars_front_up cover_left cover_middle cover_right side_plate_lp16_fuse side_plate_lp16_fuse_low; do impression-3d projet print/enclosure/$r.recipe.json --stl-dir "$MZ_FUSION_EXPORT/enclosure" -o print/enclosure/$r.3mf; done
impression-3d projet print/enclosure/wall_feet.recipe.json --stl-dir "$MZ_FUSION_EXPORT/wall_feet" -o print/enclosure/wall_feet.3mf
```

## Regenerate the flute coupon

In Fusion, with "megazillo" active and "megazillo-test-coupons" open, `run` then `export` of
`design/fusion/scripts/flute_coupon.py` (the slice and its flutes are copied from "megazillo" as it is open, so rerun it
after changing the `flute_*` parameters), then:

```bash
impression-3d projet print/fit-coupons/flute_coupon.recipe.json --stl-dir "$MZ_FUSION_EXPORT/flute_coupon" -o print/fit-coupons/flute_coupon.3mf
```

## Regenerate the speaker mount coupon

In Fusion, with "megazillo-test-coupons" open, `run` then `export` of `design/fusion/scripts/speaker_coupon.py`
(its dimensions are at the top of the script), then:

```bash
impression-3d projet print/fit-coupons/speaker_coupon.recipe.json --stl-dir "$MZ_FUSION_EXPORT/speaker_coupon" -o print/fit-coupons/speaker_coupon.3mf
```
