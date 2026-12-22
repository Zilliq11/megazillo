# Shared helpers for the Megazillo Fusion scripts (run inside Fusion, exec'd by each script).
# Ported from the lib.py of the maintainer's Claudemetre project, same frame:
# origin at the centre of the front face, X to the right, Z up, +Y towards the wall.
# API units are cm; parameter expressions are in mm.
import adsk.core, adsk.fusion, re

app = adsk.core.Application.get()
VI = adsk.core.ValueInput.createByString
P3 = adsk.core.Point3D.create
HOR = adsk.fusion.DimensionOrientations.HorizontalDimensionOrientation
VER = adsk.fusion.DimensionOrientations.VerticalDimensionOrientation
NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
CUT = adsk.fusion.FeatureOperations.CutFeatureOperation
JOIN = adsk.fusion.FeatureOperations.JoinFeatureOperation
POS = adsk.fusion.ExtentDirections.PositiveExtentDirection
NEG = adsk.fusion.ExtentDirections.NegativeExtentDirection
DOC_NAME = 'megazillo'


def design():
    return adsk.fusion.Design.cast(app.activeProduct)


def export_3mf(body, path):
    """Print mesh of a body as Fusion writes it: 3MF, high refinement, in the frame of the body's component (even for
    a proxy of the assembly). Parts leave Fusion as 3MF, not STL (rule of 2026-12-18); the print recipes give their
    shapes and pose in that frame."""
    em = adsk.fusion.Design.cast(body.parentComponent.parentDesign).exportManager
    opt = em.createC3MFExportOptions(body, path)
    opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
    opt.sendToPrintUtility = False
    assert em.execute(opt), path


def check_doc():
    name = app.activeDocument.name
    assert name == DOC_NAME or name.startswith(DOC_NAME + ' v'), name


def ev(expr):
    """Value of an expression in internal units (cm). Parameter names are replaced by their current values first:
    after a driving parameter changes, evaluateExpression can return the old value of a dependent parameter
    (cover_screw_z after out_h, 2026-12-09) while parameter.value is right."""
    d = design()
    def value(m):
        p = d.allParameters.itemByName(m.group(0))
        if not p:
            return m.group(0)
        if p.unit == '':
            return '(%r)' % p.value
        if p.unit in ('deg', 'rad'):
            return '(%r rad)' % p.value
        return '(%r cm)' % p.value
    return d.unitsManager.evaluateExpression(re.sub(r'[A-Za-z_][A-Za-z_0-9]*', value, expr), 'mm')


def set_params(rows):
    up = design().userParameters
    for name, expr, comment in rows:
        unit = 'deg' if expr.endswith('deg') else ('' if expr.endswith('!') else 'mm')
        expr = expr.rstrip('!')
        p = up.itemByName(name)
        if p:
            p.expression = expr
            p.comment = comment
        else:
            up.add(name, VI(expr), unit, comment)


def toward_wall(comp):
    """Extrusion direction towards +Y (the wall) for a sketch parallel to XZ."""
    return POS if comp.xZConstructionPlane.geometry.normal.y > 0 else NEG


def plane_y(comp, expr, name):
    """Plane parallel to XZ at y = expr (mm, towards the wall)."""
    e = expr if comp.xZConstructionPlane.geometry.normal.y > 0 else '-( ' + expr + ' )'
    return offset_plane(comp, comp.xZConstructionPlane, e, name)


def sketch(comp, plane, name):
    sk = comp.sketches.add(plane)
    sk.name = 'sk_' + name
    return sk


def offset_plane(comp, base, expr, name):
    cpi = comp.constructionPlanes.createInput()
    cpi.setByOffset(base, VI(expr))
    pl = comp.constructionPlanes.add(cpi)
    pl.name = name
    return pl


def spt(sk, u, v):
    """Sketch point from sketch coordinates (cm). Scripts that draw in model coordinates map them first."""
    return P3(u, v, 0)


def rect(sk, w_e, h_e, x0_e, z0_e, sx=-1, sz=-1, cx=0.0, cz=0.0):
    """Rectangle w x h in sketch coordinates; its corner (sx, sz) (-1 = negative side) is dimensioned from the
    origin by x0_e / z0_e (positive distances). cx, cz: centre (cm), only to place the geometry before the
    dimensions."""
    w, h = ev(w_e), ev(h_e)
    pts = [spt(sk, cx - w / 2, cz - h / 2), spt(sk, cx + w / 2, cz - h / 2),
           spt(sk, cx + w / 2, cz + h / 2), spt(sk, cx - w / 2, cz + h / 2)]
    L = sk.sketchCurves.sketchLines
    l0 = L.addByTwoPoints(pts[0], pts[1])
    l1 = L.addByTwoPoints(l0.endSketchPoint, pts[2])
    l2 = L.addByTwoPoints(l1.endSketchPoint, pts[3])
    l3 = L.addByTwoPoints(l2.endSketchPoint, l0.startSketchPoint)
    g = sk.geometricConstraints
    g.addHorizontal(l0); g.addHorizontal(l2); g.addVertical(l1); g.addVertical(l3)
    d = sk.sketchDimensions
    d.addDistanceDimension(l0.startSketchPoint, l0.endSketchPoint, HOR,
                           spt(sk, cx, cz - h / 2 - 0.5)).parameter.expression = w_e
    d.addDistanceDimension(l1.startSketchPoint, l1.endSketchPoint, VER,
                           spt(sk, cx + w / 2 + 0.5, cz)).parameter.expression = h_e
    corner = {(-1, -1): l0.startSketchPoint, (1, -1): l1.startSketchPoint,
              (1, 1): l2.startSketchPoint, (-1, 1): l3.startSketchPoint}[(sx, sz)]
    px, pz = cx + sx * w / 2, cz + sz * h / 2
    d.addDistanceDimension(sk.originPoint, corner, HOR, spt(sk, px / 2, pz + 0.4)).parameter.expression = x0_e
    d.addDistanceDimension(sk.originPoint, corner, VER, spt(sk, px + 0.4, pz / 2)).parameter.expression = z0_e
    return [l0, l1, l2, l3]


