"""Writes the printable "radio" enclosure as Partdown CAD files (3D Builds) in the folder given as argument.

Units mm. x right, y from the front towards the back (0 = front of the acrylic), z up, origin at the screen centre.
The panel, acrylic, controller and insert sizes come from docs/ and design/blender/fusion_export/.
"""
import datetime, json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FRAME = "  frame o = place(origin: [0, 0, 0], z: [0, 0, 1])\n"
LIFT = 198  # the legs stand on z = 0
CREAM, WOOD, BRASS, DARK = "#ece0c4", "#8f5a32", "#c39a4a", "#33363a"

def part(name, title, body, color, material="PETG", made="print(walls: 3, infill: 20)", params=""):
    made = "bought" if made == "bought" else f"made by {made}"
    (OUT / f"{name}.part.txt").write_text(f'partdown 2\npart "{title}" {{\n  material "{material}"\n  color "{color}"\n  {made}\n{params}{body}{FRAME}}}\n')

SEG = '  param seg: count = 0 in 0..2 "Morceau (gauche, milieu, droite)"\n'
def keep(lo, hi, z=600):
    """Keeps one of three pieces along x."""
    return f"""  // Keep one piece, short enough for a 250 mm bed
  let lo = {lo}
  let hi = {hi}
  sketch piece_plan on xz(100) {{ piece = rect(hi[seg] - lo[seg], {z}, center: [(hi[seg] + lo[seg]) / 2, 0]) }}
  piece = cut(piece_plan, outside: true)
"""

