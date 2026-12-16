# Iteration 7 • 325 V DC three-phase GaN motor inverter
**Fabrication hold • 16 December 2026 • Engineering review only**

The design passes the configured CAD checks. There is no physical test evidence for this revision. Do not order or energize this design until the electrical and mechanical release checks below have been resolved by a qualified high-voltage engineer. The Gerber archive is provided for CAM review and quotation.

## Changes from Iteration 6

- Replaced the REM2A-1212S with RECOM R12C2T12/R-CT in a custom 36-pin SSOP footprint and updated the power sheet, both libraries, local routing and inner planes. Added C43–C49 and R61–R64. The new module requires a different board footprint and 11 additional parts. [element14 India](https://in.element14.com/recom-power/r12c2t12-r-ct/dc-dc-conv-15-5v-15-5v-0-1a-0/dp/4574457) listed ₹819.73 for one module, excluding additional parts, assembly and any tax or delivery charges. No purchase made.
- Added four 3.2 mm unplated M3 mounting holes. Centers are 5 mm in from each edge, with 127 × 125 mm pitch. Copper keepout polygons have a 4.6 mm vertex radius. Use insulating fasteners and standoffs only, pending enclosure and isolation review. Moved J20 and its polarity labels 6 mm to the right and adjusted the bus plane. Confirm enclosure and cable fit.
- Profile centerline measures 137 × 135 mm. Four layers, nominal 1.6 mm board. The job file includes the 0.05 mm outline stroke in its size. The manufacturer must confirm the final stackup and clearances.

## Checks performed

| Test | Result |
|---|---|
| KiCad 10.0.4 ERC | Zero reported violations. See ERC.json for ignored categories. |
| Refilled DRC with all track errors, schematic parity and exclusions | Zero violations, zero unconnected items, zero parity discrepancies. FullDRC.json lists the configured omissions, including missing courtyards and via centering. |
| Netlist comparison | All 460 original connections outside U22 preserved by reference, pin and net name. The new schematic has 518 net-assigned pins. U22 and the 11 new parts checked against the intended map. |
| Layout inventory | 148 footprints and 531 pads, including mechanical features. Review/Parts.csv lists values and positions. It is not a procurement BOM. |
| Manufacturing data | 11 Gerber files, job metadata and two Excellon files. Verified the closed rectangular outline, layer files and all 285 drill records by location, diameter and plating within 0.00051 mm per axis. 281 plated holes, 4 unplated. No via center inside an SMD pad detected. This screen cannot exclude partial drill or mask overlap. |
| Routing | Review/I7.html and I7.json cover 834 segments and 236 vias. The model assumes 35 µm copper, 20 µm barrel plating and room-temperature resistivity. Each entry applies a hypothetical 5 A individually. Actual signal currents, zone current distribution and thermal coupling are outside the model. |

## U22 and isolation

See the [RECOM data sheet](https://recom-power.com/pdf/Econoline/R12C2T12_R.pdf), especially pages 1, 5, 12 and 13. The 1.4 kV DC working voltage applies to the component. System compliance depends on the whole assembly. J21 requires a separate nominal 12 V input. Never apply the 325 V bus to J21. The gate rail and PWR_GND belong to the hazardous bus side.

- Primary return connects pins 1, 2, 5 and 8–18. Pins 6 and 7 receive AUX12_IN. Pin 3 is unused. R61/R62 set the pin 4 enable level to about 3.38 V at 12 V before loading.
- Secondary return connects pins 19–27, 30, 31 and 36. Pins 28 and 29 supply GATE_12V. Pin 32 is open in the positive-only circuit. Pins 33 and 34 sense the feedback divider, with pin 35 routed to the low-side reference. R63/R64 give 2.5 × (1 + 42.2/11) ≈ 12.09 V ideally.
- The 0.65 mm pitch lands have a nominal 0.20 mm same-row gap and 8.10 mm inside row separation. A 0.19 mm local rule applies within U22. The external supply and controller separation rules retain 8 mm. Verify the required distances for maximum continuous and transient voltages, installation category, altitude, pollution degree, board material, connector access and enclosure hardware. CAD rules alone cannot establish insulation safety.
- Positive output rating is 100 mA, about 1.2 W at 12 V. Nominal directly connected capacitance is 27.4 µF. Charging this alone to 12 V would take 3.29 ms at a constant 100 mA without other loads. This estimate does not predict startup. Verify effective capacitance under bias, startup into the complete load, all three drivers and the U8-fed 3.3 V rail, bootstrap charging, ripple, brownout behavior and thermal derating. RECOM recommends 2 oz inner copper for thermal performance. The exported default stack assumes 35 µm. Resolve that difference with the fabricator and rerun checks after any stack change.

## Switching study

Reran the existing ideal switched motor model for 19 cases at 20 kHz. Review/model.py and data.json include assumptions and individual results. It assumes two pole pairs, 3.285 mH phase inductance, half of 3.07 Ω winding resistance plus lumped losses and 36 V/krpm. Verify winding and back-EMF conventions against the exact motor. This model does not simulate PCB parasitics, the converter, device-level switching or a closed protection loop.

| Operating point | Calculated result |
|---|---|
| 325 V, 4600 rpm, 3.69 A RMS command, SVM | 3.691 A RMS, 5.400 A peak, highest modeled average shunt dissipation 0.136 W |
| Same with 20% less inductance | 5.446 A peak |
| Same with 10% higher current command | 5.922 A peak |
| 5 A RMS command at 4600 rpm | 7.251 A peak with protection omitted |
| 48 V at 4600 rpm | Insufficient bus voltage. Model skips current calculation. |

The earlier 512-case sensitivity calculation in Review/EarlierCorners.json estimates a 5.746–6.259 A positive threshold. The nominal operating point leaves about 0.345 A to its low corner. A 10% overload can cross that corner. A 5 A RMS sine already reaches 7.07 A before ripple. Keep the nominal 6 A protection unchanged until the allowable current, fault energy and timing are independently established. A 5 A trace calculation gives no assurance of 5 A RMS operation.

The 2.5 mm phase and motor trunk segments total 38.90, 36.71 and 61.78 mm for U, V and W. At 5 A their summed calculated losses are 0.192, 0.181 and 0.304 W respectively, excluding planes, pads, sensors and contacts. Check the longer W route, 0.7 mm motor pad branches, 0.3 mm shunt collectors and bus via sharing with a current-density and thermal analysis.

## Release checklist

1. Resolve whether 5 A means short peak or continuous RMS. Validate positive and negative trip thresholds, deadtime, propagation delays, shutdown, restart interlock and device safe operating limits. Confirm regenerative bus maximum, overvoltage control, fault protection and stored-energy discharge.
2. Establish worst-case U22 current and thermal margin, or replace it with a higher-current qualified supply. Obtain an independent review of insulation, component ratings and the final copper stackup before ordering a prototype.
3. Obtain fabricator DFM and CAM review for drills, annular rings, solder-mask webs, via treatment, copper weights, U22 orientation and board profile. Confirm all mechanical dimensions. Re-export from the approved design.
4. Before any high-voltage operation, require controlled low-energy bring-up and a qualified lab validation plan covering power sequencing, current sensing, PWM interlock, switching overshoot, thermal soak, insulation and abnormal operation. No bench, dielectric, EMI or production qualification tests were performed.

