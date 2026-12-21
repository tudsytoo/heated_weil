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

Run `python3 checks/verify-tilted.py` from the root. The standard-library verifier reads `tilted.json`, `recursive.json` and `reverse.json` and compares exact fractions. All decimals printed in the log are for inspection. See IV.G §§9–10 and IV.H §§9–12 for the proofs.

## Inner exclusion and reverse implications

**Inner exclusion (IV.H §11).** Using the recursive single-zero certificate (`recursive.json` entry 1, where $K_T,K_S,K_C\ge0$ at every node), a shallow standard target ($x_0\le 0.205$) rules out shallow, tightly aligned companions:
- Standard near $3t$: $|y|\le 0.25 \implies x>3.1$ (ruling out the shallow aligned configuration for the three-height test); $|y|\le 0.5 \implies x>1.1$.
- Symmetric square near $2t$: $|y|\le 0.25 \implies x>5.0$.
- Symmetric cube near $t$: $|y|\le 0.25 \implies x>3.1$.

**Reverse cube and square doubling (IV.H §12).** Exact rational sum-of-squares certificates in `checks/reverse.json` (verified by exact rational $LDL^T$ over all real Hecke traces $X\in\mathbb R$, without temperedness) give:
- A symmetric cube zero at $t$ with depth $\le 0.044$ forces a standard zero near $3t$ with $x<8, |y|<10$ (and depth $\le 0.0444$ forces $x<45, |y|<60$).
- A symmetric square zero at $t$ with depth $\le 0.085$ forces another symmetric square zero near $2t$ with $x<20, |y|<27$ (and depth $\le 0.095$ forces $x<100, |y|<133$).

The main independent checks are the limiting signed formula (10)–(11), the Taylor remainder comparison, the multiplicity of each term in the three-height square, the inner-exclusion Jensen bound, and the unshifted Rankin–Selberg moments used in the reverse SOS polynomials.
