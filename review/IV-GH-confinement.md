# Confinement and three heights

This revision builds on [the earlier tilted tests](IV-GH-tilted-tests.md). It replaces the single-zero threshold 0.191 and the earlier radius of four million. All statements concern the fixed level-one form and asymptotic conventions of IV.G. No explicit starting height or comparison with a published record is claimed.

## The three advances

**Separate coordinates.** Let $L=\log t$, with a positive zero ordinate $t$ and depth $x_0=(1-\beta_0)L$. Each row gives one companion satisfying both stated bounds. The depth is $x=(1-\beta)L$ and the offset is $|y|=L|\gamma-kt|$ at the indicated multiple.

| Function | Center | Upper limit on target depth | Depth below | Offset below |
|---|---|---:|---:|---:|
| Standard | $3t$ | 0.205 | 180 | 240 |
| Standard | $3t$ | 0.200 | 60 | 80 |
| Standard | $3t$ | 0.194 | 30 | 40 |
| Symmetric square | $2t$ | 0.205 | 18 | 24 |
| Symmetric cube | $t$ | 0.205 | 20 | 26 |
| Symmetric square | $2t$ | 0.242 | 140 | 186 |
| Symmetric cube | $t$ | 0.292 | 350 | 466 |

The new proof bounds the prime signal by extrapolating a logarithmic derivative from a positive real shift. Under absence of zeros in a rectangle, the rational Taylor remainder has separate horizontal and vertical estimates. Integration by parts transfers the resulting bound to the actual piecewise linear prime weight. The smallest numerical margin in the table exceeds 0.000060.

**Recursive positivity.** The auxiliary square tests give lower limits greater than 0.071 and 0.042. Substitution into the full four-channel test improves the standard depth to 0.192. The argument uses rescaling at a sequence realizing the lower limit. A further increase would require another certificate.

**Shared phases.** The three-height square sees the same prime at all three frequencies. Three standard zeros at $t,3t+O(1),9t+O(1)$ must have mean depth above 0.300. Under consecutive scaled gaps at most 0.25 the stronger 0.301 bound uses four repeated frequencies. The log intentionally shows a negative margin for the 0.301 test before the repeated-frequency credit. The assertion checks the sum. Existence of a standard zero on the third rung remains open.

## Reproduction and review

Run `python3 checks/verify-tilted.py` from the root. The standard-library verifier reads both JSON files and compares exact fractions. All decimals printed in the log are for inspection. The archive includes both papers, the verifier, both datasets, this note and the log. See IV.G §§9–10 and the last two sections of IV.H for the proofs.

The main independent checks are the limiting signed formula (10)–(11), the Taylor remainder comparison, and the multiplicity of each term in the three-height square. The next arithmetic question is whether a forced companion can be localized on the 0.25 offset scale. Even the improved rectangle for the shallowest targets leaves a factor of 160 in the first offset. The companion may also be too deep to repeat the original hypothesis.
