# LP-16 side plate with a fuse, component side_plate_lp16_fuse: port of the Claudemetre plaque_bossage_fusible
# ("Gorge" shape). LP-16 and 5 x 20 panel fuse holder on two stepped faces, parallel axes at 45 deg. The single
# fuse protects the feed of both +5 V / GND pairs (decision of 2026-12-11). The component holds the plate, the
# connector, the fuse holder and their hardware: it is shown or hidden as a whole, instead of side_plate_lp16, which
# is kept (hidden) for a build without the fuse.
#
# Two variants of the same shape, one component each (VARIANTS), differing only by the position of the shape along
# the plate: side_plate_lp16_fuse, centred (upper foot at 38); side_plate_lp16_fuse_low (2026-12-18), against the
# plate end on the connector side, i.e. the bottom edge with the connector looking down. Only one is shown.
#
# Outline, seated part, rails and the 4 interface screws come from the generic plate parameters (side_plates.py),
# read at build time. The shape dimensions are at the top of this file, not in the design parameters: to change
# them, delete the component and run build() again. Plate frame of side_plates.py: flat on XY, origin at the centre
# of the seating face, visible face towards +Z, X across the frame depth, Y vertical. Mounted on the right flank like
# side_plate_lp16, turned by lp16_turn (180 deg = connector looking down).
#
# Profile: s along the LP-16 face from its upper foot, t below that face.
#
# build(ctx, name): plate, LP-16 with 4 inserts and 4 FHCS M3x12, fuse holder, joint on the right flank; hides
#             side_plate_lp16 and the other variant. fins(ctx, name): slots of the left plate on the flat parts of a
#             fuse plate or of side_plate_lp16. check(ctx, name): read only, interferences and gaps (as
#             check_side_plates.py).
import adsk.core, adsk.fusion, math, os

SP = os.path.join(os.path.dirname(__file__), 'side_plates.py')
exec(compile(open(SP, encoding='utf-8').read(), SP, 'exec'))

V3 = adsk.core.Vector3D.create
JG = adsk.fusion.JointGeometry
NAME = 'side_plate_lp16_fuse'

# upper foot of the LP-16 face above the plate centre (Claudemetre: 34.4), per variant. Centred: 38. Low: plate_h / 2
# - plate_screw_m - cb_d / 2 - 1 = 64, 1 mm between the foot and the interface screw counterbores (as boss_foot).
VARIANTS = {'side_plate_lp16_fuse': 38.0, 'side_plate_lp16_fuse_low': 64.0}
ANGLE = 45.0            # axes above the horizontal (plate frame)
FOOT = VARIANTS[NAME]
FACE = 34.0             # length of the LP-16 face: 1.75 margin under the flange, as on the sides
LP_S = 18.0             # LP-16 centre along the face
STEP = 20.0             # fuse face below the LP-16 face
FUSE_S = 8.5            # fuse axis past the end of the LP-16 face: 1 between collar and boss
R_CORNER, R_NOSE, R_EDGE = 4.5, 8.0, 0.5
R_TUBE, R_BORE, R_HOLE = 11.0, 9.0, 5.75       # hole: thread Ø 11 on the model, to be confirmed on the part
R_GROOVE, LIP = 10.0, 2.5                       # the groove stops under the LP-16 face: margin kept
NUT, NUT_DEPTH = 15.3, 3.5                      # 15 across flats; washers 1 + nut 2.5
WALL_FACE, WALL_STEP, WALL_FUSE = 6.0, 4.5, 4.0
COLLAR = 10.0           # from the model zero to the back of the collar


def use(name):
    """Select the variant built, checked or finned: component name and position of the shape."""
    global NAME, FOOT
    assert name in VARIANTS, name
    NAME, FOOT = name, VARIANTS[name]


def axes_local():
    """Normal of the faces and direction up the slope (towards the upper foot), plate frame. Overrides the
    side_plates.py version (boss_angle) for fit_connector."""
    a = math.radians(ANGLE)
    return V3(0, math.sin(a), math.cos(a)), V3(0, math.cos(a), -math.sin(a))


