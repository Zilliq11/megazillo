"""Writes the six style mock-ups as Partdown CAD files (3D Builds) in the folder given as argument. Units mm."""
import os,datetime,json
import sys
R=sys.argv[1].rstrip("/")+"/"
os.makedirs(R,exist_ok=True)
O='  frame o = place(origin: [0, 0, 0], z: [0, 0, 1])\n'
WARN='  warning "Plus grand que le plateau de 250 mm : à couper en tronçons une fois le style choisi"\n'
def w(n,s): open(R+n+".txt","w").write(s)
def part(n,title,body,color=None,mat="PETG",made="print",warn=False,alt=True):
    s=f'partdown 2\npart "{title}" {{\n  material "{mat}"{" (density: 1200 kg/m3)" if mat=="Silicone" else ""}\n'
    if color: s+=f'  color "{color}"\n'
    if made=="bought": s+='  bought\n'
    else:
        s+=f'  made by {made}\n'
        if warn: s+=WARN
        if alt: s+='  or made by print(process: "SLS"), material "PA12"\n'
    w(n+".part",s+body+O+"}\n")
# common screen seat, y=0 is the front of the acrylic
def seat(lip=True):
    s='  sketch window_plan on xz(60) { view = rect(482, 162) }\n  window = cut(window_plan, depth: 60.1)\n' if lip else ''
    return s+'''  sketch acrylic_plan on xz { sheet = rect(489.2, 169.2) }
  acrylic_seat = cut(acrylic_plan, depth: 3.2)
  sketch panel_plan on xz(-3.1) { panels = rect(480.4, 160.4) }
  panel_seat = cut(panel_plan, depth: 14.7)
'''
# ---- screens
F={'0':["01110","10001","10001","10001","10001","10001","01110"],'1':["00100","01100","00100","00100","00100","00100","01110"],'2':["01110","10001","00001","00110","01000","10000","11111"],'4':["00010","00110","01010","10010","11111","00010","00010"],'5':["11111","10000","11110","00001","00001","10001","01110"],':':["0","0","1","0","1","0","0"]}
def clock(p,x0,z0):
    out=[];x=x0
    for c in "21:45":
        g=F[c]
        for r,row in enumerate(g):
            for k,b in enumerate(row):
                if b=="1": out.append((x+k*p,z0-r*p))
        x+=(len(g[0])+1)*p
    return out
