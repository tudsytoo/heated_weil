# Paper XV · Guide for an independent reader

28 December 2026 · [Manuscript](../pdf/XV-Higher-rank-potential.pdf) · [Source](../papers/XV-Higher-rank-potential.tex) · [Finite diagnostics](../checks/loop-variance.py) · [Results](../results/loop-variance.txt)

## What changed

The earlier draft recovered the average of a potential on every periodic maximal flat. Those averages may discard information. Section 3 now uses unaveraged integrals of individual based loops, or sums over specific groups of coincident loops. The new claim is that these data already determine the potential. **Open Problem 22 is still open.** Theorem 23 assumes extra nonzero Fourier modes on the flats.

The worked example opening §3 treats a compact quotient of $\mathrm{SL}_3(\mathbb R)/\mathrm{SO}(3)$ by a torsion-free lattice. Here there is one lattice block, a two-dimensional flat, no generic-torus selection, no rank-one variance argument and no mixed reversals. Check this case before reading the product extension.

## How to try to break the proof

| Step | What must hold | A useful failure test |
|---|---|---|
| Lemma 2 | The first potential-dependent coefficient is linear in the path integral, with the same weight on reversal. | Check the factor $1/(4r)$ against the precise Riesz normalization of XIII. A single point always supplies both orientations. |
| §3.1 | Every long return between the chosen frame neighborhoods lands in a fixed coset and has exactly the required labels. | Check the order of the factors in $u a_T=g v$. On an irreducible lattice across several simple factors, XVII must give an entire subcoset of generic elements. A sequence of examples would be insufficient. |
| Lemmas 4–5 | Two endpoint restrictions do not change the leading second moment. | After removing logarithmic endpoint intervals, check separately the near diagonal, the reflected diagonal and their intersection. In the near case the three-point estimate must absorb the cluster norm. |
| §3.3, Lemma 6 | The endpoint shifts depend on the sampled frame. | Bounding the integrand pointwise costs order $\epsilon T$. The parameter Sobolev argument must control the endpoint-dependent choice at order $\epsilon\sqrt T$ in root mean square for fixed bumps. Check the logarithmic endpoint error when shrinking the bumps jointly with increasing length. |
| §3.4 | Vanishing variance in every regular direction annihilates each centered component. | In rank two a density may vanish at zero. Test a positive patch away from zero and choose the normal to a line through it. For a rank-one singleton use the Anosov kernel theorem separately. |
| Corollary 7 | Direction averaging gives an observable lower bound. | Verify that the adjoint-invariant Casimir combination for the actual metric commutes with translations on frames. The norm bound applies after extracting and normalizing arrivals. |
| Theorem 8 | The exceptional set is independent of the rival and of both potentials. | Check countability after alignment, use the intersection lattice to reverse paths, and compare identical label lists before subtracting geometric terms. A Schrödinger large-time limit need not give volume. |
| Theorem 9 | The rate is for the normalized root second moment. | Check the square-root loss at zero variance, the two cut ends, and the cost of scaling both bump norms. The constants depend on the direction and geometry. |
| Corollary 10 | Finitely many directions control the centered model. | Verify coercivity on its unit sphere. Raw heat noise need not stay small after dividing by arrival amplitudes. |
| Theorem 11 | Almost every schedule works simultaneously for all parameters. | First differentiate the wave coefficient to separate tangents. For multiple zeros check the countable stratification by orders of vanishing before projecting onto schedules. |
| Theorem 12 | Excursions into cusps do not require an orbit cutoff. | Check that the compactly supported part lifts to compact support in the finite cover and constant terms are handled separately. |
| Theorem 15 | Inserting one regular period detects mixed curvature. | Check both long legs at the same speeds, the swept area after straightening, and the coordinate periods when a Fourier index has only one nonzero entry. Holonomy conjugators may vary with the orbit. |
| Theorem 23 | A nearby flat of controlled regular period supports a sufficiently wide frequency cutoff. | Check uniform exponential closing at each frame and the tail of a convolution kernel raised to a growing power. The period parameter is the shortest regular translation, not the volume. |

