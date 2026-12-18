# Iteration 8B · engineering review

**18 December 2026** • [Latest fabrication checks, release blockers and Mouser sourcing options](Review/Preflight.md). This supersedes earlier stock and price estimates.


**HOLD for fabrication and energization.** This is the updated Iteration 8 project. Download the complete folder, including all three local footprint libraries, and open [Iteration_8.kicad_pro](Iteration_8.kicad_pro) in KiCad 10. Do not mix files with earlier revisions.

[Engineering report](Engineering-review.pdf) · [Schematic](Schematic.pdf) · [Board](Iteration_8.kicad_pcb) · [Assembly map](Review/Assembly-map.png) · [India BOM](Review/India-BOM.md)

![Operating envelope](Review/limits.png)

## 325 V decision · 17 December 2026

**Do not connect the 560 V trainer.** The project retains a nominal 325 V target. None of the photographed supplies is qualified. See the [current report](Report.md) and [datasheet register](Review/Datasheets.md). The [earlier supply comparison](College-supply-review.pdf) predates this revision.

KiCad reports zero ERC violations, DRC violations, parity issues and unrouted items. Explicit no-connect flags and individual local names identify U29 and U30 pin 1. The independent audit checks that each NC has exactly one pad, no tracks and no zone. No rule was disabled.

**C4 and C58** use a parallel pair of Nichicon UCY2W101MHD capacitors. Read the [capacitor assessment](Review/Capacitors.md) before procurement. Nominal stored energy is 10.58 J at 325 V. Existing passive discharge takes longer. Do not use the earlier discharge predictions.

## Work register

| # | Work | Evidence and remaining decision |
|---|---|---|
| 1 | Bootstrap | [Matched sweeps](Review/envelope.csv) indicate that 280 V at 4600 rpm can starve the bootstrap. 3900 rpm recovers margin in this model. No speed or duty limiter has been deployed. Verify startup and low bus behavior. |
| 2 | Gate drive | [Candidate comparison](Review/gate-options.csv) retains 470 pF and 3.6 kΩ provisionally. No tested pair maintains the ideal negative bias across every modeled rail. Validate VGS, ringing and pulse dissipation. |
| 3 | Thermal and copper | Widened motor routes. [2,592 cases](Review/thermal.csv) include thicker inner planes and reduced spreading. Request a [four-layer quote](https://jlcpcb.com/features/4-layer-pcb) for 1.6 mm, 1/2/2/1 oz. Confirm actual cooling and dielectric stack. |
| 4 | Trace and via screen | [All 1,220 objects](Review/copper-hot.csv) include cold and hot resistance. Download [interactive viewer](Review/I8.html) to use locally. Plane current distribution, via sharing and plating require validation. |
| 5 | Hall bias | R35/37/39 now 1.10 kΩ. [Input sweep](Review/oc-range.csv) stays above 300 mV. Backup trip rises to 8.11 A nominal. Obtain lab acceptance. |
| 6 | Shunt protection | [512 corners](Review/trip-corners.csv) leave around 0.34 A margin at the nominal scenario. Verify trip timing and noise. 5 A RMS continuous operation is outside the present trip envelope. |
| 7 | Interlock | Added U23–U28 with C50–C55. [Static logic](Review/enable-logic.csv) rejects conflicting commands. [Timing sensitivity](Review/transition.csv) cannot guarantee dynamic exclusion. Verify independent fault shutdown and dead time. |
| 8 | DC link | [Ripple analysis](Review/ripple.csv) estimates 2.15 A RMS at 325 V and 20 kHz. Measure actual current sharing, ripple spectrum and heating for C4 and C58. |
| 9 | Regulator | [Load sweep](Review/regulator.csv) and [startup sensitivity](Review/startup.csv) require verification of inrush, actual current and pulse limits. |
| 10 | Insulation | [Rule tests](Review/Rule-tests.json) detect deliberate spacing faults on a test copy. Check [local exceptions](Iteration_8.kicad_dru) against insulation category, pollution, altitude and materials. |
| 11 | Switching | [Fourteen 325 V speed cases](Review/speed325.csv) show 4550 and 4600 rpm exceed the 90% duty screen with higher motor resistance and back EMF. Nine matched-current points from 10–50 kHz. 20 kHz is the target. No safe maximum established. |
| 12 | Placement | [Assembly index](Review/assembly.csv) gives pin 1, side, coordinates and rotation. C40–C42, U29, U30, C56 and C57 mount underneath. Review physical tolerances and wire access. |
| 13 | Footprints | [Package checks](Review/package-check.csv) cover IC pin counts, selected pad spacings and terminal pitches. [All lands](Review/pads.csv) are recorded. Verify custom exposed-pad geometry, stencil windows and exact orderable parts. |
| 14 | Procurement | [India sourcing CSV](Review/India-BOM.csv) covers 169 fitted positions. 158 have indicative pricing. The complete [BOM](Review/BOM.csv) also records DNP and mechanical entries. |
| 15 | CAM | [Manifest](Review/cam-manifest.csv) for 14 review files. 314 drill hits matched. [ERC](ERC.json) and [DRC](FullDRC.json) show no ERC or layout violations under project settings. Independent CAM inspection and vendor DFM are open. |
| 16 | Documentation | This folder contains the KiCad sources, reports, scripts, export snapshots and sourcing evidence. Only the current 8B revision is supplied for Iteration 8. |

## Before release

The lab must establish the rectifier model, supply isolation, grounding, fault current, precharge, DC-rated upstream protection, discharge, maximum voltage, source sinking and regenerative energy limits. Confirm the actual auxiliary supply, controller, mechanical fit and airflow. A nameplate photo may require follow-up with the manual. Bench work requires suitably equipped qualified personnel. Do not rely on the elapsed bleeder time as proof of discharge.

## Reproducibility

Use the commands described in the [report](Report.md) from Review. Run footprints.py with standard Python. physical.py requires KiCad 10 Python. The checked-in trace JSON is bound to the board SHA-256. A board save can change that digest. The plots, BOM links, XML, placement and raster are revision snapshots. Refresh them and regenerate the manufacturing exports and analyses after edits. The calculations use numerical approximations and assumptions, without measured switching parasitics, validated manufacturer transistor models or a fabricated sample.

