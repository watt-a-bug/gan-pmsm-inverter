# Iteration 2 loop revision

**Fabrication hold.** This is a separate KiCad copy of `100c36e`.

## Routing

- The existing RC gate networks use 180 Ω transient resistors and 3.3 nF coupling capacitors. Both gate paths on all six channels are shorter. The transient paths decreased by 0.412–1.602 mm.
- On each phase, the dedicated power trace from the centre of the GaN source pad row to the shunt source pad decreased from 4.926 mm to 4.089 mm. The revised branch uses 1 mm copper throughout. The separate current-sense branches remain connected as before.
- The isolated 12 V rail uses U22, RECOM R12C2T12/R-CT. The schematic net and pin connections match the base revision.

[Routing measurements](loop-revision-routes.csv)

## KiCad

KiCad 10.0.4 reported zero ERC findings, DRC violations, unconnected items and schematic parity mismatches with the project rules and refilled zones.

[ERC report](loop-revision-erc.txt) · [DRC and parity report](loop-revision-drc.json)

## 320 V switching screen

The SIMetrix deck uses the original Infineon IGI60L1111B1M model. It covers three phases, both polarities of 2 A and 5.218446 A, and three parasitic estimates per operating point. It uses a 12 V driver supply, nominal component values, and solver-computed output points at 0.5 ns intervals. The changed gate-branch and shunt-branch inductances are scaled by the respective CAD path length ratios. Package parasitics and the DC-link drain inductance estimates are retained. The PCB trace estimates do not include a field extraction or bench correlation.

The simulation checks off-state gate voltage at the package pins and inside the model, overlap of forward channel currents, drain-source voltage and intended commutation. The gate-voltage screen uses 0.9 V and the overlap screen uses 100 mA.

[SIMetrix deck](simulation/loop-revision-320v.net). Obtain the IGI60L1111B1M.lib file from Infineon and place it beside the deck.

The sweep completed all 36 cases. Thirty-three passed. The three +2 A high-inductance cases exceeded the low-side off-state package-pin gate-voltage screen on phases U, V and W, respectively peaking at 4.911 V, 4.885 V and 5.142 V. The worst internal off-state gate peak was 0.536 V, peak drain-source voltage was 345.818 V, and the highest simultaneous forward channel current was 6.44 nA. The board remains on fabrication hold.

[Results for all 36 cases](simulation/loop-revision-320v-results.csv)
