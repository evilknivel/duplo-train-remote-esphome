"""Throttle stick holder: M3 heat-set inserts, bosses moved 3.5 mm outward (clear of the lever slot).

usage: python throttle_holder.py "<original RLDT - Throttle Stick Holder v1.0.stl>" <output.stl>
"""
import sys, manifold3d as mf
from meshio_util import load, save

src, dst = sys.argv[1], sys.argv[2]
H = load(src)
ZT = 20.0
INSERT_D, DEPTH = 4.0, 7.0   # CNC Kitchen M3x5.7: hole 4.0, >= 6.7 deep
SHIFT = 3.5                      # must match LEVER_SHIFT in top plate
R_OLD, R_NEW = 3.0, 4.0          # boss radius old (M2) / new (M3 insert, 2 mm wall)
for x in (-11.35, 9.05):
    for sy in (1, -1):
        yo, yn = sy*32.2, sy*(32.2+SHIFT)
        H = H + mf.Manifold.cylinder(ZT, 1.9, 1.9, 48).translate([x, yo, 0])          # close old M2 hole
        boss = mf.Manifold.batch_hull([mf.Manifold.cylinder(ZT, R_OLD, R_OLD, 96).translate([x, yo, 0]),
                                       mf.Manifold.cylinder(ZT, R_NEW, R_NEW, 96).translate([x, yn, 0])])
        H = H + boss
        H = H - mf.Manifold.cylinder(DEPTH+1, INSERT_D/2, INSERT_D/2, 64).translate([x, yn, ZT-DEPTH])
save(H, dst)
