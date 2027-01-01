#!/usr/bin/env python3
"""
Voron 0.2 + Tulip Gantry — Hyper-Optimized Stressed-Skin Aluminum Enclosure & Airtight Full Door
Generates:
  1. Laser-ready 2D XY DXFs (CUT-only, clean LINE/ARC/CIRCLE entities):
     - V02_Tulip_Side_Panel_3mm_230x328.4.dxf       (Qty 2, 3.0 mm 6061-T6 / 5052-H32 Al)
     - V02_Tulip_Front_Bezel_3mm_236x328.4.dxf      (Qty 1, 3.0 mm 6061-T6 / 5052-H32 Al)
     - V02_Tulip_Full_Door_PC_3mm_224x320.dxf       (Qty 1, 3.0 mm Clear Polycarbonate)
  2. FreeCAD 3D Assembly & Printable Lift-Off Hinge Macro:
     - V02_Tulip_FreeCAD_Macro.FCMacro              (Run inside FreeCAD to build 3D panels,
                                                     door, gasket, lift-off hinges & latches)
  3. High-resolution Engineering Blueprint PNG:
     - blueprint_overview.png
"""

import math
import os

OUT_DIR = "/home/habib/Files/v02_alu/optimized_v2"
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================================================================
# MASTER PARAMETRIC DIMENSIONS (Verified against V0.2R1 Master Assembly + DeepSeek coords)
# ==============================================================================
T_ALU = 3.0          # Optimal laser-cut Al thickness (6061-T6 preferred, 5052-H32 ok)
T_DOOR = 3.0         # Clear Polycarbonate (Lexan) full-height door
FRAME_W = 230.0      # Outer 1515 frame width (X: -115..+115)
FRAME_D = 230.0      # Outer 1515 frame depth (Y: -115..+115)
EXT_W = 15.0         # 1515 extrusion width
EXT_C = 7.5          # Extrusion centerline from outer face

# Vertical stack (Panel Y=0 corresponds to World Z = 49.20 mm, bottom of 1515 lower frame)
Z_BASE = 49.20
TOPHAT_GAP = 0.40    # Matches your current 328.40 mm assembly (set 0.0 if dead-flush tophat)
H_LOWER = 200.0      # 200 mm corner verticals
H_GANTRY = 48.0      # Gantry zone (200..248 mm)
H_TOPHAT = 80.0      # 80 mm extrusion tophat verticals
PANEL_H = H_LOWER + H_GANTRY + TOPHAT_GAP + H_TOPHAT  # 328.40 mm

# Horizontal 1515 rail centerlines (in panel Y coordinates, 0 = bottom edge)
Y_RAIL_BOT = 7.50
Y_RAIL_YMID = 192.50             # Y-axis linear rail extrusion (185..200)
Y_RAIL_GTOP = 240.50             # Upper gantry side extrusion (233..248)
Y_RAIL_TOP = PANEL_H - EXT_C     # 320.90 mm (exact 7.50 mm from top edge!)

# Front bezel overlaps BOTH side panels by T_ALU -> closes corner rabbet 100% airtight!
FRONT_W = FRAME_W + 2.0 * T_ALU  # 236.0 mm
FRONT_X_L = T_ALU + EXT_C        # 10.50 mm (Left front vertical 1515 centerline)
FRONT_X_R = FRONT_W - FRONT_X_L  # 225.50 mm (Right front vertical 1515 centerline)

# Fastener diameters (Precision laser-cut ratios: 3.2 / 3.0 = 1.07x -> crisp vertical walls)
D_M3_CLEAR = 3.20    # Close-fit M3 clearance hole (r = 1.60 mm)
R_M3 = D_M3_CLEAR / 2.0
D_TENSIONER = 6.50   # Tulip M3 BHCS tensioner access (passes Ø5.7 head + 6.5mm silicone plug)
R_TENS = D_TENSIONER / 2.0

# Tulip front tensioner access centers (from your verified FreeCAD coords: Z=270.20 L, Z=261.20 R)
Y_TENS_L = 270.20 - Z_BASE       # 221.00 mm
Y_TENS_R = 261.20 - Z_BASE       # 212.00 mm

# Wrap-around lift-off hinge & compression latch vertical stations (3-point anti-bowing clamp)
HINGE_Y_PAIRS = [
    (42.0, 62.0),    # Bottom station (center Y=52.0)
    (155.0, 175.0),  # Middle station (center Y=165.0, right below gantry!)
    (274.0, 294.0),  # Tophat station (center Y=284.0)
]

# Full-height Polycarbonate Door dimensions (sits centered on Front Bezel)
# Gasket path sits at 13.5..19.5 mm from outer edges (continuous unbroken 360 deg loop)
DOOR_W = 224.0       # Centered on 236 mm front bezel -> 6.0 mm inset per side
DOOR_H = 320.0       # Centered on 328.4 mm front bezel -> 4.2 mm inset top/bottom
DOOR_CORNER_R = 6.0

