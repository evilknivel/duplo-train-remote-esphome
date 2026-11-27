"""TopPlate v2: 5.2 mm thick, smooth top (printed top face down), no lugs, no text,
6 button holes, counterbores for M3 socket head screws (flush), 5th button-holder screw.

usage: python topplate.py "<original RLDT - TopPlate v1.0.stl>" <output_dir>
writes  topplate_print.stl  (print orientation, top face on the bed)
        topplate_assembly.stl (assembly orientation, underside at z=0)
"""
import sys, os, numpy as np, trimesh, manifold3d as mf
from shapely.geometry import Polygon
from meshio_util import save

src_path, outdir = sys.argv[1], sys.argv[2]
T      = 5.2      # plate thickness (was 2.2); underside z=0 unchanged -> holders/body unchanged
C_OUT  = 0.6      # chamfer outer top edge
C_HOLE = 0.8      # chamfer button holes
C_SLOT = 1.0      # chamfer lever slot
D_THRU, D_CB, CB_DEPTH = 3.4, 6.2, 3.3     # M3 DIN 912: head 5.5 x 3.0 -> sunk 0.3 below surface
src = trimesh.load(src_path)
sec = src.section(plane_origin=[0,0,1.1], plane_normal=[0,0,1])
P2 = sec.to_2D(to_2D=trimesh.transformations.translation_matrix([0,0,-1.1]))[0]
full = max(P2.polygons_full, key=lambda p: p.area)
outline = Polygon(full.exterior.coords)
slot = [Polygon(h.coords) for h in full.interiors if -53 < Polygon(h.coords).bounds[0] < -52]
assert len(slot)==1; slot = slot[0]
print('outline convex:', abs(outline.convex_hull.area-outline.area) < 1e-3, 'slot bounds', np.round(slot.bounds,2))
def cs(poly):
    ext = np.array(poly.exterior.coords[:-1])
    if not Polygon(ext).exterior.is_ccw: ext = ext[::-1]
    return mf.CrossSection([ext.tolist()])
def chamfered_prism(poly, h, c, top_grow):  # convex prism 0..h, top edge chamfered by c (shrink or grow)
    a = cs(poly).extrude(h - c)
    b = cs(poly.buffer(top_grow*c, join_style=1)).extrude(0.001).translate([0,0,h-0.001])
    return mf.Manifold.batch_hull([a, b])
plate = chamfered_prism(outline, T, C_OUT, -1)
# lever slot with chamfer at top
slot_cut = cs(slot).extrude(T+4).translate([0,0,-2]) + mf.Manifold.batch_hull([
              cs(slot).extrude(0.001).translate([0,0,T-C_SLOT]),
              cs(slot.buffer(C_SLOT+0.5, join_style=1)).extrude(0.001).translate([0,0,T+0.5])])
plate = plate - slot_cut
# button holes
R = 29.157/2
BTN = [(17.494,20.407),(57.494,20.407),(17.494,-19.593),(57.494,-19.593),(-18.0,20.407),(-18.0,-19.593)]
for x,y in BTN:
    plate = plate - mf.Manifold.cylinder(T+4, R, R, 180).translate([x,y,-2])
    plate = plate - mf.Manifold.cylinder(C_HOLE+0.5, R, R+C_HOLE+0.5, 180).translate([x,y,T-C_HOLE])
# M3 socket head screws, counterbored from top
SCR = [(-82.506,-60.385),(-82.506,52.115),(2.494,-60.385),(2.494,52.115),(87.494,-60.385),(87.494,52.115),
       (-0.806,-37.893),(-0.806,38.707),(75.794,-37.893),(75.794,38.707),
       (-54.706,-35.293),(-54.706,36.107),(-34.306,-35.293),(-34.306,36.107),
       (-10.0, 0.407)]   # 5th button-holder screw (stiffens the new button column)
for x,y in SCR:
    plate = plate - mf.Manifold.cylinder(T+4, D_THRU/2, D_THRU/2, 48).translate([x,y,-2])
    plate = plate - mf.Manifold.cylinder(CB_DEPTH+1, D_CB/2, D_CB/2, 64).translate([x,y,T-CB_DEPTH])
save(plate.rotate([180,0,0]).translate([0,0,T]), os.path.join(outdir, 'topplate_print.stl'))
save(plate, os.path.join(outdir, 'topplate_assembly.stl'))