def largest(sk):
    return max(sk.profiles, key=lambda p: p.areaProperties().area)


def plate_body(comp):
    a = math.radians(ANGLE)
    s, c = math.sin(a), math.cos(a)
    seated, ep = ev('plate_t'), ev('plate_t + boss_rail') * 10
    W, H = ev('plate_w') * 5, ev('plate_h') / 2
    SC = FACE + FUSE_S

    def plate(sv, t, xv=0.0):
        return P3(xv / 10, (FOOT - sv * c - t * s) / 10, (ep + sv * s - t * c) / 10)

    sk = sketch(comp, comp.xYConstructionPlane, 'plate')
    centered_rect(sk, 'plate_w', 'plate_h')
    body = extrude(comp, sk.profiles.item(0), NEW, 'plate_t + boss_rail', POS, 'plate').bodies.item(0)
    body.name = NAME
    assert body.boundingBox.minPoint.z > -1e-4, 'plate extruded the wrong way'
    fillet(comp, [e for e in body.edges if corner_edge(e, ev('plate_w'), ev('plate_h'))], 'plate_r', 'plate_corners')

    # construction lines of both faces and LP-16 centre
    sk = plane_yz(comp, 'axes')

    def pz(sv, t):
        q = plate(sv, t)
        return pyz(sk, q.y, q.z)
    f1 = sk.sketchCurves.sketchLines.addByTwoPoints(pz(0, 0), pz(FACE, 0))
    f1.isConstruction = True
    f2 = sk.sketchCurves.sketchLines.addByTwoPoints(pz(FACE, STEP), pz(FACE + 2 * FUSE_S, STEP))
    f2.isConstruction = True
    centre = sk.sketchPoints.add(pz(LP_S, 0))

    cpi = comp.constructionPlanes.createInput()
    cpi.setByAngle(f2, VI('90 deg'), comp.yZConstructionPlane)
    fplane = comp.constructionPlanes.add(cpi)
    fplane.name = 'plane_fuse_face'
    out_pos = fplane.geometry.normal.dotProduct(V3(0, s, c)) > 0
    inward, outward = (NEG, POS) if out_pos else (POS, NEG)

    def plane_t(t, name):
        i = comp.constructionPlanes.createInput()
        i.setByOffset(fplane, VI('%g mm' % (-t if out_pos else t)))
        p = comp.constructionPlanes.add(i)
        p.name = name
        return p

    def q_(k, sv, xv, t):
        r = k.modelToSketchSpace(plate(sv, t, xv))
        return P3(r.x, r.y, 0)

    def circle(pl, name, r_mm, t):
        k = sketch(comp, pl, name)
        k.sketchCurves.sketchCircles.addByCenterRadius(q_(k, SC, 0, t), r_mm / 10)
        return k

    def closed(k, pts, t):
        L = k.sketchCurves.sketchLines
        first = l = L.addByTwoPoints(q_(k, pts[0][0], pts[0][1], t), q_(k, pts[1][0], pts[1][1], t))
        for p in pts[2:]:
            l = L.addByTwoPoints(l.endSketchPoint, q_(k, p[0], p[1], t))
        L.addByTwoPoints(l.endSketchPoint, first.startSketchPoint)

    def drop(pl):
        """Tube section: sides tangent to the boss corners, nose of radius R_NOSE, flat end."""
        k = sketch(comp, pl, 'drop')
        ca = (FACE - R_CORNER, W - R_CORNER)
        cb = (SC + R_TUBE - R_NOSE, R_TUBE - R_NOSE)
        dx, dy = cb[0] - ca[0], cb[1] - ca[1]
        dist = math.hypot(dx, dy)
        ux, uy = dx / dist, dy / dist
        kk = (R_CORNER - R_NOSE) / dist
        m = math.sqrt(1 - kk * kk)
        n = (kk * ux - m * uy, kk * uy + m * ux)
        ta = (ca[0] + R_CORNER * n[0], ca[1] + R_CORNER * n[1])
        tb = (cb[0] + R_NOSE * n[0], cb[1] + R_NOSE * n[1])
        L = k.sketchCurves.sketchLines

        def arc(p0, mid, p1):
            end = q_(k, p1[0], p1[1], STEP)
            a_ = k.sketchCurves.sketchArcs.addByThreePoints(p0, q_(k, mid[0], mid[1], STEP), end)
            return a_.endSketchPoint if a_.endSketchPoint.geometry.distanceTo(end) < 1e-6 else a_.startSketchPoint

        def middle(sign):
            am = math.atan2(sign * n[1], n[0]) / 2
            return (cb[0] + R_NOSE * math.cos(am), sign * (cb[1] + R_NOSE * abs(math.sin(am))))

        l1 = L.addByTwoPoints(q_(k, ta[0], -ta[1], STEP), q_(k, tb[0], -tb[1], STEP))
        p = arc(l1.endSketchPoint, middle(-1), (SC + R_TUBE, -cb[1]))
        l_ = L.addByTwoPoints(p, q_(k, SC + R_TUBE, cb[1], STEP))
        p = arc(l_.endSketchPoint, middle(1), (tb[0], tb[1]))
        l2 = L.addByTwoPoints(p, q_(k, ta[0], ta[1], STEP))
        L.addByTwoPoints(l2.endSketchPoint, l1.startSketchPoint)
        return k

    # full-width corner: LP-16 face, then back to the plate parallel to the axis
    sk = plane_yz(comp, 'boss')
    q, r = plate(FACE, 0), plate(FACE, FACE * s / c)
    poly(sk, [pyz(sk, y, z) for y, z in ((FOOT / 10, seated), (FOOT / 10, ep / 10), (q.y, q.z), (r.y, ep / 10), (r.y, seated))])
    extrude_sym(comp, largest(sk), JOIN, '%g mm' % (2 * W), 'boss', [body])
    assert comp.bRepBodies.count == 1
    body = comp.bRepBodies.item(0)
    corners = []
    for e in body.edges:
        if isinstance(e.geometry, adsk.core.Line3D):
            p, q2 = e.startVertex.geometry, e.endVertex.geometry
            if abs(abs(p.x) - W / 10) < 1e-4 and abs(abs(q2.x) - W / 10) < 1e-4:
                dy_, dz_ = q2.y - p.y, q2.z - p.z
                ln = math.hypot(dy_, dz_)
                if ln > 0.5 and abs(abs(dy_ / ln * s + dz_ / ln * c) - 1) < 1e-4:
                    corners.append(e)
    assert len(corners) == 2, len(corners)
    fillet(comp, corners, '%g mm' % R_CORNER, 'boss_lower_corners')
    body = comp.bRepBodies.item(0)

    # fuse tube, cut flush with the seating face (and the plate end if it got past it)
    extrude(comp, largest(drop(fplane)), JOIN, '70 mm', inward, 'tube', [body])
    body = comp.bRepBodies.item(0)
    big = H + 1.0
    k = sketch(comp, comp.xYConstructionPlane, 'flush_back')
    k.sketchCurves.sketchLines.addTwoPointRectangle(P3(-big, -big, 0), P3(big, big, 0))
    extrude(comp, k.profiles.item(0), CUT, '80 mm', NEG, 'flush_back', [body])
    body = comp.bRepBodies.item(0)
    if body.boundingBox.minPoint.y < -H - 1e-4:
        k = sketch(comp, comp.xYConstructionPlane, 'flush_end')
        k.sketchCurves.sketchLines.addTwoPointRectangle(P3(-big, -big, 0), P3(big, -H, 0))
        extrude(comp, k.profiles.item(0), CUT, 'plate_t + boss_rail', POS, 'flush_end', [body])
        body = comp.bRepBodies.item(0)
    assert body.boundingBox.minPoint.y > -H - 1e-4 and body.boundingBox.minPoint.z > -1e-4

    # hollow behind the LP-16, window width
    sk = plane_yz(comp, 'hollow')
    sf = FACE - WALL_STEP
    h1, h2, h3 = plate((WALL_FACE * c - ep) / s, WALL_FACE), plate(sf, WALL_FACE), plate(sf, (sf * s + ep) / c)
    poly(sk, [pyz(sk, p.y, p.z) for p in (h1, h2, h3)])
    extrude_sym(comp, largest(sk), CUT, 'side_win_w', 'hollow', [body])
    body = comp.bRepBodies.item(0)

    # groove around the cap
    k = circle(fplane, 'groove', R_GROOVE, STEP)
    extrude(comp, k.profiles.item(0), CUT, '%g mm' % (STEP - LIP), outward, 'groove', [body])
    body = comp.bRepBodies.item(0)

    # edges: around the LP-16 face, around the fuse face, then the rails
    def t_of(p):
        return (p.y * 10 - FOOT) * s + (p.z * 10 - ep) * c

    def s_of(p):
        return -(p.y * 10 - FOOT) * c + (p.z * 10 - ep) * s

    def on(e, t):
        return abs(t_of(e.startVertex.geometry) + t) < 1e-3 and abs(t_of(e.endVertex.geometry) + t) < 1e-3

    def corner_round(e):
        return any(isinstance(f.geometry, adsk.core.Cylinder) and abs(f.geometry.radius - R_CORNER / 10) < 1e-4 for f in e.faces)

    zr, wp, hp = ep / 10, ev('plate_w') / 2, H
    e1, e2, e3 = [], [], []
    for e in body.edges:
        p, q2 = e.startVertex.geometry, e.endVertex.geometry
        if on(e, 0):
            if not (abs(p.z - zr) < 1e-4 and abs(q2.z - zr) < 1e-4):    # not the re-entrant feet on the rail
                e1.append(e)
        elif on(e, STEP):
            g = e.geometry
            if isinstance(g, (adsk.core.Arc3D, adsk.core.Circle3D)):
                if abs(g.radius - R_NOSE / 10) < 1e-4:
                    e2.append(e)
            elif not corner_round(e) and not (abs(s_of(p) - FACE) < 1e-3 and abs(s_of(q2) - FACE) < 1e-3):
                e2.append(e)
        elif abs(p.z - zr) < 1e-4 and abs(q2.z - zr) < 1e-4:
            if (abs(p.x - q2.x) < 1e-4 and abs(abs(p.x) - wp) < 1e-4) or (abs(p.y - q2.y) < 1e-4 and abs(abs(p.y) - hp) < 1e-4) \
                    or (isinstance(e.geometry, adsk.core.Arc3D) and abs(e.geometry.radius - ev('plate_r')) < 1e-4):
                e3.append(e)
    ff = comp.features.filletFeatures
    inp = ff.createInput()
    for lst in (e1, e2, e3):
        coll = adsk.core.ObjectCollection.create()
        for e in lst:
            coll.add(e)
        inp.edgeSetInputs.addConstantRadiusEdgeSet(coll, VI('%g mm' % R_EDGE), True)
    ff.add(inp).name = 'edges'
    body = comp.bRepBodies.item(0)

    # inside the tube: bore, nut pocket (tightened from outside), hole for the thread
    t1 = WALL_FUSE + NUT_DEPTH
    k = circle(plane_t(t1, 'plane_bore'), 'bore', R_BORE, STEP + t1)
    extrude(comp, k.profiles.item(0), CUT, '70 mm', inward, 'bore', [body])
    body = comp.bRepBodies.item(0)
    f = plate(SC, STEP)
    if f.y * 10 - f.z * 10 * s / c - R_BORE / c < -H * 10 + 3:
        # the bore would reach the plate end: band closed below
        k = sketch(comp, comp.xYConstructionPlane, 'end_band')
        k.sketchCurves.sketchLines.addTwoPointRectangle(P3(-0.8, -H + 0.05, 0), P3(0.8, -H + 0.3, 0))
        extrude(comp, k.profiles.item(0), JOIN, 'plate_t + boss_rail', POS, 'end_band', [body])
        body = comp.bRepBodies.item(0)
    rc = NUT / 2 / math.cos(math.radians(30))
    k = sketch(comp, plane_t(WALL_FUSE, 'plane_nut'), 'nut_pocket')
    closed(k, [(SC - rc * math.sin(math.radians(60 * i - 60)), rc * math.cos(math.radians(60 * i - 60))) for i in range(6)],
           STEP + WALL_FUSE)
    extrude(comp, k.profiles.item(0), CUT, '%g mm' % NUT_DEPTH, inward, 'nut_pocket', [body])
    body = comp.bRepBodies.item(0)
    hole = circle(fplane, 'fuse_hole', R_HOLE, STEP)
    extrude(comp, hole.profiles.item(0), CUT, '%g mm' % WALL_FUSE, inward, 'fuse_hole', [body])
    body = comp.bRepBodies.item(0)

    face = boss_holes(comp, body, f1, centre)
    body = comp.bRepBodies.item(0)
    plate_screws(comp, body, 'plate_t + boss_rail', 'plate_screws')
    return comp.bRepBodies.item(0), face, hole