part("body", "Caisson", """  // Outer box, cheeks excluded
  sketch box_plan on xz(3) { outline = rect(540, 248, center: [0, -24]) }
  box = extrude(box_plan, 88, down: true)
  soft_front = fillet(edges(box.front, box.top + box.bottom), 9)
  // View of the LEDs, 1 mm wider than the lit area; the 3 mm lip holds the acrylic
  sketch window_plan on xz(4) { view = rect(482, 162) }
  window = cut(window_plan, depth: 5)
  // Acrylic (488 x 168 x 3) then panels, both put in from the back
  sketch pocket_plan on xz { pocket = rect(489.2, 169.2) }
  pocket = cut(pocket_plan, depth: 18)
  // Room for the wiring; its front face at y = 17.7 carries the panel holders
  sketch cavity_plan on xz(-17.7) { cavity = rect(528, 238, center: [0, -24]) }
  cavity = cut(cavity_plan, depth: 80)
  // Speaker chamber behind a 4 mm front wall
  sketch chamber_plan on xz(-1) { chamber = rect(528, 48, center: [0, -119]) }
  chamber = cut(chamber_plan, depth: 20)
  // Opening of the grille, flared at 45 degrees so that the grille prints without support
  sketch opening_land on xz(4) { opening = rect(328, 36, center: [-77.5, -119], corner: 4) }
  land = cut(opening_land, depth: 3)
  sketch opening_front on xz(1) { opening = rect(328, 36, center: [-77.5, -119], corner: 4) }
  sketch opening_rear on xz(-1) { opening = rect(332, 40, center: [-77.5, -119], corner: 6) }
  opening = cut(loft: [opening_front, opening_rear])
  // Shafts of the two rotary encoders
  sketch shaft_plan on xz(4) { shafts = circle(d: 7.2, center: [150, -119]) + circle(d: 7.2, center: [215, -119]) }
  shafts = cut(shaft_plan, depth: 6)
  // Groove that places the brass trim
  sketch groove_plan on xz(3) { groove = rect(498.4, 178.4) - rect(489.6, 169.6) }
  groove = cut(groove_plan, depth: 1)
  // Hidden flanges join the pieces; their slope prints without support
  sketch flange_plan on xz(-26) {
    top_right = polygon([[92, 84], [108, 84], [119, 95], [119, 97], [81, 97], [81, 95]])
    low_right = polygon([[92, -132], [81, -143], [81, -145], [119, -145], [119, -143], [108, -132]])
    all = top_right + low_right + mirror(top_right, across: y) + mirror(low_right, across: y)
  }
  flanges = extrude(flange_plan, 55, down: true)
  // Corner columns for the back
  sketch column_plan on xz(-26) { columns = rect(16, 13, center: [257, 89.5]) + rect(16, 13, center: [-257, 89.5]) + rect(16, 13, center: [257, -137.5]) + rect(16, 13, center: [-257, -137.5]) }
  columns = extrude(column_plan, 55, down: true)
  // Bosses for the middle plate of the back, sloped like the flanges
  sketch boss_plan on xz(-26) {
    top_boss = polygon([[50, 83], [62, 83], [75, 96], [75, 97], [37, 97], [37, 96]])
    low_boss = polygon([[50, -131], [37, -144], [37, -145], [75, -145], [75, -144], [62, -131]])
    all_bosses = top_boss + low_boss + mirror(top_boss, across: y) + mirror(low_boss, across: y)
  }
  bosses = extrude(boss_plan, 55, down: true)
  // M3 heat-set inserts: 4.3 x 6 (docs/hardware/insert-m3-hangtife/specs.md)
  let joint_points = [[40, 89.5], [62, 89.5], [40, -137.5], [62, -137.5]]
  sketch insert_r on yz(100) { holes = repeat(circle(d: 4.3), at: joint_points) }
  inserts_r = cut(insert_r, depth: 6.1)
  sketch clear_r on yz(108) { holes = repeat(circle(d: 3.4), at: joint_points) }
  clear_holes_r = cut(clear_r, depth: 8)
  sketch head_r on yz(121) { holes = repeat(circle(d: 6.5), at: joint_points) }
  heads_r = cut(head_r, depth: 13)
  sketch insert_l on yz(-93.9) { holes = repeat(circle(d: 4.3), at: joint_points) }
  inserts_l = cut(insert_l, depth: 6.1)
  sketch clear_l on yz(-100) { holes = repeat(circle(d: 3.4), at: joint_points) }
  clear_holes_l = cut(clear_l, depth: 8)
  sketch head_l on yz(-108) { holes = repeat(circle(d: 6.5), at: joint_points) }
  heads_l = cut(head_l, depth: 13)
  sketch holder_plan on xz(-11.7) { holes = repeat(circle(d: 4.3), at: mirrored([[24, 89.8], [132, 89.8], [232, 89.8]], across: both)) }
  holder_inserts = cut(holder_plan, depth: 6.1)
  sketch back_plan on xz(-75) { holes = repeat(circle(d: 4.3), at: mirrored([[56, 89.5], [96, 89.5], [104, 89.5], [257, 89.5], [56, -137.5], [96, -137.5], [104, -137.5], [257, -137.5]], across: y)) }
  back_inserts = cut(back_plan, depth: 6.1)
  // Cheeks are screwed from inside
  sketch cheek_plan on yz(271) { holes = repeat(circle(d: 3.4), at: [[35, 45], [65, 45], [35, -95], [65, -95]]) }
  cheek_holes = cut(cheek_plan)
  // Legs are screwed from inside
  sketch leg_plan on xy(-142) { holes = repeat(circle(d: 3.4), at: ring(center: [235, 20], d: 22, count: 3, start: 90 deg)) + repeat(circle(d: 3.4), at: ring(center: [235, 62], d: 22, count: 3, start: 90 deg)) + repeat(circle(d: 3.4), at: ring(center: [-235, 20], d: 22, count: 3, start: 90 deg)) + repeat(circle(d: 3.4), at: ring(center: [-235, 62], d: 22, count: 3, start: 90 deg)) }
  leg_holes = cut(leg_plan, depth: 7)
  // Keep one piece, short enough for a 250 mm bed; the screen separates the two middle bars
  let lo = [-280, -100, -100, 100]
  let hi = [-100, 100, 100, 280]
  let low = [-200, 0, -200, -200]
  let high = [200, 200, 0, 200]
  sketch piece_plan on xz(100) { piece = rect(hi[seg] - lo[seg], high[seg] - low[seg], center: [(hi[seg] + lo[seg]) / 2, (high[seg] + low[seg]) / 2]) }
  piece = cut(piece_plan, outside: true)
  // Printed standing on an end, so that the front needs no support
  frame print_bed = place(origin: [[-270, 100, 100, 270][seg], 40, [-24, 92, -120, -24][seg]], z: [[-1, 1, 1, 1][seg], 0, 0])
""", CREAM, params=SEG.replace("0..2", "0..3").replace("gauche, milieu, droite", "gauche, haut, bas, droite"))

