# Armored 0.2 — Laser-Cut Plates, Thermal Foam & Fastener BOM

> **Note:** Printed enclosure hardware (door hinges, latches, handle, top clips, and `SOLID017` cleats) has been intentionally removed for a ground-up redesign. Fastener counts below for hinge/latch/clip mounting will be updated once the redesigned printed hardware is finalized.

## 1. Laser-Cut Panels (`dxf/`)
All aluminum parts: **3.0 mm 6061-T6** (preferred) or **5052-H32**. All M3 holes Ø3.20 mm close-fit.

| File | Qty | Material | Size (mm) | Holes | Notes |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `01_Side_Panel_3mm_Al_Qty2_230x328.4.dxf` | 2 | 3.0 mm 6061-T6 Al | 230.0 × 328.4 | 16 ea | Lean layout: 3 bolts/vertical edge + 6-bolt gantry bridge |
| `02_Front_Bezel_3mm_Al_Qty1_236x328.4.dxf` | 1 | 3.0 mm 6061-T6 Al | 236.0 × 328.4 | 10 M3 + 2 Ø6.5 | **ONLY 4 CSK 90° holes** (2 top, 2 bot); 6 shared w/ hinges & latches |
| `03_UpperRear_Wall_3mm_Al_Qty1_236x162.6.dxf` | 1 | 3.0 mm 6061-T6 Al | 236.0 × 162.6 | 9 M3 | Laps 3 mm over sides; bare Al behind NEMA 14s acts as heatsink |
| `04_SOLID017_MotorBridge_3mm_Al_Qty1_124x37.dxf` | 1 | 3.0 mm 6061-T6 Al | 124.0 × 37.0 | 6 M3 | T-rib stiffener (+195% rear freq!) |
| `05_Top_ShearRing_3mm_Al_Qty1_236x236.dxf` | 1 | 3.0 mm 6061-T6 Al | 236.0 × 236.0 | 8 M3 | **ZERO CSK holes!** |
| `06_Full_Door_3mm_ClearPC_Qty1_210x318.dxf` | 1 | 3.0 mm Clear Polycarbonate | 210.0 × 318.0 | 0 | Zero holes, zero metal — frameless full clear door |
| `07_Top_DoublePane_InnerPC_1.5mm_Qty1_199x199.dxf` | 1 | 1.5 mm Clear Polycarbonate | 199.0 × 199.0 | 0 | *(Optional)* Tapes under Top Ring -> 5 mm dead-air roof window |
| *(Reuse Stock)* Tophat Top Acrylic Panel | 1 | Stock 3.0 mm Acrylic | 212.0 × 212.0 | 0 | Clamped on top of Top Ring + EPDM gasket |

---

## 2. Exact 6 mm Thermal Foam, 2 mm CLD & NEMA 14 Thermal Pad Cut Schedule
*(Recessed inside 1515 extrusion bays — zero belt/rail/bed collision!)*

| Part | Material | Qty | Exact Cut Size (mm) | Placement & Critical Clearance Notes |
| :--- | :--- | :---: | :--- | :--- |
| **Lower Side CLD** | 2.0 mm Butyl + Al Foil | 2 | `130 × 136 mm` | Center of hot-chamber lower side bay (`Y = -85..+45, Z = 81..217`) |
| **Lower Side Foam** | 6.0 mm Closed-Cell EPDM | 2 | `156 × 166 mm` | Over CLD (`Y = -98..+58, Z = 66..232`); **stops 2 mm before Mid Panel** so rear electronics stay cool! |
| **Tophat Side Foam** | 6.0 mm Closed-Cell EPDM | 2 | `196 × 62 mm` | Tophat side bays (`Y = -98..+98, Z = 299..361`); **DO NOT put foam in `Z = 249..282` belt zone!** |
| **Tophat Rear CLD** | 2.0 mm Butyl + Al Foil | 1 | `150 × 50 mm` | Rear tophat bay (`X = -75..+75, Z = 305..355`) |
| **Tophat Rear Foam** | 6.0 mm Closed-Cell EPDM | 1 | `196 × 62 mm` | Rear tophat bay (`X = -98..+98, Z = 299..361`); **DO NOT put foam behind `Z = 249..297` GT2 belt!** |
| **NEMA 14 Thermal Pads** | 2.5 mm Soft Silicone (≥6 W/m·K) | 2 | `35 × 32 mm` | Behind A & B NEMA 14 bodies (`X = ±65..±100, Z = 216..248`, 10 mm below A-belt!) |

---

## 3. Panel Fasteners, Gaskets & Sealing Hardware

| Item | Spec | Qty (Buy) | Where Used |
| :--- | :--- | :---: | :--- |
| **M3×8 BHCS** | ISO 7380 | 47 (55) | Sides (32), Upper Rear (9), SOLID017 & Rear Bridge (6) |
| **M3×8 FHCS (90° CSK)** | DIN 7991 | **4** (10) | **ONLY 4 countersunk holes total!** (2 top + 2 bottom on Front Bezel) |
| **M3×12 BHCS / SHCS** | ISO 7380 / DIN 912 | 11 (15) | Top panel clips (8) + Front Hinge Bases (3) *(subject to printed-hardware redesign)* |
| **M3 Steel Nut Bars** | 1515 slot | ~59 holes | High-preload slip-critical frame clamping |
| **3M VHB Clear Tape** | 4910 / 5952, 10–12 mm | ~0.5 m | Frameless PC door mounting |
| **Closed-Cell EPDM Gasket** | 6 mm × 3 mm | 2.5 m | Unbroken 360° Front Bezel & Top Ring gaskets |
| **Corner Lap Seal** | 1 mm EPDM strip / RTV | 1.5 m | Seals 3 mm Front/Rear/Top corner overlaps |
| **Silicone Plugs** | Ø6.5 mm (200 °C) | 2 | Airtight plugs for 2× Tulip front tensioner holes |
