"""Body: XIAO ESP32C6 cradle with USB-C pass-through, switch hole closed, M3 heat-set inserts.

usage: python body.py "<original RLDT - Body v1.0.stl>" <output.stl>
"""
import sys, numpy as np, manifold3d as mf
from meshio_util import load, save

src, dst = sys.argv[1], sys.argv[2]
M = load(src)
from meshio_util import box
def rrect_y(cx,cz,w,h,r,y0,y1):
    """rounded rectangle in XZ, extruded along Y from y0 to y1"""
    cs = mf.CrossSection.square([w,h]).translate([cx-w/2,cz-h/2])
    cs = cs.offset(-r, mf.JoinType.Miter).offset(r, mf.JoinType.Round, circular_segments=32)
    return cs.extrude(y1-y0).rotate([90,0,0]).translate([0,y1,0])  # extrude w -> y=-w, z=v

# ---------- existing geometry ----------
F32 = lambda a: float(np.float32(a))
FLOOR = F32(2.2)
WALL_IN, WALL_OUT = F32(57.8), F32(60.0)

# 1) remove the 4 old ESP32 standoffs; rear ones are merged into the back wall, so that
#    wall section (incl. the old USB opening) is cleared and rebuilt as a plain slab
M = M - box(-11.2-3.4,-11.2+3.4,30.8-3.4,30.8+3.4,FLOOR,17.6) - box(75.8-3.4,75.8+3.4,30.8-3.4,30.8+3.4,FLOOR,17.6)
for x0,x1 in [(-15.5,-6.5),(57.0,79.5)]:
    M = M - box(x0,x1,52.0,61.0,FLOOR,22.0)
    M = M + box(x0,x1,WALL_IN,WALL_OUT,FLOOR,22.0)

# 1b) close the former switch opening (x -76..-64, z 11.7..30.7): rebuild that wall section
M = M - box(-79.0,-61.0,52.0,61.0,FLOOR,F32(34.0))
M = M + box(-79.0,-61.0,WALL_IN,WALL_OUT,FLOOR,F32(34.0))

# ---------- XIAO ESP32C6 cradle ----------
PCB_L, PCB_W, PCB_T = 21.0, 17.8, 1.2       # Seeed XIAO
USB_W, USB_H = 8.94, 3.26                    # USB-C receptacle shell
CL = 0.2                                     # fit clearance
X0 = 67.5                                    # same x as old USB opening
ZB = FLOOR + 9.5                             # PCB underside: 9.5 mm room for down-facing pin headers
Y_BACK = WALL_IN - CL                        # PCB edge on USB side
Y_FRONT = Y_BACK - PCB_L
ZT = ZB + PCB_T
ZC = ZT + USB_H/2                            # USB-C centre height
hx = PCB_W/2 + CL

parts = []
# side rails (guide in x), from floor up to 1 mm above PCB top
RW = 1.6
for s in (-1,1):
    xa, xb = sorted([X0+s*hx, X0+s*(hx+RW)])
    parts.append(box(xa,xb,Y_FRONT-CL,WALL_IN+0.5,FLOOR-0.5,ZT+1.0))
# rear supports under the PCB beside the USB-C connector (outside header rows)
for s in (-1,1):
    xa, xb = sorted([X0+s*(USB_W/2+0.6), X0+s*(hx+0.3)])
    parts.append(box(xa,xb,Y_BACK-1.5,WALL_IN+0.5,FLOOR-0.5,ZB))