def fit(occ, comp, df, target, n, y_want, name, offsets=(None,)):
    """Rigid joint of the model origin on a sketch point (proxy), trying the possible senses."""
    root = design().rootComponent
    sub = comp.occurrences.addByInsert(df, adsk.core.Matrix3D.create(), True)
    sub.isGroundToParent = False
    o = sub.createForAssemblyContext(occ)
    want = target.worldGeometry
    for flip in (False, True):
        for off in offsets:
            for ang in ('0 deg', '90 deg', '180 deg', '270 deg'):
                ji = root.joints.createInput(JG.createByPoint(sub.component.originConstructionPoint.createForAssemblyContext(o)),
                                             JG.createByPoint(target))
                ji.setAsRigidJointMotion()
                ji.isFlipped = flip
                ji.angle = VI(ang)
                if off:
                    ji.offset = VI(off)
                j = root.joints.add(ji)
                j.name = name
                p, x, y, z = o.transform2.getAsCoordinateSystem()
                gap = abs(j.offset.value) if off else 0
                above = want.copy()
                v = n.copy()
                v.scaleBy(gap)
                above.translateBy(v)
                if p.distanceTo(above) < 1e-3 and z.dotProduct(n) > 0.999 and y.dotProduct(y_want) > 0.999:
                    return o, (flip, ang, off)
                j.deleteMe()
    raise RuntimeError('no pose fits ' + name)


