# GaN PMSM Inverter

## Current KiCad 10 projects · 16 December 2026

**Engineering prototypes · fabrication and energization on hold.** Download the full project folder with its libraries. Open the .kicad_pro file in KiCad. Each revision has its own project tree.

| Revision | Open in KiCad | Review |
|---|---|---|
| 8B · PWM conflict logic and revised motor copper | [Project](Iteration_8B/Iteration_8.kicad_pro) · [PCB](Iteration_8B/Iteration_8.kicad_pcb) | [16-item status](Iteration_8B/README.md) · [Report](Iteration_8B/Engineering-review.pdf) · [India BOM](Iteration_8B/Review/India-BOM.md) |
| 6 · external DC fuse requirement | [Project](Iteration_6/Iteration_6.kicad_pro) · [PCB](Iteration_6/Iteration_6.kicad_pcb) | [Power sheet](Iteration_6/01_Power_Supplies.kicad_sch) · [Schematic PDF](Iteration_6/External_protection/Iteration_6-schematic.pdf) · [Project ZIP](Iteration_6-External-Protection-HOLD.zip) |
| 7 · revised U22 and four M3 mounting holes | [Project](Iteration_7/Iteration_7.kicad_pro) · [PCB](Iteration_7/Iteration_7.kicad_pcb) | [Report](Iteration_7/Report.md) · [Schematic PDF](Iteration_7/Schematic.pdf) · [Project ZIP](Iteration_7/Iteration_7-Project.zip) |

Iteration 6 calls for an **external** fuse at J20. See [panel parts and open checks](Iteration_6/External_protection/README.md). The fuse marking was added to Iteration 6 only. Do not use Iteration 7 manufacturing files for Iteration 6. Reports and archives are dated snapshots. Recheck against the latest KiCad source before release.

![Iteration 6 J20](Iteration_6/External_protection/J20.png)

## Historical design · Iteration 2

**Iteration 2 Thermal (December 2, 2026).** This four-layer, 109 × 129 mm KiCad board is a three-phase gallium nitride (GaN) inverter prototype for a permanent-magnet synchronous motor (PMSM). It uses three Infineon IGI60L1111B1M half-bridges and provides isolated PWM and control signals, phase-current sensing, and an encoder interface for the external controller.

## PCB renders

### Top side

![Top-side KiCad render showing the three GaN phases, DC input, motor terminals, and controller connectors](docs/pcb-top.png)

### Bottom side

![Bottom-side KiCad render showing back-side copper and routing on the Iteration 2 Thermal board](docs/pcb-bottom.png)

Iteration 2 Thermal restores copper lands beneath all three GaN devices and adds thermal vias and back-side copper spreaders.

## Open in KiCad

Open [`Iteration_2.kicad_pro`](Iteration_2.kicad_pro) in KiCad 10. The [PCB layout](Iteration_2.kicad_pcb), [schematic](Iteration_2.kicad_sch), [custom design rules](Iteration_2.kicad_dru), and project-local symbol and footprint libraries are included.

## Verification status

KiCad checks on the published revision reported zero PCB design-rule violations, zero unconnected items, zero schematic-to-PCB mismatches, and zero schematic electrical-rule violations under the saved project settings. Hardware validation is outside the scope of these CAD checks.

## 12 V auxiliary input isolation

U22 (RECOM REM2A-1212S) separates the external 12 V return (/AUX12_NEG) from the DC bus negative (/PWR_GND). The input return connects only to VDD1 pin 1 and U22 pin 1. U22 pin 10 provides the separate DC-bus-referenced return for the GaN drivers.

KiCad 10.0.4 reported zero ERC or DRC violations, unconnected items, or schematic-to-PCB mismatches with the saved 8 mm auxiliary barrier rule. A temporary 12 mm rule measured an 11.00 mm minimum board clearance and creepage among the checked copper pairs, between U22 pads 2 and 7. The saved rule remains 8 mm.

**320 V DC release status: pending.** RECOM specifies 250 VAC continuous working isolation and a 5 kVAC one-minute withstand test. The public datasheet does not establish the module's continuous DC working rating for the maximum voltage across this barrier. Before release, obtain RECOM's part-specific DC working-voltage and surge limits or qualify a replacement with explicit DC ratings. Confirm the maximum barrier voltage and required spacing for the grounding, environment, and impulse conditions of the drive. Hardware verification is pending.

[RECOM REM2A datasheet](https://recom-power.com/pdf/Medline_DC-DC/REM2A.pdf#page=5) · [IEC 61800-5-1 drive safety scope](https://webstore.iec.ch/en/publication/62103)

## Iteration 6 engineering prototype

[Open the complete KiCad project folder](Iteration_6) or read the [325 V simulation results and release hold](README-Iteration-6.md).

