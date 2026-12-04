# Component Database & Netlist Inventory

**Source Files:**
- [fyp1_updated_layout.kicad_sch](../fyp1_updated_layout.kicad_sch)
- [fyp1_updated_layout.net](../fyp1_updated_layout.net)
- [fyp1_updated_layout.kicad_pcb](../fyp1_updated_layout.kicad_pcb)

> **Strict Accuracy Note:** No component values, ratings, part numbers, or pin assignments have been invented. Any field not present in the schematic/PCB/netlist is marked `UNSPECIFIED`.

---

## 1. Complete Component Inventory (31 Electrical + 1 Logo + 4 Power Symbols)

### Power Stage — GaN Half-Bridge ICs
| Ref | Schematic Value | Lib Symbol | PCB Footprint | Part Number / Ratings | Schematic Pin Connections | PCB Pos `(x, y)` mm / Rot | Missing Info / Issues |
|---|---|---|---|---|---|---|---|
| `U1` | `IGI60L1111B1M u` | `IGI60L1414B1M:IGI60L1414B1M` | `IGI60_GaN:IFX-SMD-IGI60L5050A1M-V` | **MISMATCH** (`1414B1M` vs `1111B1M` vs `5050A1M`); Datasheet: `None`; Ratings: `UNSPECIFIED` | `1..7 (SL1..7)`: `Net-(U1-SL1)`; `8 (GL)`: `Net-(U1-GL)`; `9,11,12 (NC1..3)`: NC; `10 (OUTL)`: `Net-(U1-OUTL)`; `13..15 (DH1..3)`: `Net-(U1-DH1)`; `16..19,22 (SW1..5)`: `Net-(AC_out1-u)`; `20 (GH)`: `Net-(U1-GH)`; `21 (OUTH)`: `Net-(U1-OUTH)`; `23 (VB)`: `Net-(U1-VB)`; `24 (VDD)`: `Net-(U1-VDD)`; `25 (INH)`: `/D36/TC`; `26 (INL)`: `/D35/TC`; `27 (COM)`: `Net-(U1-COM)` | `(110.6753, 125.625)`, `-90°`, `F.Cu`, 27 pads | 3-way MPN mismatch; 3 `<no net>` `F.Cu` polygons cause shorting DRC errors; `0.250 mm` pin clearance; `Output`-to-`Output` ERC errors on `SW1..5`; no `CVDD`; `COM` not tied to `GND`/`SL` |
| `U2` | `IGI60L1111B1M v` | `IGI60L1414B1M:IGI60L1414B1M` | `IGI60_GaN:IFX-SMD-IGI60L5050A1M-V` | **MISMATCH** (`1414B1M` vs `1111B1M` vs `5050A1M`); Datasheet: `None`; Ratings: `UNSPECIFIED` | `1..7 (SL1..7)`: `Net-(U1-SL1)`; `8 (GL)`: `Net-(U2-GL)`; `9,11,12 (NC1..3)`: NC; `10 (OUTL)`: `Net-(U2-OUTL)`; `13..15 (DH1..3)`: `Net-(U1-DH1)`; `16..19,22 (SW1..5)`: `Net-(AC_out1-v)`; `20 (GH)`: `Net-(U2-GH)`; `21 (OUTH)`: `Net-(U2-OUTH)`; `23 (VB)`: `Net-(U2-VB)`; `24 (VDD)`: `Net-(U1-VDD)`; `25 (INH)`: `/*D38`; `26 (INL)`: `/*D37`; `27 (COM)`: `Net-(U1-COM)` | `(125.9501, 125.975)`, `-90°`, `F.Cu`, 27 pads | Same footprint/symbol/grounding issues as `U1` |
| `U3` | `IGI60L1111B1M w` | `IGI60L1414B1M:IGI60L1414B1M` | `IGI60_GaN:IFX-SMD-IGI60L5050A1M-V` | **MISMATCH** (`1414B1M` vs `1111B1M` vs `5050A1M`); Datasheet: `None`; Ratings: `UNSPECIFIED` | `1..7 (SL1..7)`: `Net-(U1-SL1)`; `8 (GL)`: `Net-(U3-GL)`; `9,11,12 (NC1..3)`: NC; `10 (OUTL)`: `Net-(U3-OUTL)`; `13..15 (DH1..3)`: `Net-(U1-DH1)`; `16..19,22 (SW1..5)`: `Net-(AC_out1-w)`; `20 (GH)`: `Net-(U3-GH)`; `21 (OUTH)`: `Net-(U3-OUTH)`; `23 (VB)`: `Net-(U3-VB)`; `24 (VDD)`: `Net-(U1-VDD)`; `25 (INH)`: `/*D40`; `26 (INL)`: `/*D39`; `27 (COM)`: `Net-(U1-COM)` | `(139.9001, 125.725)`, `-90°`, `F.Cu`, 27 pads | Same footprint/symbol/grounding issues as `U1` |

