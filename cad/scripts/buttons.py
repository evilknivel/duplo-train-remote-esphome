"""Button caps (v1.3) with a flat top and a flush, multi-colour symbol inlay (+ two extra caps).

For each cap two files are written with the same origin: "<name>_base.stl" and "<name>_symbol.stl".
Load both together in the slicer as ONE object with two parts and give the symbol a second colour.
The cap shaft is lengthened by 3 mm to match the 5.2 mm TopPlate v2 (set EXTEND = 0 for the 2.2 mm plate).

usage: python buttons.py <dir with original "RLDT - Button <Light|Music|Stop|Water> v1.0.stl"> <output_dir>
"""
import sys, os, numpy as np, trimesh, manifold3d as mf
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
from meshio_util import load, save

ZTOP = 10.0      # flat top of the original cap (raised symbol above is removed)
DEPTH = 1.0      # inlay depth (5 layers @ 0.2 mm)
EXTEND, ZCUT = 3.0, 6.0   # lengthen the plain cylindrical shaft by EXTEND at height ZCUT

# Clearance cut (v1.3): on the left side of the remote the retaining flange (r 16.6 mm) touched the
# throttle stick holder. Material is removed from the flange in the two mirrored contact zones and at
# the outer edge, so every cap fits in every position. The rest of the flange still retains the cap.
CLEAR_Z = 2.6             # cut height above the cap's bottom face (the centre plunger is not touched)


def clearance_cutter():
    return mf.Manifold.batch_boolean([
        mf.Manifold.cube([30, 10, CLEAR_Z + 1]).translate([-31.0, 10.5, -1]),     # x < -1, y > 10.5
        mf.Manifold.cube([30, 10, CLEAR_Z + 1]).translate([-31.0, -20.5, -1]),    # x < -1, y < -10.5
        mf.Manifold.cube([5, 40, CLEAR_Z + 1]).translate([-21.0, -20, -1]),       # x < -16
    ], mf.OpType.Add)

orig_dir, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)


def footprint(path, z=10.3):
    """outline of the raised symbol (even-odd combination of all section loops)"""
    s = trimesh.load(path).section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    g = Polygon()
    for e in s.discrete:
        g = g.symmetric_difference(Polygon(e[:, :2]).buffer(0))
    return g


def to_cs(g):
    geoms = g.geoms if hasattr(g, 'geoms') else [g]
    contours = []
    for p in geoms:
        ext = np.array(p.exterior.coords[:-1])
        if not Polygon(ext).exterior.is_ccw: ext = ext[::-1]
        contours.append(ext.tolist())
        for h in p.interiors:
            hi = np.array(h.coords[:-1])
            if Polygon(hi).exterior.is_ccw: hi = hi[::-1]
            contours.append(hi.tolist())
    return mf.CrossSection(contours, mf.FillRule.EvenOdd)


def extend(M):
    if EXTEND <= 0: return M
    lo = M.trim_by_plane([0, 0, -1], -ZCUT)
    hi = M.trim_by_plane([0, 0, 1], ZCUT).translate([0, 0, EXTEND])
    return lo + M.slice(ZCUT).extrude(EXTEND).translate([0, 0, ZCUT]) + hi


def make(cap, symbol, name):
    inlay = to_cs(symbol).extrude(DEPTH).translate([0, 0, ZTOP - DEPTH])
    base = cap - inlay - clearance_cutter()
    inlay = inlay ^ cap
    print(name)
    save(extend(base), os.path.join(outdir, f'button_{name}_base.stl'))
    save(inlay.translate([0, 0, EXTEND]), os.path.join(outdir, f'button_{name}_symbol.stl'))


def orig(n): return os.path.join(orig_dir, f'RLDT - Button {n} v1.0.stl')


for n in ['Light', 'Music', 'Stop', 'Water']:
    cap = load(orig(n)).trim_by_plane([0, 0, -1], -ZTOP)
    make(cap, footprint(orig(n)), n.lower())

# ---- two extra caps (blank = Stop cap without symbol) ----
blank = load(orig('Stop')).trim_by_plane([0, 0, -1], -ZTOP)
body = Polygon([(-8.5, -2.6), (-5.5, -2.6), (-1.0, -6.8), (-1.0, 6.8), (-5.5, 2.6), (-8.5, 2.6)]).buffer(0.4).buffer(-0.4)


def arc(r, w, ang=50):
    a = np.radians(np.linspace(-ang, ang, 60))
    outer = [(r + w / 2) * np.array([np.cos(t), np.sin(t)]) for t in a]
    inner = [(r - w / 2) * np.array([np.cos(t), np.sin(t)]) for t in a[::-1]]
    return Polygon(outer + inner).buffer(0.3).buffer(-0.3)


speaker = unary_union([body] + [affinity.translate(arc(r, 1.6), 0.5, 0) for r in (3.5, 6.5, 9.5)])
make(blank, affinity.translate(speaker, -0.5, 0), 'speaker')

pts = []
for i in range(10):
    r = 10.5 if i % 2 == 0 else 4.6
    t = np.radians(90 + 36 * i); pts.append((r * np.cos(t), r * np.sin(t) - 0.6))
make(blank, Polygon(pts).buffer(0.6).buffer(-0.6).buffer(-0.3).buffer(0.3), 'star')
