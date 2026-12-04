# Antigravity Baseline Engineering Report

**Project:** 750 W Three-Phase GaN PMSM Inverter (325 V Nominal DC Bus, TI LAUNCHXL-F28379D)
**Date:** 2026-12-04
**KiCad Version:** 10.0.4 (IPC backend enabled and verified)
**Status:** Read-Only Baseline Audit (No project files modified)

---

## 1. Project Identification & Backup
- **Active Project Identified:** `fyp1_updated_layout/`
  - [fyp1_updated_layout.kicad_pro](../fyp1_updated_layout.kicad_pro) (`2026-10-16 23:02:35`)
  - [fyp1_updated_layout.kicad_pcb](../fyp1_updated_layout.kicad_pcb) (`2026-10-16 23:02:35`)
  - [fyp1_updated_layout.kicad_sch](../fyp1_updated_layout.kicad_sch) (`2026-10-15 19:27:37`)
  - [fyp1_updated_layout.net](../fyp1_updated_layout.net) (`2026-10-15 19:27:47`)
  - [drc-report.txt](../drc-report.txt) (`2026-10-16 23:02:39`)
- **Relation to Other Workspace Copies:**
  - `2026-10-15\i\work\fyp1_redesign_v1\` shares the exact same schematic SHA256 (`96E3A583619744325EAB3D698E05B346F7C38A18C233FD54C022AC2B932EE095`), but has an older Oct 15 placement (`dc+1`/`dc-1` on the left edge, `C1..C3` further left, swapped low/high gate-drive rows) plus an experimental `fyp1-before-local-routes.kicad_pcb` (101 tracks).
  - `2026-10-16\fyp1_updated_layout\` is the latest clean layout revision (updated Oct 16 placement, 0 copper traces).
- **Complete Backup Created:** `fyp1_updated_layout_backup_2026-12-04/` (exact copy of all 6 files in `fyp1_updated_layout` taken prior to adding `AI_Communication/`).

---

## 2. Schematic & PCB Architecture Summary
- **Schematic:** Single root sheet (`fyp1_updated_layout.kicad_sch`), 243 wires, 51 junctions, 9 no-connect flags, 36 local labels, 0 global labels.
  - Title text on sheet: *"Design and Implementation of a Load-Adaptive and Efficiency-Optimized FCS-MPC for a GaN-Based PMSM Drive"*.
  - 34 schematic components: 3 GaN half-bridge ICs (`U1`, `U2`, `U3`), 12 gate-drive resistors (`R1..R8`, `R13..R16`), 10 capacitors (`C1..C8`, `C11`, `C12` — note `C9`, `C10` and `R9..R12` are skipped in numbering), 2 BoosterPack 2x10 connectors (`J3-J1`, `J2-J4`), 4 power/phase connectors (`dc+1`, `dc-1`, `AC_out1`, `VDD1`), and 4 power symbols (`#PWR0101` `+3V3`, `#PWR0102` `GND`, `#PWR0103` `GND`, `#PWR0104` `+5V`).
