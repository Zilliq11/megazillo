# Megazillo enclosure: technical description

**English** | [Français](fr/enclosure.md)

Status as of 2026-12-22: Fusion design "megazillo" **version 39** (since version 25: fuse side plate, centred and low;
speaker mount; wall feet; WAGO holders sunk into the cover), test coupons, gluing aids and drilling template in
"megazillo-test-coupons" **version 9** (Fusion folder `megazillo/`).
Dimensions come from the design's user parameters (names in backticks, e.g. `out_w`). The Blender mockup
(`design/blender/`) and the 3D page "Megazillo éclaté" are rebuilt from this design (§ 13).

Coordinate system used throughout: **x** to the right seen from the front, **z** up, **y** from the front face
(y = 0) towards the wall (y = 48). Origin at the centre of the front face. Dimensions in mm.

## 1. Overview

```
                         front view (502 × 182)
 ╭───────────────────┬──────────────────────┬───────────────────╮
 │ ┌───────────────┐ │ ┌──────────────────┐ │ ┌───────────────┐ │
 │ │  panel 1      │ │ │  panel 2         │ │ │  panel 3   ◄──┼─┼── controller
 │ ├───────────────┤ │ ├──────────────────┤ │ ├───────────────┤ │   (back, HUB75
 │ │  panel 4      │ │ │  panel 5         │ │ │  panel 6      │ │    input)
 │ └───────────────┘ │ └──────────────────┘ │ └───────────────┘ │ ◄ LP-16
 ╰───────────────────┴──────────────────────┴───────────────────╯   (right side)
        x = −80 ─────┘                      └───── x = +80
        back cover cuts, on the panel joints; frame cut at x = ±96
```

- 6 P2.5 64 × 32 panels (160 × 80) edge to edge, in 3 columns × 2 rows: 480 × 160 of lit area
  (192 × 64 pixels). The bottom row is turned 180°.
- Front: a single piece of smoked grey acrylic, 3 mm thick, PLEXIGLAS GS Grey 7C83 (21 % light
  transmission, dark enough to hide the unlit panels), directly against the LEDs. There is no egg-crate
  grid (dropped on 2026-12-09).
- Khaki PETG frame in 4 pieces, with a visible 10 mm border. Only the front edges are rounded; the back is flat
  against the wall.
- Black PETG back cover in 3 pieces seated in the frame. The panels are screwed to the back cover, which is
  screwed to the frame.
- Sides: a plain plate on the left; on the right, a plate with a boss carrying the LP-16 power socket and its
  fuse holder (a version without the fuse stays in the model, hidden).
- Wall mounting: 2 keyholes in the back cover.

## 2. Overall dimensions and depth stack

| Item | Dimension | Parameters |
| --- | --- | --- |
| Overall size | 502 × 182 × 48 | `out_w`, `out_h`, `depth` |
| Front corners | R 14; front edges R 5, sharp rear edges | `corner_r`, `edge_r` |
| Visible border | 10 (window 482 × 162, 1 mm beyond the lit area) | `border`, `win_w`, `win_h` |
| Wall behind the front band | 3 (cavity with R 11 corners) | `wall` |
| Lip in front of the acrylic | 3 | `lip_t` |
| Acrylic slot | 3.2 deep, 0.6 clearance per side (489.2 × 169.2: room for a saw-cut sheet ordered at 488 × 168) | `slot_t`, `acr_clear` |
| Acrylic | 488 × 168 × 3, 3 overlap under the lip | `acr_w`, `acr_h`, `acr_t`, `acr_overlap` |
| Panel pocket | 480.4 × 160.4 × 14.5 (0.2 clearance per side) | `pocket_w`, `pocket_h`, `panel_t` |
| Back cover | 4 thick, from y = 44 to 48, 0.3 clearance against the walls | `cover_t`, `cover_clr` |

```
 front                                                               wall
 y = 0   3   6.2          20.7     27.9                40.7   44    48
 │ lip  │acryl.│   panels    │ board  │  cables (20 mm)    │ gap │back│
 ├──────┼──────┼─────────────┼────────┼────────────────────┼─────┼────┤
 │  3   │ 3.2  │    14.5     │  7.2   │                    │  3  │ 4  │
 └──────┴──────┴─────────────┴────────┴────────────────────┴─────┴────┘
 └──────── solid front band (band_d = 20.7) ──┘└──────── cavity ────────┘
```