part("holder", "Porte-panneaux", """  // Two halves cut at x = 0, in the middle of the centre panels: each half is in one piece across a joint
  // between panels (x = 80) and a joint of the box (x = 100), and is screwed on both sides of them
  sketch plate_plan on xz(-17.7) {
    tabs = rect(42, 20, center: [100, 90])
    notches = tabs + mirror(tabs, across: y) + mirror(tabs, across: x) + mirror(mirror(tabs, across: x), across: y)
    // Plugs of the panels, then their rear pegs
    plugs = repeat(rect(116, 44, corner: 3), at: grid(center: [0, 0], count: [3, 2], step: [160, 80]))
    pegs = repeat(rect(24, 40), at: grid(center: [0, 0], count: [4, 2], step: [160, 80]))
    // The controller is plugged into the top right panel
    board = rect(54.5, 58, center: [192.25, 34])
    plate = rect(479.6, 189) - notches - plugs - pegs - board
  }
  plate = extrude(plate_plan, 4, down: true)
  sketch panel_plan on xz(-17.7) { holes = repeat(circle(d: 3.4), at: mirrored([[63.3, 72.3], [63.3, 7.3], [96.7, 72.3], [96.7, 7.3], [223.3, 72.3], [223.3, 7.3]], across: both)) }
  panel_holes = cut(panel_plan, depth: 5)
  sketch body_plan on xz(-17.7) { holes = repeat(circle(d: 3.4), at: mirrored([[24, 89.8], [132, 89.8], [232, 89.8]], across: both)) }
  body_holes = cut(body_plan, depth: 5)
""" + keep("[-250, 0.15]", "[-0.15, 250]") + """  frame print_bed = place(origin: [[-120, 120][seg], 21.7, 0], z: [0, 1, 0])
""", DARK, made="print(walls: 4, infill: 40)", params=SEG.replace("0..2", "0..1").replace("gauche, milieu, droite", "gauche ou droite"))

part("back", "Fond", """  // Closes the box, flush with its rear edge. Cut at x = 68, so that the side plates tie the joints of the box (x = 100)
  sketch plate_plan on xz(-81) { plate = rect(527.4, 237.4, center: [0, -24]) }
  plate = extrude(plate_plan, 4, down: true)
  sketch screw_plan on xz(-81) { holes = repeat(circle(d: 3.4), at: mirrored([[56, 89.5], [96, 89.5], [104, 89.5], [257, 89.5], [56, -137.5], [96, -137.5], [104, -137.5], [257, -137.5]], across: y)) }
  screws = cut(screw_plan, depth: 5)
  // Air enters low and leaves high
  sketch vent_plan on xz(-81) {
    vents = repeat(slot(from: [0, -14], to: [0, 14], width: 4), at: row(from: [-230, 55], to: [-94, 55], count: 18)) + repeat(slot(from: [0, -14], to: [0, 14], width: 4), at: row(from: [-48, 55], to: [48, 55], count: 13)) + repeat(slot(from: [0, -14], to: [0, 14], width: 4), at: row(from: [94, 55], to: [230, 55], count: 18)) + repeat(slot(from: [0, -14], to: [0, 14], width: 4), at: row(from: [-230, -95], to: [-94, -95], count: 18)) + repeat(slot(from: [0, -14], to: [0, 14], width: 4), at: row(from: [-48, -95], to: [48, -95], count: 13)) + repeat(slot(from: [0, -14], to: [0, 14], width: 4), at: row(from: [94, -95], to: [126, -95], count: 5))
  }
  vents = cut(vent_plan, depth: 5)
  // LP-16 power inlet and its 5 x 20 fuse holder
  sketch power_plan on xz(-81) { holes = circle(d: 16.5, center: [200, -95]) + repeat(circle(d: 3.4), at: grid(center: [200, -95], count: [2, 2], step: [20, 20])) + circle(d: 11.5, center: [150, -95]) }
  power = cut(power_plan, depth: 5)
""" + keep("[-280, -67.9, 68.1]", "[-68.1, 67.9, 280]") + """  frame print_bed = place(origin: [[-180, 0, 180][seg], 85, -24], z: [0, 1, 0])
""", DARK, params=SEG)

