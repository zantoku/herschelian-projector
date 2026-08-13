"""Parametric generator for the Herschelian solar projector.

Rebuilds every printed part from the PARAMS block and exports STLs.

Run headless:              freecadcmd generator.py
Or in the FreeCAD console: exec(open("/path/to/generator.py").read())
To build a custom config programmatically:
    SKIP_AUTORUN = True; exec(open("generator.py").read())
    build(dict(PARAMS, focal_length=650, mirror_diameter=130.0), "/tmp/out")

SAFETY: this is an unfiltered solar instrument. The off-axis mask must be
fitted before the mirror ever faces the sun. Projection viewing only —
never put an eye anywhere in the beam. Never leave the rig unattended.
"""
import math, os
import FreeCAD as App
import Part, Mesh
from FreeCAD import Vector

PARAMS = dict(
    # --- measure these on your hardware ---------------------------------
    mirror_diameter  = 133.6,   # glass OD [mm]
    mirror_thickness = 14.0,    # glass edge thickness [mm]
    focal_length     = 1100.0,  # measure by projecting the sun; markings lie!
    rod_diameter     = 10.0,    # main rail tubes [mm]
    rod_ext_diameter = 8.0,     # thinner tubes that telescope inside (0 = none)
    rod_length       = 1000.0,  # length of one main tube [mm]
    barlow_barrel    = 31.75,   # 1.25" barrel; V-block tolerates any, this sets height
    # --- design choices (defaults are sane) -----------------------------
    tilt_deg         = 4.0,     # Herschelian tilt, built into the cell bosses
    aperture         = 50.0,    # off-axis mask hole diameter
    aperture_reduced = 40.0,    # heat step-down reducer ring
    rail_spacing     = 60.0,    # rail center-to-center
    fit_snug         = 0.2,     # added to bores that grip (glue) the rod
    fit_slide        = 0.4,     # added to bores that slide on the rod
    card             = 150.0,   # screen card edge length (square)
    # QR dovetail for the tripod block; set to None for a 1/4"-20 nut trap.
    qr = dict(bottom=41.5, top=35.0, height=8.5, length=41.5),
)


def derive(P):
    d = dict(P)
    a = math.radians(P["tilt_deg"])
    d["tilt_rad"] = a
    mr = P["mirror_diameter"] / 2.0
    d["cup_id"]   = P["mirror_diameter"] + 0.8
    d["cup_od"]   = d["cup_id"] + 8.0
    d["ring_h"]   = P["mirror_thickness"] + 2.0     # rim stands 2mm proud of glass
    d["skirt_id"] = d["cup_od"] + 0.6
    d["skirt_od"] = d["skirt_id"] + 4.8
    d["hole_off"] = mr - 4.8 - P["aperture"] / 2.0  # mask hole center off axis
    d["seat_r"]   = mr - 14.8                       # cell back ring seat, inner radius
    # boss drop: rod bosses must clear the mask skirt radially
    sp2 = P["rail_spacing"] / 2.0
    d["h"] = math.ceil(math.sqrt((d["skirt_od"]/2.0 + 0.7 + 8.0)**2 - sp2**2)) + 1.0
    # slider tower (local coords: rail bores at z=8)
    br = P["barlow_barrel"] / 2.0
    d["optic_z"]   = 8.0 + d["h"]
    d["vertex"]    = d["optic_z"] - br * math.sqrt(2.0)
    contact        = d["optic_z"] - br / math.sqrt(2.0)
    d["tower_top"] = max(d["optic_z"] - 8.0, contact + 2.5)
    d["half_w"]    = (d["tower_top"] - d["vertex"]) + 7.55
    # rail architecture: do Barlow/screen ride the thin extension section?
    FL, t = P["focal_length"], P["mirror_thickness"]
    joint = P["rod_length"] - (4.0 + t)             # step position, from mirror surface
    d["ext_used"] = P["rod_ext_diameter"] > 0 and (FL + 250 > P["rod_length"] or FL - 100 > joint)
    slider_rod = P["rod_ext_diameter"] if d["ext_used"] else P["rod_diameter"]
    d["bore_cell"]   = P["rod_diameter"] / 2.0 + P["fit_snug"] / 2.0
    d["bore_tripod"] = P["rod_diameter"] / 2.0 + P["fit_slide"] / 2.0
    d["bore_slider"] = slider_rod / 2.0 + P["fit_slide"] / 2.0
    # stations & checks
    d["screen_station"] = FL + 137.0
    d["stations"] = {"2x (fb~90)": FL - 62.5, "3x (fb~45)": FL - 35.7}
    d["prime_image"] = FL / 107.0
    screen_x = math.sin(2*a) * d["screen_station"]
    d["shadow_margin"] = screen_x - 85.0 + (d["hole_off"] - P["aperture"]/2.0)
    return d


