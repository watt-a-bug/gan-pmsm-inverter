# 1 nF low-side damping refinement

**Fabrication and 320 V operation are on hold.**

This separate KiCad trial starts from the shortened-loop routing copy. Each phase uses a 1 nF C0G capacitor in series with 6.8 Ω between GL and SL, and a 270 Ω high-side transient resistor. The 180 Ω low-side drive and 3.3 nF drive coupling capacitors remain fitted. The new branch layout is carried over from the previous damping trial. The original net and pin assignments were verified, including the 12 V isolated converter at U22.

KiCad 10.0.4 reported zero electrical-rule or design-rule violations, unconnected items or schematic parity mismatches. [ERC](refined-gate-erc.txt) · [DRC and parity](refined-gate-drc.json)

## 320 V results

Both 220 Ω and 270 Ω high-side resistor candidates passed 36 of 36 cases at 0.5 ns. With 270 Ω, peak drain-source voltage was 345.88 V, the highest modeled off-state internal gate voltage was 0.855 V, and simultaneous forward channel current peaked at 0.554 µA. The gate-voltage screening limit is 0.9 V. [270 Ω case results](simulation/refined-gate-320v-results.csv) · [220 Ω case results](simulation/220r-320v-results.csv)

The 270 Ω candidate passed four of six high-inductance cases at 0.1 ns. Phase V still recorded low-side package-pin peaks of 24.33 V at +2 A and 10.67 V at +5.218 A. The corresponding modeled internal low-side gate stayed below threshold. The other two high-side resistor configurations and the added high-side 680 pF branch also left unresolved gate-pin excursions. The four further capacitor and resistance combinations tested on Phase V did not clear both currents. [Six-case comparison](simulation/refined-gate-fine-comparison.csv) · [Phase V component screen](simulation/phase-v-component-margin.csv)

The model uses estimated routing inductance and the vendor's typical Infineon IGI60L1111B1M native subcircuits. It uses solver-computed output points. The difference across timesteps prevents treating the full sweep pass as verification of a hardware fix. Place the Infineon IGI60L1111B1M.lib file beside the decks to reproduce them. [36-case deck](simulation/refined-gate-320v.net) · [Fine-check deck](simulation/refined-gate-fine.net)
