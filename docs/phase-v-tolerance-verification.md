# Iteration 2 Phase V tolerance investigation

**Fabrication and 320 V operation remain on hold.** December 8, 2026.

## KiCad

This separate copy retains the 255 Ω 0402 at Phase V R6 and the existing 1 nF and 6.8 Ω low-side damping network. No parts were added. The schematic, PCB, project file and both library tables match the 255 Ω trial byte for byte. KiCad 10.0.4 reported zero ERC findings, zero DRC violations, zero unconnected items and zero schematic parity findings under the saved project rules. The reports list the checks excluded by those rules. See [ERC](simulation/phase-v-tolerance-erc.txt) and [DRC](simulation/phase-v-tolerance-drc.json).

## Model changes and criteria

The earlier fine deck printed points at 0.1 ns and allowed a maximum solver step of 0.5 ns. The new fine runs set both fields to 0.1 ns. The full 36-case sweep uses a 0.5 ns maximum solver step and 0.5 ns printed points over 7.5 µs. [SIMetrix transient command reference](https://help.simetrix.co.uk/8.3/simetrix/simulator_reference/topics/commandreference_dot_tran.htm)

The earlier deck placed a 1 fH placeholder in series with the 2.7 kΩ low-side DC gate resistor. In the ideal-connection trial, the simulation connects that resistor directly between the same two effective nodes. The control deck compares the original 1 fH with an illustrative 1 nH. The latter is a sensitivity check. The board's 5.091 mm Phase V low-side DC gate path has no field-extracted inductance in this trial. The Infineon package model and the other PCB parasitic estimates are retained.

The fine checks compare the package-pin and modeled die off-state gate peaks with 0.9 V, device VDS with 600 V and modeled forward-channel overlap with 100 mA. The nominal 36-case audit also checks commutation and settled phase current.

## 36-case 320 V sweep

All 36 nominal cases passed at 0.5 ns with the ideal connection, covering the three phases, both current magnitudes and polarities, and three parasitic estimates. The worst off-state gate peak was 0.854 V, the worst VDS was 345.9 V, and the worst forward overlap was 0.55 µA. The fine checks and tolerance results below govern the hold. See the [complete sweep results](simulation/full-phase-v-255-ideal.csv).

## 0.1 ns and DC branch results

| Phase V R6 at +2 A | Original 1 fH | Ideal connection | Illustrative 1 nH |
|---|---:|---:|---:|
| 252.45 Ω | 29.19 V | 29.19 V | 13.44 V |
| 257.55 Ω | 23.01 V | 23.01 V | 20.28 V |

The values are low-side package-pin gate-to-source peaks. Both R6 endpoints exceeded 0.9 V in all three branch variants. Each exceedance occupied a single printed point under the 0.1 ns checks. The modeled die gate stayed negative, and device VDS and forward-channel overlap stayed within their limits. The 1 fH placeholder did not cause the spikes by itself. See the [control values](simulation/dc-branch-control.csv), [control excursions](simulation/dc-branch-control-excursions.csv), [fine and tolerance values](simulation/fine-and-tolerance.csv) and [fine excursions](simulation/fine-and-tolerance-excursions.csv).

At +5.218 A both Phase V endpoints passed, as did Phase V at nominal 255 Ω at both loads. Five of six nominal cases passed the fine package-pin gate check. Phase U at +5.218 A also produced a one-point 9.85 V package-pin excursion with its internal gate below threshold.


## Damping resistor screen

The 3.3 Ω, 4.7 Ω and 10 Ω substitutions for Phase V R106 were tested with the same 1 nF capacitor and the illustrative 1 nH DC-branch inductance. All six combinations exceeded the 0.9 V package-pin limit at Phase V +2 A. The substitutions were excluded from the KiCad copy. See the [screen deck](simulation/damping-tolerance-screen.net), [results](simulation/damping-tolerance-screen.csv) and [excursion audit](simulation/damping-tolerance-screen-excursions.csv).

## 50 ps package-pin cross-check

With the original 1 fH branch, changing both the output interval and maximum time step to 50 ps moved the peaks and increased them to 50.61 V and 46.69 V. Both endpoints had two consecutive printed points above 0.9 V, spaced 50 ps apart. Subtracting the separately printed gate and source voltages agreed with the differential gate trace to within 7 nV. The modeled die gate remained negative, with forward-channel overlap below 7 nA. The package-pin waveform did not converge across these time steps, and its physical origin remains unverified. The 255 Ω part remains a nominal trial on hold. See the [50 ps deck](simulation/package-probe-control.net), [results](simulation/package-probe-control.csv) and [probe comparison](simulation/package-probe-control-excursions.csv).

## Decks

The [full sweep](simulation/full-phase-v-255-ideal.net), [fine sweep](simulation/fine-and-tolerance.net) and [inductance control](simulation/dc-branch-control.net) reference the locally supplied Infineon SIMetrix model under the filename `IGI60L1111B1M.lib`. The [prior verification report](phase-v-resistor-verification.md) records the original 255 Ω baseline.