### Gate-Drive Resistors (All `Resistor_SMD:R_0201_0603Metric`, 2 Cu pads + 2 F.Paste pads)
| Ref | Value | MPN / Rating | Connections | PCB Pos `(x, y)` mm / Rot | Missing Info / Issues |
|---|---|---|---|---|---|
| `R1` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U1-GL)`, `2`: `Net-(C5-Pad2)` | `(106.4, 118.9)`, `0°` | Value/power/MPN missing; `0201` (`0.180 mm` gap) DRC fail; Phase U low-side |
| `R2` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U1-GL)`, `2`: `Net-(U1-OUTL)` | `(106.4, 120.9)`, `0°` | Same + courtyard overlap with `U1` + silkscreen clipping/height |
| `R3` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U1-GH)`, `2`: `Net-(C6-Pad2)` | `(114.6, 130.0)`, `0°` | Same + courtyard overlap with `U1` + silkscreen clipping/overlap |
| `R4` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U1-GH)`, `2`: `Net-(U1-OUTH)` | `(114.6, 132.0)`, `0°` | Value/power/MPN missing; `0201` DRC clearance fail; Phase U high-side |
| `R5` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U2-GL)`, `2`: `Net-(C7-Pad2)` | `(122.5, 118.9)`, `0°` | Value/power/MPN missing; `0201` DRC clearance fail; Phase V low-side |
| `R6` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U2-GH)`, `2`: `Net-(C8-Pad2)` | `(129.9, 130.0)`, `0°` | Same + courtyard overlap with `U2` |
| `R7` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U2-GL)`, `2`: `Net-(U2-OUTL)` | `(122.5, 120.9)`, `0°` | Same + courtyard overlap with `U2` |
| `R8` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U2-GH)`, `2`: `Net-(U2-OUTH)` | `(129.9, 132.0)`, `0°` | Value/power/MPN missing; `0201` DRC clearance fail; Phase V high-side |
| `R13` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U3-GL)`, `2`: `Net-(C11-Pad2)` | `(136.4, 118.9)`, `0°` | Value/power/MPN missing; `0201` DRC clearance fail; Phase W low-side |
| `R14` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U3-GH)`, `2`: `Net-(C12-Pad2)` | `(143.8, 130.0)`, `0°` | Same + courtyard overlap with `U3` |
| `R15` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U3-GL)`, `2`: `Net-(U3-OUTL)` | `(136.4, 120.9)`, `0°` | Same + courtyard overlap with `U3` |
| `R16` | `R` (UNSPECIFIED) | `UNSPECIFIED` | `1`: `Net-(U3-GH)`, `2`: `Net-(U3-OUTH)` | `(143.8, 132.0)`, `0°` | Value/power/MPN missing; `0201` DRC clearance fail; Phase W high-side |

*(Note: Designators `R9..R12` do not exist in the project.)*

### Capacitors (All `Capacitor_SMD:C_0402_1005Metric_Pad0.74x0.62mm_HandSolder`)
| Ref | Value / Type | MPN / Voltage Rating | Connections | PCB Pos `(x, y)` mm / Rot | Missing Info / Issues |
|---|---|---|---|---|---|
| `C1` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(AC_out1-w)`, `2`: `Net-(U3-VB)` | `(145.3, 128.1)`, `90°` | Bootstrap cap (Phase W); value/voltage/dielectric missing; `0402` package |
| `C2` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(AC_out1-v)`, `2`: `Net-(U2-VB)` | `(131.4, 128.35)`, `90°` | Bootstrap cap (Phase V); value/voltage/dielectric missing; `0402` package |
| `C3` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(AC_out1-u)`, `2`: `Net-(U1-VB)` | `(116.0, 127.6)`, `90°` | Bootstrap cap (Phase U); value/voltage/dielectric missing; `0402` package |
| `C4` | `C_Polarized` | `UNSPECIFIED` | `1`: `Net-(U1-DH1)` (+DC), `2`: `Net-(U1-SL1)` (-DC) | `(111.3175, 86.5)`, `0°` | **CRITICAL:** Only DC-bus cap on 325 V bus; `0402` placeholder cannot withstand 325 V or 750 W ripple; placed far from `U1..U3` near LaunchPad headers |
| `C5` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(U1-OUTL)`, `2`: `Net-(C5-Pad2)` (`R1.2`) | `(108.0, 119.9)`, `0°` | Phase U low-side gate shaping cap; value/voltage missing |
| `C6` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(U1-OUTH)`, `2`: `Net-(C6-Pad2)` (`R3.2`) | `(116.2, 131.0)`, `0°` | Phase U high-side gate shaping cap; value/voltage missing |
| `C7` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(U2-OUTL)`, `2`: `Net-(C7-Pad2)` (`R5.2`) | `(124.1, 119.9)`, `0°` | Phase V low-side gate shaping cap; value/voltage missing |
| `C8` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(U2-OUTH)`, `2`: `Net-(C8-Pad2)` (`R6.2`) | `(131.5, 131.0)`, `0°` | Phase V high-side gate shaping cap; value/voltage missing |
| `C11` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(U3-OUTL)`, `2`: `Net-(C11-Pad2)` (`R13.2`) | `(138.0, 119.9)`, `0°` | Phase W low-side gate shaping cap; value/voltage missing |
| `C12` | `C` (`Device:C`) | `UNSPECIFIED` | `1`: `Net-(U3-OUTH)`, `2`: `Net-(C12-Pad2)` (`R14.2`) | `(145.4, 131.0)`, `0°` | Phase W high-side gate shaping cap; value/voltage missing |

*(Note: Designators `C9`, `C10` do not exist in the project.)*

### Connectors, LaunchPad Headers & Mechanical / Power Symbols
| Ref | Value | Lib Symbol | Footprint | Ratings / MPN | Connections | PCB Pos `(x, y)` mm / Rot | Missing Info / Issues |
|---|---|---|---|---|---|---|---|
| `dc+1` | `dc+` | `Connector:Conn_01x01_Socket` | `TerminalBlock_MetzConnect:TerminalBlock_MetzConnect_360271_1x01_Horizontal_ScrewM3.0_Boxed` | `UNSPECIFIED` | `1`: `Net-(U1-DH1)` | `(113.0, 155.0)`, `90°` | Verify voltage/current rating of MetzConnect 360271 |
| `dc-1` | `dc-` | `Connector:Conn_01x01_Socket` | `TerminalBlock_MetzConnect:TerminalBlock_MetzConnect_360271_1x01_Horizontal_ScrewM3.0_Boxed` | `UNSPECIFIED` | `1`: `Net-(U1-SL1)` | `(104.5, 155.0)`, `90°` | `5.5 mm` pad-to-pad gap to `dc+1`; verify current/voltage rating |
| `AC_out1` | `~` (empty) | `Connector:Conn_01x03_Pin` | `TerminalBlock_Dinkle:TerminalBlock_Dinkle_DT-55-B01X-03_P10.00mm` | `UNSPECIFIED` | `1(u)`: `Net-(AC_out1-u)`, `2(v)`: `Net-(AC_out1-v)`, `3(w)`: `Net-(AC_out1-w)` | `(124.5, 151.5)`, `0°` | `6.7 mm` pad-to-pad gap; verify Dinkle DT-55-B01X-03 voltage/current rating |
| `VDD1` | `~` (empty) | `Connector:Conn_01x02_Socket` | `Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical` | `UNSPECIFIED` | `1(g)`: `Net-(U1-COM)`, `2(vcc)`: `Net-(U1-VDD)` | `(102.5, 104.5)`, `0°` | Supply voltage (e.g. 12 V) undocumented; `COM` isolated from `GND`/`SL`; no decoupling or reverse-polarity protection |
| `J3-J1` | `Conn_01x10` | `Connector_Generic:Conn_02x10_Odd_Even` | `Connector_PinSocket_2.54mm:PinSocket_2x10_P2.54mm_Vertical` | `UNSPECIFIED` | `1:+3V3`, `2:+5V`, `4:GND`, remaining 17 pins have isolated single-pin labels (`D2/ADC..D10/SDA`, `D23/ADC..D30/DAC`) | `(102.54, 74.6)`, `180°` | All 17 signal pins unused (`isolated_pin_label`); verify `LAUNCHXL-F28379D` BoosterPack site |
| `J2-J4` | `Conn_01x10` | `Connector_Generic:Conn_02x10_Odd_Even` | `Connector_PinSocket_2.54mm:PinSocket_2x10_P2.54mm_Vertical` | `UNSPECIFIED` | `1:/*D40` (`U3.INH`), `2:GND`, `3:/*D39` (`U3.INL`), `5:/*D38` (`U2.INH`), `7:/*D37` (`U2.INL`), `9:/D36/TC` (`U1.INH`), `11:/D35/TC` (`U1.INL`), remaining 13 pins isolated | `(145.72, 74.6)`, `180°` | Verify `J2-J4` pins `1,3,5,7,9,11` actually correspond to ePWM outputs on `LAUNCHXL-F28379D`; 13 pins unused |
| `G1` | `LaunchPad-Logo` | *(PCB-only)* | `LOGO` | N/A | None | `(125.4, 82.22)`, `180°` | PCB-only silkscreen/graphic logo (0 pads) |
| `#PWR0101` | `+3V3` | `power:+3.3V` | None | N/A | `+3V3` (`J3-J1.1`) | Schematic only | `power_pin_not_driven` ERC error |
| `#PWR0102` | `GND` | `power:GND` | None | N/A | `GND` (`J2-J4.2`) | Schematic only | `power_pin_not_driven` ERC error |
| `#PWR0103` | `GND` | `power:GND` | None | N/A | `GND` (`J3-J1.4`) | Schematic only | Shares `GND` net |
| `#PWR0104` | `+5V` | `power:+5V` | None | N/A | `+5V` (`J3-J1.2`) | Schematic only | `power_pin_not_driven` ERC error |

---

## 2. Missing Functional Subcircuits (Not Present in Schematic/PCB)
- **Phase Current Sensing** (shunts or isolated Hall/fluxgate sensors + ADC conditioning)
- **DC-Bus Voltage Sensing** (resistive divider or isolated sense + ADC conditioning)
- **DC-Link Bulk & High-Frequency Film/Ceramic Bank** (only `C4` 0402 exists)
- **Gate Driver `VDD` Decoupling (`CVDD`)** at `U1`, `U2`, `U3`
- **Bootstrap Diodes & Bootstrap Limiting Resistors** (if required by selected IC)
- **Reference/Ground Coupling (`COM`/`SL`/`GND`) or Galvanic Digital Isolation + Isolated Bias Supply**
- **Protection / Auxiliary Features:** overcurrent/fault latch, pull-down resistors on `INH/INL`, gate-driver undervoltage/enable status, thermal sensing, fusing, pre-charge, bleeder resistor, mounting holes.

---

## 3. Netlist Summary (76 Total Nets, All Assigned to `Default` Netclass)
- **Active Multi-Node Nets (26):**
  - Power / HV: `Net-(U1-DH1)` (11 nodes: `dc+1`, `C4.1`, `U1/U2/U3` `DH1..3`), `Net-(U1-SL1)` (23 nodes: `dc-1`, `C4.2`, `U1/U2/U3` `SL1..7`), `Net-(AC_out1-u)` (7 nodes), `Net-(AC_out1-v)` (7 nodes), `Net-(AC_out1-w)` (7 nodes)
  - Logic / Driver Supply: `Net-(U1-VDD)` (4 nodes: `VDD1.2`, `U1/U2/U3.24`), `Net-(U1-COM)` (4 nodes: `VDD1.1`, `U1/U2/U3.27`), `GND` (2 nodes: `J2-J4.2`, `J3-J1.4`)
  - PWM Inputs (6): `/*D40` (`J2-J4.1`–`U3.25`), `/*D39` (`J2-J4.3`–`U3.26`), `/*D38` (`J2-J4.5`–`U2.25`), `/*D37` (`J2-J4.7`–`U2.26`), `/D36/TC` (`J2-J4.9`–`U1.25`), `/D35/TC` (`J2-J4.11`–`U1.26`)
  - Gate-Drive & Bootstrap Local Nets (12): `Net-(U1-GL)`, `Net-(U1-OUTL)`, `Net-(C5-Pad2)`, `Net-(U1-GH)`, `Net-(U1-OUTH)`, `Net-(C6-Pad2)`, `Net-(U1-VB)`, and corresponding sets for `U2` and `U3`.
- **Single-Node BoosterPack Nets (32):** `+3V3`, `+5V`, and 30 unused `J3-J1`/`J2-J4` signal nets.
- **Unconnected Pin Nets (9):** `U1/U2/U3` `NC1..3` (`9, 11, 12`).
