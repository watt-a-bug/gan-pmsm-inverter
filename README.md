# GaN PMSM Inverter

**Current hardware revision: Iteration 2 Thermal (December 2, 2026).** This four-layer, 109 × 129 mm KiCad board is a three-phase gallium nitride (GaN) inverter prototype for a permanent-magnet synchronous motor (PMSM). It uses three Infineon IGI60L1111B1M half-bridges and provides isolated PWM and control signals, phase-current sensing, and an encoder interface for the external controller.

## PCB renders

### Top side

![Top-side KiCad render showing the three GaN phases, DC input, motor terminals, and controller connectors](docs/pcb-top.png)

### Bottom side

![Bottom-side KiCad render showing back-side copper and routing on the Iteration 2 Thermal board](docs/pcb-bottom.png)

Iteration 2 Thermal restores copper lands beneath all three GaN devices and adds thermal vias and back-side copper spreaders.

## Open in KiCad

Open [`gan_pmsm_drive_team_prototype_jumpers.kicad_pro`](gan_pmsm_drive_team_prototype_jumpers.kicad_pro) in KiCad 10. The [PCB layout](gan_pmsm_drive_team_prototype_jumpers.kicad_pcb), [schematic](gan_pmsm_drive_team_prototype_jumpers.kicad_sch), [custom design rules](gan_pmsm_drive_team_prototype_jumpers.kicad_dru), and project-local symbol and footprint libraries are included.

## Verification status

KiCad checks on the published revision reported zero PCB design-rule violations, zero unconnected items, zero schematic-to-PCB mismatches, and zero schematic electrical-rule violations under the saved project settings. Hardware validation is outside the scope of these CAD checks.
