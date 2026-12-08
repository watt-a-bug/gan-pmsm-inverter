# Low-side gate damping trial

**Fabrication hold.** This separate KiCad project starts from the compact loop-routing revision. It keeps the 180 Ω and 3.3 nF drive networks. Each phase adds a 680 pF C0G capacitor in series with 2.2 Ω between the low-side gate and its local power-source pin. C107–C109 and R105–R107 are the six new parts. A project-local resistor land pattern provides 0.24 mm copper separation. Assembly qualification is open. The isolated rail still uses U22, RECOM R12C2T12/R-CT.

## KiCad

KiCad 10.0.4 reports zero ERC findings, DRC violations, unconnected items or schematic-parity mismatches. The original pin-to-net assignments all match the compact loop-routing revision.

[ERC](damped-gate-erc.txt) · [DRC and parity](damped-gate-drc.json)

## 320 V switching screen

The 36-case sweep at 0.5 ns passed all cases. The low-side off-state pin peaked at −0.104 V, peak drain-source voltage was 342.31 V, and simultaneous forward channel current peaked at 6.44 nA.

The separate 0.1 ns high-inductance screen covered +2 A and +5.218446 A on phases U, V and W. At +2 A the U and W low-side gate-pin values met the 0.9 V screen, but those two runs showed switch-node samples above 2.7 kV and drain-source estimates above 600 V. Phase V still showed an 11.32 V low-side gate-pin spike. At +5.218446 A the low-side package-pin peaks ranged from 15.54 V to 36.39 V. The modeled internal low-side gate stayed negative in the fine runs and the overlap checks remained below the 100 mA screen. The simultaneous waveform discrepancies and sensitivity to timestep leave the transient unresolved.

The model uses the vendor typical Infineon IGI60L1111B1M library and a 3 nH estimate for the new damping branch. No field extraction or bench validation is included. The decks use solver-computed output points. Place the Infineon IGI60L1111B1M.lib file beside the deck to reproduce them.

[36-case results](simulation/damped-gate-320v-results.csv) · [0.1 ns results](simulation/damped-gate-fine-results.csv) · [36-case deck](simulation/damped-gate-320v.net) · [Fine-check deck](simulation/damped-gate-fine.net)

## Auxiliary converter comparison

The RECOM RFM datasheet lists RFM-0505S at 5 V input and 5 V output. The 1 kV DC figure is a one-second isolation withstand test for functional insulation. The datasheet gives no continuous DC working voltage across the barrier. The trial uses the existing 12 V converter.

[RECOM RFM datasheet](https://recom-power.com/pdf/Econoline/RFM.pdf)

## Follow-up damping comparison

The 0.1 ns, 320 V high-inductance checks covered all three phases at +2 A and +5.218446 A. The 470 pF and 15 Ω branch passed zero of six cases. The 1 nF and 6.8 Ω branch passed two of six, including Phase V at +2 A. Phases U and W at +2 A still peaked at 14.21 V and 13.54 V. The six-case 680 pF and 2.2 Ω control reproduced every recorded metric exactly using the native model definitions recovered from the earlier SIMetrix logs. The alternative components remain simulation candidates. Fabrication and 320 V operation stay on hold.

[Fine-timestep comparison](simulation/dec08-fine-damping-comparison.csv)