def hardware(occ, comp, body, lp, n):
    """4 inserts in the seats and 4 FHCS M3x12 in the flange countersinks."""
    def height(e):
        return e.geometry.center.asVector().dotProduct(n)

    def circles(bd, r):
        out = [e for e in bd.edges if isinstance(e.geometry, adsk.core.Circle3D) and abs(e.geometry.radius - r) < 1e-4
               and abs(abs(e.geometry.normal.dotProduct(n)) - 1) < 1e-4]
        top = max(height(e) for e in out)
        return [e for e in out if abs(height(e) - top) < 1e-3]

    seats = circles(body.createForAssemblyContext(occ), ev('insert_d') / 2)
    csinks = circles(max(lp.bRepBodies, key=lambda b: b.volume), 0.3)
    assert len(seats) == 4 and len(csinks) == 4, (len(seats), len(csinks))
    for i, e in enumerate(seats):
        bind(occ, comp, model_file('heat_insert_M3'), e, n, 'fuse_plate_insert_%d' % (i + 1), appearance('brass'))
    for i, e in enumerate(csinks):
        # the head stands proud of the flange: the model has a 0.2 mm cylindrical rim that the countersink lacks
        bind(occ, comp, model_file('screw_FHCS_M3x12'), e, n, 'fuse_plate_screw_%d' % (i + 1), appearance('black_oxide'), '-0.2 mm')


