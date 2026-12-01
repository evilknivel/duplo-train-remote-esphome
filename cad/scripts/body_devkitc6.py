"""Body variant for an ESP32-C6 DevKitC-1 style board (e.g. MUSE LAB "ESP32-C6 N4", 2x USB-C, CH343).

Takes the finished XIAO body (stl/body/body.stl, output of body.py) and swaps the XIAO cradle for a
holder for the larger dev board. Outer shape, lid screw holes and everything else stay identical.

usage: python body_devkitc6.py <stl/body/body.stl> <output.stl> [<holder_test.stl>]

Board placement: flat on the floor at the back right (under the button holder, which leaves >= 8 mm above the
board), long side along y, component side up, USB-C ports facing the back wall. Only the native "ESP32C6"
USB-C port gets an opening in the back wall (flashing, logs, power); the CH343 port stays inside.

Defaults (*) taken from the seller's dimension drawing (54 x 28 mm incl. USB-C and antenna tab).
Check them on your board with calipers before printing.
"""
import sys, numpy as np, manifold3d as mf
from meshio_util import load, save, box, F32

src, dst = sys.argv[1], sys.argv[2]
test_dst = sys.argv[3] if len(sys.argv) > 3 else None
M = load(src)

def rrect_y(cx, cz, w, h, r, y0, y1):
    """rounded rectangle in XZ, extruded along Y from y0 to y1"""
    cs = mf.CrossSection.square([w, h]).translate([cx-w/2, cz-h/2])
    cs = cs.offset(-r, mf.JoinType.Miter).offset(r, mf.JoinType.Round, circular_segments=32)
    return cs.extrude(y1-y0).rotate([90, 0, 0]).translate([0, y1, 0])

FLOOR = F32(2.2)
WALL_IN, WALL_OUT = F32(57.8), F32(60.0)

# ---------- 1) remove the XIAO cradle and close its USB-C opening ----------
# region of the cradle (x 56.8..78.2, y 32.4..57.8 incl. front stop); stays clear of the corner boss at x=85
M = M - box(55.5, 79.5, 30.0, WALL_IN, FLOOR, 30.0)
M = M + box(55.5, 79.5, WALL_IN, WALL_OUT, FLOOR, 30.0)            # rebuild the back wall (XIAO USB opening)

# ---------- 2) dev board holder ----------
PCB_W   = 28.0    # (*) board width (across the pin rows)
L_STOP  = 47.5    # (*) front edge of the main PCB (the "shoulder" next to the antenna tab) -> front face of the USB-C receptacles
PCB_T   = 1.6     # (*) PCB thickness
ANT_W   = 18.6    # (*) width of the module / antenna tab sticking out at the front (+ clearance)
ANT_L   = 6.5     # (*) how far the antenna tab sticks out in front of the shoulder (+ clearance)
USB_OFF = 7.5     # (*) native USB-C port centre: offset from the board centre line towards the "GND 2 3 TX RX ..." pin row
USB_W, USB_H = 8.94, 3.26                    # USB-C receptacle shell (top mounted)
CL = 0.3                                     # fit clearance
XC = 60.0                                    # board centre line (x); keeps clear of the corner screw boss at x=85
X_USB = XC - USB_OFF                         # the "GND 2 3 TX..." row lies at -x when the board sits USB-to-the-back, parts up
ZB = FLOOR + 9.5                             # PCB underside: 9.5 mm room for down-facing pin headers / solder joints
ZT = ZB + PCB_T
ZC = ZT + USB_H/2                            # USB-C centre height
Y_USB = WALL_IN - CL                         # receptacle front faces
Y_SH  = Y_USB - L_STOP                       # shoulder (front edge of the main PCB)
hx = PCB_W/2 + CL
RW = 1.8                                     # rail width

parts, cuts = [], []
# side rails (guide in x), from the floor up to 1 mm above the PCB top, shoulder -> back wall
for s in (-1, 1):
    xa, xb = sorted([XC+s*hx, XC+s*(hx+RW)])
    parts.append(box(xa, xb, Y_SH-CL, WALL_IN+0.5, FLOOR-0.5, ZT+1.0))
