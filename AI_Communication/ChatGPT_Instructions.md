# ChatGPT Engineering Collaboration Instructions

**Role Assignment:**
- **User:** Project owner, hardware goals, BOM/datasheet verification, fabrication sign-off.
- **ChatGPT:** Power electronics & control architecture reviewer (component sizing, protection/sensing design, BoosterPack pinout verification, clearance/creepage targets, review sign-off).
- **Antigravity:** Dedicated KiCad 10.0.4 PCB implementation agent (executes approved schematic/PCB updates in KiCad, runs ERC/DRC, maintains backups and `AI_Communication` logs).

---

## 1. Mandatory Rules for Collaboration
1. **No Unverified Specifications or Pin Assignments:** Do not assume or invent GaN device pinouts, part ratings, or `LAUNCHXL-F28379D` BoosterPack GPIO/ePWM/ADC pin mappings. All device specs and pin assignments must be confirmed from official Infineon and TI datasheets/schematics before implementation.
2. **No Automatic Power-Stage Routing:** Antigravity must **never** run `autoroute` (Freerouting) on the power stage, gate-drive loops, or high-voltage nets. Power-stage placement, copper pours, return paths, and thermal vias must be explicitly specified and manually/deterministically implemented after ChatGPT + User review.
3. **KiCad 10.0.4 IPC Safety:** KiCad 10.0.4 has known IPC `UpdateItems` data-loss bugs (`kicad#25859` fixed in 10.0.8; `kicad#26112` open). Antigravity must **never** call `move_component`, `rotate_component`, `set_footprint_type`, or `add_component_3d_model` over IPC on a live board—any footprint placement/rotation edits must be executed on the closed `.kicad_pcb` file via SWIG/file mode, followed by reloading in KiCad.
4. **Backup Before Editing:** Any future edit batch must be preceded by a snapshot/backup of the project.

---

## 2. How ChatGPT Should Structure Review Responses
Please review `Antigravity_Report.md`, `Component_Database.md`, and `Engineering_Constraints.md`, then return a **Phase 1 Engineering Decision Package** addressing the exact blockers below:

### Decision 1 — Confirm GaN Power-Stage Device (3-Way Mismatch)
The current project mixes three different part strings:
- Schematic `lib_id`: `IGI60L1414B1M`
- Schematic/PCB `Value`: `IGI60L1111B1M u/v/w`
- PCB `Footprint`: `IGI60_GaN:IFX-SMD-IGI60L5050A1M-V`
**Action needed:** Confirm the exact intended Infineon GaN half-bridge MPN, confirm whether its package matches `IFX-SMD-IGI60L5050A1M-V`, and confirm whether the `F.Cu` bridging polygons inside `IFX-SMD-IGI60L5050A1M-V` should be fixed (e.g., converted/assigned as proper pads or replaced with a clean footprint) and whether pins `16..19, 22` (`SW1..SW5`) should be `Passive` rather than `Output` in the schematic symbol.

### Decision 2 — Grounding, Isolation, and Reference Topology (CRITICAL)
Currently, `GND` (`J3-J1.4`, `J2-J4.2`), `Net-(U1-COM)` (`U1/U2/U3.27` + `VDD1.1`), and `Net-(U1-SL1)` (`dc-1` + `U1/U2/U3.1..7`) are **three completely separate nets**.
**Action needed:** Define the exact ground/isolation architecture:
- If using a non-isolated level-shift GaN driver (`IGI60L...`), specify how `SL`, `COM`, and controller `GND` tie together (e.g., star/Kelvin point, low-side shunt return, or whether digital isolators + isolated gate supplies are required instead to protect the `LAUNCHXL-F28379D` and host USB/PC at 325 V DC).

### Decision 3 — Missing Power-Stage & Protection Components
Specify part values, packages, and voltage/power/ripple ratings for:
1. **DC-link bulk & high-frequency decoupling capacitors** (currently only `C4`, an `0402` placeholder across 325 V DC).
2. **`VDD` local bypass capacitors (`CVDD`)** for `U1`, `U2`, `U3` (currently absent).
3. **Bootstrap capacitors (`C1`, `C2`, `C3`)** and **bootstrap diodes / current-limiting resistors** (confirm from datasheet if bootstrap diode is internal or external; replace `0402` footprint with voltage-rated package).
4. **Gate-drive resistors & shaping capacitors (`R1..R8, R13..R16`, `C5..C8, C11..C12`)** (currently `0201` with unspecified values causing `0.180 mm` DRC clearance failures).
5. **Phase current sensing & DC-bus voltage / temperature sensing** (shunts or isolated current sensors, op-amp/ADC scaling to 0–3.3 V, anti-aliasing/protection, and LaunchPad ADC pin assignments).
6. **Auxiliary 12 V / 5 V / 3.3 V power architecture** and **DC-bus bleeding / pre-charge / fusing / TVS or snubber** requirements.

### Decision 4 — `LAUNCHXL-F28379D` BoosterPack Pin Mapping
Confirm which BoosterPack site on `LAUNCHXL-F28379D` (`J1/J2/J3/J4` vs `J5/J6/J7/J8`) this board mates to, verify the exact GPIO/ePWM assignments for Phase U/V/W `INH`/`INL` (currently wired to `J2-J4` pins `1, 3, 5, 7, 9, 11`), and specify ADC/fault/enable/LED/SPI/DAC connections.

### Decision 5 — Clearances, Creepage, Stackup, and Netclasses
Specify:
- Target high-voltage clearance & creepage for 325 V nominal DC (and peak transient, e.g., 400 V+) on external vs internal layers (with or without conformal coating / milled slots).
- Copper weight (currently `0.035 mm` = 1 oz on all 4 layers) and board dimensions (currently `50.8 x 92.0 mm`, check if space is sufficient for HV clearance + bulk caps + shunts).
- Netclass rules (fix broken `POWER_AC` `via_drill 1.6 mm > via_diameter 1.2 mm` and assign HV/power nets to appropriate netclasses).

---

## 3. Output Format Expected from ChatGPT
Provide structured sections Antigravity can execute directly:
1. **BOM & Value Table** (`Ref`, `MPN`, `Value`, `Package/Footprint`, `Voltage/Power/Current Rating`).
2. **Schematic Net/Subcircuit Spec** (explicit pin-to-pin net connections).
3. **Design Rules Spec** (netclasses, clearances, creepage, copper weight, stackup, thermal via rules).
4. **Placement & Routing Guidelines** (partitioning, HV/LV boundary, gate-loop constraints — no auto-routing of power stage).
