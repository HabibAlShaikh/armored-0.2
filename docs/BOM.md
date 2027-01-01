# Armored 0.2 — Complete Bill of Materials (BOM)

## 1. Laser-Cut Panels (`dxf/`)
All aluminum parts: **3.0 mm 6061-T6** (preferred) or **5052-H32**. All M3 holes are Ø3.20 mm close-fit.

| File | Qty | Material | Size (mm) | Holes | Notes |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `01_Side_Panel_3mm_Al_Qty2_230x328.4.dxf` | 2 | 3.0 mm 6061-T6 Al | 230.0 × 328.4 | 20 M3 ea | 6-bolt Tulip gantry deck + `Z = 312.0` tophat bridge + top/bot center bolts |
| `02_Front_Bezel_3mm_Al_Qty1_236x328.4.dxf` | 1 | 3.0 mm 6061-T6 Al | 236.0 × 328.4 | 14 M3 + 2 Ø6.5 | Corner hinge/mag bolts (`Z = 72.0 & 354.8`), flush structural bolts (`227.2, 312.0`, top/bot centers) |
| `03_UpperRear_Wall_3mm_Al_Qty1_236x162.6.dxf` | 1 | 3.0 mm 6061-T6 Al | 236.0 × 162.6 | 11 M3 | Bridges A/B motor gap (`Z = 312.0 & 354.8`); bare Al behind NEMA 14s acts as heatsink |
| `04_SOLID017_MotorBridge_3mm_Al_Qty1_124x37.dxf` | 1 | 3.0 mm 6061-T6 Al | 124.0 × 37.0 | 6 M3 | T-rib stiffener (+195% rear frequency) |
| `05_Top_ShearRing_3mm_Al_Qty1_236x236.dxf` | 1 | 3.0 mm 6061-T6 Al | 236.0 × 236.0 | 12 M3 | `8` corner clip bolts + `4` flush mid-span torsion-box bolts |
| `06_Full_Door_3mm_ClearPC_Qty1_210x318.dxf` | 1 | 3.0 mm Clear Polycarbonate | 210.0 × 318.0 | 0 | Zero holes, zero metal — frameless full clear door |
| `07_Top_DoublePane_InnerPC_1.5mm_Qty1_199x199.dxf` | 1 | 1.5 mm Clear Polycarbonate | 199.0 × 199.0 | 0 | *(Optional)* Tapes under Top Ring -> 5 mm dead-air roof window |
| *(Reuse Stock)* Tophat Top Acrylic Panel | 1 | Stock 3.0 mm Acrylic | 212.0 × 212.0 | 0 | Clamped on top of Top Ring + 2 mm compressed EPDM gasket |

---

## 2. Printed Hardware (`printed-hardware/stl/` & `step/`)
All files are **pre-oriented for zero-support FDM printing** in ABS/ASA (`0.2 mm` layers, `4` perimeters, `40%` infill). `[a]_` denotes Accent color.

| File | Qty | Color | Role |
| :--- | :---: | :--- | :--- |
| `Top_Panel_Clip_OEM_x4.stl` | 4 | Primary | OEM Voron 0.2 triangular corner clip (`6.45 mm` total, extended `+2.0 mm` for EPDM) |
| `Hinge_Frame_Bottom_x1.stl` | 1 | Primary | Bottom-Right bezel hinge mount (bolts flush at `Z = 72.0`) |
| `Hinge_Frame_Top_x1.stl` | 1 | Primary | Top-Right bezel hinge mount (bolts flush at `Z = 354.8`) |
| `[a]_Hinge_Door_Bottom_x1.stl` | 1 | Accent | OEM `4.8 mm` bottom-right door hinge with **integrated bottom door support cradle** |
| `[a]_Hinge_Door_Top_x1.stl` | 1 | Accent | OEM `4.8 mm` top-right door hinge with top corner capture |
| `MagCatch_Frame_Bottom_x1.stl` | 1 | Primary | Bottom-Left bezel magnetic catch (`2× Ø6×3 mm` magnets, bolts at `Z = 72.0`) |
| `MagCatch_Frame_Top_x1.stl` | 1 | Primary | Top-Left bezel magnetic catch (`2× Ø6×3 mm` magnets, bolts at `Z = 354.8`) |
| `[a]_MagCatch_Door_Bottom_x1.stl` | 1 | Accent | OEM `4.8 mm` bottom-left door corner cradle (`2× Ø6×2 mm` magnets) |
| `[a]_MagCatch_Door_Top_x1.stl` | 1 | Accent | OEM `4.8 mm` top-left door corner cap (`2× Ø6×2 mm` magnets) |
| `[a]_Door_Handle_OEM_x1.stl` | 1 | Accent | Genuine stock Voron 0.2 truss door handle (VHB-mounted on left door edge) |
| `SOLID017_Front_Cleat_x2.stl` | 2 | Primary | Front T-beam cleats joining `SOLID017` to the rear `1515` gantry deck rail |
| `SOLID017_Rear_Gusset_Cleat_x2.stl` | 2 | Primary | Rear 45° triangular L-gussets joining `SOLID017` to the Upper Rear Wall |
| `[a]_SOLID017_Split_Grommet_x1.stl` | 1 | TPU / Accent | Split umbilical/PTFE pass-through grommet (`0.6 mm` rear split slit) |