# ==============================================================================
# MINIMAL CLEAN R12 DXF WRITER (LINE, ARC, CIRCLE — 100% CAM/Laser Compatible)
# ==============================================================================
class DXFWriter:
    def __init__(self):
        self.entities = []

    def add_line(self, x1, y1, x2, y2, layer="CUT"):
        if math.hypot(x2 - x1, y2 - y1) < 1e-6:
            return
        self.entities.append(
            f"0\nLINE\n8\n{layer}\n"
            f"10\n{x1:.4f}\n20\n{y1:.4f}\n30\n0.0\n"
            f"11\n{x2:.4f}\n21\n{y2:.4f}\n31\n0.0\n"
        )

    def add_circle(self, cx, cy, r, layer="CUT"):
        self.entities.append(
            f"0\nCIRCLE\n8\n{layer}\n"
            f"10\n{cx:.4f}\n20\n{cy:.4f}\n30\n0.0\n"
            f"40\n{r:.4f}\n"
        )

    def add_arc(self, cx, cy, r, a_start_deg, a_end_deg, layer="CUT"):
        self.entities.append(
            f"0\nARC\n8\n{layer}\n"
            f"10\n{cx:.4f}\n20\n{cy:.4f}\n30\n0.0\n"
            f"40\n{r:.4f}\n"
            f"50\n{a_start_deg % 360.0:.4f}\n"
            f"51\n{a_end_deg % 360.0:.4f}\n"
        )

    def add_filleted_polygon(self, pts, radii, layer="CUT"):
        """
        pts: list of (x, y) in CCW order.
        radii: list of fillet radii per vertex (0 for sharp).
        Emits exact tangent LINE and ARC segments (CCW arcs in DXF).
        """
        n = len(pts)
        trims = []
        arcs = []
        for i in range(n):
            p_prev = pts[(i - 1) % n]
            p_curr = pts[i]
            p_next = pts[(i + 1) % n]
            r = radii[i]

            v1x, v1y = p_prev[0] - p_curr[0], p_prev[1] - p_curr[1]
            v2x, v2y = p_next[0] - p_curr[0], p_next[1] - p_curr[1]
            l1 = math.hypot(v1x, v1y)
            l2 = math.hypot(v2x, v2y)
            u1x, u1y = v1x / l1, v1y / l1
            u2x, u2y = v2x / l2, v2y / l2

            dot = max(-1.0, min(1.0, u1x * u2x + u1y * u2y))
            ang = math.acos(dot)  # interior angle between u1 and u2
            cross = u1x * u2y - u1y * u2x  # >0 means concave (right turn in CCW), <0 means convex (left turn in CCW)

            if r <= 1e-6 or abs(ang - math.pi) < 1e-5:
                trims.append((p_curr, p_curr))
                arcs.append(None)
                continue

            half = ang / 2.0
            d = r / math.tan(half)
            # Clamp trim length to 48% of adjacent edge if needed
            max_d = 0.48 * min(l1, l2)
            if d > max_d:
                d = max_d
                r = d * math.tan(half)

            t1 = (p_curr[0] + u1x * d, p_curr[1] + u1y * d)
            t2 = (p_curr[0] + u2x * d, p_curr[1] + u2y * d)
            trims.append((t1, t2))

            # Unit bisector pointing toward arc center
            bx, by = u1x + u2x, u1y + u2y
            bl = math.hypot(bx, by)
            bx, by = bx / bl, by / bl
            dist_c = r / math.sin(half)
            cx, cy = p_curr[0] + bx * dist_c, p_curr[1] + by * dist_c

            a1 = math.degrees(math.atan2(t1[1] - cy, t1[0] - cx))
            a2 = math.degrees(math.atan2(t2[1] - cy, t2[0] - cx))
            # DXF ARC always sweeps CCW from start to end
            if cross < 0:
                # Left turn (convex corner in CCW polygon): sweep CCW from a1 to a2
                arcs.append((cx, cy, r, a1, a2))
            else:
                # Right turn (concave corner in CCW polygon): sweep CW from a1 to a2 => CCW from a2 to a1
                arcs.append((cx, cy, r, a2, a1))

        for i in range(n):
            p_start = trims[i][1]
            p_end = trims[(i + 1) % n][0]
            self.add_line(p_start[0], p_start[1], p_end[0], p_end[1], layer)
            if arcs[i] is not None:
                cx, cy, r, a_s, a_e = arcs[i]
                self.add_arc(cx, cy, r, a_s, a_e, layer)

        return trims, arcs

    def save(self, path):
        content = (
            "0\nSECTION\n2\nHEADER\n"
            "9\n$ACADVER\n1\nAC1009\n"
            "9\n$INSUNITS\n70\n4\n"  # millimeters
            "0\nENDSEC\n"
            "0\nSECTION\n2\nENTITIES\n"
            + "".join(self.entities)
            + "0\nENDSEC\n0\nEOF\n"
        )
        with open(path, "w") as f:
            f.write(content)


# ==============================================================================
# 1. SIDE PANEL (230.0 x 328.4 mm, Qty 2 — Symmetric Left & Right!)
# ==============================================================================
def build_side_panel():
    dxf = DXFWriter()
    W, H = FRAME_D, PANEL_H

    # Outer perimeter with subtle R1.5 deburr corner radii (laser-friendly, zero sharp snags)
    outer_pts = [(0.0, 0.0), (W, 0.0), (W, H), (0.0, H)]
    dxf.add_filleted_polygon(outer_pts, [1.5, 1.5, 1.5, 1.5])

    holes = []

    # Horizontal 1515 extrusion bolt rows (using steel M3 nut bars in slots!)
    # X=15..215 is the 200 mm horizontal extrusion between the two 15 mm verticals.
    # Outermost bolts at X=28 and X=202 give 13 mm clearance from extrusion end/blind joints!
    x_horiz_6 = [28.0, 62.0, 96.0, 134.0, 168.0, 202.0]
    for y in [Y_RAIL_BOT, Y_RAIL_YMID, Y_RAIL_GTOP]:
        for x in x_horiz_6:
            holes.append((x, y, R_M3))

    # Tophat top horizontal rail (Y = 320.90 mm — exact 7.50 mm from 328.40 top!)
    x_top_5 = [28.0, 71.5, 115.0, 158.5, 202.0]
    for x in x_top_5:
        holes.append((x, Y_RAIL_TOP, R_M3))

    # Vertical 1515 columns (Rear X=7.50, Front X=222.50)
    # Front/Rear identical so panels are 100% interchangeable & reversible!
    # Includes the 3 hinge/latch pairs: (42,62), (155,175), (274,294) + mid-span bolt at Y=108.5
    # Bottom lowest Y=25? Wait: 42 is 34.5 above 7.5; add Y=24? No, hinge base occupies 34..70 ->
    # put Y=24 clear? Actually Y=42 & Y=62 IS the bottom cluster, Y=108.5 is mid, Y=155 & Y=175 is upper-lower
    # (17.5 mm clear below Y=192.5 blind joint!), and Y=264/274/294/308 in tophat ->
    # Let's use clean non-overlapping stations:
    # Lower vertical (0..200, blind joints at 7.5 and 192.5):
    #   Hinge/Latch 1: 42.0, 62.0 (plus corner anchor at 24.0? Wait: hinge base is 36..68, so 24.0 is 12 mm below!)
    #   Mid span: 108.5
    #   Hinge/Latch 2: 155.0, 175.0 (right below Y=192.5 gantry rail!)
    # Tophat vertical (248.4..328.4, blind joint at 320.9):
    #   Hinge/Latch 3: 274.0, 294.0 (plus 260.0? 14 mm below 274 -> 274/294 is already centered in 80 mm tophat!)
    y_verts = [24.0, 42.0, 62.0, 108.5, 155.0, 175.0, 274.0, 294.0]
    for x in [EXT_C, W - EXT_C]:
        for y in y_verts:
            holes.append((x, y, R_M3))

    for cx, cy, r in holes:
        dxf.add_circle(cx, cy, r)

    out_path = os.path.join(OUT_DIR, f"V02_Tulip_Side_Panel_3mm_{int(W)}x{H:.1f}.dxf")
    dxf.save(out_path)
    return out_path, outer_pts, holes