def px(name,pts,s,col):
    P=", ".join(f"[{round(a,2)}, {round(b,2)}]" for a,b in pts)
    return f'''  sketch {name}_plan on xz {{ dots = repeat(rect({s}, {s}), at: [{P}]) }}
  {name} = extrude({name}_plan, 0.4)
  color {name} "{col}"
'''
import re
LIT={}
def screen(n,title,content):
    LIT[n]=[]
    for ch in re.split(r'(?m)(?<=")\n(?=  (?://|sketch))',content.strip("\n")):
        ch=ch.strip("\n")
        mm=re.search(r'\n  color (\w+) "(#\w+)"',ch)
        nm=n.replace("screen_","lit_")+"_"+mm[1]; LIT[n].append(nm)
        body=re.sub(r'^.*sketch',"  // Pixels allumés, juste devant l'acrylique\n  sketch",ch.replace(mm[0],""),flags=re.S)
        part(nm,"LED allumées "+mm[1],body+"\n",mm[2],"Acrylic","bought")
    content=""
    part(n,title,'''  sketch sheet_plan on xz { sheet = rect(488, 168) }
  sheet = extrude(sheet_plan, 3, down: true)
  sketch panels_plan on xz(-3) { panels = rect(480, 160) }
  panels = extrude(panels_plan, 14.5, down: true)
'''+content,"#14161a","Acrylic","bought")
H=[4,6,7,7,6,5,4,3,2,3,3,4,5,5,4,3,4,5,6,5,4,5,6,7]
bars=lambda lo,hi:[(-218+i*19,-70+j*8.5) for i,h in enumerate(H) for j in range(lo,min(h,hi))]
screen("screen_clock","Écran : horloge et spectre",px("digits",clock(9,-215,66),8,"#ffa63d")+px("low",bars(0,3),7.3,"#4fd35a")+px("mid",bars(3,5),7.3,"#e6cf45")+px("high",bars(5,9),7.3,"#ff5a3c"))
screen("screen_big","Écran : grande horloge",px("digits",clock(17,-187,51),15.4,"#f4f7ff"))
inv=["00100000100","00010001000","00111111100","01101110110","11111111111","10111111101","10100000101","00011011000"]
sq=["00011000","00111100","01111110","11011011","11111111","00100100","01011010","10100101"]
def spr(g,cx,cz,p): return [(cx+(k-(len(g[0])-1)/2)*p,cz-(r-(len(g)-1)/2)*p) for r,row in enumerate(g) for k,b in enumerate(row) if b=="1"]
ship=["0000100000","0001110000","0111111100","1111111110"]
screen("screen_invaders","Écran : extraterrestres",px("squids",sum([spr(sq,x,42,6) for x in(-170,-85,0,85,170)],[]),5.4,"#ff5fa8")+px("crabs",sum([spr(inv,x,-13,6) for x in(-170,-85,0,85,170)],[]),5.4,"#54e07a")+px("ship",spr(ship,30,-60,6),5.4,"#5fc8ff"))
screen("screen_sunset","Écran : coucher de soleil",'''  sketch sky_plan on xz { sky = rect(476, 96, center: [0, 30]) - circle(d: 118, center: [0, 8]) }
  sky = extrude(sky_plan, 0.3)
  color sky "#5b2a86"
  sketch sun_plan on xz { sun = (circle(d: 112, center: [0, 8]) & rect(200, 100, center: [0, 34])) - rect(200, 3, center: [0, 28]) - rect(200, 4.5, center: [0, 14]) - rect(200, 6, center: [0, 0]) }
  sun = extrude(sun_plan, 0.4)
  color sun "#ff9a3d"
  sketch grid_plan on xz { lines = (rect(476, 2, center: [0, -20]) + rect(476, 2, center: [0, -30]) + rect(476, 2, center: [0, -46]) + rect(476, 2, center: [0, -68]) + stroke([[0, -20], [0, -78]], width: 2) + stroke([[40, -20], [90, -78]], width: 2) + stroke([[-40, -20], [-90, -78]], width: 2) + stroke([[85, -20], [190, -78]], width: 2) + stroke([[-85, -20], [-190, -78]], width: 2) + stroke([[140, -20], [300, -78]], width: 2) + stroke([[-140, -20], [-300, -78]], width: 2)) & rect(476, 60, center: [0, -48]) }
  grid = extrude(grid_plan, 0.4)
  color grid "#ff3fb4"
''')
# ---- back cover
part("cover","Fond",'''  param w: length = 480 "Largeur"
  param h: length = 175 "Hauteur"
  param r: length = 10 "Rayon des coins"
  param y: length = 41 "Position en profondeur"
  param cz: length = 0 "Décalage en hauteur"
  sketch plate_plan on xz(-y) { plate = rect(w, h, center: [0, cz], corner: r) }
  plate = extrude(plate_plan, 4, down: true)
  sketch vent_plan on xz(-y) { vents = repeat(slot(from: [0, 12], to: [0, 38], width: 4), at: row(from: [-90, cz], to: [90, cz], count: 16)) }
  vents = cut(vent_plan, depth: 4)
  sketch key_plan on xz(-y) { keys = repeat(circle(d: 8.6) + slot(from: [0, 0], to: [0, 10.3], width: 4.6), at: [[-180, cz + 25], [180, cz + 25]]) }
  keyholes = cut(key_plan, depth: 4)
''',"#33363a")
# ---- 1 khaki
part("khaki_body","Cadre cannelé",'''  param width: length = 502 in 500..540 "Largeur"
  param height: length = 182 in 180..220 "Hauteur"
  sketch frame_plan on xz(3) { outline = rect(width, height, corner: 14) }
  body = extrude(frame_plan, 48, down: true)
  soft_front = fillet(edges(body.start, body.sides), 5)
'''+seat()+'''  sketch cavity_plan on xz(-17.7) { cavity = rect(width - 18, height - 6, corner: 8) }
  cavity = cut(cavity_plan, depth: 40)
  sketch flute_plan on yz(-222) { ring = rect(60, height + 20, center: [20, 0]) - rect(60, height - 1.8, center: [27.9, 0], corner: 4) }
  flute = cut(flute_plan, depth: 4)
  flutes = repeat(flute, count: 29, by: [16, 0, 0])
  sketch right_plan on yz(width / 2) { seat = rect(32.3, 144.3, center: [26.5, 0], corner: 3) }
  right_seat = cut(right_plan, depth: 3)
  left_seat = mirror(right_seat, across: yz)
''',"#76803a",warn=True)
part("khaki_plate","Plaque de flanc à ailettes",'''  sketch plate_plan on yz(248) { plate = rect(32, 144, center: [26.5, 0], corner: 3) }
  plate = extrude(plate_plan, 4)
  sketch fin_plan on yz(252) { fins = repeat(rect(26, 3), at: row(from: [26.5, -54], to: [26.5, 54], count: 19)) }
  fins = cut(fin_plan, depth: 1.5)
  screws = hole(plate.end, at: [[14.5, 68], [38.5, 68], [14.5, -68], [38.5, -68]], d: 3.4, counterbore_d: 6, counterbore_depth: 2)
''',"#2f3230")
# ---- 2 radio
part("radio_body","Caisson crème",'''  param depth: length = 88 in 70..120 "Profondeur"
  sketch box_plan on xz(3) { outline = rect(540, 238, center: [0, -21]) }
  body = extrude(box_plan, depth, down: true)
  soft_front = fillet(edges(body.front, body.top + body.bottom), 14)
'''+seat()+'''  sketch cavity_plan on xz(-17.7) { cavity = rect(528, 226, center: [0, -21]) }
  cavity = cut(cavity_plan, depth: 120)
  sketch chamber_plan on xz(-1) { chamber = rect(528, 44, center: [0, -110]) }
  chamber = cut(chamber_plan, depth: 20)
  sketch slot_plan on xz(3) { slots = repeat(slot(from: [0, -11], to: [0, 11], width: 4), at: row(from: [-238, -111], to: [86, -111], count: 37)) }
  slots = cut(slot_plan, depth: 5)
  sketch axle_plan on xz(3) { axles = circle(d: 7, center: [150, -111]) + circle(d: 7, center: [215, -111]) }
  axles = cut(axle_plan, depth: 5)
  frame leg_a = place(origin: [-235, 16, -140], z: [0, 0, 1], x: [-14, -8, 0])
  frame leg_b = place(origin: [235, 16, -140], z: [0, 0, 1], x: [14, -8, 0])
  frame leg_c = place(origin: [-235, 68, -140], z: [0, 0, 1], x: [-14, 8, 0])
  frame leg_d = place(origin: [235, 68, -140], z: [0, 0, 1], x: [14, 8, 0])
  frame knob_a = place(origin: [150, -3, -111], z: [0, -1, 0])
  frame knob_b = place(origin: [215, -3, -111], z: [0, -1, 0])
''',"#ece0c4",warn=True)
part("radio_cheek","Joue en chêne",'''  sketch cheek_plan on yz(270) { cheek = rect(108, 250, center: [41, -19], corner: 28) }
  cheek = extrude(cheek_plan, 18)
  soft_edge = fillet(edges(cheek.end, cheek.sides), 4)
''',"#a8703c","Oak","saw then router",alt=False)
part("radio_trim","Filet laiton",'''  sketch trim_plan on xz(3) { trim = rect(498, 178) - rect(490, 170) }
  trim = extrude(trim_plan, 1.2)
''',"#c39a4a","360 brass","laser",alt=False)
part("radio_cloth","Toile de haut-parleur",'''  sketch cloth_plan on xz(-1.1) { cloth = rect(342, 40, center: [-76, -110]) }
  cloth = extrude(cloth_plan, 1, down: true)
''',"#7a4b2e","PLA")
part("knob","Bouton rotatif",'''  sketch knob_plan on xy { disc = circle(d: 36) - spin(circle(d: 3, center: [18.4, 0]), count: 30) }
  knob = extrude(knob_plan, 15)
  sketch cap_plan on knob.top { cap = circle(d: 27) }
  cap = extrude(cap_plan, 2)
  color cap "#ece0c4"
  sketch mark_plan on cap.top { mark = rect(2, 9, center: [0, 8]) }
  mark = extrude(mark_plan, 0.6)
''',"#c39a4a")
part("radio_legs","Pied fuselé","""  sketch top_plan on xy { top = circle(d: 20) }
  sketch tip_plan on xy(-50) { tip = circle(d: 10, center: [16, 0]) }
  leg = loft([tip_plan, top_plan])
""","#a8703c","Oak","turn",alt=False)
# ---- 3 slim
part("slim_body","Coque effilée",'''  sketch front_plan on xz { outline = rect(496, 176, corner: 5) }
  rim = extrude(front_plan, 20, down: true)
  sketch wide on xz(-20) { outline = rect(496, 176, corner: 5) }
  sketch narrow on xz(-45) { outline = rect(440, 120, corner: 5) }
  taper = loft([wide, narrow])
'''+seat(False)+'''  sketch hollow_wide on xz(-17.7) { outline = rect(484, 164, corner: 3) }
  sketch hollow_narrow on xz(-45.1) { outline = rect(432, 112, corner: 3) }
  cavity = cut(loft: [hollow_wide, hollow_narrow])
''',"#c6cad0",warn=True)
part("slim_halo","Ruban LED du halo",'''  sketch strip_plan on xz(-45) { strip = rect(412, 98, corner: 8) - rect(396, 82, corner: 4) }
  strip = extrude(strip_plan, 2, down: true)
''',"#ffd79a","Silicone","bought")
# ---- 4 capsule
part("capsule_body","Coque capsule",'''  sketch pill_plan on xz(14) { pill = slot(from: [-220, 0], to: [220, 0], width: 250) }
  body = extrude(pill_plan, 74, down: true)
  soft_front = fillet(edges(body.start, body.sides), 24)
  soft_back = fillet(edges(body.end, body.sides), 8)
  sketch mouth_plan on xz(14) { mouth = rect(506.4, 186.4, corner: 22) }
  mouth = cut(mouth_plan, depth: 14)
'''+seat(False)+'''  sketch cavity_plan on xz(-17.7) { cavity = slot(from: [-220, 0], to: [220, 0], width: 226) }
  cavity = cut(cavity_plan, depth: 60)
  sketch ends_plan on xz(9) { ends = slot(from: [-220, 0], to: [220, 0], width: 200) - rect(516, 260) }
  ends = cut(ends_plan, depth: 30)
  sketch grille_plan on xz(14) { dots = repeat(circle(d: 4.4), at: spread(circle(d: 58), step: 7.4, margin: 2.5, stagger: true)) }
  sketch grille_at on xz(14) { dots = move(repeat(circle(d: 4.4), at: spread(circle(d: 56), step: 7.4, margin: 2.4, stagger: true)), by: [-290, 0]) }
  grille = cut(grille_at, depth: 6)
  frame button_seat = place(origin: [290, -14, 0], z: [0, -1, 0])
'''.replace('''  sketch grille_plan on xz(14) { dots = repeat(circle(d: 4.4), at: spread(circle(d: 58), step: 7.4, margin: 2.5, stagger: true)) }
''',''),"#f1efe8",warn=True)
part("capsule_bezel","Lunette orange",'''  sketch ring_plan on xz(14) { ring = rect(505.6, 185.6, corner: 21.6) }
  ring = extrude(ring_plan, 13.9, down: true)
  sketch slope_out on xz(14.1) { edge = rect(500, 180, corner: 19) }
  sketch slope_in on xz(3) { edge = rect(482, 162, corner: 3) }
  slope = cut(loft: [slope_out, slope_in])
  sketch window_plan on xz(4) { view = rect(482, 162, corner: 3) }
  window = cut(window_plan, depth: 10)
''',"#ef6a1f",warn=True)
part("capsule_button","Bouton poussoir",'''  sketch ring_plan on xy { ring = circle(d: 52) }
  ring = extrude(ring_plan, 3)
  sketch push_plan on ring.top { push = circle(d: 40) }
  push = extrude(push_plan, 5)
  soft = fillet(edges(push.end, push.sides), 3)
  color push "#ef6a1f"
''',"#d9d6cc")
part("capsule_foot","Pied tulipe",'''  sketch half on xz(-28) { half = path([0, -125], line([17, -125]), spline([[15, -150], [22, -185], [60, -208], [115, -216]], smooth: none), line([115, -220]), line([0, -220])) }
  foot = revolve(half, axis: y)
'''.replace(", smooth: none",""),"#f1efe8")
# ---- 5 arcade
SIDE="[[-112, -178], [92, -178], [92, 142], [40, 164], [-62, 164], [-62, 108], [-14, 86], [-14, -86], [-112, -124]]"
part("arcade_side","Flanc de borne",f'''  sketch side_plan on yz(259) {{ side = polygon({SIDE}, corner: 9) }}
  side = extrude(side_plan, 18)
  sketch band_plan on yz(277) {{ bands = (stroke([[-140, -150], [120, 60]], width: 16) + stroke([[-140, -122], [120, 88]], width: 10)) & offset(polygon({SIDE}, corner: 9), -5) }}
  bands = extrude(band_plan, 0.6)
  color bands "#ff5fa8"
''',"#2c3f9e","Plywood","cnc_router",alt=False)
part("arcade_edge","Jonc jaune",f'''  sketch edge_plan on yz(259.5) {{ side = polygon({SIDE}, corner: 9)
    ring = offset(side, 2.5) - offset(side, 0.05) }}
  edge = extrude(edge_plan, 17)
''',"#ffc928","TPU",alt=False)
part("arcade_body","Caisson de borne",'''  sketch profile on yz { side = polygon([[-102, -174], [82, -174], [82, 132], [36, 154], [-46, 154], [-46, 112], [-3, 90], [-3, -87], [-102, -127]]) }
  body = extrude(profile, 517.6, both: true)
'''+seat().replace("xz(60)","xz(10)").replace("60.1","10.1")+'''  sketch cavity_plan on xz(-17.7) { cavity = rect(500, 285, center: [0, -23]) }
  cavity = cut(cavity_plan, depth: 90)
  sketch deck_plan on yz { deck = polygon([[-96, -168], [20, -168], [20, -97], [-4, -95], [-96, -132]]) }
  deck = cut(deck_plan, depth: 500, both: true)
  frame stick = place(origin: [-170, -54, -107.6], z: [0, -40, 99])
  frame red_a = place(origin: [90, -44, -103.56], z: [0, -40, 99])
  frame red_b = place(origin: [130, -40, -101.95], z: [0, -40, 99])
  frame red_c = place(origin: [170, -40, -101.95], z: [0, -40, 99])
  frame yellow_a = place(origin: [84, -80, -118.11], z: [0, -40, 99])
  frame yellow_b = place(origin: [124, -76, -116.49], z: [0, -40, 99])
  frame yellow_c = place(origin: [164, -76, -116.49], z: [0, -40, 99])
''',"#23274a","Plywood","cnc_router then glue",alt=False)
part("arcade_marquee","Fronton lumineux",'''  sketch panel_plan on xz(46) { panel = rect(508, 36, center: [0, 133]) }
  panel = extrude(panel_plan, 3)
''',"#ffe9a8","Acrylic","laser",alt=False)
part("arcade_title","Titre du fronton","  sketch title_plan on xz(49) { words = text(\"MEGAZILLO\", height: 21, font: bold, at: [0, 122.5], align: center) }\n  words = extrude(title_plan, 0.8)\n","#e0245e","Acrylic","laser",alt=False)
for n,c,t in(("button_red","#e5312b","rouge"),("button_yellow","#ffc928","jaune")):
    part(n,"Bouton d'arcade "+t,'''  sketch ring_plan on xy { ring = circle(d: 33) }
  ring = extrude(ring_plan, 4)
  soft_ring = fillet(edges(ring.end, ring.sides), 2)
  sketch push_plan on ring.top { push = circle(d: 24) }
  push = extrude(push_plan, 4)
''',c,"ABS","bought")
part("joystick","Manette à boule",'''  sketch disc_plan on xy { disc = circle(d: 42) }
  disc = extrude(disc_plan, 2)
  sketch shaft_plan on disc.top { shaft = circle(d: 9) }
  shaft = extrude(shaft_plan, 38)
  color shaft "#c9ccd0"
  sketch ball_plan on xz { half = path([0, 34], arc([0, 68], radius: 17, way: ccw)) }
  knob = revolve(ball_plan, axis: y)
  color knob "#e5312b"
'''.replace("arc([0, 68], radius: 17, way: ccw)","arc([0, 68], through: [17, 51])"),"#2a2c30","ABS","bought")
# ---- 6 boombox
part("boom_body","Coque de ghetto-blaster",'''  sketch box_plan on xz(3) { outline = rect(780, 220, center: [0, -5], corner: 18) }
  body = extrude(box_plan, 98, down: true)
  soft_front = fillet(edges(body.start, body.sides), 7)
'''+seat()+'''  sketch cavity_plan on xz(-17.7) { cavity = rect(768, 208, center: [0, -5], corner: 12) }
  cavity = cut(cavity_plan, depth: 100)
  sketch chamber_plan on xz(-2) { chambers = rect(132, 208, center: [318, -5], corner: 10) + rect(132, 208, center: [-318, -5], corner: 10) }
  chambers = cut(chamber_plan, depth: 20)
  sketch driver_plan on xz(3) { bores = circle(d: 112, center: [318, -36]) + circle(d: 112, center: [-318, -36]) + circle(d: 40, center: [318, 64]) + circle(d: 40, center: [-318, 64]) }
  driver_bores = cut(driver_plan, depth: 10)
  frame foot_a = place(origin: [-320, 22, -115], z: [0, 0, 1])
  frame foot_b = place(origin: [320, 22, -115], z: [0, 0, 1])
  frame foot_c = place(origin: [-320, 72, -115], z: [0, 0, 1])
  frame foot_d = place(origin: [320, 72, -115], z: [0, 0, 1])
  frame woofer_a = place(origin: [-318, -3, -36], z: [0, -1, 0])
  frame woofer_b = place(origin: [318, -3, -36], z: [0, -1, 0])
  frame tweeter_a = place(origin: [-318, -3, 64], z: [0, -1, 0])
  frame tweeter_b = place(origin: [318, -3, 64], z: [0, -1, 0])
''',"#c9352c",warn=True)
part("driver","Haut-parleur",'''  param d: length = 124 in 40..140 "Diamètre"
  let r = d / 2
  sketch half on xz { half = polygon([[0, -12], [r * 0.3, -12], [r * 0.78, 0], [r * 0.84, 2.5], [r * 0.9, 0.5], [r * 0.9, 4], [r, 4], [r, 0], [r * 0.88, 0], [r * 0.8, -2], [r * 0.3, -16], [0, -16]]) }
  cone = revolve(half, axis: y)
  color cone.side(half.edge[4]) + cone.side(half.edge[5]) + cone.side(half.edge[6]) "#d4d7da"
  sketch dome_plan on xz { dome = path([0, -13], line([r * 0.3, -13]), arc([0, -4], through: [r * 0.2, -6])) }
  dome = revolve(dome_plan, axis: y)
  color dome "#d4d7da"
''',"#26282b","ABS","bought")
part("boom_handle","Poignée",'''  handle = tube(along: [[-300, 46, 105], [-300, 46, 160], [300, 46, 160], [300, 46, 105]], d: 20, bend: 24)
''',"#d4d7da","6061-T6","bend",alt=False)
part("boom_keys","Touches de cassette",'''  sketch rail_plan on xy(105) { rail = rect(236, 30, center: [0, 30]) }
  rail = extrude(rail_plan, 2)
  sketch key_plan on xy(107) { keys = repeat(rect(34, 26, corner: 2), at: row(from: [-95, 30], to: [95, 30], count: 6)) }
  keys = extrude(key_plan, 8)
  color keys "#ece8dc"
''',"#2a2c30")
part("boom_feet","Patin","""  sketch pad_plan on xy { pad = circle(d: 26) }
  pad = extrude(pad_plan, 6, down: true)
""","#2a2c30","TPU")
def asm(n,title,first,parts,joints=""):
    s=f'partdown 2\nassembly "{title}" {{\n  use body = part("{first}.part")\n'
    parts=parts+[(l,l,"") for l in LIT[parts[0][1]]]
    for a,f,ex in parts: s+=f'  use {a} = part("{f}.part"{ex})\n'
    for a,f,ex in parts:
        if a[0]!='_' and not a.startswith("x_"): s+=f'  joint {a}_joint = fixed(body.o, {a}.o, same_way: true)\n'
    w(n+".asm",s+joints+"}\n")