The 48 depth (`depth`) is worked out as follows: back of the panels at 20.7 (`band_d`), rearmost point of the
controller at 27.9 (SPK connector), 20 mm of cables, 3 of margin, back cover of 4. `panel_t` = 14.5 was measured
with a ruler on the MuenLed panels received; it is the flat back of the panel, without its 3 mm lugs
(`docs/hardware/panel-p2.5-64x32/specs.md`).

## 3. Frame

### Pieces

The acrylic (488) does not fit through the panel pocket (480.4): the frame must therefore open. It is cut at
x = ±96 (`frame_cut`). Between the two cuts only the borders remain, hence 4 pieces.

The frame cuts are offset by 16 from the panel and back cover joints (x = ±80), so that no hinge line runs through
all the layers (decision of 2026-12-10, back cover already printed): at x = ±80 the frame bars bridge the joint; at
x = ±96 the panels and the back cover do, screwed together there by the corner wells. ±96 sits at the bottom of a
flute (a multiple of the 16 pitch) and keeps the keys (x from 84 to 108) clear of the cover columns (±40 and ±130).

| Piece | Dimensions (x × z × y) | Model volume |
| --- | --- | --- |
| `frame_left`, `frame_right` (C-shaped) | 155 × 182 × 48 | 129.0 cm³ each |
| `frame_top`, `frame_bottom` (bars) | 199.7 × 15.3 × 48 (192 + 2 tongues) | 56.6 cm³ each |
| `key_1` to `key_4` (keys) | 24 × 6 × 6 | 0.6 cm³ each |

All pieces fit on the U1 bed (≤ 250 × 250).

### Invisible joints

The joints show no screws on the front (style constraint, `CLAUDE.md`).

| Item | Dimensions | Parameters |
| --- | --- | --- |
| Bar tongue in a groove of the side pieces | 3 (z) × 4 (x), from y = 7.2 to 13.7, at z = ±85.6; 0.15 clearance per side | `tongue_*` |
| Dovetail keys, slid in from the back into the band | 24 long, 6 at the ends, 3 at the neck, 6 deep from the back of the band; at z = ±84.1; −0.05 clearance per side, i.e. keys 0.1 larger than their pockets (key 6 of the flute coupon, 2026-12-10: printed pockets come out slightly small) | `key_*`, `key_fit` |
| V-groove on the front, on each cut | 2 wide, 1 deep; now inside the flute that runs over each cut (below) | `vgroove_w`, `vgroove_d` |

### Back cover screw columns

The 12 columns rise from the top and bottom walls and each carries an M3 insert for the back cover.

- 8 rectangular columns, 10 wide, at x = ±40 and ±130, with the screw axis at z = ±80.7 (`boss_w`,
  `cover_x_in`, `cover_x_mid`, `cover_screw_z`). These positions avoid the wells and supports of the back cover.
- 4 corner columns that follow the rounded corner: an arc 0.5 into the wall (`corner_col_r` = 11.5), attached to
  both walls. Their screw is on the diagonal, at x = ±239.6, z = ±79.6, 7 from the rounded edge of the back cover
  (`cover_screw_c`).
- The columns have two heights. The part outside the panel pocket runs down to the front band. The part above the
  panel edge (about 4.5, because of the 10 borders) stops 4 from the back of the panels (`boss_gap`).
- The screws are 7 from the edge of the back cover (`cover_screw_m`). Each insert hole is Ø 4.3 × 6, with a
  12 deep hole from the back cover's seat (`insert_d`, `insert_p`, `boss_hole_p`).

### Side windows

Each side has a rabbet for its plate, with a 24 × 126 window in the middle (`side_win_w`, `side_win_h`).
It is cut through the front band down to the panel pocket (`side_win_d` = 10.8), to let the socket wires through.
Under the rabbet, pillars and a rib on the wall side carry 4 blind M3 insert holes per side, at y = 26.5 ± 12 and
z = ±68 (7 deep, `side_hole_p`).

### Relief: flutes

Decision of 2026-12-10, after concept renders, khaki kept: the top and bottom of the frame are fluted. Each flute
runs from the wall over the top (or bottom) face, the R5 front edge and the whole front border down to the window.
The pitch divides `frame_cut`, so each cut sits at the bottom of a flute and disappears in the pattern; the flute
also swallows the V-groove.

| Item | Dimensions | Parameters |
| --- | --- | --- |
| Flutes | 29 per face, 4 wide, 0.9 deep, pitch 16, centred on x = 0, the last at x = ±224, off the R14 corners (`flute_x_max` = 230); first 2.5 at pitch 5, spaced and widened on request | `flute_w`, `flute_d`, `flute_pitch`, `flute_x_max`, `flute_n` |
| Front lip at the bottom of a flute | 2.1 (`lip_t` − `flute_d`) | |

