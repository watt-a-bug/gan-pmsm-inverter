# Iteration 8B · component review · 17 December 2026

**18 December 2026** • [Latest fabrication checks, release blockers and Mouser sourcing options](Preflight.md). This supersedes earlier stock and price estimates.


**Hold for engineering validation.** 325 V DC design, 20 kHz target, 3.69 A RMS motor. Applies to the live KiCad folder only. Earlier DFM, order ZIPs, drawings and pricing are historical. Do not order from those files. Copper, footprints, device functions, net names and nominal passive values are unchanged. The MPN property on the affected positions and India-BOM.csv record the sourcing selection. A hold blocks acceptance for assembly.

|Positions|Prior candidate|Reviewed option|Decision|Basis|
|---|---|---|---|---|
|C1 C2 C20 C3 C17 C21 C31|CC0603KRX7R8BB105|[C0603C105K3RACTU](https://search.kemet.com/download/specsheet/C0603C105K3RACTU)|Bias hold|1 uF 25 V X7R 0603. C1-C3 need >=0.45 uF effective for the modeled bootstrap corner. Check C20 at maximum LDO input and C31 bypass under bias.|
|C10 C13 C9|GRM21BR71E475KA73L|[CL21B475KAFNNNE](https://product.samsungsem.com/mlcc/CL21B475KAFNNN.do)|Bias hold|4.7 uF 25 V X7R 0805. Check retained capacitance and rail ripple at 15.43 V before release.|
|C32|CL21B105KAFNNNE|[C0805C105K5RACTU](https://search.kemet.com/component-documentation/download/specsheet/C0805C105K5RACTU)|Spec match|1 uF 50 V X7R 0805 at 1.25 V. Keep total effective REF3312 load within 0.1 to 10 uF.|
|C50 C51 C52 C53 C54 C55 C56 C57|CC0402KRX7R7BB104|[GRM155R71C104KA88D](https://www.murata.com/en-global/api/pdfdownloadapi?cate=luCeramicCapacitorsSMD&partno=GRM155R71C104KA88%23)|Spec match|100 nF 16 V X7R 0402. 3.3 V bypass. Verify rail noise on prototype.|
|R22 R23 R24 R25 R26 R27 R51 R52 R56 R57 R34 R36 R38|ERA-3AEB103V|[TNPW060310K0BEEA](https://www.digikey.in/en/products/detail/vishay-dale/TNPW060310K0BEEA/1606881)|Spec match|10 kohm 0.1% 0603. Includes three precision Hall dividers. Check drift and trip range.|
|R41 R43 R45 R48 R50|ERA-3AEB102V|[RT0603BRD071KL](https://www.digikey.in/en/products/detail/yageo/RT0603BRD071KL/1072344)|Spec match|1 kohm 0.1% 0603. Preserve shunt trip divider and summing ratios.|
|R47|RT0603BRD073K05L|[RN73R1JTTD3051B25](https://www.digikey.in/en/products/detail/koa-speer-electronics-inc/RN73R1JTTD3051B25/10014931)|Spec match|3.05 kohm 0.1% 0603 100 mW. Preserve exact high trip divider value.|
|R64|RT0603BRD0711KL|[TNPW060311K0BEEA](https://www.digikey.in/en/products/detail/vishay-dale/TNPW060311K0BEEA/1606885)|Spec match|11 kohm 0.1% 0603. Keep R63/R64 feedback ratio and measure gate rail at startup.|
|U12 U13 U14|SN74LVC2G08DCUR|[74LVC2G08DP,125](https://assets.nexperia.com/documents/package-information/SOT505-2.pdf)|Retain TI|Reject 74LVC2G08DP,125 at 0.65 mm. Board pitch is 0.50 mm. Retain TI DCU. DCUT is a packaging option, also zero stock.|
|U16|TPS3808G33DBVR|[TPS3808G33DBVT](https://www.ti.com/lit/ds/symlink/tps3808.pdf)|Pack option|Same DBV-6 supervisor. 3.07 V nominal, active-low open drain, CT open gives nominal 20 ms. Both packs zero.|
|U18|SN74LVC1G74DCUR|[SN74LVC1G74DCUT](https://www.ti.com/product/SN74LVC1G74/part-details/SN74LVC1G74DCUT)|Pack change|Same positive edge D flip-flop and DCU-8 pinout. Small reel suffix.|
|U21|AM26LV32EIDR|[DS34LV86TMX/NOPB](https://www.ti.com/lit/ds/symlink/ds34lv86t.pdf)|Retain TI|Reject DS34LV86TMX/NOPB. Pin 12 low disables index channel. Keep AM26LV32EIDR and its IEC ESD rating.|
|U29 U30|SN74LVC1G17DCKR|[SN74LVC1G17QDCKRQ1](https://www.ti.com/lit/ds/symlink/sn74lvc1g17-q1.pdf)|Timing hold|Q1 DCK-5 Schmitt buffer. Same polarity and pin map. Allow 8 ns per buffer at 3.3 V under datasheet conditions. Measure fault latency and reset before use.|
|U8|TLV76033DBZT|[TLV76033DBZR](https://www.ti.com/lit/ds/symlink/tlv760.pdf)|Pack option|Same 3.3 V 100 mA DBZ-3 regulator. 1 OUT, 2 IN, 3 GND. Both packs zero. Confirm R69 dissipation, thermal margin and startup.|

## Fault threshold sensitivity

Reused the divider equation from checks.py for 512 independent sign corners at each temperature. Assumed 25 ppm/K per divider resistor in addition to 0.1% tolerance, 0.5% reference, 1% shunt and 2 mV input offset. This sensitivity check holds the last three bounds fixed and excludes shunt self-heating, noise, transients and propagation time. The 125 °C case is a stress calculation only.

|°C|Negative trip A|Positive trip A|Smallest margin to 5.41 A peak|
|---:|---:|---:|---:|
|25|-6.249 to -5.759|5.746 to 6.259|0.336|
|85|-6.302 to -5.708|5.676 to 6.330|0.266|
|125|-6.337 to -5.674|5.630 to 6.378|0.220|

5 A RMS sinusoidal operation exceeds the trip range. Check shutdown on hardware before high-voltage operation. The 20 kHz model used 0.45 and 1 µF effective bootstrap capacitance. Verify actual capacitance under operating voltage, aging and temperature. Measure VBS, gate supply ripple and switching transients. See [REF3312](https://www.ti.com/lit/gpn/REF3312) for C32 stability.

## IC checks

* U8 and U16 have alternate reel sizes only. Digi-Key India showed zero for both forms of each part. [TLV76033DBZR](https://www.ti.com/product/TLV760/part-details/TLV76033DBZR) and [TPS3808G33DBVT](https://www.ti.com/product/TPS3808/part-details/TPS3808G33DBVT) preserve the existing pin functions. U16 pins 1–6 are active-low reset, ground, MR high, CT open, sense and supply. Verify the reset release on actual rail ramps.
* U12–U14 use 0.50 mm DCU. [TI DCUT](https://www.ti.com/product/SN74LVC2G08/part-details/SN74LVC2G08DCUT) retains this package. The rejected DP gate has the same logic pin order but wider leads and pitch.
* U21 pin 4 high and pin 12 low enable the [original](https://www.ti.com/lit/ds/symlink/am26lv32e.pdf). The DS34 part independently enables pairs, disabling channel 3 at pin 11 here.
* U29 and U30 use pins NC, A, GND, Y and VCC in that order. Keep the original until Q1 delay, threshold and pulse rejection are verified for both fault paths. U18 has only a reel suffix change.

## KiCad verification

KiCad 10 rechecked the modified project on 17 December 2026. [ERC](Parts-ERC.json) and [DRC including schematic parity and zone refill](Parts-DRC.json) reported zero violations, unconnected items or parity differences with the existing project rule configuration. See the ignored checks in each report, including missing courtyards and footprint filters. The command line could not write Windows preferences but exported all reports successfully.

All 604 reference and pin assignments in the new XML netlist match the earlier export. All 48 new MPN fields agree with the sourcing list. After excluding the new fields and the U18 reel suffix, the PCB content matches the backup line by line. No new fabrication package was generated.
