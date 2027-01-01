# Armored 0.2

Laser-cut **3.0 mm 6061-T6 aluminum structural enclosure panels** and **6.0 mm interior thermal insulation layout** for a **Voron 0.2** with a **Tulip Gantry**.

Designed to turn the `1515` extrusion frame into a stiff, damped, airtight stressed-skin shear box for high-acceleration ABS/ASA printing — using a lean bolt layout, minimal countersinking, and a frameless full-height clear polycarbonate door.

> **Project Status (WIP):**
> - **Metal & Clear Polycarbonate Plates (`dxf/`):** Ready for laser cutting (`V4 Lean` layout, 6 mm EPDM foam & 2 mm CLD clearances verified).
> - **Printed Hardware (Hinges, Door Latches, Top Clips, `SOLID017` Cleats):** **Removed — scheduled for ground-up redesign.** This repo currently contains only the metal/polycarbonate plate files, parametric panel generator, and insulation/fastener BOM.

---

## Repository Contents

```text
armored-0.2/
├── README.md
├── docs/
│   ├── BOM.md                           # Laser-cut panel list, 6 mm foam + 2 mm CLD cut schedule, fastener BOM
│   └── images/
│       └── blueprint-overview.png       # Panel layout & thermal insulation overview
├── dxf/
│   ├── 01_Side_Panel_3mm_Al_Qty2_230x328.4.dxf
│   ├── 02_Front_Bezel_3mm_Al_Qty1_236x328.4.dxf
│   ├── 03_UpperRear_Wall_3mm_Al_Qty1_236x162.6.dxf
│   ├── 04_SOLID017_MotorBridge_3mm_Al_Qty1_124x37.dxf
│   ├── 05_Top_ShearRing_3mm_Al_Qty1_236x236.dxf
│   ├── 06_Full_Door_3mm_ClearPC_Qty1_210x318.dxf
│   └── 07_Top_DoublePane_InnerPC_1.5mm_Qty1_199x199.dxf
└── scripts/
    ├── generate_v02_tulip_panels.py     # Parametric DXF & enclosure geometry generator
    └── V02_Tulip_FreeCAD_Macro.FCMacro  # FreeCAD assembly import macro
```

---

## Key Engineering Features

- **Structural Shear Skin:** `3.0 mm` **6061-T6** (or 5052-H32) aluminum side panels, front bezel, upper rear wall, `SOLID017` T-rib motor bridge (`+195%` rear stiffness frequency), and top shear ring.
- **Lean Fastener Pattern:** 3 bolts per vertical side edge + 6-bolt gantry bridge spanning the Tulip rail zone, with **only 4 countersunk (`90°` CSK) holes total** across the entire enclosure (zero CSK on the top shear ring).
- **Front Tulip Access & Full Clear Door:** Front bezel retains access to the Tulip front belt tensioners (sealed with `2× Ø6.5 mm` silicone plugs) and pairs with a frameless `3.0 mm` clear polycarbonate full-height door (`210 × 318 mm`, zero metal in door) plus a continuous `360°` `6 × 3 mm` EPDM perimeter gasket.
- **Thermal Insulation + Resonance Damping:** Recessed `1515` bay layout engineered for `2.0 mm` butyl/aluminum CLD sheets + `6.0 mm` closed-cell EPDM thermal foam while staying completely clear of the `Z = 249–297 mm` GT2 belt zone and keeping the rear electronics bay isolated. Bare rear aluminum behind the A/B NEMA 14 motors acts as a passive heatsink via `2.5 mm` silicone thermal pads.

![Armored 0.2 Blueprint Overview](docs/images/blueprint-overview.png)

---

## Next Up (Redesign Queue)

- [ ] Ground-up redesign of printable **door hinges** (Voron-style, clean printability, zero slop)
- [ ] Ground-up redesign of **door latch / closure mechanism**
- [ ] Ground-up redesign of **top panel clips** (exact fit for top shear ring + acrylic/PC double-pane roof)
- [ ] Ground-up redesign of **`SOLID017` motor-bridge cleats & umbilical grommet**

See [docs/BOM.md](docs/BOM.md) for exact plate dimensions, foam/CLD cut sizes, and fastener specs.