Width, depth and pitch are favourite parameters, to be set from the flute coupon (`flute_coupon.py`, which copies a fluted slice,
`print/fit-coupons/flute_coupon.3mf`). `relief.py` builds them: one sketched band per border (fixed outer contour,
inner contour offset by `flute_d`), cut over `flute_w` through the 4 pieces, patterned along x.

## 4. Front: acrylic and panels

- The acrylic sits in the slot behind the lip, put in when the frame is assembled.
- The panels rest against the acrylic, in the pocket. Nothing screws them to the frame: the back cover holds them.
- **Panel links** (`panel_links.py`): 10 links of 23 × 8 × 3. Each has 2 pins Ø 7.2 × 4,
  chamfered 0.3, 15 apart, **press-fitted** into the empty corner bosses of the panels
  (−0.2 clearance, `link_pin_fit`; spacing `link_pitch`). Both values come from the printed test coupons.
  - 8 horizontal links span the vertical joints x = ±80, at z = ±7.5 and ±72.5 (7.5 from the edges, `boss_edge_m`).
  - 2 vertical links span the joint between the rows, at x = ±232.5.
  - The closed back cover, 0.19 from the corner wells, keeps them from coming out.
- The empty bosses of the panels received are **symmetrical**, 7.5 from both edges. Those of the Adafruit 5036
  model are not: small overlaps therefore remain between the model and the links or the supports
  (≈ 10 mm³ per pin, ≈ 26 mm³ per support). They come from the model, not from the enclosure.

## 5. Back cover

### Pieces and fastening

The back cover is in 3 pieces cut at x = ±80, with 0.2 clearance between them (`cover_gap`). Each piece carries the
2 panels of its column.

| Piece | Dimensions (x × z × y, wells included) | Model volume |
| --- | --- | --- |
| `cover_left` | 167.6 × 175.4 × 31.3 | 136.2 cm³ |
| `cover_middle` | 159.8 × 175.4 × 31.3 | 131.4 cm³ |
| `cover_right` (with the WAGO holders and the speaker mount) | 167.6 × 175.4 × 31.3 | 125.2 cm³ |

- Fastening to the frame: 4 FHCS (countersunk) M3 × 12 per piece, 12 in all, with Ø 6.5 90° countersinks (`csk_d`),
  into the column inserts.
- **Panel screw wells**: 4 per panel (at the corners), 24 in all. Each well is a Ø 10 tube running from the back
  cover to the back of the panel, with a Ø 6.5 bore for the head of the SHCS (socket head cap screw) M3 × 12. The
  well floor is 5: the screw goes 7 into the panel insert, which takes 10.5 according to the measurement
  (`standoff_d`, `well_d`, `well_floor`, `panel_screw_l`, `panel_screw_e`).
- **Supports at the middle of each panel side**:
  - long sides: Ø 9.8 column on the ring of the central boss, and a Ø 6.6 × 4 pin in its hole
    (`boss_col_d`, `boss_pin_d`, `boss_pin_l`);
  - short sides: Ø 7 column with a Ø 2.6 × 3.5 hole for the panel's lug, which aligns the panel when screwing it
    (`pin_col_d`, `pin_hole_d`, `pin_hole_p`);
  - 12 supports of each kind.

### WAGO holders

