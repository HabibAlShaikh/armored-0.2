# Armored 0.2

Laser-cut **3.0 mm 6061-T6 aluminum structural enclosure panels**, **OEM-adapted Voron 0.2 printed hardware**, and **6.0 mm interior thermal insulation layout** for a **Voron 0.2** with a **Tulip Gantry**.

Designed to turn the `1515` extrusion frame into a stiff, damped, airtight stressed-skin shear box for high-acceleration ABS/ASA printing — bridging the `48.4 mm` plastic Tulip gantry gap with continuous `3.0 mm` aluminum shear plates, a frameless full-height clear polycarbonate door, `2×` bottom/top-supported OEM-slim hinges, and hidden magnetic corner closure.

| Front Right (2× Hinges + Stiffness Bolts) | Front Left (Magnetic Catch + OEM Handle) | Top Shear Ring & OEM Top Clips |
| :---: | :---: | :---: |
| ![Armored 0.2 Front Right](docs/images/armored02-front-right.png) | ![Armored 0.2 Front Left](docs/images/armored02-front-left.png) | ![Armored 0.2 Top](docs/images/armored02-top.png) |

---

## Repository Contents

```text
armored-0.2/
├── README.md
├── docs/
│   ├── BOM.md                               # Laser-cut panel list, printed parts, magnets, foam/CLD & fastener BOM
│   └── images/
│       ├── armored02-front-right.png
│       ├── armored02-front-left.png
│       ├── armored02-top.png
│       ├── armored02-rear-solid017.png
│       └── blueprint-overview.png
├── dxf/
│   ├── 01_Side_Panel_3mm_Al_Qty2_230x328.4.dxf
│   ├── 02_Front_Bezel_3mm_Al_Qty1_236x328.4.dxf
│   ├── 03_UpperRear_Wall_3mm_Al_Qty1_236x162.6.dxf
│   ├── 04_SOLID017_MotorBridge_3mm_Al_Qty1_124x37.dxf
│   ├── 05_Top_ShearRing_3mm_Al_Qty1_236x236.dxf
│   ├── 06_Full_Door_3mm_ClearPC_Qty1_210x318.dxf
│   └── 07_Top_DoublePane_InnerPC_1.5mm_Qty1_199x199.dxf
├── printed-hardware/
│   ├── stl/                                 # Pre-oriented zero-support FDM STLs ([a]_ = Accent color)
│   └── step/                                # Matching editable STEP files
└── scripts/
    ├── generate_v02_tulip_panels.py
    └── V02_Tulip_FreeCAD_Macro.FCMacro
```

---

## Key Engineering Highlights

### 1. Stressed-Skin Aluminum Panels (`dxf/`, `1.60 kg` Total in 6061-T6)
Every `Voron 0.2` has a **`48.4 mm` vertical plastic gap** (`Z = 249.2..297.6`) between the lower `200 mm` frame columns and the `80 mm` extrusion tophat where the printed Tulip gantry blocks sit. Armored 0.2 bridges this gap across all four walls with `3.0 mm` 6061-T6 aluminum and targeted stiffness-bridge bolts right above the tophat seam (`Z = 312.0`) and at top/bottom mid-spans:

| Aluminum Panel | Mass (6061-T6) | M3 Holes | Structural Stiffness Upgrade |
| :--- | :---: | :---: | :--- |
| **Side Panels (`×2`)** | `610.5 g` ea | `20` ea | 6-bolt Tulip gantry deck (`Z = 241.7 & 289.7`) + `Z = 312.0` tophat bridge + top/bottom center anti-drum bolts (`+140%` seam stiffness) |
| **Front Bezel (`×1`)** | `183.6 g` | `14` + `2× Ø6.5` | Corner bolts at `Z = 72.0 & 354.8`, flush mid-column (`Z = 227.2`) + `Z = 312.0` bridge (`+169%` across Tulip idlers) + top/bottom centers (`8×` flange stiffness) |
| **Upper Rear Wall (`×1`)** | `310.1 g` | `11` | `Z = 312.0 & 354.8` bridge across A/B motor gap (`+105%` stiffness); bare Al behind NEMA 14s acts as passive heatsink |
| **Top Shear Ring (`×1`)** | `156.0 g` | `12` | `8` corner clip bolts + `4` flush mid-span bolts (`8×` torsional flange stiffness, zero CSK needed on clip corners) |
| **`SOLID017` Motor Bridge (`×1`)** | `33.9 g` | `6` | T-rib stiffener tying the rear gantry deck to the Upper Rear Wall (`+195%` rear resonance frequency) |

### 2. OEM-Adapted Slim Printed Hardware (`printed-hardware/`)
Built directly from genuine stock **Voron 0.2** CAD parts — keeping the razor-slim **`4.8 mm` door profile**, **`6.45 mm` OEM top clip style**, zero decorative logos, and **zero-support FDM printability**:
- **Top (`×4`):** `Top_Panel_Clip_OEM_x4` — authentic stock Voron 0.2 triangular corner clip extended `+2.0 mm` underneath to accommodate the `2.0 mm` compressed EPDM gasket while preserving the exact `1.4 mm` slim OEM top cap.
- **Right Door (`×2` Hinges Only):** `[a]_Hinge_Door_Bottom_x1` & `_Top_x1` + `Hinge_Frame_Bottom_x1` & `_Top_x1` — ultra-slim `4.8 mm` OEM Voron 0.2 hinges that **mechanically cradle the bottom & top edges of the 3 mm clear PC door** (zero VHB gravity creep at 60 °C).
- **Left Door (Magnetic Closure + OEM Handle):** `[a]_MagCatch_Door_Bottom_x1` & `_Top_x1` + `MagCatch_Frame_Bottom_x1` & `_Top_x1` + `[a]_Door_Handle_OEM_x1` — matches the `4.8 mm` OEM bottom/top corner cradle look with hidden neodymium magnets (`4× 6×3 mm` frame + `4× 6×2 mm` door) pulling evenly across the `2 mm` EPDM gasket, paired with the genuine stock Voron 0.2 truss door handle.
- **Back (`SOLID017` Motor Bridge):** `SOLID017_Front_Cleat_x2`, `SOLID017_Rear_Gusset_Cleat_x2`, and `[a]_SOLID017_Split_Grommet_x1` (PTFE/umbilical split pass-through).

![Armored 0.2 Rear SOLID017 Cleats & Split Grommet](docs/images/armored02-rear-solid017.png)

### 3. Recommended Print Settings (Voron Standard)
All STLs in `printed-hardware/stl/` are **pre-oriented on the build plate** and require **zero supports**:
- **Material:** ABS or ASA (`[a]_SOLID017_Split_Grommet_x1` in TPU 95A or ABS/ASA)
- **Settings:** `0.4 mm` nozzle, `0.2 mm` layer height, `4` perimeters, `5` top/bottom layers, `40%` gyroid/grid infill, **Supports: OFF**.

See [docs/BOM.md](docs/BOM.md) for the complete bill of materials, 6 mm foam + 2 mm CLD cut schedule, magnet specs, and fastener counts.
