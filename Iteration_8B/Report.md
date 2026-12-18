# Engineering review • Iteration 8B

**18 December 2026** • [Latest fabrication checks, release blockers and Mouser sourcing options](Review/Preflight.md). This supersedes earlier stock and price estimates.


## 325 V inverter review — Hold fabrication and power-up

### Design basis

Iteration 8B retains a 325 V nominal DC bus, a 20 kHz PWM target and 3.69 A RMS motor nameplate current. The numerical model uses 4600 rpm. Neither the source nor the assembled board has passed a hardware test.

### Changes to the board

R70 through R75 add 68 kΩ from each gate to its own source. The upper returns are the phase nodes, and the lower returns are the shunt tops. U29 and U30 condition POWER_TRIP_N and HALL_OC_N before U18 pin 6 and U20 pin 2. Each uses a separate local 3.3 V domain with a 100 nF bypass.

### Layout and assembly

The auxiliary input zone clearance rule increases to 8.5 mm. The 8 mm creepage rule remains. Two vias were moved away from C35. The copper audit covers 957 segments and 263 vias. All 314 drill hits matched. Check both faces for assembly, including U29, U30, C56 and C57.

### KiCad checks passed

ERC, layout violations, parity warnings and unrouted counts are zero. The two unused pin 1 pads on U29 and U30 each have a unique local name, an explicit no-connect marker and no copper route. The independent audit matched all 604 endpoints and confirmed both pads remain isolated. The project rules remain active.

### Scope

Prior independent AI checks covered gate and fault circuits, insulation and capacitor suitability. See Review/Datasheets.md, FullDRC.json, Review/pin-map.csv and the assembly map for evidence. No hardware or supplier sign-off is implied.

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

At 325 V with elevated resistance and back EMF, 4500 rpm requires 89.80% duty. At 4550 and 4600 rpm the estimated duty exceeds the proposed 90% ceiling. See speed325.csv. This is a model boundary, not an approved speed. No frequency or speed limit has been validated. The gate transient approximation includes 68 kΩ.

## Release checklist — Evidence still needed

### Laboratory supply

The 220 V and 240 V DC supplies cannot deliver the target. The photographed 415 VAC trainer is labeled 560 V DC, 45 A. This is above the 450 V C4 rating. Do not connect it directly. A standard variac alone provides no galvanic isolation or guaranteed DC ceiling. The exact Semikron trainer manual was unavailable.

### Source approval

Have qualified laboratory staff establish the maximum unloaded, loaded and transient voltage, isolation and grounding, available fault current, protective disconnect, current limiting, DC fuse interrupt capability, precharge, verified discharge, braking and emergency stop. Keep the enclosure closed and de-energized pending approval.

### DC-link bank

C4 and C58 each use Nichicon UCY2W101MHD, 100 µF at 450 V. A 60/40 share of the modeled switching ripple gives 1.29 A in the heavier capacitor against a provisional 1.50 A screen. At 70/30 it exceeds the screen. Confirm spectrum and heating. The bus now stores 10.58 J nominal. Ideal time to 60 V is 75.8 s. Verify absence of voltage independently.

### Gate and protection tests

Confirm local gate voltages and timing, overshoot, damping, trip noise and delay, supervisor sequencing, regulator startup and fault reset recovery. U29 and U30 preserve logic polarity but introduce delay. Validate the independent shutdown path and dead time before enabling motor operation.

### Fabricator and procurement

Review the exposed pads, stencil, creepage exceptions, CTI, altitude, copper thickness, dielectric and thermal constraints with the fabricator. The India BOM has indicative prices for 158 of 169 fitted positions. Do not order from Fab-HOLD. Earlier reports are archived context only.

[Capacitor review](Review/Capacitors.md) · [Datasheets](Review/Datasheets.md) · [Chemi-Con KXJ](https://www.chemi-con.co.jp/products/relatedfiles/capacitor/catalog/KXJLL-e.PDF) · [Nichicon UCY](https://www.nichicon.co.jp/series_items/catalog_pdf/ja/pdf/xja043/ucy.pdf)

Board SHA-256 781b7736809cb5eb92ad2e0d32d19a1cec0358508ccf475115fdfd5f72454cc5
