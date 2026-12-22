# Wall feet (2026-12-11): 6 printed feet glued on the wall side of the back cover, so that each of its 3 pieces rests
# on 2 of them: on the 4 outermost panel screw wells (x = +-223.3, z = +-72.3: 2 on cover_left, 2 on cover_right) and
# on the 2 outer supports of cover_middle (x = 0, z = +-72.5, d 9.8 with a 6.6 hole); the enclosure stands off the
# wall (air gap behind the speaker, whose membrane face is flush with the back) and rests on optional pads.
# Each foot: a cone, wide on the cover (foot_base_d), narrow on the wall side (foot_top_d), foot_h high; a straight
# bore (foot_hole_d) on the axis of the well or support, to reach and take out the CHC M3 panel screw; on the wall side a recess
# for the pad (InLine 12 x 3.6 mm silicone pads, solid: punch them at the centre, or peel them off to reach the screw).
# Separate parts: nothing to reprint on the back cover. Bodies built from temporary B-Reps in a base feature of the
# component wall_feet: re-run build after changing the foot_* parameters (it replaces the component).
#
# Run in Fusion (MCP fusion360), document megazillo:
#   p = r'<repo>\design\fusion\scripts\wall_feet.py'
#   (<repo>: this repository as Windows sees it, e.g. its \\wsl.localhost\... path)
#   ns = {'__file__': p, '__name__': 'wall_feet'}; exec(compile(open(p, encoding='utf-8').read(), p, 'exec'), ns)
#   ns['build'](None)    # the 6 feet
#   ns['export'](None)   # one foot (3MF written by Fusion) in %TEMP%\megazillo\export\wall_feet (print: print/enclosure/wall_feet.3mf, 6 copies)
# Gluing aids, built in "megazillo-test-coupons" (not in the enclosure design, so not in the mockup):
#   ns['tools'](None)    # centring pin (corner feet) and jig (middle feet), 3MF in the same export folder
#   ns['export_tools'](None)   # the same files from the tools already built (no rebuild)
import adsk.core, adsk.fusion, os

LIB = os.path.join(os.path.dirname(__file__), 'lib.py')
exec(compile(open(LIB, encoding='utf-8').read(), LIB, 'exec'))

COMP = 'wall_feet'
PARAMS = [
    ('foot_base_d', '24 mm', 'Wall feet: diameter on the back cover (2.6 from the countersink of the corner cover screw)'),
    ('foot_top_d', '16 mm', 'Wall feet: diameter on the wall side (rim of 1.8 around the pad)'),
    ('foot_h', '6 mm', 'Wall feet: height, gap to the wall without pads (favourite)'),
    ('foot_hole_d', '7 mm', 'Wall feet: straight bore on the panel screw well (d 6.5): key and CHC M3 head (5.5) pass'),
    ('foot_pad_d', '12.4 mm', 'Wall feet: recess for the pad (InLine silicone pads 12 x 3.6, 0.2 per side)'),
    ('foot_pad_p', '2 mm', 'Wall feet: recess depth (the 3.6 pad stands 1.6 proud)'),
]


def well_axes():
    """(x, z) in cm of the 4 outermost panel screw wells, from the well bores (cylinders of well_d) of the cover."""
    occ = occurrences_of('back_cover')[0]
    r = ev('well_d') / 2
    pts = set()
    for b in occ.bRepBodies:
        if b.name not in ('cover_left', 'cover_right'):
            continue
        for f in b.faces:
            g = f.geometry
            if isinstance(g, adsk.core.Cylinder) and abs(g.radius - r) < 1e-4 and abs(abs(g.axis.y) - 1) < 1e-6:
                pts.add((round(g.origin.x, 4), round(g.origin.z, 4)))
    xm = max(abs(x) for x, z in pts)
    zm = max(abs(z) for x, z in pts if abs(abs(x) - xm) < 0.01)              # 0.1 mm: the panels are placed to 0.02
    out = sorted((x, z) for x, z in pts if abs(abs(x) - xm) < 0.01 and abs(abs(z) - zm) < 0.01)
    assert len(out) == 4, (out, sorted(pts))
    return out


