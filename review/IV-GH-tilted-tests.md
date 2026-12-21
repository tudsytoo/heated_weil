# IV.G–H · Separate weights for the four channels

See the [later revision](IV-GH-confinement.md) for updated constants and separate coordinate bounds.
21 December 2026 · Research draft for independent review

## Significance within the series

These rankings reflect my assessment of the mathematical contribution and its readiness for scrutiny. They are not estimates of journal acceptance or priority.

| Rank | Work | Why it matters | Main qualification |
|---|---|---|---|
| 1 | IV.G–H | A restriction on an individual form, strengthened by a different test for each channel. A companion at three times the ordinate has a mandatory increase in depth. | The analytic passage to signed tests needs independent review. The logarithmic order remains. |
| 2 | IV.D | A centered family estimate near the critical line, especially for short degree-two spectral windows. | Uniform truncation remains an assumption in degree three. |
| 3 | IV.B | Signed Hermite spectra and simultaneous reconstruction of locations and multiplicities. | Stability and gap assumptions matter. |
| 4 | III and IV.A | A uniform family moment argument plus deterministic finite detectors. | Exceptional harmonic mass leaves individual forms uncontrolled. |
| 5 | IV.C | Translates the zero question into reciprocal and shifted sums with precise losses. | The required cancellation is open. |
| 6 | V | Exact odd-moment and prime-phase calculations. | Local symmetry alone cannot identify global self-duality. |
| 7 | VI | Useful hybrid length restrictions and corrected Haar factors. | The principal hybrid density and central-value predictions are conditional. |

IV.E–F are earlier steps of the individual-zero program. The historical manuscript on small-time quantization is outside this ranking.

## Results to check first

For a fixed level-one Hecke–Maass form with real spectral parameter, put $L=\log |t|$ and $x=(1-\beta)L$ at an ordinate $t$. The proposed improvement in the asymptotic lower bound for depth is from 0.17285 to 0.191. This is about 10.5% relative to the previous draft. It is not a comparison with a published record. No effective starting height is claimed.

| Quantity | Previous | Revised |
|---|---:|---:|
| Single zero depth | 0.17285 | 0.191 |
| Mean depth of a separated pair | 0.2283 | 0.254 |
| Mean depth, also bounded physical separation | 0.253 | 0.281 |
| Target depth forcing all three companions | 0.187 | 0.205 |
| Target depth forcing both higher lifts | 0.225 | 0.242 |
| Target depth forcing the cube lift | 0.274 | 0.292 |

For pairs use a common scale $\log T$, comparable absolute ordinates and separation of absolute ordinates at least $25/\log T$. The standard companion near $3t$ for $x\le0.205$ must have depth $x'>0.508-x\ge0.303$. In particular $x'-x>0.098$. The three mandatory signals give an explicit scaled radius of four million. This large constant is a bound on distance in the limiting coordinate. It gives no practical search height.

## Verification

From the repository root run

~~~sh
python3 checks/verify-tilted.py
~~~

Only the Python standard library is needed. The integers in [tilted.json](../checks/tilted.json) are the certificate. The verifier reconstructs sums of squares and real autocorrelations, checks integral inequalities with Taylor bounds, accounts for both zeta pole terms, and bounds the errors used in the radius calculation. Floating-point output is for readability. The [log](../results/verify-tilted.txt) lists the margins. The smallest exceeds 0.0004.

## How the coefficients were found

At each logarithmic grid point, a nonnegative combination of squares in four variables produces a vector of channel weights. The search normalizes the integrated pole cost to one. Its objective is the retained target integral less the disk costs. One can add a new square direction at a grid point by diagonalizing the four by four matrix of the dual linear functional on the coefficients. The largest eigenvector gives the next candidate. For two heights the variables are shared across the heights as in IV.G §9.

To guide the search, sample the cosine series of the damped nodal weights and require it to be nonnegative. Refine the angular grid near negative minima. Approximate a spectral factor of each resulting sequence by taking the Fourier coefficients of the logarithm of its regularized power spectrum, halving the constant coefficient, keeping positive frequencies and exponentiating. Round the factor coefficients and square vectors to integers in units of $10^{-8}$. The final check uses these factors directly. It does not require a sampled trigonometric polynomial to stay positive off the grid, or a numerical optimizer to find the global optimum.

## Independent analytic review

1. Check (10) of [IV.G](../papers/G-Edge-density.tex) by subtracting the full real-part formula at a fixed base point before letting the disk radius grow. The limiting background is bounded above separately in each channel.
2. Check (11) with positive horizontal damping first. Positivity is recovered only after each zero's exponential has been included. The Fourier transform of the undamped weight can have either sign.
3. Verify the rescaling at the liminf. All standard zeros near the target and triple height acquire the same lower depth bound. Both auxiliary lower bounds survive the increase of scale.
4. Check that a linear interpolant of squares is used. Interpolating a single coefficient vector and then squaring it changes the channel weights.
5. Recheck the finite radius calculation in [IV.H](../papers/H-Maass-ladders.tex) and the two-height argument separately. A forced companion need not have the exact ordinate $3t$.

The next useful estimate would constrain a companion's horizontal depth and vertical offset separately. The disk bound alone permits a large offset, so the joint inequalities at $t$ and $3t$ cannot yet be treated as aligned. The explicit short-band criterion of IV.H remains the route to a change of order.
