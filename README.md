# GaN PMSM Inverter

KiCad hardware design for a three-phase gallium nitride (GaN) inverter for a permanent-magnet synchronous motor (PMSM). The schematic includes three half-bridge stages, DC input, U/V/W motor outputs, and headers intended for a TI LAUNCHXL-F28379D controller. The project targets 750 W and a nominal 325 V DC bus. Both are design targets pending hardware validation.

## PCB preview

![Oblique KiCad render showing the LaunchPad header footprints, three GaN stages, and input and output terminals](docs/pcb-oblique.png)

KiCad renders of the current 50.8 × 92.0 mm, four-layer board. The [top view](docs/pcb-top.png) makes the placement easier to inspect. Footprints without available 3D models appear as pads and outlines.

## Design status

**Placement and schematic draft. Routing and design verification are still open.** KiCad 10 checks on this snapshot found 177 PCB design-rule violations, 96 unconnected items, and 55 schematic ERC findings (19 errors and 36 warnings). The layout requires further engineering review before fabrication or power-up.

The GaN part references disagree across the schematic symbol, part value, and PCB footprint. The gate-driver and controller reference topology, DC-link components, current sensing, and protection remain open. See the [engineering baseline](AI_Communication/Antigravity_Report.md) and [design progress](AI_Communication/Design_Progress.md) for details.

## Open the project

Open [`fyp1_updated_layout.kicad_pro`](fyp1_updated_layout.kicad_pro) in KiCad 10. The [schematic](fyp1_updated_layout.kicad_sch) and [PCB](fyp1_updated_layout.kicad_pcb) contain embedded symbol and footprint data. The standalone custom Infineon libraries are absent from this snapshot and may be needed to update library-linked parts.

The [exported netlist](fyp1_updated_layout.net) and [saved DRC report](drc-report.txt) are historical snapshots. Use the KiCad source files to regenerate them after design changes.