- **PCB Physical Geometry:**
  - Board outline (`Edge.Cuts` Rect): `(100.0, 68.0)` to `(150.8, 160.0)` mm = **50.80 mm × 92.00 mm** (2.00" wide TI BoosterPack width, extended height).
  - Stackup: **4 copper layers** (`F.Cu`, `In1.Cu`, `In2.Cu`, `B.Cu`, each `0.035 mm` / 1 oz), FR4 (`0.10 mm` prepreg / `1.24 mm` core / `0.10 mm` prepreg), total thickness `1.60 mm`.
  - Routing state: **0 tracks, 0 vias, 0 copper zones** (completely unrouted).
  - Footprints placed: **32** (31 electrical + `G1` `LaunchPad-Logo`, `0` schematic parity errors).
  - Placement organization:
    - Top area (`y ~ 74.6..97.5 mm`): BoosterPack headers `J3-J1` (`x=102.54/105.08`) and `J2-J4` (`x=145.72/148.26`), `43.18 mm` pin-1 pitch; `C4` at `(111.3175, 86.5)`; `VDD1` at `(102.5, 104.5)`.
    - Middle row (`y ~ 125.6..126.0 mm`): Three GaN half-bridges `U1` (`x=110.6753`), `U2` (`x=125.9501`), `U3` (`x=139.9001`), rotated `-90°`. Low-side gate-drive passives (`R1, R2, C5`; `R5, R7, C7`; `R13, R15, C11`) placed above (`y=118.9..120.9`); high-side gate-drive passives (`R3, R4, C6`; `R6, R8, C8`; `R14, R16, C12`) placed below (`y=130.0..132.0`); bootstrap caps `C3, C2, C1` placed at right of each IC (`y=127.6..128.35`).
    - Bottom edge (`y=151.5..155.0 mm`): `dc-1` (`104.5, 155.0`), `dc+1` (`113.0, 155.0`), `AC_out1` (`124.5, 151.5`, 10 mm pitch).

---

## 3. Critical Design Issues, Missing Components & Incomplete Connections

### A. Critical Electrical & Safety Defects (Must Fix Before Routing)
1. **Disconnected Ground / Reference Domains (`GND` vs `COM` vs `SL`):**
   - `GND` is connected **only** to `J2-J4.2` and `J3-J1.4` (`#PWR0102`, `#PWR0103`).
   - `Net-(U1-COM)` is connected **only** to `U1.27`, `U2.27`, `U3.27` (`COM`) and `VDD1.1`.
   - `Net-(U1-SL1)` is connected **only** to `dc-1.1`, `C4.2`, and `U1/U2/U3` pins `1..7` (`SL1..SL7`).
   - **Impact:** The 12 V gate-driver return (`COM`), the DC-bus negative / low-side source (`SL`), and the LaunchPad controller ground (`GND`) are completely isolated from each other in the schematic, yet LaunchPad PWM signals (`D35/TC..*D40`) drive `U1..U3` `INH/INL` directly with no return path and no galvanic isolation!
2. **Part Number / Footprint 3-Way Mismatch on `U1`, `U2`, `U3`:**
   - Schematic `lib_id`: `IGI60L1414B1M:IGI60L1414B1M`
   - Component `Value`: `IGI60L1111B1M u` / `v` / `w`
   - PCB `Footprint`: `IGI60_GaN:IFX-SMD-IGI60L5050A1M-V`
   - **Impact:** Three distinct Infineon part/package identifiers exist in the same design. Must be reconciled against the actual BOM device and datasheet.
3. **DC-Bus Bulk Capacitor `C4` is an `0402` Placeholder:**
   - `C4` (`C_Polarized`) sits across `Net-(U1-DH1)` (`+325 V`) and `Net-(U1-SL1)` (`dc-`), using footprint `C_0402_1005Metric_Pad0.74x0.62mm_HandSolder` placed near the LaunchPad headers at `(111.3175, 86.5)` instead of near the GaN bridges.
   - An `0402` capacitor cannot safely hold `325 V DC` (plus switching transients) nor provide the bulk energy storage and low-inductance high-frequency DC-bus decoupling required for a 750 W inverter.
4. **Custom Footprint Copper Polygons Causing 30 Shorting Errors (`U1..U3`):**
   - `IGI60_GaN:IFX-SMD-IGI60L5050A1M-V` contains 3 un-netted `PCB_SHAPE` polygons on `F.Cu` (`<no net>`) bridging `SL` (`1..7`), `DH` (`13..15`), and `SW` (`16..19, 22`). KiCad DRC flags **30 `shorting_items`** errors and **15 `0.0000 mm` `clearance`** errors against these polygons.
5. **High-Voltage Clearance Violations & Inadequate Rules:**
   - All 76 nets are assigned to netclass `Default` (`clearance = 0.254 mm`). `POWER_AC` netclass exists in `.kicad_pro` (`clearance = 0.5 mm`, `track_width = 2.5 mm`) with **zero nets assigned** and an invalid via definition (`via_drill = 1.6 mm > via_diameter = 1.2 mm`).
   - Observed copper pad-to-pad gaps on `U1..U3` (`IFX-SMD-IGI60L5050A1M-V`): `SL1–COM27 = 0.250 mm`, `SL7–GL8 = 0.250 mm`, `NC3(12)–DH1(13) = 0.350 mm`, `DH3(15)–SW1(16) = 2.200 mm`, `SW4(19)–GH(20) = 0.250 mm`, `SW5(22)–VB(23) = 0.350 mm`, `VB(23)–VDD(24) = 2.950 mm`.
   - `dc+1` to `dc-1` pad-to-pad gap is `5.5 mm`; `AC_out1` pad-to-pad gap is `6.7 mm`; `U2` to `U3` bounding-box X gap is `2.901 mm` (vs `4.226 mm` for `U1` to `U2`).
   - Note: `0.254 mm` is far below standard PCB creepage/clearance for a 325 V DC bus (`IPC-2221` / `IEC 62477-1`).

### B. Missing Components & Incomplete Subcircuits
1. **No Phase Current Sensing:** Zero shunts (`SL` pins go straight to `dc-1` with no sense resistors), zero current-sense amplifiers or isolated current sensors, and zero connections to LaunchPad ADC pins (`D2/ADC`, `D6/ADC`, `D23..D28/ADC`). FCS-MPC requires phase current feedback.
2. **No DC-Bus Voltage or Temperature Sensing:** Zero resistive divider/isolated voltage sense for the 325 V bus; zero NTC/temperature feedback.
3. **No `VDD` Local Decoupling (`CVDD`):** `U1.24`, `U2.24`, `U3.24` (`VDD`) connect directly to `VDD1.2` with zero local bypass capacitors at the ICs (`VDD`–`COM`).
4. **No External Bootstrap Diodes / Series Resistors:** Only `C1`, `C2`, `C3` (`0402`, unspecified value/voltage) are placed between `VB` and `SW`. Confirm from the selected GaN IC datasheet whether an external high-voltage fast-recovery bootstrap diode (and resistor) is required or integrated.
5. **All Passive Values Unspecified:** `R1..R8, R13..R16` all have Value `'R'`; `C1..C3, C5..C8, C11..C12` all have Value `'C'`; `C4` has Value `'C_Polarized'`. No MPNs, tolerances, voltage ratings, or power ratings exist anywhere in the schematic.
6. **Unsuitable Passive Packages:**
   - Gate-drive resistors `R1..R8, R13..R16` use `R_0201_0603Metric` (`0.180 mm` pad-to-pad gap → fails `0.254 mm` DRC clearance on every resistor, very low pulse power rating, difficult assembly).
   - Bootstrap capacitors `C1..C3` use `C_0402_1005Metric` (typically limited voltage/capacitance stability under DC bias).
7. **Unused / Unverified Controller Pins & Missing Aux Power/Protection:**
   - 30 of 40 BoosterPack pins (`D2..D34`, `*D19`) have local labels attached to single pins with no destinations (causing 30 `isolated_pin_label` warnings).
   - `+3V3` (`J3-J1.1`) and `+5V` (`J3-J1.2`) have no decoupling or regulator/protection; `PWR_FLAG` is missing on `VDD`, `VB`, `GND`, `+3V3`, `+5V`.
   - No TVS/snubber, pre-charge, bleeder resistor, fuse, or fault/enable logic (`nFAULT`, gate enable pull-downs) is present.
   - `VDD1` (`PinHeader_1x02`) has no polarity key, no voltage label (nominal 12 V?), and no reverse-polarity protection.

---

## 4. Current ERC & DRC Results

### ERC Results (`fyp1_updated_layout.kicad_sch`)
Two references confirm identical circuit errors (schematic SHA256 is identical to `fyp1_redesign_v1`):
- **Host KiCad ERC (`erc-report.txt` in `fyp1_redesign_v1`, with global libraries):** **55 messages — 19 Errors, 36 Warnings**
  - `pin_to_pin` (**12 errors**): On each of `U1`, `U2`, `U3`, pins `16..19` and `22` (`SW1..SW5`) are typed `Output` in `IGI60L1414B1M` and tied together (`4 output-to-output pairs × 3 ICs = 12`).
  - `power_pin_not_driven` (**7 errors**): `U1.24 [VDD]` (also covers `U2/U3.24` on same net), `U1.23 [VB]`, `U2.23 [VB]`, `U3.23 [VB]`, `#PWR0102 [GND]`, `#PWR0101 [+3V3]`, `#PWR0104 [+5V]`.
  - `isolated_pin_label` (**30 warnings**): Unused BoosterPack net labels (`D2..D34`, `*D19`).
  - `lib_symbol_mismatch` (**6 warnings**): `VDD1`, `AC_out1`, `#PWR0101`, `#PWR0102`, `#PWR0103`, `#PWR0104`.
- **Sandboxed `kicad-cli sch erc --severity-all` (run 2026-12-04):** **115 violations — 19 Errors (identical), 96 Warnings** (the extra 60 warnings are `lib_symbol_issues` / `footprint_link_issues` caused only by sandbox access denial to `AppData\Roaming\kicad\10.0\` library tables).

### DRC Results (`fyp1_updated_layout.kicad_pcb`)
- **Host KiCad DRC (`drc-report.txt`, `2026-10-16T23:02:39`):** **177 violations + 96 unconnected pads, 0 Footprint errors**
- **Sandboxed `kicad-cli pcb drc --schematic-parity --severity-all` (run 2026-12-04):** **201 violations, 96 unconnected items, 0 schematic parity issues** (exact match on all geometric/copper rules; +24 difference is purely `31 lib_footprint_issues` vs `7 lib_footprint_mismatch` due to sandboxed library table access):
  - `unconnected_items`: **96** (0 tracks routed)
  - `clearance`: **69 errors** (`0.254 mm` `Default` rule violated by: `48` on `<no net>` `U1..U3` `F.Cu` polygons (`0.0000–0.2514 mm`), `12` on `0201` resistors `R1..R16` (`0.1800 mm`), `9` on `U1..U3` tight pin pitches (`0.2500 mm`))
  - `shorting_items`: **30 errors** (`U1..U3` `<no net>` `F.Cu` polygons overlapping `SL1..7` and `DH1..3` pads)
  - `silk_over_copper`: **29 errors** (silkscreen clipped by solder mask on `U1..U3`, `R2`, `R3`, `R15`, `C1`, `C11`, `C12`, etc.)
  - `silk_overlap`: **18 errors** (silkscreen collisions around `U1..U3` value/silk and surrounding passives)
  - `text_height`: **18 warnings** (`0.7000 mm` reference text height vs `0.8000 mm` board minimum)
  - `courtyards_overlap`: **6 errors** (`R2/U1`, `R3/U1`, `R6/U2`, `R7/U2`, `R14/U3`, `R15/U3`)
  - `lib_footprint_mismatch` (host): **7 warnings** (`lib_footprint_issues`: 31 in sandbox)
  - `schematic_parity`: **0 issues**

---

## 5. KiCad 10.0.4 IPC Status & Limitations
- **MCP IPC Configuration:** `api.enable_server` enabled (`true`) in `kicad_common.json`; `KiCAD-MCP-Server` connects via `kipy` (Windows named pipes) with `backend: "ipc"`, `realtime_sync: true`.
- **Known Limitations Documented in Server (`IPC_BACKEND_STATUS.md` & `ipc_backend.py`):**
  1. **Unsafe Footprint Operations (`kicad#25859`, `kicad#26112`):** Calling `move_component`, `rotate_component`, `set_footprint_type`, or `add_component_3d_model` via IPC invokes KiCad `UpdateItems`, which drops `(units ...)` pad-to-unit maps (until KiCad 10.0.8), pad fabrication properties (e.g., heatsink pads), and turns `'default'` graphic strokes into `'solid'`. **Mitigation:** Do not use these IPC commands on live boards; perform footprint moves/rotations/edits in SWIG/file mode with the board closed in KiCad UI.
  2. **Session Pinning (`#223`):** `open_project` pins to `ipc` only if KiCad GUI already has the exact `.kicad_pcb` open; otherwise it pins to `swig` and will not upgrade mid-session.
  3. **Schematic Ops:** All schematic editing tools operate on `.kicad_sch` files on disk (not live over IPC); keep the schematic closed in KiCad while editing schematics via MCP.
  4. **Hybrid Commands:** `delete_trace` falls back to SWIG; `place_component` uses SWIG for library load + IPC for placement; board edits without an IPC handler are blocked while IPC owns the live board.