def prism(pts, y0=-1.0, depth=32.0):
    w = Part.makePolygon([Vector(x, y0, z) for x, z in pts] + [Vector(pts[0][0], y0, pts[0][1])])
    return Part.Face(w).extrude(Vector(0, depth, 0))


def mk_mask(d):
    face = Part.makeCylinder(d["skirt_od"]/2, 2.4)
    ring = Part.makeCylinder((d["cup_id"]-0.4)/2, 2.0, Vector(0,0,2.4)).cut(
           Part.makeCylinder((d["cup_id"]-0.4)/2 - 2.5, 2.0, Vector(0,0,2.4)))
    skirt = Part.makeCylinder(d["skirt_od"]/2, 12.0, Vector(0,0,2.4)).cut(
            Part.makeCylinder(d["skirt_id"]/2, 12.0, Vector(0,0,2.4)))
    m = face.fuse([ring, skirt])
    return m.cut(Part.makeCylinder(d["aperture"]/2, 4.0, Vector(d["hole_off"], 0, -0.5)))


def mk_reducer(d):
    r = Part.makeCylinder(d["aperture"]/2 + 4.0, 1.6).fuse(
        Part.makeCylinder(d["aperture"]/2 - 0.3, 4.0))
    return r.cut(Part.makeCylinder(d["aperture_reduced"]/2, 6.0, Vector(0,0,-0.5)))


def mk_cell(d):
    a, h, sp2 = d["tilt_rad"], d["h"], d["rail_spacing"]/2.0
    disk = Part.makeCylinder(d["cup_od"]/2 + 1.8, 4)
    lobe_y0 = -(h + 14.0)
    lobe = Part.makeBox(2*(sp2+14), -40.0 - lobe_y0, 4, Vector(-(sp2+14), lobe_y0, 0))
    plate = disk.fuse(lobe).cut(Part.makeCylinder(d["seat_r"], 6, Vector(0,0,-1)))
    cup = Part.makeCylinder(d["cup_od"]/2, d["ring_h"], Vector(0,0,4)).cut(
          Part.makeCylinder(d["cup_id"]/2, d["ring_h"], Vector(0,0,4)))
    lean = Vector(0, -math.sin(a), math.cos(a))
    cell = plate.fuse(cup)
    for sx in (sp2, -sp2):
        cell = cell.fuse(Part.makeCylinder(8.0, 37.0, Vector(sx, -h + 2*math.tan(a), 2), lean))
        cell = cell.fuse(Part.makeBox(6, 14, 24, Vector(sx-3, lobe_y0, 4)))
    for sx in (sp2, -sp2):
        cell = cell.cut(Part.makeCylinder(d["bore_cell"], 42.0, Vector(sx, -h + 5*math.tan(a), -1), lean))
    return cell


def mk_cleat(s, z0, bx=38.0):
    bar = Part.makeBox(5, 20, 5.5, Vector(bx if s > 0 else -(bx+5), 5, z0))
    for ybase, yapex in ((4.9, 7.4), (25.1, 22.6)):
        tri = Part.Face(Part.makePolygon([Vector(s*(bx-0.1), ybase, z0-0.1), Vector(s*(bx+5.1), ybase, z0-0.1),
                                          Vector(s*(bx+2.5), yapex, z0-0.1), Vector(s*(bx-0.1), ybase, z0-0.1)]))
        bar = bar.cut(tri.extrude(Vector(0, 0, 5.7)))
    return bar