## Relation to published inputs

The mixing input is [Björklund, Einsiedler and Gorodnik, Theorem 1.1](https://arxiv.org/abs/1701.00945), applied separately on irreducible frame quotients. Applying a strong-gap theorem to the entire reducible product without decomposition would be unjustified. The rank-one argument uses [Guillarmou, Theorem 1.1 and equation (1.1)](https://arxiv.org/abs/1408.4732). The ingredients from XII and XVII remain working proofs within this repository. The new step to review is the passage from conditioned correlations to exact based-loop data.

## What the computations establish

The Gaussian calculation tests the combinatorics of independent block reversals with two pinned endpoints. The matrix calculation tests the proxy geodesic on the universal cover. The Fourier integral tests a density with a zero at the origin.

### Actual returns on a compact product

[Source](../checks/octagon-returns.cpp) · [Full output](../results/octagon-returns.txt). From the repository root run

```sh
g++ -O3 -std=c++17 -Wall checks/octagon-returns.cpp -o /tmp/octagon-returns
/tmp/octagon-returns
```

The two regular octagons give a **reducible** compact lattice. Replaying the side labels tests the endpoint convention. The two parity restrictions test coset selection. Neither tests the arithmetic genericity argument in XVII. Independent Haar samples estimate the correlation integral as 0.0012886 at cutoff 6 and 0.0012897 at cutoff 10. The latter has estimated standard error 0.0000042.

| Length | Position radius | Angular radius | Pinned second moment | Standard error |
|---:|---:|---:|---:|---:|
| 16 | 0.62 | 1.20 | 0.0015036 | 0.0000401 |
| 48 | 0.62 | 1.20 | 0.0013966 | 0.0000328 |
| 112 | 0.62 | 1.20 | 0.0013122 | 0.0000292 |
| 112 | 0.42 | 0.90 | 0.0013201 | 0.0000308 |

Each row uses 4,096 accepted pairs. The shorter runs visibly overshoot. Both long runs are within one combined standard error of the cutoff-10 estimate. At length 112 narrowing both windows reduces the RMS change from pinning from 0.01845 to 0.01271. Sampling errors exclude truncation and numerical integration bias. These data test the predicted scale and reversal factor, without certifying a rate or bounding the correlation tail.

## Priority after review

1. Audit [XVI §3](../papers/XVI-Stability-tomography.tex). It bounds sensitivity from above for all fixed-window schedules and gives matching optimal spatial designs. A lower bound for the best single-site schedule on a generic XV geometry is still missing.
2. **Insertion audit & matrix connections (updated):** The abelian insertion argument (exponential mixing with $\delta=T^{-4}$, $O(\delta)$ cutoff acceleration, CAT(0) Green bound $\sup r\le\frac{D}{4}\int|\nabla_t\dot b|\,dt$, Jacobi swept-area bound $O(D^2\delta)=O(T^{-2})$, Fourier spanning of $k^\perp$) checks out. For non-abelian unitary connections, the orbitwise compatibility question is resolved on $S_s M$ by `Proposition \ref{prop:unitary-gauge}`: alternating leg doublings $T_k=2^k T$ give a unique smooth flow-intertwining section $U_s\in C^\infty(S_s M,U(\pi^*E))$ with $U_s(x,\cdot)=\mathrm{Id}$ and $U_s(y,\cdot)=\mathrm{Id}$, yielding a global common gauge on $M$ for all flat bundles ($m\ge1$) and for CKT-free connections when $m=1$. What remains open is ruling out velocity-dependent twisted CKTs for general non-flat connections on products ($m\ge2$) — or using the subleading $U_1$ curvature term to bypass them.
3. Test periodic-flat means alone against cancellation between spherical representations. The fluctuation theorem uses richer data.