There are 2 clip holders for WAGO 221-415 (WAGO tilted 15°), one per polarity. They are derived from the design
"support wago 221" (from another of the maintainer's projects) and joined to `cover_right`. They are stacked vertically behind the bottom-right
panel, between its vertical centre line and the right wells, wire entries facing −x (towards the panel power plugs
and the controller): x from 188.2 to 213.6, z from −76.3 to −6.7, 3 between holders (2026-12-11; before, side by
side at x 157 to 226.6 and z −65.5 to −40.1, under the power plug of that panel, which sits on its centre line at
x = 160 and stands 20 behind its back). They are sunk 3.35 into the cover (`WAGO_SINK`, 2026-12-12), so that the
lowest point of the WAGO floor is flush with its inner face: they stand 13.9 instead of 17.25, the cover fills the
open parts of their base. Their number is `WAGO_N` in `back_cover.py`. The WAGOs are in the model
(`wago_221-415` from the `models` folder, `hardware` component, `place_wagos` in `hardware.py`): back against the
bottom of the pocket, base on the tilted floor, levers and wire entries facing up. The `Support 221-415` components
stay hidden in the design: they are the tool bodies of the `wago_holders_join` join, do not delete them.

### Speaker

The 8 Ω 5 W speaker of the Waveshare kit (45 × 100 × 21, `docs/hardware/waveshare-esp32-s3-rgb-matrix/specs.md`)
sits in `cover_right` (decision of 2026-12-11, so that only this piece is reprinted), long axis vertical, behind the
bottom right panel, membranes towards the wall, through a window of the cover (`speaker_mount` in `back_cover.py`,
`SPEAKER_PARAMS`, `spk_*`). Its outline comes from the GrabCAD model, the notches, the ears and their spacing from
the coupon tried with the received part (2026-12-12).

| Item | Dimensions | Parameters |
| --- | --- | --- |
| Position | centre x = 128.4 (4.2 from the left wells and from the middle supports), z = −23 (2.7 above the frame column at x = 130) | `spk_x`, `spk_z` |
| Window | through the cover, shape of the membrane face (45 × 100 + 0.3 per side) with a square notch at each corner, under the ear: its sides tangent to the column, its inner corner rounded on it; straight edges 27.5 at the ends and 82.5 along the sides; the membrane face is flush with the wall side, which acts as the grille | `spk_w`, `spk_l`, `spk_clr`, `spk_out` |
| Columns | 4, Ø 8.5 × 5.5 under the ears (36 × 91; ears 9.5 below the membrane face) | `spk_col_d`, `spk_ear_x`, `spk_ear_z`, `spk_ear_drop` |
| Screws | 4 FHC M4 × 20 from the wall side (Ø 4.5 holes, Ø 9 countersinks, 0.25 into the window edge), M4 nut on each ear (about 2 thick), no washer: the nut (7 across flats) covers the ear hole (about 6.5) | `spk_screw_d`, `spk_csk_d` |

- The HUB75 plugs of the panels stand **8 mm** off their backs (`docs/hardware/panel-p2.5-64x32/specs.md`); the
  input plug of the bottom right panel (about x 115 to 124, z −55 to −31) is under the speaker, whose back stops at
  y = 27: **1.7 mm into the measured plug height**, accepted by the maintainer, to be tried (the plug and its
  ribbon are expected to give way). No other place in the back cover clears the plugs (they repeat in each column
  of panels, 54 mm apart in z); `spk_out` = 3 would clear them, with the speaker 3 mm proud of the back and at
  least 6 mm to the wall.
- Earlier versions: a 2 mm pocket with 2 grilles of slots (v30 in M3, v31 and v32 in M4), R 10 corner notches and
  columns at 38 × 93 from the model (v30 to v35): the first coupon showed the notches too big and the columns 2 mm
  too far apart on both axes.
- The model is in the design (`speaker_waveshare_8ohm_5W` from the `models` folder, `hardware` component,
  `place_speaker` in `hardware.py`), with its screws and nuts (groups `speaker_screws` and `speaker_nuts` of
  `hardware.py`, nuts on the screw axes, nut model from `fastener_models.py`). The model differs from the received
  part (ears at 38 × 93, R 10 corner notches): it meets the columns, the screws and the nuts by a few mm³, nothing
  else.
- Coupon `speaker_coupon.py` of "megazillo-test-coupons" (`print/fit-coupons/speaker_coupon.3mf`): the same
  notches and columns in a 2 mm pocket with grilles; tried with the speaker on 2026-12-12, it fits.

### Wall feet

6 printed feet glued on the wall side of the back cover (decision of 2026-12-11), 2 per piece: on the outermost panel
screw wells (x = ±223.3, z = ±72.3: 2 on `cover_left`, 2 on `cover_right`) and on the 2 outer supports of
`cover_middle` (x = 0, z = ±72.5, Ø 9.8 with a Ø 6.6 hole): they stand the enclosure off the wall, which gives
air behind the speaker, and carry optional self-adhesive pads. Separate parts, nothing to reprint on the cover
(`wall_feet.py`, component `wall_feet`, `foot_*` parameters).

| Item | Dimensions | Parameters |
| --- | --- | --- |
| Cone | Ø 24 on the cover (2.6 from the countersink of the corner cover screw), Ø 16 on the wall side, 6 high | `foot_base_d`, `foot_top_d`, `foot_h` |
| Bore | Ø 7, straight, on the panel screw well (Ø 6.5): the key and the CHC M3 head pass | `foot_hole_d` |
| Pad recess | Ø 12.4 × 2, for InLine 12 × 3.6 silicone pads (they stand 1.6 proud): gap to the wall 6 without pads, 7.6 with | `foot_pad_d`, `foot_pad_p` |

- A solid pad covers the bore: punch it at the centre (6 or 7 mm punch) or peel it off to take out the panel screw.
- The wall screws of the keyholes must stand out of the wall by the height of the feet (and pads).
- Printed wide base down, no support (`print/enclosure/wall_feet.3mf`, 6 feet and the gluing aids: 18 g, 40 min).

### Keyholes

See § 8.

## 6. Sides

The side interface comes from the Claudemètre: rabbet, window, pillars, 4 inserts. It is identical on both sides,
and any plate derived from the generic plate fits on it.

| Item | Dimensions | Parameters |
| --- | --- | --- |
| Generic plate `side_plate` (left side) | 144 × 32 × 4: 3 in the rabbet, 1 proud; R 3 corners, 0.5 fillet on the visible face; 0.15 clearance per side | `plate_h`, `plate_w`, `plate_t`, `plate_proud`, `plate_r`, `plate_rf`, `plate_fit` |
| Position | centred on the flat part of the side: y from 10.5 to 42.5 | `side_y` = 26.5 |
| Screws | 4 SHCS M3 × 6 in Ø 6 × 2 counterbores, 4 from the edges | `cb_d`, `cb_p`, `plate_screw_m` |
| Plate `side_plate_lp16` (right side) | same plate, with the Claudemètre's compact boss in the middle (86 long); face tilted from 33 to 30°, ridge 17.5 from the side | `boss_len`, `boss_face`, `boss_angle`, `boss_sail` |
| Fins of the generic plate | 19 slots 26 × 3, 1.5 deep (2.5 left), pitch 6, centred between the screws; on the LP-16 plates, the same slots where the face is flat (`fins` of `side_plate_fuse.py`): 6 on the centred fuse plate (±42 to ±54 from the centre), 7 on the low one (−54 to −18), 10 on the plate without the fuse (−54 to −42 and 18 to 54, plate frame) | `fin_l`, `fin_w`, `fin_d`, `fin_pitch`, `fin_n` |
| LP-16 socket | Ø 16.5 bore; 4 screws 20 apart into 5 deep M3 inserts; **connector facing down** (180°), can be turned to face up with the same piece | `lp16_hole`, `lp16_screws`, `insert_p_min`, `lp16_turn` |

The model carries a **2-pole** LP-16: the planned 4-pole one has the same exterior. Its screws come with the socket
(Phillips FHCS, 4 nuts not used), the same as on the Claudemètre: they go into M3 heat-set inserts, as in the
Claudemètre's plates, **checked by the user** (2026-12-09). The socket's sheet is in the wiki
("CNLinko LP-16").

Check (`check_side_plates.py`, with the socket in both orientations): the only overlap is the expected ring of the
inserts. The socket stays 4.6 from the frame, and the screw tips 0.8.

### Plate with a fuse `side_plate_lp16_fuse`

Port of the Claudemètre's fuse plate (`plaque_bossage_fusible`, "Gorge" shape): the LP-16 and a 5 × 20 panel fuse
holder (`docs/hardware/fuse-holder-5x20/specs.md`) on two stepped faces, parallel axes at 45°. **One fuse protects
the feed of both pairs** (decision of 2026-12-11). It does not protect the pins of a pair if the other one fails: the
remaining pair then carries the whole current. `side_plate_lp16`, without the fuse, stays in the model, hidden, for a
build without it: all mount on the same interface.

Two variants of the same shape, one component each, differing only by where the shape sits along the plate:
`side_plate_lp16_fuse`, centred, and `side_plate_lp16_fuse_low` (2026-12-18), moved 26 towards the bottom edge (with
the connector facing down), as close to it as the interface screws allow. The low one is shown on the right side, the
centred one is kept, hidden.

Script `side_plate_fuse.py` (`build`, `check`, `fins`, each taking the variant name). The shape dimensions are at the top of the script, not in the
design parameters: to change them, delete the component and build it again. Outline, rails, interface screws, LP-16
bore and inserts come from the parameters of the other plates. The plate is turned by `lp16_turn` like
`side_plate_lp16`: connector facing down, fuse above it, cap facing down too.

| Item | Dimensions |
| --- | --- |
| LP-16 face | 34 long, 45°; upper foot 38 from the plate centre (34.4 on the Claudemètre: shape centred on the long plate), 64 on the low variant (1 between the foot and the counterbores of the interface screws); LP-16 18 from the foot |
| Fuse face | 20 below the LP-16 face; axis 8.5 past the step, 1 between the collar and the boss |
| Tube | drop-shaped section, sides tangent to the boss corners, Ø 22, nose R 8; boss corners R 4.5, edges R 0.5; flush with the seating face |
| Groove | Ø 20 around the cap, stopped 2.5 under the LP-16 face |
| Hollow | width of the window; walls of 6 under the LP-16 face, 4.5 under the step |
| Inside the tube | wall of 4, hole Ø 11.5, hexagonal pocket 15.3 across flats × 3.5 that holds the nut (the holder is tightened from outside), bore Ø 18 |

The plate stands 24.8 proud of the side. Check (`check`, connector facing down): the only overlaps are the expected
ones, the 4 inserts of the plate in their seats (81.8 mm³, like the 4 of the frame side). Nothing touches the panels,
the controller, the back cover or the hardware. Gaps to the frame: LP-16 5.5 (4.35 on the low variant), fuse holder
9.5, LP-16 screws 3.1. To
be confirmed on a printed part, as on the Claudemètre: thread (Ø 11 on the model, or M12), nut and strength of the
tube.

## 7. Controller and wiring

- The Waveshare ESP32-S3-RGB-Matrix controller is plugged onto the HUB75 input of the top-right panel. It is placed
  from the user's close-up photo (±1 mm), its bottom edge level with the bottom row of inserts. It covers the
  bottom middle insert (`docs/hardware/panel-p2.5-64x32/specs.md`); the corner insert, which is used, stays free.
  Its envelope model comes from `controller_model.py`.
- Power: the 4-pole LP-16 socket receives 2 pairs +5 V / GND, joined by a Y, then through
  a single fuse on the side plate (§ 6). Distribution is in a star, through one WAGO 221-415 per polarity, with 5 wires on each:
  - the feed (the Y from the LP-16, after the fuse);
  - the 3 Y cables supplied with the panels, each for 2 panels;
  - the controller, through its H2 / H3 nuts.

  The socket wires go through the right side window.
- The cables are not modelled. The depth allows 20 mm for them behind the controller. They must stay out of the
  path of the wall screw heads (§ 8).

## 8. Wall mounting

### Keyholes

There are 2 keyholes in `cover_left` and `cover_right` (`keyholes` in `back_cover.py`). They are straight
cuts through the back cover, printable without supports.

| Item | Dimensions | Parameters |
| --- | --- | --- |
| Wall screw | Ø 8 head, Ø 4 shank under the head: design values to be measured on the chosen screws | `keyhole_head_d`, `keyhole_shank_d` (favourites) |
| Position | x = ±180 (360 apart, between the connectors of the top panels); top of the slot at z = 60, above the centre of gravity | `keyhole_x`, `keyhole_z` |
| Large hole and slot | Ø 8.6 centred at z = 49.7; slot 4.6 wide, 0.3 clearance per side | `keyhole_clr` |
| Travel | 10.3: the enclosure drops 10.3 after the heads engage, and each head overlaps 2 of back cover beyond the large hole | `keyhole_travel`, `keyhole_overlap` |

- The enclosure hangs by the back cover. The 12 FHCS M3 × 12 of the back cover carry its weight to the frame.
- The underside of the head must stand about 4.4 off the wall (back cover of 4 + 0.4 clearance). This is a
  **deduced** value, by the same rule as the Claudemètre (3 + 0.4).
- The path of the head (14 wide, 15 behind the back cover) touches no modelled part.

### Drilling template

The template is the `wall_template` component of the "megazillo-test-coupons" design (`wall_template.py`). It follows
the Claudemètre's template: a 1 thick plate with the enclosure's dimensions, a 10 frame, a 20 bar carrying
2 Ø 3 holes, and 1.2 × 3 notches in the middle of the four sides. Its dimensions are read from "megazillo" on
each run (`tpl_*` parameters).

- The outline is that of the enclosure **once hung**: each hole is on the axis of a screw when the shank is
  against the top of the slot.
  - Holes at x = ±180 and z = +60.3 from the centre.
  - That is 30.7 below the top of the enclosure and 71 from the side edges.
- To hang the enclosure, present it 10.6 higher (`tpl_drop`), heads in the large holes, then let it
  drop.
- The template is 502 × 182, too large for the bed. It is therefore cut into 3 pieces (171 / 160 / 171) at
  x = ±80, joined by 4 / 7 × 5 dovetails (0.15 clearance) on the rails and the bar. An upright
  lines each cut.
- The print files are `print/fit-coupons/wall_template_{left,middle,right}.3mf`.

## 9. Fasteners and purchases

| Item | Quantity | Where |
| --- | --- | --- |
| Heat-set insert M3 Hangtife HLTI-M3-SET01 (M3 × 5 × 4) | 24 | 12 back cover columns, 8 sides, 4 LP-16 plate |
| FHCS M3 × 12 | 12 | back cover → frame columns (stock has exactly 12) |
| SHCS M3 × 12 | 24 | back cover wells → panel inserts |
| SHCS M3 × 6 | 8 | side plates |
| LP-16 socket screws | 4 | supplied with the socket (Phillips FHCS M3), into 4 inserts of the plate |
| Panel fuse holder 5 × 20 and fuse | 1 | fuse plate (`docs/hardware/fuse-holder-5x20/specs.md`), rating to be chosen |
| WAGO 221-415 | 2 | holders of `cover_right`, one per polarity |
| Smoked acrylic PLEXIGLAS GS Grey 7C83 (21 %), 3 mm | 1 | 488 × 168, to be ordered at the final dimensions |
| Wood screws and wall plugs | 2 | wall (Ø 8 head, Ø 4 shank under the head, to be chosen and measured) |

Insert hole rule (sheet `docs/hardware/insert-m3-hangtife/specs.md`): Ø 4.3, at least 5 deep, at least 1.6 of
wall. All holes meet it; they were checked with probes. The inserts, screws and nuts are modelled in the
`hardware` component (`hardware.py`), placed by joints on their holes.

## 10. Printed parts

Everything is in PETG. Model colours: frame and LP-16 plate khaki; back cover, left plate, keys and links black.

| Part | Quantity | Print file |
| --- | --- | --- |
| Frame sides | 2 | `print/enclosure/frame_left.3mf`, `frame_right.3mf` (2 × 87 g, 2 × 3 h 40) |
| Frame bars, keys, left plate | 2 + 4 + 1 | `print/enclosure/frame_bars.3mf` (74 g khaki + 18 g black, 3 h 28) |
| Back cover, 3 pieces | 3 | `print/enclosure/cover_left.3mf`, `cover_middle.3mf`, `cover_right.3mf` (89 g, 86 g, 84 g; 3 h 05, 3 h 00, 3 h 10), no vents yet |
| LP-16 plate, with the fuse (`side_plate_lp16_fuse`, centred, or `side_plate_lp16_fuse_low`) or without (`side_plate_lp16`) | 1 | `print/enclosure/side_plate_lp16_fuse.3mf` or `side_plate_lp16_fuse_low.3mf` (21 g, 56 and 57 min); without the fuse: exported, no 3MF yet |
| Panel links | 10 + 2 spares | `print/fit-coupons/links_final.3mf` (8.8 g, 29 min) |
| Drilling template | 3 | `print/fit-coupons/wall_template_*.3mf` (3 × 12 g, 3 × 23 min) |

The volumes given in § 3 and § 5 are those of the solid bodies. The printed weight depends on the infill: it will
be given at slicing (Snorca, 0.20 mm layers, 15 % infill). The frame pieces are printed front face on the bed, like
the flute coupon: flutes, lip, acrylic slot (4.4 mm overhang) and tongues without support. The only enforced
supports are tree supports on the outside of each side piece, under the top of the plate rebate (138 mm bridge) and
of the side window (126 mm); none in the acrylic slot. The left plate prints inner face down, the keys flat. The back
cover prints outer face on the bed, without support (only overhangs: the 1.5 mm ring at the bottom of the
screw wells and the WAGO holders, under 45°). The fuse plate prints seating face on the bed, with tree supports only in
the hollow behind the LP-16 (removed from the back) and a support blocker in the fuse bore, whose 45° walls print
alone.

## 11. Assembly (planned order, not tried yet)

1. Install the heat-set inserts: frame columns, sides, LP-16 plate.
2. Lay flat, front face down, the two frame sides and the bars. Slide the acrylic into the slot, then
   engage the bar tongues and slide the 4 keys in from the back.
3. Place the panels in the pocket, LEDs against the acrylic, the bottom row turned around. Press the
   10 links into the empty bosses.
4. Plug the controller onto the top-right panel. Wire the power: LP-16, WAGOs in their holders,
   panels.
5. Place each back cover piece, then screw it to the panels (8 SHCS M3 × 12 per piece, in the wells) and to the frame
   (4 FHCS M3 × 12).
6. Screw on the side plates (4 SHCS M3 × 6 each).
7. Wall: mark with the template, drill, set the screws about 4.4 proud, then hang (§ 8).

Reaching the controller requires taking the enclosure off the wall; normally, updates go over OTA.

## 12. Checks done on the model

- Interference between all parts. Only the expected overlaps remain: the inserts in their
  holes (Ø 5 in Ø 4.3), the ring of the LP-16 inserts, and the deviations of the Adafruit model (§ 4).
- No feature in error in the timeline.
- Insert holes: closed bottom or shoulder, walls at least 1.6 (24 holes probed).
- Side plates with the socket in both orientations (`check_side_plates.py`); fuse plates, centred and low, connector
  facing down (`side_plate_fuse.py`, `check`).
- Wall screw head path clear.
- Flutes and fins (`relief.py`, `probe`): depths probed at the flutes, the lands, the cuts and past `flute_x_max`;
  `flute_d`, `flute_pitch` and `fin_n` changed then restored, the model follows.

## 13. Design files

| Script (`design/fusion/scripts/`) | Role |
| --- | --- |
| `lib.py` | common functions (parameters, sketches, extrusions, colours), taken from the Claudemètre |
| `frame.py` | one-piece frame: box, window, slot, pocket, cavity, side interface |
| `frame_split.py` | cutting the frame into 4 pieces, tongues, keys, V-grooves; STL export of the assembly, 3MF export (written by Fusion) of the parts to print (`export_print`) |
| `side_plates.py`, `check_side_plates.py` | side plates, LP-16 socket, check |
| `side_plate_fuse.py` | LP-16 plate with a fuse holder (Claudemètre port), check |
| `front_stack.py` | acrylic, panels (Adafruit 5036 model), controller |
| `controller_model.py` | envelope model of the Waveshare controller |
| `back_cover.py` | back cover: frame columns, pieces, screws, wells, supports, WAGO holders, keyholes, speaker mount |
| `panel_links.py` | links between panels |
| `hardware.py` | inserts and screws, placed by joints; WAGOs placed in their holders, speaker in its mount |
| `relief.py` | relief: flutes of the frame, fins of the generic side plate; depth probe |
| `fit_coupons.py` | test coupons (press fit, spacing, final links) and STL export of a component |
| `flute_coupon.py` | flute coupon: fluted slice of the frame around a cut, copied from "megazillo", keys 1 to 6 |
| `speaker_coupon.py` | speaker mount coupon: plate as thick as the back cover with the window, columns and countersunk holes of the speaker mount |
| `wall_feet.py` | the 6 wall feet glued on the back cover (cones with a bore on the outermost panel screw wells and the outer supports of the middle piece, and a pad recess) |
| `wall_template.py` | wall drilling template |
| `export_mockup_parts.py` | export of the visible parts (meshes, positions, colours) to `design/blender/fusion_export/`, source of the Blender mockup and the 3D page |

- Each script is run in Fusion through the MCP; the call line is at the top of the file.
- Dimensions are user parameters. Favourite parameters: `border`, `panel_screw_l`, `panel_screw_e`,
  `boss_pin_l`, `link_pitch`, `link_pin_fit`, `key_fit`, `keyhole_head_d`, `keyhole_shank_d`, `flute_*`, `fin_*`.
- Regenerating the print files: see `print/README.md`.
- `design/fusion/megazillo.f3z`: archive of the design (version 39) with its external models, to open in Fusion
  (File > Open, from the computer; Fusion uploads the design and its models to the chosen folder). To redo it: File >
  Export, type `.f3z`, by hand (the API export leaves the external models out). Fusion writes local paths, with the
  Windows user name, into the archive: `clean_f3z.py` removes them before publication (skill `update-fusion-archive`).
- Blender mockup and 3D page: after each version of the design, `export_mockup_parts.py`, then
  `build_enclosure_d.py` in Blender and `export_mockup.py` (skill `update-mockup`, `design/mockup/README.md`
  (in French)).

## 14. Still to do

- Print the flute coupon (`print/fit-coupons/flute_coupon.3mf`): front lip, flutes on the edge, hidden cut, fit of
  the keys 1 to 6; then set `flute_*` and `key_fit`.
- Vents: up to about 40 W inside the enclosure, ventilation to be validated.
- Controller mounting, cable routing and retention. Fuse: rating to be chosen; thread (Ø 11 or M12) and rating
  of the fuse holder to be confirmed on the part bought.
- Wall screws to be chosen and measured.
- The back cover 3MF again once the vents are added.
- Printing the middle section with 2 panels for the trial, then the whole; ordering the acrylic.
