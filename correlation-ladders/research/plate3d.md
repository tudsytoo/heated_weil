# X.B.2 · A three-dimensional stress test for thermal inspection

[Simulation](../checks/plate3d.py) · [Output](../results/plate3d.txt) · [Previous 2D benchmark](thermal.md)

**Bench recommendation.** Compare four complementary half-field exposures (top, bottom, left, right) with four equal-energy uniform flashes. Use the same 16 surface patches and the same time samples. The simple pattern beat the original optimized pattern on the first off-grid test. A revised objective selected these same four halves from 2,556 designs. The follow-up did not establish a clear winner between the two structured designs.

## Forward model and budgets

Use a 12 by 12 by 6 insulated grid, unit spacing and uniform loss .002. Nearest-neighbor diffusivity k is reduced to $k/(1+R)$ across a buried horizontal ellipse to model an imperfect thermal contact. The time evolution is a sparse matrix exponential. The top face is divided into 16 patches, each 3 by 3 cells. Each shot deposits unit energy in the top layer and temperature is averaged over each patch at delays 1, 3 and 8. There are 192 readings. Flash assigns 1/16 to each patch. The structured designs assign 1/8 to each of eight patches, then illuminate the complement. Two such pairs give the same integrated input at every patch. The peak cap is common but flash uses half the peak. A full thermal reset is assumed after each shot. These are dimensionless units.

The design library combines four regular cuts and 68 seeded random balanced cuts. We train on circular contacts at nine centers from coordinates 3, 6 and 9, two depths 2 and 3, radius 2.1 and resistance 5. The original objective maximizes the smallest projected defect norm, after removing the nominal healthy response and its diffusivity derivative. It scores detection alone. A bank of 18 normalized matched filters reports the highest score and corresponding center. The threshold is the 95th percentile on 3,000 simulated null observations. A separate 3,000 estimate the false positive rate. There are 100 draws per defect case. Gain drift is uniform within ±3% for each trial and ±1% independently per patch, constant across all delays and patterns. Gaussian readout noise is independent. Designs share draws for comparison.

## First test and follow-up

The first 32 cases use centers at coordinates 4 and 8, both depths, diffusivities .9 and 1.1, radius 1.9, resistance 4 and two axis ratios. At noise .0001 the original projected method yielded the following percentages. Localization requires detection and Euclidean center error at most two cells.

| Pattern | False alarms | Detected | Detected and localized |
|---|---:|---:|---:|
| Flash | 4.87 | 53.69 | 25.88 |
| Random balanced, mean of 30 | 5.07 | 58.64 | 28.14 |
| Original optimized | 5.37 | 60.28 | 23.78 |
| Four half fields | 5.37 | 62.94 | 37.87 |

The original optimization missed an important issue. A large signal can look like the signal from a different position. In the follow-up, approximate the noise covariance by adding the outer products of the diffusivity, overall gain and patch gain perturbations to the white-noise covariance. Whiten the templates and data. For each training template maximize, in geometric mean across the set, the product of its whitened norm and its score advantage over the best wrong-location template. The optimization uses .0001 noise. This choice followed inspection of the first results and is exploratory.

The new design is exactly the four half fields. A second simulation uses six fresh centers, two depths, diffusivities .92 and 1.08, radius 2, resistance 4.5 and new aspect ratios and noise draws, giving 48 cases. The detector keeps its original location dictionary. These cases also change defect severity, so averages across the two test sets are not measures of algorithmic improvement. All methods in the table below use whitening and the original calibration population.

| Noise | Pattern | False alarms | Detected | Detected and localized |
|---|---|---:|---:|---:|
| .0001 | Flash | 4.57 | 76.08 | 46.69 |
| .0001 | Four half fields | 4.90 | 80.67 | 52.21 |
| .0001 | Original optimized | 4.73 | 80.56 | 53.25 |
| .0003 | Flash | 4.83 | 25.83 | 9.71 |
| .0003 | Four half fields | 5.50 | 32.83 | 13.77 |
| .0003 | Original optimized | 5.13 | 33.44 | 13.67 |

At .0006 in the first test the four half fields detected only 8.28% at 5.03% false alarms. Spatial coding alone did not rescue the task. At .0003 even the revised method is too weak for reliable inspection.

## What this justifies

The candidate hardware comparison requires a flash source and a movable half mask or programmable illumination. Measure absorbed energy, peak temperature and reset times. Register the mask and camera, blind the test by physical coupon, vary surface coatings, randomize shot order and include independent cadences of gain drift. Compare against repeated flash at matched acquisition time and matched false alarm rate. The current model has no mesh refinement, calibrated units, optical blur, measured detector covariance or physical test. A dense receiver and multiple independent resets are assumptions. The useful finding is the specific low-complexity experiment to try, not a new inspection technology or a validated accuracy figure.