# ==============================================================================
# 2. FRONT STRUCTURAL BEZEL (236.0 x 328.4 mm, Qty 1 — Airtight + Gantry Gussets!)
# ==============================================================================
def build_front_bezel():
    dxf = DXFWriter()
    W, H = FRONT_W, PANEL_H  # 236.0 x 328.4 mm

    # Outer perimeter (R1.5 corner relief)
    outer_pts = [(0.0, 0.0), (W, 0.0), (W, H), (0.0, H)]
    dxf.add_filleted_polygon(outer_pts, [1.5, 1.5, 1.5, 1.5])

    # Inner cutout contour (CCW):
    # - Base pillar width = 20.0 mm (15 mm 1515 + 3 mm side overlap + 2 mm virgin gasket seat!)
    #   -> 196.0 mm clear interior width (still 76 mm wider than the 120 mm V0.2 bed!).
    #   -> Places the 6x3 mm EPDM gasket (X=14.0..20.0 & 216.0..222.0, Y=11.0..17.0 & 311.4..317.4)
    #      on 100% VIRGIN FLAT ALUMINUM — zero overlap with M3 CSK bolts (max edge 13.5) OR
    #      Tulip Ø6.5 tensioner holes (max edge 13.75)!
    # - Bottom rail = 17.0 mm + 35x35 mm 45-deg corner gussets
    # - Top rail = 17.0 mm + 30x30 mm 45-deg corner gussets
    # - GANTRY ZONE REINFORCEMENT BOSS (Y = 198..250 mm):
    #   Tapers inward +8.0 mm (pillar widens from 20 mm -> 28 mm!) around the Tulip tensioner holes
    #   (Y_L=221.0, Y_R=212.0). Gives 180 mm clear width at gantry plane (100% clear of bed/toolhead/idlers)
    #   and increases ligament around Ø6.5 mm tensioner hole from 3.5 mm to 21.5 mm total section!
    # - All vertices filleted with R10-R12 mm to eliminate stress concentration!
    x_in_L = T_ALU + EXT_W + 2.0     # 20.0 mm (virgin gasket land: X=14..20)
    x_in_R = W - x_in_L              # 216.0 mm (virgin gasket land: X=216..222)
    x_boss_L = x_in_L + 8.0          # 28.0 mm (total 28 mm pillar width at gantry plane!)
    x_boss_R = x_in_R - 8.0          # 208.0 mm

    y_bot = EXT_W + 2.0              # 17.0 mm (virgin gasket land: Y=11..17)
    y_top = H - (EXT_W + 2.0)        # 311.4 mm (virgin gasket land: Y=311.4..317.4)
    g_bot = 35.0                     # Bottom 45-deg gusset leg
    g_top = 30.0                     # Top 45-deg gusset leg

    # Gantry reinforcement boss Y bounds (45-deg lead-in/out ramps: 8 mm vertical per 8 mm horizontal)
    yb1 = 192.0   # ramp start (base width 20)
    yb2 = 200.0   # boss plateau start (width 28, aligns with bottom of Tulip idlers!)
    yb3 = 248.0   # boss plateau end (width 28, aligns with top of Tulip idlers!)
    yb4 = 256.0   # ramp end back to 20 mm

    cutout_pts = [
        (x_in_L + g_bot, y_bot),        # 0: bottom-left gusset foot
        (x_in_R - g_bot, y_bot),        # 1: bottom-right gusset foot
        (x_in_R, y_bot + g_bot),        # 2: right lower wall start
        (x_in_R, yb1),                  # 3: right gantry ramp start
        (x_boss_R, yb2),                # 4: right gantry boss bottom
        (x_boss_R, yb3),                # 5: right gantry boss top
        (x_in_R, yb4),                  # 6: right upper wall resume
        (x_in_R, y_top - g_top),        # 7: right top gusset start
        (x_in_R - g_top, y_top),        # 8: top-right gusset foot
        (x_in_L + g_top, y_top),        # 9: top-left gusset foot
        (x_in_L, y_top - g_top),        # 10: left top gusset end
        (x_in_L, yb4),                  # 11: left upper wall
        (x_boss_L, yb3),                # 12: left gantry boss top
        (x_boss_L, yb2),                # 13: left gantry boss bottom
        (x_in_L, yb1),                  # 14: left gantry ramp end
        (x_in_L, y_bot + g_bot),        # 15: left lower wall
    ]
    cutout_radii = [
        12.0, 12.0, 12.0,
        10.0, 10.0, 10.0, 10.0,
        12.0, 12.0, 12.0, 12.0,
        10.0, 10.0, 10.0, 10.0,
        12.0,
    ]
    dxf.add_filleted_polygon(cutout_pts, cutout_radii)

    holes = []
    # Bottom horizontal 1515 extrusion (Y = 7.50) — 6 bolts (countersink 90 deg for M3 FHCS!)
    x_bot_6 = [T_ALU + x for x in [28.0, 62.0, 96.0, 134.0, 168.0, 202.0]]
    for x in x_bot_6:
        holes.append((x, Y_RAIL_BOT, R_M3))

    # Tophat top horizontal 1515 extrusion (Y = 320.90) — 5 bolts (countersink 90 deg for M3 FHCS!)
    x_top_5 = [T_ALU + x for x in [28.0, 71.5, 115.0, 158.5, 202.0]]
    for x in x_top_5:
        holes.append((x, Y_RAIL_TOP, R_M3))

    # Vertical front 1515 columns (X = 10.50 & 225.50) — 9 bolts per side (countersink for M3 FHCS!)
    # Lower vertical: 24, 58, 92, 126, 160, 184 (6 bolts — note: 184 is clear because front has NO horizontal at 192.5!)
    # Tophat vertical (248.4..328.4): 264, 286, 306 (3 bolts — 15 mm clear of 320.9 blind joint!)
    y_front_verts = [24.0, 58.0, 92.0, 126.0, 160.0, 184.0, 264.0, 286.0, 306.0]
    for x in [FRONT_X_L, FRONT_X_R]:
        for y in y_front_verts:
            holes.append((x, y, R_M3))

    # Tulip Front Idler Tensioner Access Holes (Ø6.50 mm — passes M3 BHCS head & 2.5 mm ball hex; seal w/ 6.5 mm silicone plug)
    tens_holes = [
        (FRONT_X_L, Y_TENS_L, R_TENS),   # Left:  (10.50, 221.00) -> World Z=270.20
        (FRONT_X_R, Y_TENS_R, R_TENS),   # Right: (225.50, 212.00) -> World Z=261.20
    ]
    holes.extend(tens_holes)

    for cx, cy, r in holes:
        dxf.add_circle(cx, cy, r)

    out_path = os.path.join(OUT_DIR, f"V02_Tulip_Front_Bezel_3mm_{int(W)}x{H:.1f}.dxf")
    dxf.save(out_path)
    return out_path, outer_pts, cutout_pts, cutout_radii, holes, tens_holes


