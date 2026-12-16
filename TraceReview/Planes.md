# 5 A inner-plane review

The wider DC bus in Iteration 6 cuts the estimated W-leg feed loss by **18.5%**. A narrow section remains at the U-stage via cluster. Review local current crowding and actual copper thickness before printing.

## Plane-only drop at 5 A, mV

| Board and plane | Grid mm | U | V | W |
|---|---:|---:|---:|---:|
| I5 DC+ | 0.30 | 16.49 | 34.14 | 46.64 |
| I5 DC+ | 0.20 | 16.84 | 34.54 | 47.16 |
| I6 DC+ | 0.30 | 16.28 | 29.83 | 38.01 |
| I6 DC+ | 0.20 | 16.63 | 30.16 | 38.42 |
| I5 return | 0.30 | 3.29 | 3.97 | 5.14 |
| I5 return | 0.20 | 3.43 | 4.13 | 5.30 |
| I6 return | 0.30 | 3.29 | 3.97 | 5.14 |
| I6 return | 0.20 | 3.43 | 4.13 | 5.30 |

Each case uses a single 5 A injection at a stage via cluster and the corresponding J20 contact. Other stage clusters float as local equipotentials. Each column is a separate test. The W DC plane alone dissipates approximately 236 mW on I5 and 192 mW on I6 under these assumptions. Actual switching currents depend on duty, motor load and DC-link capacitors.

![I5 DC feed to W](I5-DC_BUS_POS.png)
![I6 DC feed to W](I6-DC_BUS_POS.png)

Purple indicates the J20 reference. Red shows the largest voltage difference in each W test. Each image uses its own scale. Colors show voltage, not temperature.

## Cross sections

Gross copper measured in vertical slices through the KiCad filled DC+ polygon at 0.01 mm X intervals. These sections screen geometry and may differ from widths normal to the actual current flow.

- X = 92.59 mm improves from 1.424 to 5.467 mm. Between X = 80 and 110 mm, the I6 minimum becomes 2.726 mm at X = 95.77 mm.
- X = 78.74 mm remains 2.299 mm gross in both boards. Subtracting three nominal 0.30 mm drilled holes leaves 1.399 mm in that slice. At 35 µm copper, forcing the entire 5 A through this section would average 102 A/mm². Actual spreading into plated barrels and parallel outer lands requires a 3D model or physical measurements. Evaluate additional bus width at this location without reducing clearance.
- Confirm the actual **inner** foil thickness. At 18 µm the same sheet model multiplies resistance by 35/18, taking I6 W feed drop to roughly 74.7 mV.

## Reproduction and limitations

Run audit.py and extract.py separately with the revision number using KiCad 10 Python. Then run mesh.py with the same number and neck.py without arguments using NumPy, SciPy and OpenCV. Each I5 or I6 HTML contains the board digest and the complete track and via audit. JSON row calculations use the default assumptions.

The solver rasterizes filled planes and approximates same-net land rings, with contact radii rounded to grid points and at least one grid cell of annulus. It solves the four-neighbor resistor network by sparse LU with 0.4926 mΩ per square at 20 °C and 35 µm. The two grid resolutions show sensitivity to discretization. Sub-grid holes and rasterized boundaries affect the result. No barrel, outer trace, component, thermal, frequency-dependent or insulation effects enter this plane-only estimate. A 20 kHz circuit simulation is a separate analysis. Review conductor heating against the [IPC-2152 scope](https://www.ipc.org/TOC/IPC-2152.pdf#page=5) using the finished stackup.
