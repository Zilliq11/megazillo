"""Builds radio.glb, the model of the 3D page, from one STL per body (exported by the 3D Builds CAD tool: --stl --body).

    blender -b --factory-startup -P enclosures/radio/page/build_glb.py -- <stl folder> enclosures/radio/page/radio.glb

Frame of generate.py: mm, x right, y towards the back, z up. Exploded offsets in mm, same frame.
"""
import bpy, datetime, json, math, pathlib, sys
from mathutils import Matrix

SRC, OUT = pathlib.Path(sys.argv[-2]), pathlib.Path(sys.argv[-1]).resolve()
CREAM, WOOD, BRASS, DARK = ("ece0c4", .5, 0), ("8f5a32", .6, 0), ("c9a050", .35, .8), ("33363a", .6, 0)
# id: (bodies with their offset, look, French, English)
GROUPS = {
    "name": ({"name": (0, -150, 0)}, BRASS, ["Nom", "« Megazillo » en cursive, une seule pièce de 2 mm d'épaisseur, collée sur la façade."], ["Name", "“Megazillo” in script, a single 2 mm thick piece, glued on the front."]),
    "knobs": ({"knob_a": (0, -110, 0), "knob_b": (0, -110, 0)}, BRASS, ["Boutons", "Deux boutons rotatifs de 36 mm, pour axe en D de 6 mm. Leur branchement reste à décider."], ["Knobs", "Two 36 mm knobs for a 6 mm D shaft. Their wiring is still to be decided."]),
    "trim": ({"trim_left": (-25, -90, 0), "trim_right": (25, -90, 0)}, BRASS, ["Filet laiton", "Cadre de l'écran en deux moitiés, collé dans sa rainure."], ["Brass trim", "Frame of the screen in two halves, glued in its groove."]),
    "grille": ({"grille_left": (0, -60, 0), "grille_right": (0, -60, 0)}, CREAM, ["Grille", "Deux moitiés, posées par l'arrière et collées. Les fentes sont devant le haut-parleur."], ["Grille", "Two halves, put in from behind and glued. The slots are in front of the speaker."]),
    "box": ({"body_left": (-70, 0, 0), "body_right": (70, 0, 0), "body_top": (0, 0, 60), "body_bottom": (0, 0, -45)}, CREAM, ["Caisson", "Quatre morceaux de moins de 250 mm, vissés par l'intérieur."], ["Box", "Four pieces under 250 mm, screwed together from inside."]),
    "cheeks": ({"cheek_left": (-150, 0, 0), "cheek_right": (150, 0, 0)}, WOOD, ["Joues", "Deux joues de 18 mm, en PLA aspect bois ou en chêne, vissées par l'intérieur."], ["Cheeks", "Two 18 mm cheeks, wood-look PLA or oak, screwed from inside."]),
    "legs": ({n: (0, 0, -110) for n in ("leg_fl", "leg_fr", "leg_bl", "leg_br")}, WOOD, ["Pieds", "Quatre pieds inclinés, vissés sous le caisson."], ["Legs", "Four splayed legs, screwed under the box."]),
    "acrylic": ({"acrylic": (0, 55, 0)}, ("0c0d0f", .15, 0), ["Acrylique fumé (option)", "Plaque de 488 × 168 × 3 mm, facultative : elle cache les LED éteintes et les protège, mais assombrit l'écran. Rien d'autre ne change sans elle."], ["Smoked acrylic (optional)", "488 × 168 × 3 mm sheet, optional: it hides the unlit LEDs and protects them, but dims the screen. Nothing else changes without it."]),
    "panels": ({n: (0, 105, 0) for n in ("panels", "lit_digits", "lit_low", "lit_mid", "lit_high")}, ("1b1d20", .6, 0), ["Panneaux LED", "Six panneaux HUB75 P2,5 de 64 × 32 pixels (forme simplifiée), vissés aux porte-panneaux. L'affichage est un exemple."], ["LED panels", "Six HUB75 P2.5 panels, 64 × 32 pixels each (simplified shape), screwed to the panel holders. The display is an example."]),
    "holders": ({n: (0, 150, 0) for n in ("holder_left", "holder_right")}, DARK, ["Porte-panneaux", "Deux plaques qui tiennent les panneaux. Chacune passe d'un seul tenant sur un joint de panneaux et un joint du caisson."], ["Panel holders", "Two plates that hold the panels. Each one runs unbroken across a panel joint and a box joint."]),
    "controller": ({"controller": (0, 190, 0)}, ("1f6b46", .6, 0), ["Contrôleur", "Carte Waveshare ESP32-S3 (forme simplifiée)."], ["Controller", "Waveshare ESP32-S3 board (simplified shape)."]),
    "speaker": ({"speaker": (0, 105, 0)}, ("26282b", .7, 0), ["Haut-parleur", "Haut-parleur de 45 × 100 mm, vissé derrière la grille (forme simplifiée)."], ["Speaker", "45 × 100 mm speaker, screwed behind the grille (simplified shape)."]),
    "back": ({n: (0, 240, 0) for n in ("back_left", "back_middle", "back_right")}, DARK, ["Fond", "Trois plaques vissées, décalées des joints du caisson, avec les aérations, l'embase LP-16 et le porte-fusible."], ["Back", "Three screwed plates, offset from the joints of the box, with the vents, the LP-16 inlet and the fuse holder."]),
}
EDGES = {"grille", "box", "cheeks", "holders", "back", "panels"}
LIT = {"lit_digits": "ffa63d", "lit_low": "4fd35a", "lit_mid": "e6cf45", "lit_high": "ff5a3c"}
FRONT = Matrix.Rotation(math.pi / 2, 4, "X")
PLACE = {"knob_a": Matrix.Translation((150, -3.5, -119)) @ FRONT, "knob_b": Matrix.Translation((215, -3.5, -119)) @ FRONT}
PLACE |= {n: Matrix.Translation((x, y, -148)) for n, x, y in (("leg_fl", -235, 20), ("leg_fr", 235, 20), ("leg_bl", -235, 62), ("leg_br", 235, 62))}

