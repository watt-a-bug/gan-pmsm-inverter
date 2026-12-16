# GaN motor drive | Iteration 6

**Engineering prototype. Hold fabrication and energization.** Open [Iteration 6](Iteration_6/Iteration_6.kicad_pro) in KiCad 10. The 137 x 135 mm four-layer layout retains all 476 pad assignments from Iteration 5. The saved ERC and DRC checks reported zero findings, zero opens and zero schematic differences under the configured rules.

![Top view](Iteration_6/top.png)

## 325 V DC and 20 kHz PWM

The nominal DC link is 325 V. The motor plate matches the [Motor Power Company TETRA 85SR2.2 winding 14 table](https://www.artisantg.com/info/Motor_Power_M_T85_SR_3_2_E_L_12_003_A_09_25_104_Datasheet_202022416541.pdf#page=13). The manufacturer gives 3.69 A RMS as continuous stall current. Operation at that current and 4,600 rpm is a simulation scenario. The continuous torque envelope still needs confirmation.

| Simulated condition at 4,600 rpm | Low-side peak A |
|---|---:|
| 325 V, 3.69 A RMS target, centered SVM | 5.400 |
| 292.5 V | 5.367 |
| 357.5 V | 5.428 |
| Sinusoidal PWM at 325 V | 5.506 |
| 10% higher current target at 325 V | 5.922 |
| 5 A RMS overload at 325 V | 7.251 |

The baseline leaves 0.600 A to the nominal 6 A shunt threshold and 0.345 A to the lowest positive trip estimate in [the sensitivity study](Checks.json). A 10% overload can exceed that corner. Threshold comparisons exclude filter dynamics and noise. No protection values were changed.

Run Python 3 with NumPy from Simulation325 using python model.py. It regenerates [all 19 cases](Simulation325/data.json) and a local waveform file. The 48 V case is voltage limited and skips transient calculation. The switching model solves a floating star load with sinusoidal back EMF at prescribed speed. It uses four poles, 36 V RMS line-to-line per krpm, 3.07 ohm and 6.57 mH line-to-line, plus estimated 0.129 ohm per phase for inverter conduction. Results use a full repeating interval after 30 ms settling. Startup, dead time, feedback, regeneration, device parasitics and thermal behavior are outside this model.

## Outstanding review

See the [Iteration 6 trace audit](TraceReview/I6.html), [plane study](TraceReview/Planes.md) and [prior electrical review](IndependentReview.md). The floating gate spacing finding prompted new layout rules and rerouting in Iteration 6. The earlier 5 A RMS evaluation is an overload screen. The Hall divider, fault timing, restart, connector pinout, actual insulation and thermal performance remain open. Verify bus ripple, regeneration and switching overshoot before assessing voltage margins. C4 is marked 450 V, giving a nominal difference of 125 V at 325 V, with no surge or derating allowance included. No hardware validation is claimed.