def centered_rect(sk, w_e, h_e):
    return rect(sk, w_e, h_e, '(%s) / 2' % w_e, '(%s) / 2' % h_e)


def four_points(sk, ctr, cx, cz, dx_e, dz_e):
    """4 points at (cx +- dx, cz +- dz) around the sketch point ctr."""
    dx, dz = ev(dx_e), ev(dz_e)
    P = sk.sketchPoints
    tr = P.add(spt(sk, cx + dx, cz + dz))
    tl = P.add(spt(sk, cx - dx, cz + dz))
    br = P.add(spt(sk, cx + dx, cz - dz))
    bl = P.add(spt(sk, cx - dx, cz - dz))
    d, g = sk.sketchDimensions, sk.geometricConstraints
    d.addDistanceDimension(ctr, tr, HOR, spt(sk, cx + dx / 2, cz + dz + 0.3)).parameter.expression = dx_e
    d.addDistanceDimension(ctr, tr, VER, spt(sk, cx + dx + 0.3, cz + dz / 2)).parameter.expression = dz_e
    d.addDistanceDimension(ctr, tl, HOR, spt(sk, cx - dx / 2, cz + dz + 0.3)).parameter.expression = dx_e
    g.addHorizontalPoints(tr, tl)
    d.addDistanceDimension(ctr, br, VER, spt(sk, cx + dx + 0.3, cz - dz / 2)).parameter.expression = dz_e
    g.addVerticalPoints(tr, br)
    g.addHorizontalPoints(br, bl)
    g.addVerticalPoints(tl, bl)
    return [tr, tl, br, bl]


def profiles(sk):
    return [sk.profiles.item(i) for i in range(sk.profiles.count)]


def prof_area(p):
    return p.areaProperties(adsk.fusion.CalculationAccuracy.MediumCalculationAccuracy).area


def extrude(comp, prof, op, dist_e, direction, name, bodies=None):
    """prof: a profile or a list of profiles."""
    ext = comp.features.extrudeFeatures
    if isinstance(prof, list):
        coll = adsk.core.ObjectCollection.create()
        for p in prof:
            coll.add(p)
        prof = coll
    inp = ext.createInput(prof, op)
    inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(VI(dist_e)), direction)
    if bodies is not None:
        inp.participantBodies = bodies
    f = ext.add(inp)
    f.name = name
    return f


def fillet(comp, edges, r_e, name):
    coll = adsk.core.ObjectCollection.create()
    for e in edges:
        coll.add(e)
    ff = comp.features.filletFeatures
    inp = ff.createInput()
    inp.edgeSetInputs.addConstantRadiusEdgeSet(coll, VI(r_e), True)
    f = ff.add(inp)
    f.name = name
    return f


def mirror(comp, feats, plane, name):
    coll = adsk.core.ObjectCollection.create()
    for f in feats:
        coll.add(f)
    mf = comp.features.mirrorFeatures
    f = mf.add(mf.createInput(coll, plane))
    f.name = name
    return f


def line_edges(body, axis):
    """Straight edges of body parallel to the model axis 'x', 'y' or 'z', with their two end points (cm)."""
    k = 'xyz'.index(axis)
    out = []
    for e in body.edges:
        if not isinstance(e.geometry, adsk.core.Line3D):
            continue
        a, b = e.startVertex.geometry.asArray(), e.endVertex.geometry.asArray()
        if all(abs(a[i] - b[i]) < 1e-5 for i in range(3) if i != k) and abs(a[k] - b[k]) > 1e-5:
            out.append((e, a, b))
    return out


def bbox_mm(body):
    b = body.boundingBox
    return [round(v * 10, 2) for v in b.minPoint.asArray()], [round(v * 10, 2) for v in b.maxPoint.asArray()]


def new_component(name):
    root = design().rootComponent
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = name
    return occ


def unhealthy():
    tl = design().timeline
    out = []
    for i in range(tl.count):
        it = tl.item(i)
        if it.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
            out.append((it.name, it.errorOrWarningMessage))
    return out


COLOURS = {'petg_khaki': (84, 113, 23), 'petg_black': (22, 22, 22), 'brass': (200, 170, 100), 'black_oxide': (35, 35, 38),
           'smoke': (5, 5, 6), 'grid_black': (12, 12, 12), 'petg_natural': (232, 228, 214)}


def appearance(name):
    """Plain coloured copy of a Fusion library plastic (Prism-115), one per colour name of COLOURS."""
    d = design()
    a = d.appearances.itemByName('mz_' + name)
    if a:
        return a
    lib = app.materialLibraries.itemById('BA5EE55E-9982-449B-9D66-9F036540E140')
    base = lib.appearances.itemById('Prism-115') if lib else None
    if not base:
        return None
    a = d.appearances.addByCopy(base, 'mz_' + name)
    for prop in a.appearanceProperties:
        if isinstance(prop, adsk.core.ColorProperty) and prop.value:
            r, g, b = COLOURS[name]
            prop.value = adsk.core.Color.create(r, g, b, 255)
            break
    return a


def occurrences_of(name):
    return [o for o in design().rootComponent.occurrences if o.component.name == name]
