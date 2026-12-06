# Iteration 2 validation

**Fabrication status — hold.** This branch updates the 12 V auxiliary supply. The 320 V switching and hardware checks remain open. GitHub main retains the backed-up REM2A board at [8d1b4be](https://github.com/watt-a-bug/gan-pmsm-inverter/commit/8d1b4bed9d239d2946be6c973d61cfae210c6b24).

## Auxiliary supply

- U22 is RECOM R12C2T12/R-CT. RECOM specifies 1.4 kV DC working isolation, 7.6 kV peak impulse withstand and 8 mm package creepage and clearance. The selected circuit uses the single positive output configuration. The 42.2 kΩ and 11 kΩ feedback divider sets approximately 12.09 V nominal. The design assumes a regulated nominal 12 V source. Check continuous load against the manufacturer's input-voltage and temperature derating.
- VDD1 pin 1 and the input-side return terminate on the auxiliary domain. U22's isolated output return remains on PWR_GND with J20 pin 3 and the GaN COM pins. The board has a four-layer copper keepout beneath the barrier. The recommended SSOP lands are 1.85 mm long with 9.95 mm row-center spacing. Their nominal copper gap is 8.10 mm.
- KiCad 10.0.4 returned zero ERC or DRC findings, unconnected items, or schematic-parity mismatches. An independent XML netlist comparison checked all 36 U22 pads and verified that every pre-existing component other than U22 kept its original net connections. An elevated-spacing DRC diagnostic identified the 8.10 mm local minimum at the converter pads. The saved rule is 8 mm.
- The nominal pad gap leaves 0.10 mm over the CAD rule. Confirm manufactured dimensions and assembly tolerances, the maximum common-mode working voltage and surge under the intended grounding, and the equipment insulation requirements before release.

[RECOM datasheet, insulation and layout](https://recom-power.com/pdf/Econoline/R12C2T12_R.pdf#page=9) · [IEC 61800-5-1 scope](https://webstore.iec.ch/en/publication/62103)

## Simulations

- The ngspice auxiliary rail envelope used an idealized soft-start and current-limited source plus pulsed load. The three modeled operating cases stayed at or above 11.11 V after 12 ms. The 90 mA overload case dropped below the driver's operating range. This model approximates the supply and does not validate its control loop, startup into the assembled board, hardware insulation, or temperature rise. [Rail runner](simulation/run-aux12-envelope.py) · [Rail results](simulation/aux12-envelope-results.csv)
- The 320 V ngspice timing simulation used ideal switches, estimated propagation delays, precharged bootstrap supplies, and a 10 Ω plus 1 mH load per phase. It showed 499.91–500.14 ns of command dead time. It does not model GaN gate ringing or unintended channel conduction. [Timing deck](simulation/pwm-320v.cir) · [Timing results](simulation/pwm-320v-results.txt)
- The earlier vendor-model run at 325 V and −2 A showed unintended high-side turn-on on all three phases. The installed SIMetrix build reported that the program had expired. The Infineon model did not converge in ngspice after a compatibility trial. No gate resistor change from that trial was accepted.

## Release checks

Verify the auxiliary rail through cold and hot startup, switching load, and worst-case input limits. Confirm assembled barrier spacing and insulation under the applicable drive conditions. Reproduce the transient issue with a supported Infineon model and verify the chosen correction with a controlled hardware switching test. Existing capacitor, DC bus, thermal, and fault-trip checks remain part of board sign-off.