part("cheek", "Joue", """  // Screwed from inside the box: no screw shows
  sketch cheek_plan on yz(270) { cheek = rect(108, 250, center: [41, -24], corner: 17) }
  cheek = extrude(cheek_plan, 18)
  soft_edge = fillet(edges(cheek.end, cheek.sides), 4)
  sketch insert_plan on yz(276.1) { holes = repeat(circle(d: 4.3), at: [[35, 45], [65, 45], [35, -95], [65, -95]]) }
  inserts = cut(insert_plan, depth: 6.1)
  frame print_bed = place(cheek.start, at: [41, -24])
""", WOOD, "PLA", "print(walls: 3, infill: 15)\n  or made by saw then router, material \"Oak\" (density: 710 kg/m3)")

part("trim", "Filet laiton", """  param side: count = 1 in -1..1 "Côté (-1 ou 1)"
  // Glued in its groove
  sketch trim_plan on xz(4.2) { trim = (rect(498, 178) - rect(490, 170)) & rect(300, 200, center: [side * 150.05, 0]) }
  trim = extrude(trim_plan, 2.15, down: true)
  frame print_bed = place(origin: [side * 120, -2.05, 0], z: [0, 1, 0])
""", BRASS, "PLA", "print(walls: 2, infill: 100)")

part("grille", "Grille", """  param half: count = 0 in 0..1 "Moitié (gauche ou droite)"
  let lo = [-250, -77.4]
  let hi = [-77.6, 100]
  // Vertical bars, printed face down
  sketch land_plan on xz(3) { bars = rect(327.4, 35.4, center: [-77.5, -119], corner: 3.7) }
  land = extrude(land_plan, 2, down: true)
  sketch bar_front on xz(1) { bars = rect(327.4, 35.4, center: [-77.5, -119], corner: 3.7) }
  sketch bar_rear on xz(-1) { bars = rect(331.4, 39.4, center: [-77.5, -119], corner: 5.7) }
  bars = loft([bar_front, bar_rear])
  // Glued by its slope, from behind
  sketch rim_front on xz(-1) { rim = rect(331.4, 39.4, center: [-77.5, -119], corner: 5.7) }
  sketch rim_rear on xz(-3) { rim = rect(335.2, 43.2, center: [-77.5, -119], corner: 7.6) }
  rim = loft([rim_front, rim_rear])
  sketch slot_plan on xz(4) { slots = repeat(slot(from: [0, -12], to: [0, 12], width: 4), at: row(from: [-235, -119], to: [-73, -119], count: 19)) }
  slots = cut(slot_plan, depth: 8)
  // Columns of the Waveshare kit speaker: ears 36 x 91, 9.5 mm behind its face (docs/enclosure.md)
  sketch column_plan on xz(-1) { columns = repeat(circle(d: 8), at: grid(center: [-160, -119], count: [2, 2], step: [91, 36])) }
  columns = extrude(column_plan, 11.5, down: true)
  sketch insert_plan on xz(-6.4) { holes = repeat(circle(d: 4.3), at: grid(center: [-160, -119], count: [2, 2], step: [91, 36])) }
  inserts = cut(insert_plan, depth: 6.2)
  sketch piece_plan on xz(100) { piece = rect(hi[half] - lo[half], 100, center: [(hi[half] + lo[half]) / 2, -119]) }
  piece = cut(piece_plan, outside: true)
  frame print_bed = place(origin: [[-160, 0][half], -3, -119], z: [0, -1, 0])
""", CREAM)

part("name", "Nom Megazillo", """  // Script name glued on the plain half of the grille, after the Emerson 653 radio (about 1950)
  // Outlines of the font Damion (SIL Open Font License), letters joined
  sketch name_plan on xz(3) { name = import("name.svg", height: 27, at: [7.5, -119]) }
  name = extrude(name_plan, 2)
  // Thin links at the back hold the M and the dot of the i, hardly seen from the front
  sketch link_plan on xz(3) { links = stroke([[-24.6, -123.8], [-20.0, -123.8]], width: 1.8) + stroke([[27.1, -116.4], [29.0, -112.8]], width: 1.8) }
  links = extrude(link_plan, 1)
  frame print_bed = place(origin: [7.5, -3, -119], z: [0, 1, 0])
""", BRASS, "PLA", "print(walls: 3, infill: 100)")
# The page reads an imported drawing as name.svg.txt; the CAD tool lists it in manifest.txt (--import)
(OUT / "name.svg.txt").write_text((pathlib.Path(__file__).parent / "name.svg").read_text())