# ==============================================================================
# 3. FULL-HEIGHT POLYCARBONATE AIRTIGHT DOOR (224.0 x 320.0 x 3.0 mm Clear PC)
# ==============================================================================
def build_pc_door():
    dxf = DXFWriter()
    W, H = DOOR_W, DOOR_H  # 224.0 x 320.0 mm (centered on 236 x 328.4 front bezel)
    # Offset of door (0,0) relative to Front Bezel (0,0):
    dx0 = (FRONT_W - DOOR_W) / 2.0   # 6.0 mm
    dy0 = (PANEL_H - DOOR_H) / 2.0   # 4.2 mm

    outer_pts = [(0.0, 0.0), (W, 0.0), (W, H), (0.0, H)]
    dxf.add_filleted_polygon(outer_pts, [DOOR_CORNER_R] * 4)

    holes = []
    # 3x Hinge mounting pairs on RIGHT edge of door (X_door = W - 9.0 = 215.0 mm -> X_bezel = 221.0 mm, outside gasket!)
    # Wait: Gasket loop runs around cutout edge: on bezel X=14..20 and X=216..222 -> let's place gasket at
    # X_bezel = 12.5..18.5 (centered on 15.5) and X_bezel = 217.5..223.5 (centered on 220.5) ->
    # Wait! If hinge leaf bolts to door at X_door = W - 7.0 (217.0 -> X_bezel = 223.0), bolt head sits on
    # outer edge of door, OR better: put gasket slightly inboard on the bezel (X_bezel = 15..21? No, cutout starts at 18!).
    # CLEANEST SOLUTION:
    #   Door width = 230.0 mm (only 3.0 mm inset from 236 mm bezel edge, flush with 1515 extrusions!)
    #   Gasket strip (6 mm wide x 3 mm thick closed-cell EPDM) runs along:
    #     Left:  X_bezel = 12.0..18.0 mm (flush with cutout edge X=18.0)
    #     Right: X_bezel = 218.0..224.0 mm (flush with cutout edge X=218.0)
    #     Bottom: Y_bezel = 9.0..15.0 mm (flush with cutout edge Y=15.0)
    #     Top:    Y_bezel = 313.4..319.4 mm (flush with cutout edge Y=313.4)
    #   Hinge door-leaf bolts sit at X_bezel = 227.5 mm (OUTSIDE the 218..224 gasket by 3.5 mm!) ->
    #   With DOOR_W = 232.0 mm (2.0 mm inset per side -> X_bezel = 2.0..234.0):
    #     Right hinge bolts at X_door = 225.5 mm (= X_bezel 227.5 mm, 6.5 mm from door edge, 3.5 mm OUTSIDE gasket!)
    #     Left latch bolts at X_door = 6.5 mm (= X_bezel 8.5 mm, 6.5 mm from door edge, 3.5 mm OUTSIDE gasket!)
    #   ZERO bolt holes EVER touch or interrupt the 360-deg airtight gasket!
    W = 232.0
    H = 324.0
    dx0 = (FRONT_W - W) / 2.0  # 2.0 mm
    dy0 = (PANEL_H - H) / 2.0  # 2.2 mm

    dxf = DXFWriter()
    outer_pts = [(0.0, 0.0), (W, 0.0), (W, H), (0.0, H)]
    dxf.add_filleted_polygon(outer_pts, [5.0] * 4)

    # 3x Voron Lift-Off Hinge mounting pairs on RIGHT edge (X_door = W - 6.5 = 225.5 mm, 5.5 mm outside gasket)
    # Zero latch holes needed on LEFT edge (Voron rotary cam latches clamp front edge of clear PC door!)
    for y1, y2 in HINGE_Y_PAIRS:
        holes.append((W - 6.5, y1 - dy0, 1.70))  # Ø3.4 mm for M3/nylon fastener w/ slight alignment play
        holes.append((W - 6.5, y2 - dy0, 1.70))

    # Voron Pull Handle on LEFT edge (centered around Y_panel = 110 mm, two M3 holes 40 mm apart, outside gasket!)
    holes.append((6.5, 90.0 - dy0, 1.70))
    holes.append((6.5, 130.0 - dy0, 1.70))

    for cx, cy, r in holes:
        dxf.add_circle(cx, cy, r)

    out_path = os.path.join(OUT_DIR, f"V02_Tulip_Full_Door_PC_3mm_{int(W)}x{int(H)}.dxf")
    dxf.save(out_path)
    return out_path, W, H, dx0, dy0, holes


