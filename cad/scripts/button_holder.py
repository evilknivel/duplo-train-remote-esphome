"""Button holder: M3 heat-set inserts, third switch column for 2 extra buttons, stiffening plate + 5th screw post.

usage: python button_holder.py "<original button holder STL>" <output.stl> [--no-stiffening]
  --no-stiffening  builds the version without the 5th post (then glue on the retrofit braces, see brace.py)
"""
import sys, numpy as np, manifold3d as mf
from meshio_util import load, save, F32

src, dst = sys.argv[1], sys.argv[2]
STIFFEN = "--no-stiffening" not in sys.argv
H = load(src)
ZB, ZT = F32(-5.2), F32(4.2)          # base underside / post top (= TopPlate underside)
from meshio_util import box

# ---- 1) M3 inserts in the 4 corner posts: posts r=4 (2 mm wall), hole 4.0 x 7 ----
INSERT_D, DEPTH = 4.0, 7.0   # CNC Kitchen M3x5.7: hole 4.0, >= 6.7 deep
for sx in (1,-1):
    for sy in (1,-1):
        cx, cy = sx*38.3, sy*38.3
        H = H + mf.Manifold.cylinder(ZT-ZB, 4.0, 4.0, 96).rotate([0,0,1.875]).translate([cx, cy, ZB])
        H = H - mf.Manifold.cylinder(DEPTH+1, INSERT_D/2, INSERT_D/2, 64).translate([cx, cy, ZT-DEPTH])

# ---- 2) third switch column for the 2 new buttons (TopPlate holes at x=-18 -> holder x=-55.494) ----
# holder x = plate x - 37.494. Seat built like the original seats at (-20,+-20):
#   base 3.2 mm, guide ridges left/right of the 12x12 switch, 2 pin dimples, leg slots (4 mm) at both leg sides.
DX = -55.494 - (-20.0)
ZTB = float(np.float32(-1.99999976))   # exact base-top height of the source mesh
ZR = 0.8                    # ridge / rail height
# ---- 3) stiffening: infill between the two arms + 5th screw post (M3 insert) close to the new seats ----
# post at holder (-47.5, 0) -> TopPlate (-10.0, 0.407); clear of the cap flanges (r16.6) of the new buttons
# by ~1 mm and of the poti body of the throttle holder (holder x <= -54.5).
POST5 = (-47.5, 0.0)
if STIFFEN:
  H = H + box(-53.0, -37.0, -12.0, 12.0, ZB, ZTB)                       # infill plate between the arms
  H = H + mf.Manifold.cylinder(ZT-ZB, 4.0, 4.0, 96).rotate([0,0,1.875]).translate([POST5[0], POST5[1], ZB])
  H = H - mf.Manifold.cylinder(DEPTH+1, INSERT_D/2, INSERT_D/2, 64).translate([POST5[0], POST5[1], ZT-DEPTH])

for sy in (1, -1):
    Y = lambda a, b: sorted([sy*a, sy*b])
    xs0 = -29.0 + DX
    y0, y1 = Y(12.0, 28.0)
    H = H + box(xs0, -37.0, y0, y1, ZB, ZTB)                                   # arm / seat base
    for xa, xb in ((-28.0, -26.0), (-14.0, -12.0)):                            # switch guide ridges
        r0, r1 = Y(14.0, 26.0); H = H + box(xa+DX, xb+DX, r0, r1, ZTB-0.5, ZR)
    for a, b2 in ((12.0, 13.6), (26.4, 28.0)):                                 # stiffening rails
        r0, r1 = Y(a, b2); H = H + box(xs0, -36.0, r0, r1, ZB, ZR)
    for px in (-24.5, -15.5):                                                  # pin dimples d1.8, 1.8 deep
        H = H - mf.Manifold.cylinder(2.5, 0.9, 0.9, 32).translate([px+DX, sy*20.0, -3.8])
    for a, b2 in ((26.0, 30.5), (9.5, 14.0)):                                  # leg slots
        r0, r1 = Y(a, b2); H = H - box(-26.0+DX, -14.0+DX, r0, r1, ZB-1, 5.0)
save(H, dst)