part("knob", "Bouton rotatif", """  // Fits a 6 mm D shaft (EC11 encoder); try the bore on a test print
  sketch knob_plan on xy { disc = circle(d: 36) - spin(circle(d: 3, center: [18.4, 0]), count: 30) }
  knob = extrude(knob_plan, 17)
  soft = chamfer(edges(knob.top), 0.6)
  sketch mark_plan on knob.top { mark = slot(from: [0, 7], to: [0, 14], width: 1.6) }
  mark = cut(mark_plan, depth: 0.6)
  // Room for the nut of the encoder
  sketch nut_plan on xy(4) { nut = circle(d: 14.5) }
  nut_room = cut(nut_plan, depth: 4)
  sketch shaft_plan on xy(14) { shaft = circle(d: 6.15) & rect(10, 4.65, center: [0, 0.75]) }
  shaft = cut(shaft_plan, depth: 14)
  frame print_bed = place(knob.top, at: [0, 0])
""", BRASS, "PLA", "print(walls: 3, infill: 30)")

part("leg", "Pied", """  param dx: length = 14 "Écart latéral"
  param dy: length = -24 "Écart avant ou arrière"
  // Disc screwed under the box
  sketch disc_plan on xy { disc = circle(d: 34) }
  disc = extrude(disc_plan, 8, down: true)
  // Leaning leg, splayed so that the radio does not tip forward
  sketch top_plan on xy(-7) { top = circle(d: 21) }
  sketch tip_plan on xy(-50) { tip = circle(d: 11, center: [dx, dy]) }
  leg = loft([tip_plan, top_plan])
  sketch insert_plan on xy { holes = repeat(circle(d: 4.3), at: ring(center: [0, 0], d: 22, count: 3, start: 90 deg)) }
  inserts = cut(insert_plan, depth: 6)
  frame print_bed = place(disc.start, at: [0, 0])
""", WOOD, "PLA", "print(walls: 5, infill: 40)")

part("speaker", "Haut-parleur 45 × 100", """  // rough: outline of the speaker of the Waveshare kit
  sketch box_plan on xz(-3) { box = rect(100, 45, center: [-160, -119]) - repeat(rect(10.5, 10.5), at: grid(center: [-160, -119], count: [2, 2], step: [90, 35])) }
  box = extrude(box_plan, 21, down: true)
  sketch ear_plan on xz(-12.5) { ears = rect(100, 45, center: [-160, -119]) - repeat(circle(d: 6.5), at: grid(center: [-160, -119], count: [2, 2], step: [91, 36])) }
  ears = extrude(ear_plan, 2, down: true)
""", "#26282b", "ABS", "bought")
part("acrylic", "Acrylique fumé (option)", """  // Optional: nothing is held by it, the panels are screwed to their holders
  // rough: opaque here, 21 % transmission in reality
  sketch sheet_plan on xz { sheet = rect(488, 168) }
  sheet = extrude(sheet_plan, 3, down: true)
""", "#14161a", "Acrylic", "bought")
part("panels", "Six panneaux HUB75", """  // rough: flat backs, without plugs or pegs; 0.2 mm play in front
  sketch panel_plan on xz(-3.2) { panels = rect(480, 160) }
  panels = extrude(panel_plan, 14.5, down: true)
  sketch insert_plan on xz(-7.2) { holes = repeat(circle(d: 3), at: mirrored([[63.3, 72.3], [63.3, 7.3], [96.7, 72.3], [96.7, 7.3], [223.3, 72.3], [223.3, 7.3]], across: both)) }
  inserts = cut(insert_plan, depth: 11)
""", "#1b1d20", "ABS", "bought")
part("controller", "Contrôleur Waveshare", """  // rough: bounding box behind the panels, from the Fusion export
  sketch board_plan on xz(-17.75) { board = rect(50, 42, center: [192.5, 28.7]) }
  board = extrude(board_plan, 7.25, down: true)
""", "#1f6b46", "FR4", "bought")
p = OUT / "controller.part.txt"; p.write_text(p.read_text().replace('material "FR4"', 'material "FR4" (density: 1850 kg/m3)'))

GLYPH = {"0": "", "2": "01110 10001 00001 00110 01000 10000 11111", "1": "00100 01100 00100 00100 00100 00100 01110", ":": "0 0 1 0 1 0 0",
         "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110"}
