# Armored 0.2

Laser-cut **3.0 mm 6061-T6 aluminum structural enclosure panels**, **OEM-adapted Voron 0.2 printed hardware**, **2-plate thermal-break rear wall**, and **6.0 mm interior thermal insulation layout** for a **Voron 0.2** with a **Tulip Gantry**.

Designed to turn the `1515` extrusion frame into a stiff, damped, airtight stressed-skin shear box for high-acceleration ABS/ASA printing — using **ONE universal plate bolt (`M3×8 BHCS`, zero countersinking)**, `2×` bottom/top-supported OEM-slim hinges, and a **hybrid magnetic + dual cam-latch door closure**.

| Front Right (`2×` OEM Hinges + Stiffness Bolts) | Front Left (Hybrid Magnets + `2×` Slim Cam Latches) | 2-Plate Thermal-Break Rear Wall |
| :---: | :---: | :---: |
| ![Armored 0.2 Front Right](docs/images/armored02-front-right.png) | ![Armored 0.2 Front Left](docs/images/armored02-front-left.png) | ![Armored 0.2 Rear 2-Plate Thermal Break](docs/images/armored02-rear-2plate.png) |

---

## Repository Contents

```text
armored-0.2/
├── README.md
├── docs/
│   ├── BOM.md                               # Laser-cut panels, 15 printed parts, magnets, foam/CLD & uniform bolt BOM
│   └── images/
│       ├── armored02-front-right.png
│       ├── armored02-front-left.png
│       ├── armored02-top.png
│       ├── armored02-rear-2plate.png
│       ├── armored02-rear-solid017.png
│       └── blueprint-overview.png
├── dxf/
│   ├── 01_Side_Panel_3mm_Al_Qty2_230x328.4.dxf
│   ├── 02_Front_Bezel_3mm_Al_Qty1_236x328.4.dxf
│   ├── 03a_Rear_TopChamber_3mm_Al_Qty1_236x153.6.dxf
│   ├── 03b_Rear_BottomMotors_3mm_Al_Qty1_236x199.3.dxf
│   ├── 04_SOLID017_MotorBridge_3mm_Al_Qty1_124x37.dxf
│   ├── 05_Top_ShearRing_3mm_Al_Qty1_236x236.dxf
│   ├── 06_Full_Door_3mm_ClearPC_Qty1_210x318.dxf
│   └── 07_Top_DoublePane_InnerPC_1.5mm_Qty1_199x199.dxf
├── printed-hardware/
│   ├── stl/                                 # 15 pre-oriented zero-support FDM STLs ([a]_ = Accent color)
│   └── step/                                # 15 matching editable STEP files
└── scripts/
    ├── generate_v02_tulip_panels.py
    └── V02_Tulip_FreeCAD_Macro.FCMacro
```

---

## Key Engineering Highlights

### 1. Stressed-Skin Aluminum Panels (`dxf/`, Zero Countersinking — Uniform `M3×8 BHCS`)
Every `Voron 0.2` has a **`48.4 mm` vertical plastic gap** (`Z = 249.2..297.6`) between the lower `200 mm` columns and the `80 mm` extrusion tophat where the printed Tulip gantry blocks sit. Armored 0.2 bridges this gap across all four walls with `3.0 mm` 6061-T6 aluminum and **zero countersunk (`FHCS`) holes** — every plate bolt uses a single universal **`M3×8 BHCS`** (`1.65 mm` head clears the `2.0 mm` EPDM gap behind the door & top acrylic!):

