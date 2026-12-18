# Iteration 8B • 18 December 2026

**Hold fabrication and power-up.** Send the [CAM package](../8B-CAM-DFM-HOLD.zip) for manufacturer review only. No physical test, vendor DFM signoff or product certification has occurred.

## Mouser India • 17–18 December snapshot

Direct page or exact search row, INR at the one-piece tier. Recheck stock, suffix, minimum, taxes and freight at checkout. These sourcing options supersede the historical Digi-Key availability notes. Preserve the design MPNs in KiCad. The references below cover all 48 positions reviewed.

|References|Mouser option|Stock shown|₹ each|
|---|---|---:|---:|
|U8|[TLV76033DBZT](https://www.mouser.in/en/ProductDetail/Texas-Instruments/TLV76033DBZT)|124|110.83|
|U16|[TPS3808G33DBVR](https://www.mouser.in/en/ProductDetail/Texas-Instruments/TPS3808G33DBVR)|119|224.52|
|U12–U14|[SN74LVC2G08DCUT](https://www.mouser.in/en/ProductDetail/Texas-Instruments/SN74LVC2G08DCUT)|18545|145.22|
|U18|[SN74LVC1G74DCUT](https://www.mouser.in/en/ProductDetail/Texas-Instruments/SN74LVC1G74DCUT)|246|104.14|
|U21|[AM26LV32EIDRG4](https://www.mouser.in/en/ProductDetail/Texas-Instruments/AM26LV32EIDRG4)|105|252.23|
|U29–U30|[SN74LVC1G17DCKRE4](https://www.mouser.in/en/ProductDetail/Texas-Instruments/SN74LVC1G17DCKRE4)|6206|71.66|
|C1–C3/C17/C20/C21/C31|[C0603C105K3RACTU](https://www.mouser.in/en/ProductDetail/KEMET/C0603C105K3RACTU)|898680|54.46|
|C9/C10/C13|[CL21B475KAFNNNE](https://www.mouser.in/en/ProductDetail/Samsung-Electro-Mechanics/CL21B475KAFNNNE)|199123|87.90|
|C32|[C0805C105K5RACTU](https://www.mouser.in/en/ProductDetail/KEMET/C0805C105K5RACTU)|617958|63.06|
|C50–C57|[GRM155R71C104KA88D](https://www.mouser.in/en/ProductDetail/Murata-Electronics/GRM155R71C104KA88D)|50000|47.77|
|R22–R27/R34/R36/R38/R51/R52/R56/R57|[TNPW060310K0BEEA](https://www.mouser.in/en/ProductDetail/Vishay/TNPW060310K0BEEA)|550298|26.75|
|R41/R43/R45/R48/R50|[RT0603BRD071KL](https://www.mouser.in/en/ProductDetail/YAGEO/RT0603BRD071KL)|92065|9.55|
|R47|[RN73R1JTTD3051B25](https://www.mouser.in/c/?q=RN73R1JTTD3051B25)|Non-stocked|—|
|R64|[TNPW060311K0BEEA](https://www.mouser.in/en/ProductDetail/Vishay/TNPW060311K0BEEA)|Unconfirmed|—|

The original U8 and U16 total ₹335.35. The original DCUR, EIDR and DCKR rows showed incoming quantities only. Use [TI DCUT](https://www.ti.com/product/SN74LVC2G08/part-details/SN74LVC2G08DCUT) for the same DCU package. [TI identifies the U21 G4 suffix as identical](https://www.ti.com/product/AM26LV32E/part-details/AM26LV32EIDR). The [TI buffer package table](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf) lists DCKRE4 under the original family and DCK-5 package. This avoids changing to Q1. Verify fault timing on the assembled prototype. Do not use the previously rejected DP gate or DS34 receiver. For [R47](https://www.digikey.in/en/products/detail/koa-speer-electronics-inc/RN73R1JTTD3051B25/10014931) and [R64](https://www.digikey.in/en/products/detail/vishay-dale/TNPW060311K0BEEA/1606885) the earlier Digi-Key India check showed 3,067 and 10,386 respectively.

## What passed

KiCad 10 with existing rules, including their ignored checks, returned zero ERC, DRC, unconnected or parity findings. All 604 pin assignments, 169 fitted references, 55 unique BOM numbers, 48 custom MPN fields and all footprint names matched. PCB geometry matches the pre-substitution backup. Reused the verified copper geometry after comparison. The hash in I8.json now tracks the current PCB.

Regenerated the schematic PDF and 14 CAM files. All 11 Gerber and two drill streams agreed with the preceding outputs after timestamp removal. Four copper layers, 137 × 135 mm closed outline, 314 matched drills including four nonplated mounting holes, 957 segments and 263 vias. All SMD references had paste and mask records. No via drills intersected SMD pads. See [hashes](cam-manifest.csv) and [assembly](assembly.csv). Neither the stencil aperture design nor the actual copper thickness is established by this check.

## What blocks release

1. **Before PCB order** obtain fabricator review of the actual stack, copper weights, finished via plating, CTI, isolation clearances and creepage exceptions for intended altitude and environment, exposed pads and stencil. Confirm hardware insulation design with the lab. No exact stack or insulation approval is on file.
2. **Capacitor selection** obtain effective capacitance curves for [KEMET](https://search.kemet.com/download/specsheet/C0603C105K3RACTU) C1–C3 and [Samsung](https://product.samsungsem.com/mlcc/CL21B475KAFNNN.do) C9/C10/C13 across gate voltage, temperature, aging and tolerance. Nominal values alone cannot establish the 0.45 µF model assumption or rail ripple. Verify the REF3312 bypass and output network. See [99-case sensitivity](effective-cap-screen.csv). At 325 V, 20 kHz, 4600 rpm, 12 nC and 0.45 µF, minimum modeled VBS is 10.636 V. At 0.20 µF it is 10.386 V, below the 10.4 V design screen.
3. **Startup and protection** the 48 steady regulator corners give minimum input 5.30 V, peak R69 dissipation 0.422 W and estimated peak junction 94.3 °C at 40 °C ambient. All 12 startup cases assuming 55.7 mA total failed the 4.5 V input screen. Confirm actual maximum draw, startup sequencing and ramp before freezing R69. With 300 ns blanking the assumed timing sweep leaves only 35 ns worst case. Verify actual gate transients, trip noise, shutdown, reset, propagation time and dead time on protected hardware. No full transistor-level switching model or measurement is available.
4. **Motor and cooling** the 33 operating points include the 325 V, 3.69 A RMS, 20 kHz case at 5.407 A peak and 88.79% duty. The high resistance and back EMF case reaches 90.62% at 4600 rpm, exceeding the proposed 90% ceiling. 4500 rpm is a model point only. At 40 °C ambient and 100 ns assumed overlap the 2592-case thermal sweep predicts about 124 °C with 35 µm inner copper and 100 °C with 70 µm at 25 W/m²K per face. Both exceed model limits at 10 W/m²K. Confirm airflow, heatsink insulation, temperatures and trip thresholds. 5 A RMS exceeds the modeled trip range.
5. **Before energization** require qualified lab approval of source isolation, voltage ceiling, protection, braking, precharge, discharge and emergency stop. Never directly connect the 560 V trainer. The [49-case bank screen](bank-screen.csv) leaves about 0.71 A additional bank ripple at 120 Hz at 60/40 sharing. Measure actual spectra and current sharing. See [capacitor review](Capacitors.md).

These are numerical screening results. The scripts use the existing motor, thermal and gate assumptions. Run release_screen.py from Review to check the CAM, netlist and BOM and regenerate the bootstrap sensitivity table.