def middle_axes():
    """(x, z) in cm of the 2 outer supports of cover_middle (d 9.8 bosses on x = 0, the farthest from z = 0)."""
    occ = occurrences_of('back_cover')[0]
    body = [b for b in occ.bRepBodies if b.name == 'cover_middle'][0]
    pts = set()
    for f in body.faces:
        g = f.geometry
        if (isinstance(g, adsk.core.Cylinder) and abs(g.radius - 0.49) < 1e-3 and abs(abs(g.axis.y) - 1) < 1e-6
                and abs(g.origin.x) < 0.01):
            pts.add((round(g.origin.x, 4), round(g.origin.z, 4)))
    zm = max(abs(z) for x, z in pts)
    out = sorted((x, z) for x, z in pts if abs(abs(z) - zm) < 0.01)
    assert len(out) == 2, sorted(pts)
    return out


def build(ctx):
    check_doc()
    d = design()
    set_params(PARAMS)
    d.userParameters.itemByName('foot_h').isFavorite = True
    root = d.rootComponent
    for o in occurrences_of(COMP):
        o.deleteMe()
    axes = well_axes() + middle_axes()
    y0 = ev('depth')
    h, rb, rt = ev('foot_h'), ev('foot_base_d') / 2, ev('foot_top_d') / 2
    rh, rp, pp = ev('foot_hole_d') / 2, ev('foot_pad_d') / 2, ev('foot_pad_p')
    tbm = adsk.fusion.TemporaryBRepManager.get()
    cut = adsk.fusion.BooleanTypes.DifferenceBooleanType
    occ = new_component(COMP)
    occ.isGroundToParent = True
    comp = occ.component
    bf = comp.features.baseFeatures.add()
    bf.name = 'wall_feet'
    bf.startEdit()
    for x, z in axes:
        foot = tbm.createCylinderOrCone(P3(x, y0, z), rb, P3(x, y0 + h, z), rt)
        tbm.booleanOperation(foot, tbm.createCylinderOrCone(P3(x, y0 - 0.1, z), rh, P3(x, y0 + h + 0.1, z), rh), cut)
        tbm.booleanOperation(foot, tbm.createCylinderOrCone(P3(x, y0 + h - pp, z), rp, P3(x, y0 + h + 0.1, z), rp), cut)
        comp.bRepBodies.add(foot, bf)
    bf.finishEdit()
    look = appearance('petg_black')
    for i, b in enumerate(sorted(comp.bRepBodies, key=lambda b: (b.boundingBox.minPoint.x, -b.boundingBox.minPoint.z))):
        b.name = 'wall_foot_%d' % (i + 1)
        if look:
            b.appearance = look
    print('wall feet at', [(round(x * 10, 1), round(z * 10, 1)) for x, z in axes], 'h %.1f' % (h * 10),
          'volume each %.2f cm3' % comp.bRepBodies.item(0).volume, 'warnings', unhealthy())


def export(ctx):
    check_doc()
    out = os.path.join(os.environ['TEMP'], 'megazillo', 'export', 'wall_feet')
    os.makedirs(out, exist_ok=True)
    body = [b for b in occurrences_of(COMP)[0].component.bRepBodies if b.name == 'wall_foot_1'][0]
    export_3mf(body, os.path.join(out, 'wall_foot.3mf'))
    print(out, round(body.volume * 1000, 1))


# Gluing aids (2026-12-11). Corner feet: a centring pin through the bore of the foot into the panel screw well under
# it (d 6.5); the head sits on the pad recess floor. Middle feet: the supports under them are solid on the wall side
# (no hole), so a jig: a 3 mm plate with 2 pegs in the middle column wells (x = +-63.3, z = +-72.3, d 6.5) and a ring
# hole for the foot base at x = 0, z = +-72.5 (0.2 further out than the pegs); it lifts off the cone after gluing and
# serves top and bottom (turned by 180 degrees). Sizes in mm, from the parameters of megazillo (well_d 6.5,
# foot_hole_d 7, foot_base_d 24, foot_h 6, foot_pad_p 2).
TOOLS_COMP = 'wall_feet_tools'
TOOLS_X0 = 340.0                             # where they sit in the coupon design, mm (right of the coupons)
PIN = dict(head_d=11.0, head_h=4.0, body_d=6.7, body_h=4.0, tip_d=6.2, tip_h=4.0)
JIG = dict(l=141.0, w=30.0, t=3.0, ring_d=24.4, peg_d=6.2, peg_h=4.0, peg_x=63.3, peg_dz=-0.2)