| Aluminum Panel (`3.0 mm` 6061-T6) | Mass | M3 Holes | Structural & Thermal Role |
| :--- | :---: | :---: | :--- |
| **Side Panels (`×2`)** | `610.5 g` ea | `20` ea | 6-bolt Tulip gantry deck + `Z = 312.0` tophat bridge + top/bottom center anti-drum bolts (`+140%` seam stiffness) |
| **Front Bezel (`×1`)** | `183.6 g` | `16` + `2× Ø6.5` | Corner hinge/mag bolts (`72.0 & 354.8`), symmetric cam-latch/stiffness bolts (`114.8, 227.2, 312.0`), top/bot centers (`+169%` gantry bridge stiffness) |
| **Rear Top Chamber (`03a`, `×1`)** | `251.0 g` | `9` | Upper `60 °C` chamber wall with **two `20 mm` interlocking column-bridge ears** bolting across the A/B motor gap (`Z = 234 -> 312 -> 354.8`) |
| **Rear Bottom Motors (`03b`, `×1`)** | `347.7 g` | `8` | Separated by a **`2.0 mm` thermal-break air/EPDM gap** from the upper chamber; couples directly to A/B NEMA 14 thermal pads as a cool `24 °C` room-air heatsink + vented electronics cover |
| **Top Shear Ring (`×1`)** | `156.0 g` | `12` | `8` corner clip bolts + `4` mid-span torsion-box bolts (`8×` flange stiffness) |
| **`SOLID017` Motor Bridge (`×1`)** | `33.9 g` | `6` | T-rib stiffener tying the rear gantry deck to the Lower Rear Plate (`+195%` rear resonance frequency) |

### 2. OEM-Adapted Slim Printed Hardware + Hybrid Door Closure (`printed-hardware/`)
- **Top (`×4`):** `Top_Panel_Clip_OEM_x4` — genuine stock Voron 0.2 triangular corner clip (`6.45 mm` total, exact `1.4 mm` slim OEM cap extended `+2.0 mm` for EPDM).
- **Right Door (`×2` Hinges):** `[a]_Hinge_Door_Bottom_x1` & `_Top_x1` + `Hinge_Frame_Bottom_x1` & `_Top_x1` — razor-slim `4.8 mm` OEM Voron 0.2 hinges that **mechanically cradle the bottom & top edges of the 3 mm clear PC door** (zero VHB creep at 60 °C).
- **Left Door (Hybrid Magnets + `2×` Slim Cam Latches + OEM Handle):**
  - `[a]_MagCatch_Door_Bottom_x1` & `_Top_x1` + `MagCatch_Frame_Bottom_x1` & `_Top_x1` — `4.8 mm` OEM corner cradles with hidden neodymium magnets for effortless 1-hand everyday closure.
  - `CamLatch_Standoff_x2` + `[a]_CamLatch_Lever_x2` (`Z = 114.8 & 312.0`) — ultra-slim `4.2 mm` quarter-turn compression cam latches for positive mechanical EPDM crush during `60 °C+` ABS/ASA prints.
  - `[a]_Door_Handle_OEM_x1` — genuine stock Voron 0.2 truss door handle.
- **Back (`SOLID017`):** `SOLID017_Front_Cleat_x2`, `SOLID017_Rear_Gusset_Cleat_x2`, and `[a]_SOLID017_Split_Grommet_x1`.

| Top OEM Clips & Torsion Ring | Rear `SOLID017` Cleats & Split Grommet |
| :---: | :---: |
| ![Armored 0.2 Top](docs/images/armored02-top.png) | ![Armored 0.2 Rear SOLID017](docs/images/armored02-rear-solid017.png) |

### 3. Recommended Print Settings (Voron Standard)
All `15` STLs in `printed-hardware/stl/` are **pre-oriented on the build plate** and require **zero supports**:
- **Material:** ABS or ASA (`[a]_SOLID017_Split_Grommet_x1` in TPU 95A or ABS/ASA)
- **Settings:** `0.4 mm` nozzle, `0.2 mm` layer height, `4` perimeters, `5` top/bottom layers, `40%` gyroid/grid infill, **Supports: OFF**.

See [docs/BOM.md](docs/BOM.md) for the complete bill of materials, 6 mm foam + 2 mm CLD cut schedule, magnet specs, and uniform bolt list.
