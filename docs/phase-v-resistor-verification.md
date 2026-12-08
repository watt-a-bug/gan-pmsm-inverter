# Iteration 2 Phase V resistor trial

**Fabrication and 320 V operation remain on hold.** Verification was performed on December 8, 2026.

## Schematic and PCB checks

The starting 270 Ω schematic passed KiCad 10.0.4 ERC. Its exported netlist matched the earlier trial on all 535 pin-to-net assignments. The review covered the gate-drive signals, shunt returns, low-side damping branches and supplies for all three phases, as well as the controller connections.

The trial replaces R6 with 255 Ω in Phase V. The 0402 footprint, copper, pin-to-net assignments and component count are unchanged. The low-side series damping remains 1 nF and 6.8 Ω. KiCad returned zero ERC findings, zero DRC violations, zero unconnected items and zero schematic-to-PCB mismatches under the saved project rules. See the [ERC log](simulation/final-erc.txt) and [DRC and parity log](simulation/final-drc.json).

## 320 V transient checks

The 0.5 ns 320 V sweep passed all 36 cases at nominal component values. It covered all three phases, both current polarities, two load magnitudes and three parasitic estimates. The worst off-state gate peak was 0.854 V, the worst device VDS was 345.9 V and the worst forward overlap was 0.55 µA. Every case also met the switch-node commutation and settled-current criteria. See the [full sweep results](simulation/full-phase-v-255.csv).

The [full sweep deck](simulation/full-phase-v-255.net), [0.1 ns deck](simulation/fine-phase-v-255.net) and [resistor tolerance deck](simulation/phase-v-255-tolerance.net) expect the Infineon SIMetrix model in the same directory as the deck, named `IGI60L1111B1M.lib`.

The six 0.1 ns nominal checks covered the high-inductance estimate on all three phases at +2 A and +5.218 A. All six were below the 0.9 V off-state gate criterion through the checked edge. Phase V peaked at 0.192 V and 0.200 V at the package gate pin. The highest device VDS across the six checks was 327.1 V. See the [0.1 ns results](simulation/fine-phase-v-255.csv).

The separate ±1% resistor tolerance check failed both endpoints for Phase V at +2 A. The package-pin peaks were 29.04 V at 252.45 Ω and 23.01 V at 257.55 Ω. The modeled internal gate remained below 0 V in both cases and forward overlap remained below 100 mA. Phase V at +5.218 A passed at both endpoints. See the [tolerance results](simulation/phase-v-255-tolerance.csv).

Changing solver settings in the 270 Ω control changed the spike amplitude sharply. The spike appears in the modeled package-pin voltage while the internal gate remains negative. This establishes sensitivity to solver settings and resistor value. Its physical origin remains unresolved, and the 255 Ω trial lacks tolerance margin at +2 A. See the [Gear control](simulation/control-tight-gear.csv), [trapezoidal control](simulation/control-tight-trap.csv), [high-side resistor screen](simulation/high-drive.csv) and [damping resistor screen](simulation/damping-resistor.csv).

## Schematic printing

The [six-page A4 schematic](Iteration%202%20schematic%20-%20A4%20tiled.pdf) includes overlapping tiles in black and white. Print landscape at actual size and follow the row and column labels. The pages carry the fabrication hold.