---

## 3. Exact 6 mm Thermal Foam, 2 mm CLD & NEMA 14 Thermal Pad Cut Schedule
*(Recessed inside `1515` extrusion bays — zero belt/rail/bed collision!)*

| Part | Material | Qty | Exact Cut Size (mm) | Placement & Critical Clearance Notes |
| :--- | :--- | :---: | :--- | :--- |
| **Lower Side CLD** | 2.0 mm Butyl + Al Foil | 2 | `130 × 136 mm` | Center of hot-chamber lower side bay (`Y = -85..+45, Z = 81..217`) |
| **Lower Side Foam** | 6.0 mm Closed-Cell EPDM | 2 | `156 × 166 mm` | Over CLD (`Y = -98..+58, Z = 66..232`); **stops 2 mm before Mid Panel** so rear electronics stay cool |
| **Tophat Side Foam** | 6.0 mm Closed-Cell EPDM | 2 | `196 × 62 mm` | Tophat side bays (`Y = -98..+98, Z = 299..361`); **keep `Z = 249..282` belt zone bare** |
| **Tophat Rear CLD** | 2.0 mm Butyl + Al Foil | 1 | `150 × 50 mm` | Rear tophat bay (`X = -75..+75, Z = 305..355`) |
| **Tophat Rear Foam** | 6.0 mm Closed-Cell EPDM | 1 | `196 × 62 mm` | Rear tophat bay (`X = -98..+98, Z = 299..361`); **keep `Z = 249..297` GT2 belt zone bare** |
| **NEMA 14 Thermal Pads** | 2.5 mm Soft Silicone (≥6 W/m·K) | 2 | `35 × 32 mm` | Behind A & B NEMA 14 bodies (`X = ±65..±100, Z = 216..248`, 10 mm below A-belt) |

---

## 4. Fasteners, Magnets, Gaskets & Sealing Hardware

| Item | Spec | Qty (Buy) | Where Used |
| :--- | :--- | :---: | :--- |
| **M3×8 BHCS** | ISO 7380 | 57 (65) | Sides (`40`), Upper Rear (`11`), `SOLID017` cleats & grommet (`6`) |
| **M3×8 FHCS (90° CSK)** | DIN 7991 | 18 (25) | Front Bezel (`14`: `4` corners behind hinges/catches, `4` mid/bridge, `6` top/bot) + Top Ring mid-spans (`4`) |
| **M3×12 BHCS** | ISO 7380 | 8 (12) | `4×` OEM Top Panel Clips (`2` per corner) |
| **M3×25 SHCS / Dowel Pin** | DIN 912 (Stainless) | 2 (4) | Hinge pivot pins (`1` bottom, `1` top) |
| **M3 Heat-Set Inserts** | Voron spec (`M3×5×4`) | 6 (10) | `SOLID017` Front Cleats (`2`) + Rear Gusset Cleats (`4`) |
| **Neodymium Magnets (`6×3 mm`)** | N52, Ø6 × 3 mm | 4 (6) | `MagCatch_Frame_Bottom` (`2`) & `MagCatch_Frame_Top` (`2`) |
| **Neodymium Magnets (`6×2 mm`)** | N52, Ø6 × 2 mm | 4 (6) | `[a]_MagCatch_Door_Bottom` (`2`) & `[a]_MagCatch_Door_Top` (`2`) |
| **M3 Steel Nut Bars / Nuts** | 1515 extrusion slot | ~79 holes | Slip-critical structural panel clamping |
| **3M VHB Clear Tape** | 4910 / 5952, 10–12 mm | ~0.5 m | Door hinge leaves, magnetic door corners & OEM door handle |
| **Closed-Cell EPDM Gasket** | 6 mm × 3 mm | 2.5 m | Continuous 360° Front Bezel & Top Ring perimeter seals |
| **Corner Lap Seal** | 1 mm EPDM strip / RTV | 1.5 m | Seals 3 mm Front/Rear/Top corner overlaps |
| **Silicone Plugs** | Ø6.5 mm (200 °C) | 2 | Airtight plugs for `2×` Tulip front tensioner access holes |