def build(ctx, name=NAME):
    use(name)
    check_doc()
    d = design()
    root = d.rootComponent
    assert not occurrences_of(NAME), 'already built'
    occ = new_component(NAME)
    occ.isGroundToParent = False
    comp = occ.component
    occ.activate()
    body, face, hole = plate_body(comp)
    body.appearance = appearance('petg_khaki')
    d.activateRootComponent()
    # hardware while the only occurrence of the component is at the identity (see the Fusion skill notes)
    n, u = axes_local()
    ctr = [p for p in face.sketchPoints if p.isReference][0].createForAssemblyContext(occ)
    lp, pose_lp = fit(occ, comp, model_file('connector_LP-16_2pole'), ctr, n, u, 'fuse_plate_lp16')
    for bd in lp.bRepBodies:   # the STEP carries its own colours
        bd.appearance = appearance('black_oxide')
    hardware(occ, comp, body, lp, n)
    fc = hole.sketchCurves.sketchCircles.item(0).centerSketchPoint.createForAssemblyContext(occ)
    fuse, pose_f = fit(occ, comp, model_file('fuse_holder_5x20'), fc, n, V3(1, 0, 0), 'fuse_holder',
                       ('%g mm' % COLLAR, '%g mm' % -COLLAR))
    # on the right flank, turned like side_plate_lp16
    ji = root.joints.createInput(JG.createByPoint(comp.originConstructionPoint.createForAssemblyContext(occ)), flank_origin(1))
    ji.setAsRigidJointMotion()
    j = root.joints.add(ji)
    j.name = NAME + '_right'
    j.angle.expression = 'lp16_turn'
    for other in ['side_plate_lp16'] + [v for v in VARIANTS if v != NAME]:
        for o in occurrences_of(other):
            o.isLightBulbOn = False
    b = comp.bRepBodies.item(0)
    print(NAME, bbox_mm(b), 'faces', b.faces.count, 'volume mm3', round(b.volume * 1000), 'bodies', comp.bRepBodies.count,
          'LP-16', pose_lp, 'fuse', pose_f, 'parts', comp.occurrences.count, 'warnings', unhealthy())


