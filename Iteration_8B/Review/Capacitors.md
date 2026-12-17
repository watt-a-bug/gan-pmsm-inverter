# Iteration 8B · capacitor selection and protection review

C4 and C58 are Nichicon UCY2W101MHD, 100 µF ±20%, 450 V each. Both positive terminals go to DC_BUS_POS and both negatives to PWR_GND. The bank stays at **450 V rated**, never 900 V. Neither this rating nor the simulated corners authorize operation above the 325 V target.

## Mechanical fit

The [Nichicon UCY catalog](https://www.nichicon.co.jp/series_items/catalog_pdf/ja/pdf/xja043/ucy.pdf) gives the mechanical tolerances and correction factors on page 1 and the ordering code on page 6. Each nominal 18 × 35.5 mm can uses 7.5 mm pitch and 0.8 mm leads. The PCB has 1.2 mm plated holes and 21 mm center spacing, leaving 2.5 mm between maximum 18.5 mm bodies before placement tolerances. Maximum case length is 37 mm. Confirm finished holes, pressure vent clearance, lead forming, support and connector access with actual samples. The generic 3D model is illustrative.

## Ripple and heat

Each part is rated 0.835 A RMS at 105 °C and 120 Hz. A factor of 1.8 at 10 kHz gives a 1.503 A screen per capacitor. Use that factor as an assumption for the 20 kHz band, pending confirmation. The table does not explicitly rate 20 kHz. The 100 kHz factor was not used.

The matched motor case gives 2.152 A AC link RMS before rectifier ripple. Assigning that entire current to the pair gives 1.076 A per part at equal sharing and 1.291 A in the heavier part at 60/40. At 70/30 the heavier part sees 1.507 A, already outside this screen. The actual split is unknown.

[49 cases](bank-screen.csv) apply a 120 Hz equivalent RMS approximation. The model combines the switching RMS divided by 1.8 and an independent low frequency RMS divided by 1.0 in quadrature, then applies the indicated worst share to both. At 60/40 only about 0.71 A additional total bank low frequency RMS remains before the calculated threshold. The calculation assumes 120 Hz or comparable low frequency ripple. Lower frequencies, pulse edges, sidebands, impedance and unequal temperature can reduce margin. Require measured spectra, individual can temperatures, lifetime and vendor review. The board thermal simulation does not establish capacitor core temperature.

## Stored energy and fault limits

[Discharge sweep](dc-link.csv) includes 0.3 µF of local capacitors, bulk tolerance and the existing four series 56 kΩ bleeders. At 325 V the ideal nominal 200.3 µF link stores 10.58 J and reaches 60 V in 75.8 s. At 357.5 V, 240.3 µF and +1% resistance the model gives 15.36 J and 97.0 s. The model assumes an intact bleeder and disconnected source with no backfeed. Never use these times to declare the circuit safe. Qualified staff must verify de-energization.

[Ideal charge cases](precharge-screen.csv) use a hypothetical 100 Ω resistance to compare charge time only. No precharge hardware is selected. Recheck inrush, pulse energy, repeated starts, discharge interlock, regenerative clamping and DC fault protection with the actual source. The trainer label of 560 V exceeds the bank rating. Keep the board on hold.
