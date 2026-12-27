# X.B · Does a better heat pattern help detect an internal defect?

Synthetic benchmark, 27 December 2026. [Code](../checks/thermal.py) · [Full output](../results/thermal.txt)

## Decision

Test **optimized heating on a regular sensor grid** before buying more sensors. On this small simulation the grid was competitive after calibration correction. The generic heat leakage criterion found the same grid, with no demonstrated advantage. A dense camera, manufacturing variability and acquisition overhead could all change the recommendation.

## Plate and budget

We simulate a dimensionless insulated 16 by 6 cross-section. A reduced vertical conductance across a horizontal segment represents a contact resistance. Grid cells use a symmetric nearest-neighbor heat equation. For cell spacing h and diffusivity k the coupling across the segment is $k/(h^2+Rh)$ instead of $k/h^2$. Uniform loss adds a scalar to the diagonal. The first cell layer approximates surface excitation and readout. This model omits optical absorption profiles, camera blur, lateral material variation, three-dimensional heat spreading and reset time.

Each test uses four idealized independent pulses, three fixed surface patches and three delays (2, 5 and 11), for 36 scalar readings. Each of eight patches receives total weight .5 over the four pulses. Uniform flash uses 1/8 everywhere. Structured patterns put 1/4 on four patches and zero elsewhere, then illuminate the complement. All obey the same cap and total energy, but flash has lower instantaneous peak. We enumerate 595 pairs of different complementary masks and 56 sensor triples, giving 33,320 configurations. No physically calibrated flux or temperature limit has been tested.

The objective maximizes the minimum Euclidean distance of a defect response from the healthy reference over the training set. This is a detection objective under equal independent noise. It does not optimize location recovery. Pivoted QR selects independent columns of the training response matrix. A second comparison that uses only the healthy plate selects the surface rows that minimize the worst unobserved energy from eight initial probes in the healthy model. At unit mesh spacing the lag-two Gram of the full evolved inputs is the measured lag-four response by the semigroup identity. A detector observes only its selected surface rows.

Train at spacing 1, depths 1, 2, 3, half-width 2, resistance 5, unit diffusivity and no loss. Test at spacing .5, depths 1.5 and 2.5, half-widths 1.5 and 2.5, resistance 4, diffusivities .87 and 1.13, loss .002. Both use centers 4, 8 and 12. Thus 24 test conditions change the physics and mesh but retain the three possible locations. No unknown location outside the dictionary is tested.

## Readout and stress test

The detector uses the largest of nine normalized training-template inner products. Thresholds target 5% false positives on 12,000 nominal healthy Gaussian draws. We test on 4,000 new null draws and 600 noise draws per defect condition. Shared draws permit paired comparisons. These are simulation replicates, not independent physical parts.

First grant an exact healthy reference for each condition. With independent noise standard deviation .004 per differenced reading, uniform flash/grid detects 86.58%, balanced random patterns with QR average 89.72% across 80 designs, and the optimized design detects 92.51%. The latter chooses exactly the QR sensor set. At .0006 all three essentially saturate. See the output for .002 and .006.

Then use one nominal fine-grid reference, with mismatched diffusivity and a shared gain uniform on [.97,1.03] per trial. Without correction the optimized design gives **48.20% false positives**. We subtract the nominal healthy response and project both residuals and templates away from the nominal reference and its finite-difference diffusivity derivative before scoring. The same two calibration directions are available to each design. Their accuracy and measurement cost are assumed here.

| Corrected design, noise .004 | False positives | Detected | Detected and localized | Worst condition detected |
|---|---:|---:|---:|---:|
| Flash, regular grid | 5.45% | 76.69% | 76.06% | 27.83% |
| Balanced random, QR (mean) | 5.31% | 78.48% | 77.31% | 27.14% |
| Optimized heating, regular grid | 4.57% | 83.99% | 83.19% | 40.00% |
| Joint optimization | 5.15% | 83.66% | 83.01% | 32.67% |
| Joint optimization after projection | 5.50% | 84.10% | 82.20% | 37.67% |

The final row was designed after seeing the drift failure. It needs fresh validation. The observed false positive rates differ slightly. The small differences among optimized variants do not support a ranking. Detection remains poor on some conditions. These results do not establish the 25% cost-saving target in the program.

For the regular grid, use zero-based sensors 1,4,6. The script prints the four masks in acquisition order. A real trial should charge calibration shots, temperature recovery and alignment overhead to the method. Blind by specimen and batch, change defect locations, include anisotropy and unknown surface coatings, and compare receiver operating curves at common false-positive rates. Reject the approach if the same budget spent on flash averaging or a dense camera does as well.

**Prior work.** [Lecompagnon et al.](https://doi.org/10.1038/s41598-023-30494-2) motivate balanced structured heating. [Manohar et al.](https://arxiv.org/abs/1701.07569) motivate pivoted QR. These baselines adapt their ideas to a finite synthetic dictionary. They are not replications of published experiments.