# ==============================================================================
# 4. FREECAD 3D MACRO (Builds Panels + PC Door + EPDM Gasket + Lift-Off Hinges + Latches)
# ==============================================================================
def write_freecad_macro():
    macro = f'''# -*- coding: utf-8 -*-
"""
FreeCAD Macro: Voron 0.2 + Tulip Hyper-Optimized 3mm Aluminum Panels,
Airtight Full-Height PC Door, EPDM Gasket, and Wrap-Around Lift-Off Hinges.

Run inside FreeCAD (Macro -> Macros -> Execute, or via FreeCAD MCP execute_code).
Coordinate convention matches your V0.2R1 FreeCAD assembly:
  X: -115..+115 (Left/Right frame outer faces)
  Y: -115..+115 (Front = -115, Rear = +115)
  Z: 49.20..377.60 (Panel Y=0 at Z=49.20, Top at Z=377.60)
"""
import math
import FreeCAD as App
import Part

T_ALU = {T_ALU}
T_DOOR = {T_DOOR}
T_GASKET = 2.0      # Compressed EPDM gasket thickness (3.0 mm nominal -> 2.0 mm compressed)
FRAME_W = {FRAME_W}
FRAME_D = {FRAME_D}
FRONT_W = {FRONT_W}
PANEL_H = {PANEL_H}
Z_BASE = {Z_BASE}

doc = App.ActiveDocument or App.newDocument("V02_Tulip_Optimized_Panels")

grp = doc.getObject("Optimized_V2_Enclosure")
if grp is not None:
    for child in list(grp.Group):
        doc.removeObject(child.Name)
    doc.removeObject(grp.Name)
grp = doc.addObject("App::DocumentObjectGroup", "Optimized_V2_Enclosure")

def make_filleted_wire(pts2d, radii):
    """Build closed XY wire with exact vertex fillets."""
    n = len(pts2d)
    edges = []
    trims = []
    arcs = []
    for i in range(n):
        p0 = pts2d[(i - 1) % n]
        p1 = pts2d[i]
        p2 = pts2d[(i + 1) % n]
        r = radii[i]
        v1 = (p0[0]-p1[0], p0[1]-p1[1])
        v2 = (p2[0]-p1[0], p2[1]-p1[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        u1 = (v1[0]/l1, v1[1]/l1)
        u2 = (v2[0]/l2, v2[1]/l2)
        ang = math.acos(max(-1.0, min(1.0, u1[0]*u2[0] + u1[1]*u2[1])))
        if r <= 1e-6:
            trims.append((p1, p1))
            arcs.append(None)
            continue
        d = min(r / math.tan(ang/2.0), 0.48 * min(l1, l2))
        r = d * math.tan(ang/2.0)
        t1 = (p1[0] + u1[0]*d, p1[1] + u1[1]*d)
        t2 = (p1[0] + u2[0]*d, p1[1] + u2[1]*d)
        trims.append((t1, t2))
        b = (u1[0]+u2[0], u1[1]+u2[1])
        bl = math.hypot(*b)
        dist_c = r / math.sin(ang/2.0)
        c = (p1[0] + b[0]/bl*dist_c, p1[1] + b[1]/bl*dist_c)
        # Midpoint on arc toward corner p1
        m = (c[0] - b[0]/bl*r, c[1] - b[1]/bl*r)
        arcs.append((t1, m, t2))
    for i in range(n):
        if arcs[i] is not None:
            t1, m, t2 = arcs[i]
            edges.append(Part.Arc(App.Vector(t1[0], t1[1], 0), App.Vector(m[0], m[1], 0), App.Vector(t2[0], t2[1], 0)).toShape())
        a = trims[i][1]
        b = trims[(i + 1) % n][0]
        if math.hypot(b[0]-a[0], b[1]-a[1]) > 1e-5:
            edges.append(Part.makeLine(App.Vector(a[0], a[1], 0), App.Vector(b[0], b[1], 0)))
    return Part.Wire(edges)

def extrude_plate(outer_pts, outer_r, holes, thickness, cutout_pts=None, cutout_r=None):
    w_out = make_filleted_wire(outer_pts, outer_r)
    face = Part.Face(w_out)
    if cutout_pts is not None:
        w_in = make_filleted_wire(cutout_pts, cutout_r)
        face = face.cut(Part.Face(w_in))
    solid = face.extrude(App.Vector(0, 0, thickness))
    cyls = [Part.makeCylinder(r, thickness + 2.0, App.Vector(cx, cy, -1.0)) for (cx, cy, r) in holes]
    if cyls:
        solid = solid.cut(Part.makeCompound(cyls))
    return solid

def add_part(name, shape, color=(0.78, 0.80, 0.84), transparency=0):
    obj = doc.addObject("Part::Feature", name)
    obj.Shape = shape
    if App.GuiUp:
        obj.ViewObject.ShapeColor = color
        obj.ViewObject.Transparency = transparency
    grp.addObject(obj)
    return obj

# --- 1. SIDE PANELS (Left at X=-118..-115, Right at X=+115..+118) ---
side_outer = [(0.0, 0.0), (FRAME_D, 0.0), (FRAME_D, PANEL_H), (0.0, PANEL_H)]
side_holes = []
for y in [{Y_RAIL_BOT}, {Y_RAIL_YMID}, {Y_RAIL_GTOP}]:
    for x in [28.0, 62.0, 96.0, 134.0, 168.0, 202.0]:
        side_holes.append((x, y, {R_M3}))
for x in [28.0, 71.5, 115.0, 158.5, 202.0]:
    side_holes.append((x, {Y_RAIL_TOP}, {R_M3}))
for x in [{EXT_C}, FRAME_D - {EXT_C}]:
    for y in [24.0, 42.0, 62.0, 108.5, 155.0, 175.0, 274.0, 294.0]:
        side_holes.append((x, y, {R_M3}))

side_solid = extrude_plate(side_outer, [1.5]*4, side_holes, T_ALU)

# Place Right Side Panel: local X=0 (rear) -> World Y=+115, local X=230 (front) -> World Y=-115
# Wait: rotate +90 around X, then -90 around Z so local X -> -Y (rear->front), local Y -> +Z, local Z -> +X
right_s = side_solid.copy()
right_s.Placement = App.Placement(
    App.Vector(FRAME_W/2.0 + T_ALU, FRAME_D/2.0, Z_BASE),
    App.Rotation(App.Vector(0, 0, 1), -90).multiply(App.Rotation(App.Vector(1, 0, 0), 90))
)
add_part("ALU_Side_Right_3mm", right_s, (0.76, 0.79, 0.83))

left_s = side_solid.copy()
left_s.Placement = App.Placement(
    App.Vector(-FRAME_W/2.0, FRAME_D/2.0, Z_BASE),
    App.Rotation(App.Vector(0, 0, 1), -90).multiply(App.Rotation(App.Vector(1, 0, 0), 90))
)
add_part("ALU_Side_Left_3mm", left_s, (0.76, 0.79, 0.83))

# --- 2. FRONT STRUCTURAL BEZEL (Y = -118..-115, X = -118..+118) ---
front_outer = [(0.0, 0.0), (FRONT_W, 0.0), (FRONT_W, PANEL_H), (0.0, PANEL_H)]
x_in_L, x_in_R = 20.0, FRONT_W - 20.0
x_boss_L, x_boss_R = 28.0, FRONT_W - 28.0
y_bot, y_top = 17.0, PANEL_H - 17.0
front_cutout = [
    (x_in_L + 35.0, y_bot), (x_in_R - 35.0, y_bot), (x_in_R, y_bot + 35.0),
    (x_in_R, 192.0), (x_boss_R, 200.0), (x_boss_R, 248.0), (x_in_R, 256.0),
    (x_in_R, y_top - 30.0), (x_in_R - 30.0, y_top), (x_in_L + 30.0, y_top), (x_in_L, y_top - 30.0),
    (x_in_L, 256.0), (x_boss_L, 248.0), (x_boss_L, 200.0), (x_in_L, 192.0), (x_in_L, y_bot + 35.0),
]
front_cut_r = [12.0, 12.0, 12.0, 10.0, 10.0, 10.0, 10.0, 12.0, 12.0, 12.0, 12.0, 10.0, 10.0, 10.0, 10.0, 12.0]
front_holes = []
for x in [31.0, 65.0, 99.0, 137.0, 171.0, 205.0]:
    front_holes.append((x, {Y_RAIL_BOT}, {R_M3}))
for x in [31.0, 74.5, 118.0, 161.5, 205.0]:
    front_holes.append((x, {Y_RAIL_TOP}, {R_M3}))
for x in [{FRONT_X_L}, {FRONT_X_R}]:
    for y in [24.0, 58.0, 92.0, 126.0, 160.0, 184.0, 264.0, 286.0, 306.0]:
        front_holes.append((x, y, {R_M3}))
front_holes.append(({FRONT_X_L}, {Y_TENS_L}, {R_TENS}))
front_holes.append(({FRONT_X_R}, {Y_TENS_R}, {R_TENS}))

front_solid = extrude_plate(front_outer, [1.5]*4, front_holes, T_ALU, front_cutout, front_cut_r)
# Rotate +90 around X so local X -> +X, local Y -> +Z, local Z -> -Y (frontward from Y=-115 to -118)
front_s = front_solid.copy()
front_s.Placement = App.Placement(
    App.Vector(-FRONT_W/2.0, -FRAME_D/2.0, Z_BASE),
    App.Rotation(App.Vector(1, 0, 0), 90)
)
add_part("ALU_Front_Bezel_3mm", front_s, (0.72, 0.76, 0.82))

# --- 3. CLOSED-LOOP 6x2mm COMPRESSED EPDM GASKET RING (100% Virgin Flat Aluminum Seat!) ---
g_out = make_filleted_wire([(14.0, 11.0), (FRONT_W-14.0, 11.0), (FRONT_W-14.0, PANEL_H-11.0), (14.0, PANEL_H-11.0)], [4.0]*4)
g_in = make_filleted_wire([(20.0, 17.0), (FRONT_W-20.0, 17.0), (FRONT_W-20.0, PANEL_H-17.0), (20.0, PANEL_H-17.0)], [2.0]*4)
gasket_solid = Part.Face(g_out).cut(Part.Face(g_in)).extrude(App.Vector(0, 0, T_GASKET))
gasket_solid.Placement = App.Placement(
    App.Vector(-FRONT_W/2.0, -FRAME_D/2.0 - T_ALU, Z_BASE),
    App.Rotation(App.Vector(1, 0, 0), 90)
)
add_part("EPDM_Gasket_6x3mm_Compressed", gasket_solid, (0.12, 0.12, 0.14))

# --- 4. FULL-HEIGHT POLYCARBONATE AIRTIGHT DOOR (232 x 324 x 3 mm) ---
DW, DH = 232.0, 324.0
dx0, dy0 = (FRONT_W - DW)/2.0, (PANEL_H - DH)/2.0
door_outer = [(0.0, 0.0), (DW, 0.0), (DW, DH), (0.0, DH)]
door_holes = []
for y1, y2 in {HINGE_Y_PAIRS}:
    door_holes.append((DW - 6.5, y1 - dy0, 1.70))
    door_holes.append((DW - 6.5, y2 - dy0, 1.70))
    door_holes.append((6.5, 0.5*(y1+y2) - dy0, 1.70))
door_holes.append((6.5, 90.0 - dy0, 1.70))
door_holes.append((6.5, 130.0 - dy0, 1.70))

door_solid = extrude_plate(door_outer, [5.0]*4, door_holes, T_DOOR)
door_solid.Placement = App.Placement(
    App.Vector(-DW/2.0, -FRAME_D/2.0 - T_ALU - T_GASKET, Z_BASE + dy0),
    App.Rotation(App.Vector(1, 0, 0), 90)
)
add_part("PC_Full_Door_3mm", door_solid, (0.65, 0.85, 0.95), transparency=72)

# --- 5. REDESIGNED WRAP-AROUND LIFT-OFF BARREL HINGES (3x Right Side, Printable ASA/PC-CF) ---
# Frame-side leaf bolts onto Right Side Panel (X=+118) at Y_world = -107.5 (ext centerline)
# Barrel pin center at X = +122.0, Y = -121.5 (clears door corner cleanly for 180+ deg swing!)
PIN_X = FRAME_W/2.0 + T_ALU + 4.0                     # +122.0
PIN_Y = -FRAME_D/2.0 - T_ALU - T_GASKET - T_DOOR/2.0  # -121.5
PIN_R = 2.0  # Ø4 mm stainless dowel pin / M4 shoulder bolt

for idx, (y1, y2) in enumerate({HINGE_Y_PAIRS}, 1):
    z1, z2 = Z_BASE + y1, Z_BASE + y2
    zc = 0.5 * (z1 + z2)
    h_tot = 32.0
    # Frame-side knuckle (lower half of barrel, carries fixed vertical Ø4 mm pin pointing UP)
    f_plate = Part.makeBox(5.0, 22.0, h_tot, App.Vector(FRAME_W/2.0 + T_ALU, -FRAME_D/2.0 - 3.0, zc - h_tot/2.0))
    f_arm = Part.makeBox(8.0, 10.0, h_tot/2.0 - 0.3, App.Vector(FRAME_W/2.0 + T_ALU, PIN_Y - 4.0, zc - h_tot/2.0))
    f_knuckle = Part.makeCylinder(4.5, h_tot/2.0 - 0.3, App.Vector(PIN_X, PIN_Y, zc - h_tot/2.0))
    f_body = f_plate.fuse(f_arm).fuse(f_knuckle)
    # Bore M3 holes into side panel at Y_world = -107.5 (= -FRAME_D/2 + 7.5)
    for zb in (z1, z2):
        f_body = f_body.cut(Part.makeCylinder(1.7, 10.0, App.Vector(FRAME_W/2.0 + T_ALU - 1.0, -FRAME_D/2.0 + 7.5, zb), App.Vector(1, 0, 0)))
    # Bore Ø4.0 mm press-fit pin hole
    f_body = f_body.cut(Part.makeCylinder(PIN_R, h_tot, App.Vector(PIN_X, PIN_Y, zc - h_tot/2.0)))
    add_part(f"Hinge_{{idx}}_FrameHalf_LiftOff", f_body, (0.90, 0.25, 0.18))

    # Door-side knuckle (upper half of barrel — slips straight DOWN over the Ø4 mm pin for 1-sec lift-off!)
    d_knuckle = Part.makeCylinder(4.5, h_tot/2.0 - 0.3, App.Vector(PIN_X, PIN_Y, zc + 0.3))
    d_y_front = -FRAME_D/2.0 - T_ALU - T_GASKET - T_DOOR
    d_leaf = Part.makeBox(18.0, 4.5, h_tot, App.Vector(PIN_X - 18.0, d_y_front - 4.5, zc - h_tot/2.0))
    d_bridge = Part.makeBox(6.0, 6.0, h_tot/2.0 - 0.3, App.Vector(PIN_X - 4.0, d_y_front - 4.5, zc + 0.3))
    d_body = d_knuckle.fuse(d_leaf).fuse(d_bridge)
    # Slotted M3 holes at X_world = +109.5 (= +FRONT_W/2 - 8.5 -> X_door = 225.5) for gasket compression tuning!
    for zb in (z1, z2):
        d_body = d_body.cut(Part.makeCylinder(1.7, 12.0, App.Vector(FRONT_W/2.0 - 8.5, d_y_front - 6.0, zb), App.Vector(0, 1, 0)))
    d_body = d_body.cut(Part.makeCylinder(PIN_R + 0.15, h_tot, App.Vector(PIN_X, PIN_Y, zc - h_tot/2.0)))
    add_part(f"Hinge_{{idx}}_DoorHalf_LiftOff", d_body, (0.20, 0.22, 0.26))

    # Ø4x28 Stainless Hinge Pin
    pin = Part.makeCylinder(PIN_R, 28.0, App.Vector(PIN_X, PIN_Y, zc - 14.0))
    add_part(f"Hinge_{{idx}}_SS_Pin_4x28", pin, (0.85, 0.85, 0.88))

# --- 6. COMPRESSION CAM LATCH BASES (3x Left Side — uniform 6-point airtight clamping) ---
for idx, (y1, y2) in enumerate({HINGE_Y_PAIRS}, 1):
    z1, z2 = Z_BASE + y1, Z_BASE + y2
    zc = 0.5 * (z1 + z2)
    l_base = Part.makeBox(5.5, 22.0, 32.0, App.Vector(-FRAME_W/2.0 - T_ALU - 5.5, -FRAME_D/2.0 - 3.0, zc - 16.0))
    for zb in (z1, z2):
        l_base = l_base.cut(Part.makeCylinder(1.7, 12.0, App.Vector(-FRAME_W/2.0 - T_ALU - 6.5, -FRAME_D/2.0 + 7.5, zb), App.Vector(1, 0, 0)))
    add_part(f"CompressionLatch_{{idx}}_Base", l_base, (0.90, 0.25, 0.18))

doc.recompute()
if App.GuiUp:
    App.Gui.ActiveDocument.ActiveView.fitAll()
print("Built Optimized V2 Voron 0.2 + Tulip 3mm Aluminum Enclosure, Full PC Door & Lift-Off Hinges!")
'''
    macro_path = os.path.join(OUT_DIR, "V02_Tulip_FreeCAD_Macro.FCMacro")
    with open(macro_path, "w") as f:
        f.write(macro)
    return macro_path


