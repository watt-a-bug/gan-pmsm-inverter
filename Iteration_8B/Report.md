# Iteration 8B • Design hold
## Bootstrap revision   /   16 December 2026
At 325 V DC, 20 kHz and 3.69 A RMS, the revised model kept all three high-side supplies above 10 V. The lowest calculated margin is 0.65 V. This is a conditional design result. Do not release for fabrication or energize this revision.
- The original Iteration 8 remains separate. Open Iteration_8.kicad_pro in Iteration_8B. J21 still expects a nominal 12 V auxiliary input. U22 provides the internal isolated bias. Never apply the DC bus to J21.
- U22 remains the RECOM R12C2T12/R-CT. R63 changes from 42.2 to 54.9 kΩ. R64 stays at 11 kΩ. Both use 0.1% tolerance. The nominal output is 2.5 × (1 + 54.9/11) = 14.98 V. Pins 33 and 34 share feedback. COM pin 32 stays open for single-output operation.
- All six gate networks change together. R2, R4, R7, R8, R15 and R16 become 3.6 kΩ. C5–C8, C11 and C12 become 470 pF C0G, 50 V. The 220 Ω transient resistors and 1 µF bootstrap capacitors remain.
- R69 feeds only U8 and C20. The power stage takes its supply directly from GATE_15V. The additional power flag identifies the passive feed for ERC. This branch needs no additional vias.
@top.png
## Bootstrap   /   where the margin ends
The calculated voltage is VB minus SW on each phase. Infineon specifies 10–20 V in operation. The model starts charged and repeats the PWM sequence three times. Each bus voltage has 108 combinations per phase. Counts describe parameter combinations, not probabilities.
- At 325 V the old design failed 168 of 324 cases with a 7.94 V minimum. The revision spanned 10.65 to 16.62 V with zero failures. For nominal bias and zero switch offset, the minimum improved from 9.36 V to 12.17 V.
- At 280 V, the same speed and current demanded 95.0% maximum duty. Eighteen revised cases dropped below 10 V, down to 9.42 V. At 357.5 V the minimum was 10.95 V. This says nothing about allowable bus transients.
- Fixed 90% duty gave 10.42 V minimum, 92% gave 10.03 V and 95% gave 8.92 V. Review a provisional duty ceiling of 90% with undervoltage derating, bootstrap refresh and startup inhibit. No controller limit has been implemented or validated.
- Sensitivities include ±1.3% plus 0.25 V rail error, 15/36/54 Ω diode slope, 1–1.2 V drop, 0.45–1 µF effective capacitance and −2.2/0/+1.3 V charging offset. The model uses 245 µA bias, 12 nC per cycle and 600 ns lost recharge time. The linear diode law and offsets are approximations. Cold charging estimates omit converter ramp and current limiting.
@Review/Bootstrap.png
## Motor and gate drive   /   20 kHz
The centered PWM model assumes 4600 rpm, 1.664 Ω, 3.285 mH, two pole pairs and a 36 V RMS line-to-line back EMF per krpm. Verify these inputs. Blanking is 300 ns. The model omits controller dynamics and fault intervention.
- A 3.69 A open-loop command delivered 3.43 A RMS in the model shown below. Matching the nameplate current separately required a 3.949 A command. The matched case reached 5.41 A peak, 88.79% peak duty and 2.15 A RMS AC link current. It is the basis for the bootstrap comparison.
- Shunt trip estimates span +5.75 to +6.26 A and −6.25 to −5.76 A before dynamic errors. The narrowest positive margin is about 0.34 A. A 5 A RMS sine already peaks at 7.07 A. Do not claim 5 A RMS or a validated maximum switching frequency.
- At 14.98 V, 3 V forward drop gives 3.33 mA steady drive. The charge estimate gives about 5 V negative bias nominally but 1.5–6.66 V over the sensitivity grid. A separate linear RC model gives a −7.39 V excursion. Neither includes nonlinear device charge and layout coupling. Verify gate stress, false turn-on, switching energy and resistor derating. The Infineon hard-switching target is 4–5 V negative bias magnitude.
@Review/Switching.png
## Heat and auxiliary power
The 2,592 thermal scenarios use projected copper coverage on a 0.5 mm grid with 35 µm outer copper. Inner copper, lateral spreading, current, frequency, overlap time, ambient, bus voltage and convection vary. Equivalent overlap time is an assumption. No cooling system has been characterized.
- At 40 °C ambient, 35 µm inner copper, 100 ns summed overlap, 325 V and 3.69 A RMS at 20 kHz, the estimated hottest junction is about 181 °C at h = 10, 124 °C at h = 25 and 98 °C at h = 50 W/m²K per face. Values above 150 °C indicate model failure or overheating. At 25 the margin to 125 °C is only about 1 °C. Reduced heat spreading also fails.
- R69 is 200 Ω, 1%, 1 W in 2512. With 20.7 mA output and 5 mA ground current the nominal U8 input is 9.84 V. R69 dissipates 0.132 W and U8 about 0.185 W. Estimated U22 load is 40.3 mA or 0.60 W.
- Across assumed loads and resistor corners, minimum U8 input is 5.30 V, peak R69 power 0.422 W and estimated standalone U8 junction 94.3 °C at 40 °C ambient. Verify actual input headroom, startup, pulse rating, converter stability and heating from adjacent parts. Confirm effective MLCC capacitance and the final converter load.
@Review/Thermal.png
## Operating envelope and cooling
At 325 V the matched-current runs cover 10–50 kHz in 5 kHz increments. The 20 kHz baseline remains the design target. There is no qualified maximum frequency.
- With 35 µm inner layers, h = 25 W/m²K, 40 °C ambient and 100 ns overlap, the estimates are 107 °C at 10 kHz, 124 °C at 20 kHz, 132 °C at 25 kHz and 167 °C at 50 kHz. The model clips resistance above 150 °C. Treat such results as overheating indicators.
- Request a quote for 35/70/70/35 µm copper at 1.6 mm overall. The heavier inner planes reduce the illustrative 20 kHz result to 100 °C at h = 25. At h = 50 the result is 82 °C, or 102 °C with half the lateral spreading. This is a proposed stackup. The manufacturer must confirm geometry, dielectric, minimum finished copper and plating. Do not accept a default 0.5 oz inner build.
- A separate 20 kHz stress case uses 3.564 kΩ gate resistance. At 280 V, reducing simulated speed from 4600 to 3900 rpm raised bootstrap minimum from 9.41 to 10.64 V. At 325 V and 4600 rpm it was 10.64 V. Screen duty and charge time on every phase. This speed sensitivity does not implement derating in the controller.
@Review/limits.png
## Protection and control
U23–U28 are SN74LVC1G97DCKR gates upstream of U7. Pin 3 is low, pin 1 gets the requested PWM and pin 6 receives the opposite command. Each pin 4 output implements its own request AND NOT the opposite request. C50–C55 provide local bypassing. Six gates add cost and 21 net new vias including power and ground.
- For all eight static arm and command combinations the two outputs never assert together. This arrangement suppresses steady high/high requests. Propagation differences, isolator faults, delayed turn-off and upstream or downstream failures can still cause overlap. Controller dead time and a verified independent shutdown remain necessary.
- The 240 timing sensitivities in transition.csv apply assumed channel skews and turn-off tails. Worst modeled residual for 300 ns blanking is 35 ns. Confirm actual delay and pulse rejection over voltage, temperature and faults. Reset, restart and a stuck high command require physical testing.
- R35, R37 and R39 are now 1.10 kΩ at 0.1%. R34, R36 and R38 remain 10 kΩ. The minimum modeled threshold input is 305 mV including a 60 kΩ input sensitivity. TI lists 120 kΩ typical. The nominal backup threshold rises from about 7.71 A to 8.11 A. Verify that this increase is acceptable before release. The 6.86–9.42 A sensitivity includes ±10% detector error and hypothetical loading.
- Shunt trip components remain unchanged. TLV9022DR identifies the TI SOIC-8 comparator. Check threshold variation, noise, filter and trip delay, and power-up state with the selected controller. The Hall backup must not serve as the sole short-circuit protection.
- Under the assumed constant-current startup model, U8 can lose headroom at 55.7 mA branch load. R69 sees up to 1.20 W momentarily in the ideal step model. Check pulse rating, actual ground current, brownout and sequencing before enabling PWM.
## Layout, assembly and manufacturing
KiCad 10 reported zero ERC, DRC, open connections or schematic parity errors under the configured rules. 589 physical pads match 576 unique electrical endpoints plus mechanical and repeated pads. 158 items are fitted, three omitted and four mechanical. All 139 SMD references appear in paste and mask exports. C40–C42 are on the underside.
- The 137 × 135 mm outline and 307 drill hits match the design, including four 3.2 mm mounting holes. The 14-file CAM set includes both paste layers. No via center lies in an SMD pad. Inspect aperture area, exposed-pad paste windows, solder web, via tenting, wire access and module orientation against actual parts.
- Review/I8.html covers 918 tracks and 258 vias. Motor U and W bottom runs increased to 3.2 mm. The V run reaches 2.9 mm. Sensor approaches remain 2.5 mm to preserve the barrier. Straight 2.5 mm switch trunks avoid loading pin 22 with motor current.
- At 5 A and 20 °C, main trace losses excluding pads, planes and vias estimate 176, 170 and 264 mW for U, V and W. W previously gave 304 mW. U and W each use six 0.35 mm drilled vias in their transition. At assumed 20 µm plating current sharing is still unknown. The hot-copper CSV applies a hypothetical 5 A to each entry, including signal tracks, solely for comparison.
- Separate deliberately faulty designs triggered both 8 mm barriers and the 3 mm power rule. Local spacing exceptions include 0.14 mm VSSOP, 0.19 mm U22 and 0.24 mm module features. The project ignores certain library, courtyard and tuning categories. Verify insulation coordination, pollution degree, material, altitude and local clearances independently.
- Pin-1 positions and rotations are in assembly.csv and the assembly map. J20 and J32 have 9.52 mm pitch and J21 has 5.08 mm pitch. All use 1.3 mm holes. Verify the exact supplier drawings, connectors, encoder and LaunchPad orientation before ordering.
## Parts, DC link and release decision
India-BOM.md links to distributor listings. The indicative sum is INR 9,474.46 for 150 of 158 fitted positions. It excludes C4, C9, C10, C13, R47 and U9–U11, board fabrication, external hardware, taxes, freight, order minimums and assembly. Recheck availability, exact MPN, ratings and prices. No order has been placed.
- C4 is unresolved. The illustrative 100 µF, 450 V part linked in the BOM is listed at 1.17 A at 100 kHz. The modeled link current is 2.15 A RMS at the target. This example cannot be approved for the full ripple. Confirm spectrum, source sharing, ESR, endurance and real temperature, then select a part or redesign the bank.
- The local link stores about 5.30 J at 325 V. An extra 4.86 J would reach 450 V in the ideal local capacitance. Regeneration and source sinking are unverified. The 224 kΩ bleeder is a passive load. Time alone never establishes safe discharge.
- Obtain the rectifier model and manual, isolation, grounding, maximum open-circuit and transient voltage, available fault current, current-limit behavior and discharge behavior. Confirm external DC protection, emergency stop, precharge, braking, enclosure and cooling with the lab.
- The design requires qualified bench validation of bootstrap startup, all six gate waveforms, voltage overshoot, simultaneous command handling, shunt and Hall response, bias stability and temperature. No physical or vendor transistor-level test has been performed. Manufacturing and high-voltage operation remain on hold.
## Reproduction and primary references
Run checks.py, switching.py, match.py, margin.py, rail.py, extended.py, thermal.py and compare16.py from Review with Python, NumPy, SciPy and Matplotlib. Run physical.py with KiCad 10 Python. Regenerate board-derived XML, placement, copper raster, CAM and trace data after design edits. See README.md for the 16-item status and supplier links.
[TI SN74LVC1G97 truth table and SC70 package](https://www.ti.com/lit/ds/symlink/sn74lvc1g97.pdf)
[JLCPCB four-layer build options](https://jlcpcb.com/features/4-layer-pcb)
[Phoenix Contact 1714984](https://www.phoenixcontact.com/en-us/products/printed-circuit-board-terminal-mkds-5-3-95-1714984)
[Phoenix Contact 1715721](https://www.phoenixcontact.com/gb/products/1715721/pdf)
[Example C4 ripple rating, excluded from selection](https://www.digikey.in/en/products/detail/nichicon/UBR2W101MND/25597478)


[Infineon IGI60L1111B1M, pages 7–12 and 15–18](https://www.infineon.com/assets/row/public/documents/24/49/infineon-igi60l1111b1m-datasheet-en.pdf)
[RECOM R12C2T12/R, pages 1, 5 and 12–13](https://recom-power.com/pdf/Econoline/R12C2T12_R.pdf)
[TI TMCS1123, pages 3, 4 and 9](https://www.ti.com/lit/ds/symlink/tmcs1123.pdf)
[TI TLV760 package thermal data and current](https://www.ti.com/lit/ds/symlink/tlv760.pdf)
[TI ISO7760 power consumption](https://www.ti.com/lit/ds/symlink/iso7760.pdf)
[TI ISO7731 power consumption](https://www.ti.com/lit/ds/symlink/iso7731.pdf)
[TI TLV9022 comparator](https://www.ti.com/lit/ds/symlink/tlv9022.pdf)
[Candidate R65–R68, TE CRGP2512F56K](https://in.element14.com/te-connectivity/crgp2512f56k/res-56k-1-2w-2512-thick-film/dp/2861360)