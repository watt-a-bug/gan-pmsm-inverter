# Engineering Constraints & KiCad 10.0.4 Rules

---

## 1. System Targets (User-Provided vs. Unspecified)
| Parameter | Value / Status | Notes |
|---|---|---|
| Application | Three-phase PMSM inverter | FCS-MPC drive |
| Output Power | `750 W` | User-specified |
| Nominal DC Bus Voltage | `325 V` | User-specified (note: `DESIGN_STATUS.md` previously noted `315 V`) |
| Controller | TI `LAUNCHXL-F28379D` | 40-pin BoosterPack headers (`J3-J1`, `J2-J4`) |
| Max DC Bus / Transient Voltage | `UNSPECIFIED` | Needed for capacitor/GaN voltage derating & creepage |
| Motor Phase Current (RMS / Peak) | `UNSPECIFIED` | Needed for copper width/weight, connector & shunt sizing |
| Switching Frequency ($f_{\text{sw}}$) | `UNSPECIFIED` | Needed for bootstrap sizing, switching loss, thermal design |
| Ambient Temp & Cooling Method | `UNSPECIFIED` | Needed for 1 oz vs 2 oz Cu and thermal via array design |
| Safety / Insulation Standard | `UNSPECIFIED` | Needed for HV creepage/clearance (`IEC 62477-1` / `IPC-2221`) |

---

## 2. Current PCB Physical & Design-Rule Constraints (Observed)
From [fyp1_updated_layout.kicad_pcb](../fyp1_updated_layout.kicad_pcb) and [fyp1_updated_layout.kicad_pro](../fyp1_updated_layout.kicad_pro):
- **Board Outline:** `50.80 mm × 92.00 mm` (`Edge.Cuts` Rect `(100.0, 68.0)` to `(150.8, 160.0)`).
- **Stackup (4-Layer FR4, `1.60 mm` total):**
  - `F.Cu` (`0.035 mm`) / Prepreg (`0.10 mm`, $\varepsilon_r=4.5$) / `In1.Cu` (`0.035 mm`) / Core (`1.24 mm`, $\varepsilon_r=4.5$) / `In2.Cu` (`0.035 mm`) / Prepreg (`0.10 mm`) / `B.Cu` (`0.035 mm`).
- **Board Setup Minimums:**
  - `min_track_width`: `0.254 mm`
  - `min_via_diameter`: `0.889 mm`, `min_via_annular_width`: `0.05 mm`, `min_through_hole_diameter`: `0.508 mm`
  - `min_copper_edge_clearance`: `0.075 mm` (very small; typically ≥ `0.3–0.5 mm`, larger for HV)
  - `min_hole_to_hole`: `0.25 mm`
  - `min_text_height`: `0.800 mm`, `min_text_thickness`: `0.080 mm`
- **Netclasses Defined in `.kicad_pro`:**
  - `Default` (currently **all 76 nets**): `clearance = 0.254 mm`, `track_width = 0.254 mm`, `via_diameter = 0.889 mm`, `via_drill = 0.635 mm`
  - `POWER_AC` (**0 nets assigned**): `clearance = 0.500 mm`, `track_width = 2.500 mm`, `via_diameter = 1.200 mm`, `via_drill = 1.600 mm` (**INVALID**: `via_drill > via_diameter`)
- **Critical Pad-Pitch Geometry on `IFX-SMD-IGI60L5050A1M-V`:**
  - `SL1–COM27`, `SL7–GL8`, `SW4–GH`: **`0.250 mm`** (fails `0.254 mm` `Default` clearance)
  - `NC3(12)–DH1(13)` (`325 V` vs `NC`), `SW5(22)–VB(23)`: **`0.350 mm`**
  - `DH3(15)–SW1(16)` (`+325 V` to switching node): **`2.200 mm`**
  - `dc+1` to `dc-1` pad-to-pad gap: **`5.500 mm`**; `AC_out1` phase-to-phase gap: **`6.700 mm`**

---

## 3. KiCad 10.0.4 IPC Constraints & Safe Editing Protocol
- **IPC Backend Active:** KiCad `10.0.4` IPC API server (`api.enable_server = true`) works on Windows via `kipy` (`IPC_CAPABLE_COMMANDS` provide live UI synchronization on PCB).
- **Mandatory Unsafe-Operation Guardrails (`kicad#25859` & `kicad#26112`):**
  1. **NEVER** execute `move_component`, `rotate_component`, `set_footprint_type`, or `add_component_3d_model` over IPC while the board is open in KiCad 10.0.4. KiCad's IPC `UpdateItems` strips `(units ...)` pad-to-unit maps (fixed only in KiCad 10.0.8), strips pad fabrication attributes (heatsink pads), and converts `'default'` graphic strokes to `'solid'`.
  2. Perform any footprint moves, rotations, footprint replacements, or footprint library fixes in **SWIG/file mode with the board closed in KiCad UI**, then reopen/reload in KiCad.
  3. Perform all schematic edits on `.kicad_sch` files with **the schematic closed in KiCad UI** (KiCad 10 IPC does not support live schematic writes/reloads).
  4. Never use Freerouting (`autoroute`) on the power stage.