def on(a,fr): return f'  joint {a}_joint = fixed(body.{fr}, {a}.o, same_way: true)\n'
asm("khaki","1 Kaki cannelé","khaki_body",[("screen","screen_clock",""),("cover","cover",", w: 483.4, h: 175.4, r: 7.7"),("plate_right","khaki_plate",""),("plate_left","khaki_plate",", mirror: yz")])
asm("slim","2 Lame","slim_body",[("screen","screen_big",""),("cover","cover",", w: 431, h: 111, r: 3"),("halo","slim_halo","")])
asm("radio","3 Radio","radio_body",[("screen","screen_clock",""),("cover","cover",", w: 527.4, h: 225.4, r: 2, y: 81, cz: -21"),("cheek_right","radio_cheek",""),("cheek_left","radio_cheek",", mirror: yz"),("trim","radio_trim",""),("cloth","radio_cloth",""),("x_knob_a","knob",""),("x_knob_b","knob","")]+[(f"x_leg_{k}","radio_legs","") for k in "abcd"],on("x_knob_a","knob_a")+on("x_knob_b","knob_b")+"".join(on(f"x_leg_{k}",f"leg_{k}") for k in "abcd"))
asm("capsule","4 Capsule","capsule_body",[("screen","screen_sunset",""),("cover","cover",", w: 665.4, h: 225.4, r: 112.6, y: 56"),("bezel","capsule_bezel",""),("foot","capsule_foot",""),("x_button","capsule_button","")],on("x_button","button_seat"))
asm("arcade","5 Borne","arcade_body",[("screen","screen_invaders",""),("cover","cover",", w: 499.4, h: 284.4, r: 2, y: 78, cz: -23"),("side_right","arcade_side",""),("side_left","arcade_side",", mirror: yz"),("edge_right","arcade_edge",""),("edge_left","arcade_edge",", mirror: yz"),("marquee","arcade_marquee",""),("title","arcade_title",""),("x_stick","joystick","")]+[(f"x_{c}_{k}","button_"+c,"") for c in("red","yellow") for k in "abc"],on("x_stick","stick")+"".join(on(f"x_{c}_{k}",f"{c}_{k}") for c in("red","yellow") for k in "abc"))
asm("boombox","6 Ghetto-blaster","boom_body",[("screen","screen_clock",""),("cover","cover",", w: 767.4, h: 207.4, r: 11.7, y: 91, cz: -5"),("handle","boom_handle",""),("keys","boom_keys","")]+[(f"x_foot_{k}","boom_feet","") for k in "abcd"]+[(f"x_woofer_{k}","driver","") for k in "ab"]+[(f"x_tweeter_{k}","driver",", d: 46") for k in "ab"],"".join(on(f"x_foot_{k}",f"foot_{k}") for k in "abcd")+"".join(on(f"x_{t}_{k}",f"{t}_{k}") for t in("woofer","tweeter") for k in "ab"))
P=[("khaki","1  Kaki cannelé",-430,1010,-91),("slim","2  Lame",430,1010,-88),("radio","3  Radio",-430,675,-190),("capsule","4  Capsule",430,675,-220),("arcade","5  Borne",-430,210,-178),("boombox","6  Ghetto-blaster",430,210,-121)]
part("labels","Étiquettes","".join(f'  sketch t{i}_plan on xz {{ words = text("{t}", height: 20, font: bold, at: [{x}, {z+b-38}], align: center) }}\n  t{i} = extrude(t{i}_plan, 3)\n' for i,(n,t,x,z,b) in enumerate(P)),"#5b6068","PLA")
m='partdown 2\nassembly "Boîtiers Megazillo" {\n'
for n,t,x,z,b in P: m+=f'  use {n} = assembly("{n}.asm")\n'
m+='  use labels = part("labels.part")\n'
for n,t,x,z,b in P: m+=f'  frame {n}_place = place(origin: [{x}, 0, {z}], z: [0, 0, 1])\n  joint {n}_joint = fixed({n}_place, {n}.body.o, same_way: true)\n'
m+='  frame origin_place = place(origin: [0, 0, 0], z: [0, 0, 1])\n  joint labels_joint = fixed(origin_place, labels.o, same_way: true)\n}\n'
w("main.asm",m)
json.dump({"v":1,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},"title":"Boîtiers Megazillo","units":"metric","couldInjure":True,"risks":[],"suggest":[{"title":"Try it","about":"Voir les six boîtiers chez soi"},{"title":"Compare sizes","about":"Encombrement et matière de chacun"},{"title":"Build it","about":"Découper le boîtier choisi pour la U1"}]},open(R+"design.json","w"),ensure_ascii=False,indent=1)
