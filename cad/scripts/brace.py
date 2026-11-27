"""Glue-on retrofit braces for a button holder built WITHOUT the stiffening plate (--no-stiffening).

A T-profile (2 mm flange, 8 mm web) is glued under each arm of the third switch column and under
the screwed corner post. Not needed for the default button holder (with 5th screw post).

usage: python brace.py <output_dir>
writes brace_upper.stl and brace_lower.stl (mirror images) in print orientation (glue face on the bed)
"""
import sys, os, numpy as np, manifold3d as mf
from shapely.geometry import Polygon
from meshio_util import save, box, F32

outdir = sys.argv[1]
ZB = F32(-5.2)                      # underside of the button holder
T_FL, D_WEB, W_WEB = 2.0, 8.0, 3.0  # flange thickness, web depth, web width


def cs(pts): return mf.CrossSection([pts])


flange_pts = [(-64.0, 15.5), (-42.0, 15.5), (-27.0, 15.5), (-27.0, 41.0), (-42.0, 41.0), (-42.0, 24.5), (-64.0, 24.5)]
P = Polygon(flange_pts).buffer(1.0, join_style=1).buffer(-1.0, join_style=1)
ring = list(P.exterior.coords)[:-1]
fl = cs(ring if P.exterior.is_ccw else ring[::-1]).extrude(T_FL).translate([0, 0, ZB - T_FL])
web1 = box(-64.0, -27.0, 20.0 - W_WEB / 2, 20.0 + W_WEB / 2, ZB - T_FL - D_WEB, ZB - T_FL + 0.01)  # along the arm
web2 = box(-36.0 - W_WEB / 2, -36.0 + W_WEB / 2, 18.5, 40.0, ZB - T_FL - D_WEB, ZB - T_FL + 0.01)  # to the corner post
zt, zb = ZB - T_FL, ZB - T_FL - D_WEB
wedge = mf.CrossSection([[(-64.5, zt), (-64.5, zb - 0.5), (-64.0 + D_WEB + 0.5, zb - 0.5)]]).extrude(20).rotate([90, 0, 0]).translate([0, 30, 0])
brace = fl + web1 + web2 - wedge

for name, B in (('upper', brace), ('lower', brace.mirror([0, 1, 0]))):
    Pm = B.rotate([180, 0, 0])
    bb = np.array(Pm.bounding_box())
    Pm = Pm.translate([-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]])
    save(Pm, os.path.join(outdir, f'brace_{name}.stl'))