def clock(p, x, z):
    pts = []
    for c in "21:45":
        rows = GLYPH[c].split()
        pts += [(x + k * p, z - r * p) for r, row in enumerate(rows) for k, b in enumerate(row) if b == "1"]
        x += (len(rows[0]) + 1) * p
    return pts
LEVELS = [4, 6, 7, 7, 6, 5, 4, 3, 2, 3, 3, 4, 5, 5, 4, 3, 4, 5, 6, 5, 4, 5, 6, 7]
bars = lambda a, b: [(-218 + i * 19, -70 + j * 8.5) for i, h in enumerate(LEVELS) for j in range(a, min(h, b))]
LIT = {"lit_digits": (clock(9, -215, 66), 8, "#ffa63d"), "lit_low": (bars(0, 3), 7.3, "#4fd35a"), "lit_mid": (bars(3, 5), 7.3, "#e6cf45"), "lit_high": (bars(5, 9), 7.3, "#ff5a3c")}
for name, (pts, s, color) in LIT.items():
    at = ", ".join(f"[{x:g}, {z:g}]" for x, z in pts)
    part(name, "LED allumées", f"  // Display only: lit pixels in front of the acrylic\n  sketch dots_plan on xz {{ dots = repeat(rect({s}, {s}), at: [{at}]) }}\n  dots = extrude(dots_plan, 0.4)\n", color, "Acrylic", "bought")

uses, joints = [], []
def add(alias, file, extra="", at=None):
    uses.append(f'  use {alias} = part("{file}.part"{extra})\n')
    if at is None and alias == "body_bottom": joints.append(f"  joint {alias}_joint = fixed(world_place, {alias}.o, same_way: true)\n"); return
    if at:
        joints.append(f"  frame {alias}_place = {at}\n")
    joints.append(f"  joint {alias}_joint = fixed({alias + '_place' if at else 'body_bottom.o'}, {alias}.o, same_way: true)\n")
add("body_bottom", "body", ", seg: 2")
for n, i in (("left", 0), ("top", 1), ("right", 3)): add(f"body_{n}", "body", f", seg: {i}")
for f, names in (("holder", ("left", "right")), ("back", ("left", "middle", "right"))):
    for i, n in enumerate(names):
        add(f"{f}_{n}", f, f", seg: {i}")
add("cheek_right", "cheek"); add("cheek_left", "cheek", ", mirror: yz")
add("trim_right", "trim", ", side: 1"); add("trim_left", "trim", ", side: -1")
add("grille_left", "grille", ", half: 0"); add("grille_right", "grille", ", half: 1")
add("name", "name")
for a, x in (("knob_a", 150), ("knob_b", 215)): add(a, "knob", "", f"place(origin: [{x}, -3.5, {LIFT - 119}], z: [0, -1, 0])")
for a, x, y, dx, dy in (("leg_fl", -235, 20, -14, -24), ("leg_fr", 235, 20, 14, -24), ("leg_bl", -235, 62, -14, 24), ("leg_br", 235, 62, 14, 24)):
    add(a, "leg", f", dx: {dx}, dy: {dy}", f"place(origin: [{x}, {y}, {LIFT - 148}], z: [0, 0, 1])")
for f in ("speaker", "acrylic", "panels", "controller", *LIT): add(f, f)
(OUT / "main.asm.txt").write_text('partdown 2\nassembly "Radio Megazillo" {\n' + "".join(uses) + "  frame world_place = place(origin: [0, 0, " + str(LIFT) + "], z: [0, 0, 1])\n" + "".join(joints) + "}\n")
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
(OUT / "design.json").write_text(json.dumps({"v": 1, "createdOnFiles": {"v": 1, "at": now}, "title": "Radio Megazillo", "units": "metric", "couldInjure": True, "risks": [], "suggest": [
    {"title": "Build it", "about": "Imprimer et monter la radio"}, {"title": "Try it", "about": "La poser sur un meuble, allumée"}, {"title": "Tip over", "about": "Estimate: bascule-t-elle si on pousse ?"}]}, ensure_ascii=False, indent=1))
(OUT / "printer.txt").write_text(json.dumps({"name": "Snapmaker U1", "bed": [250, 250, 250]}))
(OUT / "saved-views.json").write_text(json.dumps({"views": [{"name": "Éclaté", "explode": 0.6}, {"name": "Dos", "look": "back"}, {"name": "Coupe", "look": "right", "section": {"axis": "x", "at": 0.3}}]}, ensure_ascii=False))