def tools(ctx):
    app = adsk.core.Application.get()
    assert app.activeDocument.name.startswith('megazillo-test-coupons'), app.activeDocument.name
    d = adsk.fusion.Design.cast(app.activeProduct)
    for o in [o for o in d.rootComponent.occurrences if o.component.name == TOOLS_COMP]:
        o.deleteMe()
    tbm = adsk.fusion.TemporaryBRepManager.get()
    U = adsk.fusion.BooleanTypes.UnionBooleanType
    cut = adsk.fusion.BooleanTypes.DifferenceBooleanType
    m = lambda v: v / 10.0
    cyl = lambda x, y, z0, z1, dia: tbm.createCylinderOrCone(P3(m(x), m(y), m(z0)), m(dia / 2), P3(m(x), m(y), m(z1)), m(dia / 2))
    # pin, head on the bed (z = 0)
    px, py = TOOLS_X0, -40.0
    z = 0.0
    pin = cyl(px, py, z, z + PIN['head_h'], PIN['head_d'])
    z += PIN['head_h']
    tbm.booleanOperation(pin, cyl(px, py, z - 0.01, z + PIN['body_h'], PIN['body_d']), U)
    z += PIN['body_h']
    tbm.booleanOperation(pin, cyl(px, py, z - 0.01, z + PIN['tip_h'], PIN['tip_d']), U)
    # jig, plate on the bed, pegs up (they go down into the wells in use)
    jx, jy = TOOLS_X0 + 90.0, -40.0
    c = adsk.core.Point3D.create(m(jx), m(jy), m(JIG['t'] / 2))
    ob = adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0),
                                                m(JIG['l']), m(JIG['w']), m(JIG['t']))
    jig = tbm.createBox(ob)
    tbm.booleanOperation(jig, cyl(jx, jy, -0.1, JIG['t'] + 0.1, JIG['ring_d']), cut)
    for s in (-1, 1):
        tbm.booleanOperation(jig, cyl(jx + s * JIG['peg_x'], jy + JIG['peg_dz'], JIG['t'] - 0.01, JIG['t'] + JIG['peg_h'],
                                      JIG['peg_d']), U)
    occ = new_component(TOOLS_COMP)
    comp = occ.component
    bf = comp.features.baseFeatures.add()
    bf.name = TOOLS_COMP
    bf.startEdit()
    for body in (pin, jig):
        comp.bRepBodies.add(body, bf)
    bf.finishEdit()
    for b, name in zip(comp.bRepBodies, ('wall_foot_pin', 'wall_foot_jig')):
        b.name = name
    export_tools(ctx)


def export_tools(ctx):
    """3MF (written by Fusion) of the gluing aids already built by tools, in the frame of their component (identity)."""
    app = adsk.core.Application.get()
    assert app.activeDocument.name.startswith('megazillo-test-coupons'), app.activeDocument.name
    d = adsk.fusion.Design.cast(app.activeProduct)
    occ = [o for o in d.rootComponent.occurrences if o.component.name == TOOLS_COMP]
    assert len(occ) == 1, 'run tools first'
    comp = occ[0].component
    out = os.path.join(os.environ['TEMP'], 'megazillo', 'export', 'wall_feet')
    os.makedirs(out, exist_ok=True)
    res = []
    for b in comp.bRepBodies:
        export_3mf(b, os.path.join(out, b.name + '.3mf'))
        res.append((b.name, round(b.volume * 1000, 1)))
    print('tools', res, 'in', out)