def mk_tower(d):
    hw, vx, tt = d["half_w"], d["vertex"], d["tower_top"]
    tw = Part.makeBox(2*hw, 30, tt-16, Vector(-hw, 0, 16))
    tw = tw.cut(prism([(0, vx), (tt-vx+10, tt+10), (-(tt-vx+10), tt+10)]))     # V-groove
    apex, si = vx - 5.0, hw - 5.0
    if si > 4:                                                                  # X-window
        tw = tw.cut(prism([(0, apex), (si, apex-si), (si, 22), (-si, 22), (-si, apex-si)]))
        x0 = (apex - vx + 14.0) / 2.0
        if si > x0 + 3:                                                         # side triangles
            for s in (1, -1):
                tw = tw.cut(prism([(s*x0, vx+x0-7), (s*si, vx+si-7), (s*si, apex-si+7)]))
    for s in (1, -1):                                                           # barlow-band cleats
        tw = tw.fuse(mk_cleat(s, vx + 1.45, bx=hw))
    return tw


def mk_qr(d):
    q = d["qr"]
    if q:
        dy = (q["bottom"] - 30.0) / 2.0
        prof = Part.Face(Part.makePolygon([
            Vector(-q["length"]/2, 15-q["top"]/2,    16), Vector(-q["length"]/2, 15+q["top"]/2,    16),
            Vector(-q["length"]/2, 15+q["bottom"]/2, 16+q["height"]),
            Vector(-q["length"]/2, 15-q["bottom"]/2, 16+q["height"]),
            Vector(-q["length"]/2, 15-q["top"]/2,    16)]))
        return prof.extrude(Vector(q["length"], 0, 0)), None
    # nut-trap variant: pocket cut into the top face (part is flipped in use)
    R = 11.4 / math.sqrt(3.0)
    pts = [Vector(R*math.cos(math.radians(60*i)), 15 + R*math.sin(math.radians(60*i)), 16.1) for i in range(6)]
    hexp = Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(Vector(0, 0, -5.8))
    return None, hexp.fuse(Part.makeCylinder(3.4, 18.0, Vector(0, 15, -1)))


def split_slider(d, bore_r, top_extra=None, top_cut=None):
    chans = [Part.makeCylinder(bore_r, 32.0, Vector(sx, -1, 8), Vector(0, 1, 0))
             for sx in (d["rail_spacing"]/2, -d["rail_spacing"]/2)]
    bot = Part.makeBox(76, 30, 7, Vector(-38, 0, 0))
    for c in chans: bot = bot.cut(c)
    for py in (8.0, 22.0): bot = bot.fuse(Part.makeCylinder(2.5, 6.0, Vector(0, py, 7)))
    bot = bot.fuse(mk_cleat(1, 0.0)).fuse(mk_cleat(-1, 0.0))
    top = Part.makeBox(76, 30, 7, Vector(-38, 0, 9))
    if top_extra: top = top.fuse(top_extra)
    for c in chans: top = top.cut(c)
    if top_cut: top = top.cut(top_cut)
    for py in (8.0, 22.0): top = top.cut(Part.makeCylinder(2.9, 5.5, Vector(0, py, 8.99)))
    top = top.fuse(mk_cleat(1, 9.0)).fuse(mk_cleat(-1, 9.0))
    return bot, top


def mk_screen(d):
    f = Part.makeBox(170, 160, 2, Vector(-85, 0, 0))
    f = f.cut(Part.makeBox(130, 112, 4, Vector(-65, 28, -1)))
    for sx in (d["rail_spacing"]/2, -d["rail_spacing"]/2):
        f = f.fuse(Part.makeCylinder(8.0, 30.0, Vector(sx, 8, 2)))
        f = f.cut(Part.makeCylinder(d["bore_slider"], 34.0, Vector(sx, 8, -1)))
    return f


