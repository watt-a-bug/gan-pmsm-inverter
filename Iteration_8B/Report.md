# Engineering review • Iteration 8B

## 325 V inverter review — Hold fabrication and power-up

### Design basis

Iteration 8B retains a 325 V nominal DC bus, a 20 kHz PWM target and 3.69 A RMS motor nameplate current. The numerical model uses 4600 rpm. Neither the source nor the assembled board has passed a hardware test.

### Changes to the board

R70 through R75 add 68 kΩ from each gate to its own source. The upper pair endpoints are the phase nodes, and the lower returns are the shunt tops. U29 and U30 condition POWER_TRIP_N and HALL_OC_N before U18 pin 6 and U20 pin 2. Each uses a separate local 3.3 V domain with a 100 nF bypass.

### Layout and assembly

The auxiliary input zone clearance rule increases to 8.5 mm. The 8 mm creepage rule remains. Two vias were moved away from C35. The copper audit covers 957 segments and 263 vias. All 312 drill hits matched. Check both faces for assembly, including U29, U30, C56 and C57.

### Two open KiCad warnings

ERC, board violations and unrouted counts are zero under project settings. Schematic parity reports missing pin 1 on U29 and U30. Both are NC in the TI pinout and present as isolated nodes in the XML. All 602 endpoints match in the separate audit. Resolve the KiCad discrepancy before release. No warning was waived.

### Scope

The three independent AI checks covered gate and fault circuits, insulation and capacitor suitability. See Review/Datasheets.md, FullDRC.json, Review/pin-map.csv and the assembly map for evidence. No hardware or supplier sign-off is implied.

## 20 kHz operating point — Cooling and current limits

### What the model does

The numerical switching model adjusts feedforward current to reach the motor RMS target. It approximates the motor, inverter and bootstrap. It does not reproduce measured parasitics, Miller current, short circuits or the actual controller. See Review/envelope.csv and switching.py.

### 325 V at 4600 rpm

The matched case gives 5.41 A peak, 88.79% maximum duty and 10.64 V minimum modeled bootstrap voltage. The positive shunt threshold has only about 0.34 A margin. A 5 A RMS sine peaks at 7.07 A and exceeds the estimated trip threshold. The 5 A trace screen is a stress comparison.

### Thermal sensitivity

At 40 °C ambient with 100 ns assumed switching overlap and full nominal spreading, the 2592-case sweep gives the following hottest device estimates at the target load. Surface transfer coefficients are assumed on both faces.

### Inner copper and cooling

At 10 W/m²K, both 35 and 70 µm inner layers exceed the valid 150 °C model range. At 25 W/m²K the estimates are 124 °C and 100 °C respectively. At 50 W/m²K they are 98 °C and 82 °C. Verify the actual stack, heat paths and enclosure airflow before selecting a cooling solution.

### Operating limits

20 kHz remains a target. No maximum frequency is qualified. Low bus voltage and unfavorable motor parameters can exceed the proposed 90% duty ceiling. Check startup, refresh, undervoltage inhibit, minimum pulses, timing, fault latency and safe rearm on hardware. The gate transient approximation includes 68 kΩ. Earlier component sweeps remain sensitivity studies.

## Release checklist — Evidence still needed

### Laboratory supply

The 220 V and 240 V DC supplies cannot deliver the target. The photographed 415 VAC trainer is labeled 560 V DC, 45 A. This is above the 450 V C4 rating. Do not connect it directly. A standard variac alone provides no galvanic isolation or guaranteed DC ceiling. The exact Semikron trainer manual was unavailable.

### Source approval

Have qualified laboratory staff establish the maximum unloaded, loaded and transient voltage, isolation and grounding, available fault current, protective disconnect, current limiting, DC fuse interrupt capability, precharge, verified discharge, braking and emergency stop. Keep the enclosure closed and de-energized pending approval.

### DC-link capacitor

Modeled AC link current is 2.15 A RMS before supply ripple. The fraction reaching C4 depends on the full impedance network. The 100 µF 450 V footprint remains provisional. Neither the Chemi-Con EKXJ451ELL101MMP1S nor Nichicon UCY2W101MHD was verified for the full current. A parallel bank changes stored energy and protection. No substitution was approved.

### Gate and protection tests

Confirm local gate voltages and timing, overshoot, damping, trip noise and delay, supervisor sequencing, regulator startup and fault reset recovery. U29 and U30 preserve logic polarity but introduce delay. Validate the independent shutdown path and dead time before enabling motor operation.

### Fabricator and procurement

Review the exposed pads, stencil, creepage exceptions, CTI, altitude, copper thickness, dielectric and thermal constraints with the fabricator. The India BOM has indicative prices for 158 of 168 fitted positions. Do not order from Fab-HOLD. Earlier reports are archived context only.

[Datasheets](Review/Datasheets.md) · [Chemi-Con KXJ](https://www.chemi-con.co.jp/products/relatedfiles/capacitor/catalog/KXJLL-e.PDF) · [Nichicon UCY](https://www.nichicon.co.jp/series_items/catalog_pdf/ja/pdf/xja043/ucy.pdf)

Board SHA-256 6dd067ca617fbc2b90dbd11c78da45020488906eba8916f95fe901ea7a4af53e