def check(ctx, name=NAME):
    """Read only: interferences of the plate, its parts and the frame, between groups; minimum gaps to the frame."""
    use(name)
    app_ = adsk.core.Application.get()
    d = design()
    root = d.rootComponent
    occ = {o.name: o for o in root.occurrences}
    fp = occ[NAME + ':1']
    groups = {'frame': list(occ['frame:1'].bRepBodies), 'plate': [fp.bRepBodies.item(0)]}
    for c in fp.childOccurrences:
        nm = c.component.name
        key = 'lp16' if nm.startswith('connector') else 'fuse' if nm.startswith('fuse') else \
            'inserts' if nm.startswith('heat') else 'screws'
        bodies = list(c.bRepBodies)
        for c2 in c.childOccurrences:
            bodies += list(c2.bRepBodies)
        groups.setdefault(key, []).extend(bodies)
    # neighbours whose bounding box meets that of the plate, connector and fuse holder
    zone = fp.bRepBodies.item(0).boundingBox.copy()
    for g in ('lp16', 'fuse'):
        for b in groups[g]:
            zone.combine(b.boundingBox)
    for o in root.allOccurrences:
        top = o.fullPathName.split('+')[0]
        if top.split(':')[0] in ('frame', 'side_plate', 'side_plate_lp16') + tuple(VARIANTS) or not o.isVisible:
            continue
        for b in o.bRepBodies:
            if zone.intersects(b.boundingBox):
                groups.setdefault(top.split(':')[0], []).append(b)
    owner = {}
    coll = adsk.core.ObjectCollection.create()
    for g, bodies in groups.items():
        for b in bodies:
            coll.add(b)
            owner[id(b)] = g
    res = d.analyzeInterference(d.createInterferenceInput(coll))

    def who(ent):
        for g, bodies in groups.items():
            for b in bodies:
                if b == ent:
                    return g
        return ent.parentComponent.name

    out = {}
    for r in res:
        a, b = who(r.entityOne), who(r.entityTwo)
        if a == b:
            continue
        k = ' x '.join(sorted((a, b)))
        out[k] = round(out.get(k, 0) + r.interferenceBody.volume * 1000, 2)
    mm = app_.measureManager
    gaps = {}
    for g in ('plate', 'lp16', 'fuse', 'screws'):
        gaps['frame-' + g] = round(min(mm.measureMinimumDistance(f, b).value for f in groups['frame'] for b in groups[g]) * 10, 2)
    print(NAME, 'lp16_turn', d.userParameters.itemByName('lp16_turn').expression, 'groups',
          {g: len(v) for g, v in groups.items()}, 'interference mm3', out, 'min gaps mm', gaps)