# The CAD model draws the lit pixels in front of the acrylic; here they lie on the panels, seen through it.
PLACE |= {n: Matrix.Translation((0, 3.17, 0)) @ Matrix.Diagonal((1, .3, 1, 1)) for n in LIT}
ACRYLIC_ALPHA = .2       # each face, for the eye only: the real sheet lets 21 % of the light through


def linear(hexa):
    c = [int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c] + [1]


def material(name, color, rough, metal, lit=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = linear("1b1d20" if lit else color)   # unlit pixels look like the panel
    b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = rough, metal
    if lit:
        b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = linear(color), 1
    return m


bpy.ops.wm.read_factory_settings(use_empty=True)
for gid, (bodies, look, _, _) in GROUPS.items():
    shared = material(gid, *look)
    if gid == "acrylic":
        shared.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = ACRYLIC_ALPHA
        shared.surface_render_method = "BLENDED"
    for body, offset in bodies.items():
        file = SRC / f"{body}.stl"
        bpy.ops.wm.stl_import(filepath=str(file if file.exists() else SRC / "knob_a.stl"))
        o = bpy.context.object
        o.name = body
        o.data.transform(Matrix.Scale(.001, 4) @ PLACE.get(body, Matrix()))
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.remove_doubles(threshold=1e-6)
        bpy.ops.object.mode_set(mode="OBJECT")
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(28))
        o.data.materials.clear()
        o.data.materials.append(material("led_screen_" + body, LIT[body], .6, 0, True) if body in LIT else shared)
        o["mockup_group"], o["mockup_offset"], o["mockup_hardware"], o["mockup_edges"] = gid, [float(v) for v in offset], False, gid in EDGES and body not in LIT
bpy.context.scene["mockup"] = json.dumps({
    "groups": [{"id": g, "fr": fr, "en": en} for g, (_, _, fr, en) in GROUPS.items()],
    "note": {"fr": "576 × 300 × 122 mm. Rien n'a encore été imprimé.", "en": "576 × 300 × 122 mm. Nothing has been printed yet."},
    "date": datetime.date.today().isoformat()}, ensure_ascii=False)
bpy.ops.export_scene.gltf(filepath=str(OUT), export_format="GLB", export_extras=True, export_yup=True, export_apply=True)
print("GLB", OUT.stat().st_size)