# ==============================================================================
# 5. HIGH-RES ENGINEERING BLUEPRINT PNG (Visual Verification!)
# ==============================================================================
def render_blueprint(side_holes, front_cutout, front_holes, door_w, door_h, door_holes):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Rectangle, Circle, Polygon
    except ImportError:
        print("matplotlib not installed, skipping blueprint PNG")
        return None

    fig, axes = plt.subplots(1, 3, figsize=(18, 8.5), dpi=150)
    fig.patch.set_facecolor("#11141a")
    fig.suptitle(
        "VORON 0.2 + TULIP GANTRY — HYPER-OPTIMIZED 3.0 mm LASER-CUT ALUMINUM ENCLOSURE & AIRTIGHT FULL DOOR",
        color="#f0f4f8", fontsize=13, fontweight="bold", y=0.97
    )

    def style_ax(ax, title, w, h):
        ax.set_facecolor("#181d26")
        ax.set_aspect("equal")
        ax.set_xlim(-22, w + 22)
        ax.set_ylim(-25, h + 25)
        ax.set_title(title, color="#e2e8f0", fontsize=10.5, fontweight="bold", pad=10)
        ax.tick_params(colors="#94a3b8", labelsize=8)
        for sp in ax.spines.values():
            sp.set_color("#334155")
        ax.grid(True, color="#252c38", linewidth=0.5, linestyle="--")

    # --- Panel 1: SIDE PANEL ---
    ax = axes[0]
    style_ax(ax, "SIDE PANEL (Qty 2, Reversible)\n230.0 × 328.4 × 3.0 mm 6061-T6 Al\n39× Ø3.2 mm Close-Fit M3 Holes", FRAME_D, PANEL_H)
    ax.add_patch(Rectangle((0, 0), FRAME_D, PANEL_H, facecolor="#3b4759", edgecolor="#38bdf8", lw=1.8))
    # Show 1515 extrusions behind panel (dashed)
    for rx, ry, rw, rh in [
        (0, 0, 15, 200), (215, 0, 15, 200),
        (15, 0, 200, 15), (15, 185, 200, 15), (15, 233, 200, 15),
        (0, 248.4, 15, 80), (215, 248.4, 15, 80), (15, 313.4, 200, 15)
    ]:
        ax.add_patch(Rectangle((rx, ry), rw, rh, facecolor="none", edgecolor="#64748b", lw=0.8, ls=":"))
    # Highlight gantry shear-bridge zone
    ax.add_patch(Rectangle((0, 200), FRAME_D, 48, facecolor="#f59e0b", alpha=0.10, edgecolor="none"))
    ax.text(115, 216, "48 mm PLASTIC GANTRY ZONE\nBRIDGED BY 12× M3 BOLTS\n(Y=192.5 & Y=240.5)", color="#fbbf24",
            ha="center", va="center", fontsize=7.5, fontweight="bold")
    for cx, cy, r in side_holes:
        ax.add_patch(Circle((cx, cy), r * 1.4, facecolor="#0f172a", edgecolor="#f8fafc", lw=0.8))
    # Annotate Hinge/Latch stations on front column
    for idx, (y1, y2) in enumerate(HINGE_Y_PAIRS, 1):
        ax.add_patch(Rectangle((215, y1 - 6), 15, 32, facecolor="#ef4444", alpha=0.28, edgecolor="#f87171", lw=1.0))
        ax.text(209, 0.5*(y1+y2), f"Hinge/Latch {idx}", color="#fca5a5", ha="right", va="center", fontsize=7)

    # --- Panel 2: FRONT BEZEL ---
    ax = axes[1]
    style_ax(ax, "FRONT STRUCTURAL BEZEL (Qty 1)\n236.0 × 328.4 × 3.0 mm (Overlaps Sides 3 mm)\n29× M3 CSK + 2× Ø6.5 Tulip Tensioner", FRONT_W, PANEL_H)
    ax.add_patch(Rectangle((0, 0), FRONT_W, PANEL_H, facecolor="#3b4759", edgecolor="#38bdf8", lw=1.8))
    ax.add_patch(Polygon(front_cutout, closed=True, facecolor="#181d26", edgecolor="#38bdf8", lw=1.6))
    # Show 360 deg unbroken EPDM gasket track on 100% virgin aluminum land
    ax.add_patch(Rectangle((14, 11), FRONT_W - 28, PANEL_H - 22, facecolor="none", edgecolor="#22c55e", lw=2.8, alpha=0.90, ls="-"))
    ax.text(118, 25, "Continuous 6×3mm EPDM Gasket\n(100% Virgin Aluminum Seat — Zero Bolt Overlap)", color="#4ade80", ha="center", va="bottom", fontsize=6.8, fontweight="bold")
    for cx, cy, r in front_holes:
        col = "#f43f5e" if r > 2.0 else "#f8fafc"
        ax.add_patch(Circle((cx, cy), r * (1.2 if r > 2.0 else 1.4), facecolor="#0f172a", edgecolor=col, lw=1.1))
    ax.annotate("Tulip L (Ø6.5)\n28mm Reinforced Boss", xy=(FRONT_X_L, Y_TENS_L), xytext=(52, 232),
                color="#fda4af", fontsize=7.5, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#f43f5e", lw=1.0))
    ax.annotate("Tulip R (Ø6.5)\n28mm Reinforced Boss", xy=(FRONT_X_R, Y_TENS_R), xytext=(125, 200),
                color="#fda4af", fontsize=7.5, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#f43f5e", lw=1.0))
    ax.text(118, 130, "196 × 294 mm\nFULL FRONT\nSERVICE ACCESS", color="#94a3b8", ha="center", va="center", fontsize=9, fontweight="bold")

    # --- Panel 3: FULL PC DOOR + HINGES ---
    ax = axes[2]
    style_ax(ax, f"FULL-HEIGHT AIRTIGHT PC DOOR (Qty 1)\n{int(door_w)} × {int(door_h)} × 3.0 mm Clear Polycarbonate\n3× Lift-Off Hinges + 3× Cam Latches", door_w, door_h)
    ax.add_patch(Rectangle((0, 0), door_w, door_h, facecolor="#0ea5e9", alpha=0.18, edgecolor="#38bdf8", lw=1.8))
    # Show gasket contact footprint projected onto door
    dx0, dy0 = (FRONT_W - door_w)/2.0, (PANEL_H - door_h)/2.0
    ax.add_patch(Rectangle((14 - dx0, 11 - dy0), FRONT_W - 28, PANEL_H - 22, facecolor="none", edgecolor="#22c55e", lw=2.2, ls="--"))
    for cx, cy, r in door_holes:
        ax.add_patch(Circle((cx, cy), r * 1.6, facecolor="#0f172a", edgecolor="#facc15", lw=1.0))
    for idx, (y1, y2) in enumerate(HINGE_Y_PAIRS, 1):
        yc = 0.5*(y1+y2) - dy0
        ax.text(door_w - 14, yc, f"Lift-Off\nHinge {idx} →", color="#fca5a5", ha="right", va="center", fontsize=7.5, fontweight="bold")
        ax.text(15, yc, f"← Cam\nLatch {idx}", color="#fde047", ha="left", va="center", fontsize=7.5, fontweight="bold")
    ax.text(door_w/2, door_h/2, "ALL HINGE & LATCH BOLTS\nSIT 5.5 mm OUTSIDE\nTHE EPDM GASKET LOOP\n\n(1-Second Lift-Off Removal)",
            color="#e2e8f0", ha="center", va="center", fontsize=8.5, fontweight="bold")

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    png_path = os.path.join(OUT_DIR, "blueprint_overview.png")
    plt.savefig(png_path, facecolor=fig.get_facecolor())
    plt.close(fig)
    return png_path


if __name__ == "__main__":
    p_side, _, s_holes = build_side_panel()
    p_front, _, f_cut, _, f_holes, _ = build_front_bezel()
    p_door, dw, dh, _, _, d_holes = build_pc_door()
    p_macro = write_freecad_macro()
    p_png = render_blueprint(s_holes, f_cut, f_holes, dw, dh, d_holes)
    print(f"Generated:\n  Side DXF:  {p_side} ({len(s_holes)} holes)\n  Front DXF: {p_front} ({len(f_holes)} holes)\n  Door DXF:  {p_door} ({len(d_holes)} holes)\n  Macro:     {p_macro}\n  Blueprint: {p_png}")