def fins(ctx, name=NAME):
    """Fins of the generic plate (relief.py: fin_l x fin_w, fin_d deep, at fin_pitch, fin_n centred) on the flat parts
    of an LP-16 plate (name: a fuse plate variant or side_plate_lp16), at the same heights as on the left plate: only
    the slots whose area (plus 1 mm) is flat rail face, outside the boss, its hollow and the tube. Plate frame, so
    before the lp16_turn of the joint."""
    check_doc()
    d = design()
    occ = occurrences_of(name)[0]
    comp = occ.component
    assert not comp.features.itemByName('fins'), 'fins already built'
    body = comp.bRepBodies.itemByName(name)
    v0 = body.volume
    zt = ev('plate_t + boss_rail')
    n = int(round(d.userParameters.itemByName('fin_n').value))
    pitch, w, half_l = ev('fin_pitch'), ev('fin_w'), ev('fin_l') / 2
    inside = adsk.fusion.PointContainment.PointInsidePointContainment

    def flat(y):
        for x in (-half_l, -half_l / 2, 0, half_l / 2, half_l):
            for yy in (y - w / 2 - 0.1, y, y + w / 2 + 0.1):
                if body.pointContainment(P3(x, yy, zt - 0.02)) != inside or body.pointContainment(P3(x, yy, zt + 0.02)) == inside:
                    return False
        return True

    keep = [j for j in range(-(n - 1) // 2, (n - 1) // 2 + 1) if flat(j * pitch)]
    assert keep and all(j != 0 for j in keep), keep
    occ.activate()
    pl = comp.constructionPlanes.itemByName('plane_plate_screws')          # rail face, plate_t + boss_rail
    assert pl and abs(abs(pl.geometry.origin.z) - zt) < 1e-6, 'rail face plane'
    sk = sketch(comp, pl, 'fin_slots')
    for j in keep:
        y = sk.modelToSketchSpace(P3(0, j * pitch, zt)).y
        rect(sk, 'fin_l', 'fin_w', '( fin_l ) / 2', '%d * fin_pitch - fin_w / 2' % abs(j), -1, -1 if y > 0 else 1, 0.0, y)
    profs = [p for p in sk.profiles]
    assert len(profs) == len(keep), (len(profs), len(keep))
    extrude(comp, profs, CUT, 'fin_d', NEG if pl.geometry.normal.z > 0 else POS, 'fins', [body])
    d.activateRootComponent()
    removed = (v0 - comp.bRepBodies.itemByName(name).volume) * 1000
    expected = len(keep) * ev('fin_l') * ev('fin_w') * ev('fin_d') * 1000
    assert abs(removed - expected) < 1.0, ('fins volume', removed, expected)
    print(name, 'fins at', [round(j * pitch * 10, 1) for j in keep], 'mm (plate frame), removed mm3', round(removed, 1),
          'warnings', unhealthy())