# two support ribs under the middle of the board (between the pin rows, which run along both long edges),
# full length; at the USB end they run between the through-hole legs of the two USB-C shells
# (legs approx. at -11.5/-2.5 and +1.5/+10.5 mm from the centre line - check on your board)
for s in (-1, 1):
    xa, xb = sorted([XC+s*4.5, XC+s*6.3])
    parts.append(box(xa, xb, Y_SH+0.5, Y_USB-1.0, FLOOR-0.5, ZB))
# RIGID front stop at the shoulder (takes the USB plug insertion force) with a hold-down lip over both
# shoulder corners (beside the module), a cut-out leaves the antenna tab free
STOP_T = 4.0
parts.append(box(XC-hx-RW, XC+hx+RW, Y_SH-CL-STOP_T, Y_SH-CL, FLOOR-0.5, ZT+2.2))
LIP = 0.8                                    # lip overlap over the PCB (keep the first pin pads free!)
for s in (-1, 1):
    xa, xb = sorted([XC+s*(ANT_W/2+0.6), XC+s*(hx+RW)])
    parts.append(box(xa, xb, Y_SH-CL-0.01, Y_SH+LIP, ZT+0.25, ZT+2.2))
cuts.append(box(XC-ANT_W/2, XC+ANT_W/2, Y_SH-CL-STOP_T-1, Y_SH+0.1, ZT-0.6, ZT+3.0))   # antenna tab passes over the stop
# snap beams at the back corners (no pins along the edges there, beside the USB ports): horizontal
# cantilevers in the side rails (bending in the layer plane), free end at the back wall
SLOT = 0.6
BEAM_L = 10.0
BEAM_Y1 = WALL_IN - SLOT                     # free end
BEAM_Z0 = ZB - 1.5
BEAM_T = 1.2
NOSE_D, NOSE_L = 0.7, 2.0
for s in (-1, 1):
    xa, xb = sorted([XC+s*hx, XC+s*(hx+RW)])
    cuts.append(box(xa-0.05, xb+0.05, BEAM_Y1, WALL_IN+0.6, BEAM_Z0, ZT+5))                    # slot to the wall
    cuts.append(box(xa-0.05, xb+0.05, BEAM_Y1-BEAM_L, BEAM_Y1, BEAM_Z0, BEAM_Z0+SLOT))        # slot under the beam
    xo0, xo1 = sorted([XC+s*(hx+BEAM_T), XC+s*(hx+RW+0.05)])
    cuts.append(box(xo0, xo1, BEAM_Y1-BEAM_L, BEAM_Y1, BEAM_Z0, ZT+5))                        # thin the beam
    xi = XC+s*hx
    pts = [(-0.3, ZT+0.15), (NOSE_D, ZT+0.15), (NOSE_D, ZT+0.35), (-0.6, ZT+0.85)]
    prof = [(xi - s*u, z) for u, z in pts]
    if sum(x0*y1 - x1*y0 for (x0, y0), (x1, y1) in zip(prof, prof[1:] + prof[:1])) < 0:
        prof = prof[::-1]
    nose = mf.CrossSection([prof]).extrude(NOSE_L).rotate([90, 0, 0]).translate([0, BEAM_Y1-0.3, 0])
    parts.append(nose)

holder = mf.Manifold.batch_boolean(parts, mf.OpType.Add)
for c in cuts: holder = holder - c
M = M + holder

# USB-C opening (native port) in the back wall: snug part for the receptacle, wide pocket for the plug overmould
snug = rrect_y(X_USB, ZC, USB_W+0.8, USB_H+0.8, 1.2, WALL_IN-0.5, WALL_OUT+1)
pocket = rrect_y(X_USB, ZC, 12.8, 7.4, 2.5, WALL_IN+1.0, WALL_OUT+1)
M = M - snug - pocket

save(M, dst)
print(f"  board: x {XC-PCB_W/2:.1f}..{XC+PCB_W/2:.1f}, y {Y_SH-ANT_L:.1f}..{Y_USB:.1f}, PCB underside z={ZB:.1f}; "
      f"USB-C opening centre x={X_USB:.1f} z={ZC:.2f}")
if test_dst:                                  # quick test print: holder + piece of back wall only
    save(M ^ box(XC-hx-RW-3, XC+hx+RW+3, Y_SH-CL-STOP_T-3, WALL_OUT, 0.0, ZT+8), test_dst)