def mk_hood():
    def rect(w, hgt, z):
        x, y = w/2.0, hgt/2.0
        return Part.makePolygon([Vector(-x,-y,z), Vector(x,-y,z), Vector(x,y,z), Vector(-x,y,z), Vector(-x,-y,z)])
    outer = Part.makeLoft([rect(168,158,2), rect(139.8,129.8,82)], True)
    inner = Part.makeLoft([rect(165.6,155.6,2), rect(137.4,127.4,83)], True)
    flange = Part.makeBox(168,158,2, Vector(-84,-79,0)).cut(Part.makeBox(130,112,4, Vector(-65,-56,-1)))
    return outer.fuse(flange).cut(inner)


def build(P, outdir, doc_name="projector_gen"):
    d = derive(P)
    doc = App.getDocument(doc_name) if doc_name in App.listDocuments() else App.newDocument(doc_name)
    for o in list(doc.Objects): doc.removeObject(o.Name)

    qr_extra, qr_cut = mk_qr(d)
    bbot, btop = split_slider(d, d["bore_slider"], top_extra=mk_tower(d))
    tbot, ttop = split_slider(d, d["bore_tripod"], top_extra=qr_extra, top_cut=qr_cut)
    parts = [("Mask", mk_mask(d), Vector(0,0,0)),        ("Reducer", mk_reducer(d), Vector(0,110,0)),
             ("Cell", mk_cell(d), Vector(260,0,0)),      ("ScreenFrame", mk_screen(d), Vector(700,0,0)),
             ("BarlowSliderBottom", bbot, Vector(460,200,0)), ("BarlowSliderTop", btop, Vector(460,120,0)),
             ("TripodBlockBottom", tbot, Vector(460,-90,0)),  ("TripodBlockTop", ttop, Vector(460,-170,0)),
             ("ScreenHood", mk_hood(), Vector(940,0,0))]

    os.makedirs(outdir, exist_ok=True)
    print("=== solar projector generator ===")
    for name, shape, pos in parts:
        o = doc.addObject("Part::Feature", name)
        o.Shape = shape
        o.Placement = App.Placement(pos, App.Rotation())
        doc.recompute()
        Mesh.export([o], os.path.join(outdir, name + ".stl"))
        print("  %-20s %7.1f cm3" % (name, shape.Volume/1000.0))

    print("focal length %.0f -> prime image %.1f mm" % (P["focal_length"], d["prime_image"]))
    print("screen station ~%.0f mm from mirror; Barlow ~%.0f (2x) / ~%.0f (3x)"
          % (d["screen_station"], d["stations"]["2x (fb~90)"], d["stations"]["3x (fb~45)"]))
    print("Barlow zone must lie within its focal length inside prime focus.")
    if d["ext_used"]:
        print("rails: %.0fmm tubes + %.0fmm extension telescoped in (joint at ~%.0f from mirror);"
              % (P["rod_diameter"], P["rod_ext_diameter"], P["rod_length"] - 4 - P["mirror_thickness"]))
        print("       Barlow slider + screen bores sized %.1f for the extension section." % (2*d["bore_slider"]))
    else:
        print("rails: single %.0fmm tubes suffice; all sliders bored %.1f." % (P["rod_diameter"], 2*d["bore_slider"]))
    if d["shadow_margin"] < 15:
        print("WARNING: screen shadow clears the mask hole by only %.0f mm -- increase tilt_deg." % d["shadow_margin"])
    print("SAFETY: mask on before the mirror faces the sun. Projection only. Never unattended.")
    return d


if not globals().get("SKIP_AUTORUN"):
    _here = os.path.dirname(os.path.abspath(globals().get("__file__", "."))) \
        if globals().get("__file__") else os.path.expanduser("~/work/eclipse")
    build(PARAMS, os.path.join(_here, "stl"))