# front support ledge under PCB (1.4 mm strip, in front of header rows)
parts.append(box(X0-hx+0.5,X0+hx-0.5,Y_FRONT,Y_FRONT+1.4,FLOOR-0.5,ZB))   # kept clear of the flexible rail segments
# --- retention (v2) ---------------------------------------------------------------------------
# v1 had a flexible front tab that took the full USB-C insertion force and broke. Now:
#  * a RIGID front stop takes the insertion force,
#  * the board is held down by two snap noses on short flexible rail beams at the front corners;
#    they flex sideways (x), i.e. perpendicular to the insertion force.
STOP_T = 4.0
parts.append(box(X0-hx-RW, X0+hx+RW, Y_FRONT-CL-STOP_T, Y_FRONT-CL, FLOOR-0.5, ZT+1.0))   # rigid front stop
# The snap beams are HORIZONTAL cantilevers (bending in the layer plane, i.e. strong in FDM prints):
# a vertical slot frees the front end, a horizontal slot separates the beam from the rail below.
SLOT = 0.6
BEAM_Y0, BEAM_L = Y_FRONT-CL+SLOT, 10.0      # free end at the front, fixed end 10 mm further back
BEAM_Z0 = ZB-1.5                             # horizontal slot BEAM_Z0..BEAM_Z0+SLOT, beam above it
BEAM_T = 1.2                                 # beam thickness in x (rail thinned from the outside)
NOSE_D, NOSE_L = 0.6, 1.8                    # nose depth (0.4 mm over the PCB edge) / length along y
cut_slots = []
for s in (-1, 1):
    xa, xb = sorted([X0+s*hx, X0+s*(hx+RW)])
    cut_slots.append(box(xa-0.05, xb+0.05, Y_FRONT-CL, BEAM_Y0, BEAM_Z0, ZT+5))                 # vertical slot
    cut_slots.append(box(xa-0.05, xb+0.05, Y_FRONT-CL, BEAM_Y0+BEAM_L, BEAM_Z0, BEAM_Z0+SLOT))   # horizontal slot
    xo0, xo1 = sorted([X0+s*(hx+BEAM_T), X0+s*(hx+RW+0.05)])                                   # thin the beam
    cut_slots.append(box(xo0, xo1, Y_FRONT-CL, BEAM_Y0+BEAM_L, BEAM_Z0, ZT+5))
    # snap nose near the free end: flat underside (holds), ~30 deg ramp on top (insertion)
    xi = X0+s*hx
    pts = [(0.0, ZT+0.15), (NOSE_D, ZT+0.15), (NOSE_D, ZT+0.35), (-0.4, ZT+0.85)]
    prof = [(xi - s*u, z) for u, z in pts]
    if sum(x0*y1 - x1*y0 for (x0, y0), (x1, y1) in zip(prof, prof[1:] + prof[:1])) < 0:
        prof = prof[::-1]                     # counter-clockwise for manifold
    nose = mf.CrossSection([prof]).extrude(NOSE_L).rotate([90, 0, 0]).translate([0, BEAM_Y0+0.2+NOSE_L, 0])
    parts.append(nose)

cradle = mf.Manifold.batch_boolean(parts, mf.OpType.Add)
for c in cut_slots: cradle = cradle - c
M = M + cradle

# USB-C openings in back wall: snug inner part for the receptacle, wide outer pocket for the plug overmold
snug = rrect_y(X0, ZC, USB_W+0.8, USB_H+0.8, 1.2, WALL_IN-0.5, WALL_OUT+1)
pocket = rrect_y(X0, ZC, 12.8, 7.4, 2.5, Y_BACK+1.2, WALL_OUT+1)
M = M - snug - pocket

# ---------- M3 heat-set inserts for the 6 lid screws (was M2, d3.5) ----------
INSERT_D = 4.0                      # CNC Kitchen M3x5.7: 4.0 mm hole, >= 6.7 mm deep, >= 1.6 mm wall
TILT = np.degrees(np.arctan(1.2/5.75))   # hole axis = lid normal, 11.79 deg
for x in (-85.0, 0.0, 85.0):
    for by, bz in ((-53.21, 19.468), (56.903, 42.408)):     # bottom centre of existing hole (depth 6.8)
        c = mf.Manifold.cylinder(9.0, INSERT_D/2, INSERT_D/2, 64).rotate([TILT,0,0]).translate([x, by, bz]).translate([0, 0.2087*0.1, -0.1])
        M = M - c


save(M, dst)
