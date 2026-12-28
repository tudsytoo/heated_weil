# Heated Weil forms

[28 December proof audit and scope changes](review/dec28-audit.md) · [Result index](review/lineage.md)

**[XVII. Root synchronization](pdf/XVII-Root-synchronization.pdf)** · [Source](papers/XVII-Root-synchronization.tex) · [Checks](checks/root-synchronization.py) · [Output](results/root-synchronization.txt)

A sharp factor-three estimate, a fourth-derivative Dirichlet trace formula, and a finite inversion-orbit classification of generic return heat matches after alignment for sources in the identity component.

**[XVI. Stability and tomography](pdf/XVI-Stability-tomography.pdf)** · [Source](papers/XVI-Stability-tomography.tex) · [Checks](checks/single-sensor-tomography.py) · [Output](results/single-sensor-tomography.txt)

Multi-band wave and fixed-window heat estimates for a fixed loop, a nonlinear instability lower bound for the whole potential, and finite pencil conditioning.

**[XV. Periodic flats and potentials](pdf/XV-Higher-rank-potential.pdf)** · [Source](papers/XV-Higher-rank-potential.tex) · [Checks](checks/higher-rank-potential.py) · [Output](results/higher-rank-potential.txt)

Regular rays recover periodic-flat averages on closed locally symmetric quotients. On products of negatively curved manifolds these averages determine the potential under the stated genericity conditions.

**[XIV. Hearing a Euclidean AdS3 bulk from one generic boundary point](pdf/XIV-Boundary-correlators.pdf)** · [Proof source](papers/XIV-Boundary-correlators.tex) · [Schottky checks](checks/ads3-boundary.py) · [Output](results/ads3-boundary.txt)

Working proof for torsion-free non-elementary convex cocompact groups with nonempty ordinary set. The projective argument treats one and two boundary points up to conformal scale. Finite schedules use fixed invariant representatives and require smooth dependence in varying families. The normalized Born response gives closed-geodesic periods. General recovery of a potential on the convex core remains open.

**[XIII. Hearing a potential and magnetic field from one generic point](pdf/XIII-One-point-potential.pdf)** · [Proof source](papers/XIII-One-point-potential.tex) · [Transport & shadowing checks](checks/one-point-schrodinger.py) · [Output](results/one-point-schrodinger.txt)

Working proof for review. On a known closed smooth negatively curved manifold of dimension d ≥ 2 (no real analyticity required), the return heat curve K_t^{\Delta+V}(x,x) at any point x with asymptotically simple unoriented loop-length spectrum (full-volume residual for real-analytic metrics; residual for C^\infty-generic metrics) uniquely determines any smooth real potential V globally on M, with every-octave high-frequency spectral discrepancy \Omega(R^{(d-1)/2}) when V_1 \ne V_2. On any smooth negatively curved manifold, the oriented complex transfer heat curve K_t^{A,V}(x,y) at almost every pair (x,y) uniquely determines (A,V) up to unitary gauge equivalence with u(x)=u(y).

**[XII. Return heat in higher rank](pdf/XII-Higher-rank.pdf)** · [Proof source](papers/XII-Higher-rank.tex) · [Matrix checks](checks/higher-rank.py) · [Output](results/higher-rank.txt) · [Scalar potentials](brainstorm/XI-potential-proof.md) · [Polish roadmap](review/xii-polish.md)

Generic return heat gives a common cover, and pointed recovery for irreducible covers or irreducible lattices in the identity component. Opposite cyclic gluings obstruct general product uniqueness. Anchored return and transfer give ordered recovery in d+1 shared times on countable lists of closed quotients. See XVII for product classification and the separate scope of tail distance sets.

[Beyond Paper XI — graphs, function fields and higher rank](brainstorm/XI-analogues.md) · [Exact genus-two curve check](checks/curve-echo.py) · [Counts](results/curve-echo.txt)

**[XI. Hearing a negatively curved manifold from one generic point](pdf/XI-One-point.pdf)** · [Proof source](papers/XI-One-point.tex)

Working proof. For closed real hyperbolic manifolds of curvature −1 in dimension d ≥ 3 the sharp counts are d+1 return-heat samples or 2d+1 samples between two points, at generic times, for almost every observation configuration. The paper also treats analytic families, missing short loops and high-frequency spectral discrepancies.

[One pair determines a flat torus](correlation-ladders/research/flat-tori.md) · [Five-outcome minimum and pilot](correlation-ladders/research/pentagon.md) · [Finite-temperature KMS pentagon](correlation-ladders/research/kms-pentagon.md) · [Three signs](correlation-ladders/research/three-sign.md) · [Prime trace laws](correlation-ladders/research/prime-arity.md)

[Continuous-time separation with commuting readouts](correlation-ladders/research/trine.md) · [Arity across the program](correlation-ladders/research/arity-theme.md) · [Paper VI, updated Proposition 6](pdf/VI-Hybrid-reductions.pdf) · [Review notes](review/d-arch-reading.md)

Research manuscripts · 27 December 2026

Start with the [research audit](review/research-audit.md) and [result index](review/lineage.md). For individual Maass zeros read IV.G and IV.H together. For family density read IV.D. VI establishes centered hybrid zero density and unconditional one- and two-piece central nonvanishing after verifying the spectral inputs (S). These are working proofs and models. Neither GRH nor a zero-free region beyond logarithmic scale is claimed.

## Latest revision

[Correlation Ladders](correlation-ladders/) is the standalone home for the refocused Program X ([updated roadmap](brainstorm/X-correlation-program.md)). [X.A commuting probes](correlation-ladders/research/commuting.md) (§§4–6) now adds: (i) an exact rational PSD dual certificate ([`xa-extensions.py`](correlation-ladders/checks/xa-extensions.py)) tightening the two-lag defect lower bound 28× (to `> 0.052`) and boosting certified noise tolerance 26× (to $\varepsilon < 0.0104$), (ii) the general-$p$ cone hierarchy $\mathcal{CP}_{2^p}^{\mathrm{ds}} \subseteq \mathcal{CPSD}_{2^p}^{\mathrm{ds}} \subseteq \mathcal{DNN}_{2^p}^{\mathrm{ds}}$ with exact $p=3$ transport and frustrated-triangle ($\le 15/4$) obstructions separating reversible semigroups from doubly stochastic maps, and (iii) a non-extensive local-rate locality bound on interaction graphs (Q1) verified by $64\times 64$ superoperator evolution. [X.B thermal inspection](correlation-ladders/research/thermal.md) is archived as a baseline check.

[Paper VIII](pdf/VIII-Finite-heat-data.pdf) gives two-time reconstruction on smooth closed connected manifolds in dimension d ≥ 2 using d² + 2d + 3 vertices. Two vertices suffice under a diagonal rank condition at d times. These are full joint data results. The paper also treats analytic one-time data, heat-smoothed waves and [noisy spectral estimation](results/heat-noise.txt).

[Paper IX](pdf/IX-Diffusion-increments.pdf) now recovers a Markov triple from two increments on finite sets and on **any affine image of a compact down-closed domain in $\mathbb{R}_{\ge 0}^d$** (including boxes, $d$-simplices, non-convex notched/L-shaped boxes, and curved orthant bodies) via Volterra factorization. See [down-closed recovery](checks/down-closed-recovery.py) ([output](results/down-closed-recovery.txt)), [three-position test](results/three-position.txt), [reflecting channels](checks/reflecting.py) and [robust design comparison](results/robust-mix.txt). No scanner or clinical validation has been performed.

Run the new checks from the repository root with Python 3, NumPy and SciPy.

```sh
python3 checks/milnor.py
python3 checks/down-closed-recovery.py
python3 correlation-ladders/checks/commuting.py
python3 correlation-ladders/checks/xa-extensions.py
```

[Paper VII](pdf/VII-Fifth-heat-moment.pdf) studies Milnor’s isospectral tori. The first four spatial heat moments agree, and the fifth separates them at every positive time via two positive level-5 eta products and [exact integer arithmetic](checks/milnor.py). Section 4 now connects this explicitly to the degree-$g$ Siegel theta specialization and Witt/Igusa's weight-8 genus-4 Schottky form $J_8$, establishing cycle-rank minimality ($g = 4$) across all graphs and unequal edge times and non-intersection of the $A_4$-ray with the genus-4 Jacobian locus. The [heat ladder note](brainstorm/heat-ladders.md) gives a second example on graphs and experiments with transfer matrices and diffusion.

[IV.H §35](pdf/H-Maass-ladders.pdf) excludes the continuous example of §34 by a [finite nonlinear moment test](checks/newton.py). It leaves the isolated zero problem open. [VI §8](pdf/VI-Hybrid-reductions.pdf) extends the positive-product argument to every fixed moment and transfers rare-event decay exponents above the exceptional-set scale. A [working note](brainstorm/conductor-ladder.md) treats finite pole cancellation, restrictions on the proposed Dirichlet examples and two corrected phase calculations. The new proofs and priority questions remain under review.

[IV.H §34](pdf/H-Maass-ladders.pdf) forces two distinct companions at fixed scales for a sufficiently high standard zero of depth at most 0.420. Their absolute scaled ordinate offsets lie in (2.7, 9) and (9, 27), with scaled depths below 5.625 and 18 respectively. [Exact rational tests](checks/rectangles.py) verify the two rectangles. A [continuous comparison](checks/relaxation.py) shows that the real-part identities and prime modulus bound alone permit all remaining mass at depth 4.05. This comparison violates the actual depth counts.

[IV.H §33](pdf/H-Maass-ladders.pdf) removes the exceptional scales from a two-sided companion lower bound. At a standard zero of depth at most 0.420, each factor-three band of intermediate scaled ordinate offsets from U/3 to U contains at least 0.0028 U zeros on **each** side with depth below half the absolute offset. A second bound narrows the allowed angle over longer ranges. The companions can lie deeper than 0.420. The proof uses IV.G (3), (6) and IV.H §20. [Rational checks](checks/companions.py) cover the final constants.

[IV.H §§31–32](pdf/H-Maass-ladders.pdf) gives two necessary conditions for a high standard zero. Below depth 0.420 with fixed slack, a common prime oscillation detects both short coefficient sums. At depth at most 0.420 the critical-line modulus must reach at least $t^{1/5}$ on more than 34% of the unit interval centered at the ordinate. The latter argument also treats shrinking intervals on lines approaching 1. It depends on the single-zero comparison in §20 and does not require the short coefficient estimates. [Numerical check](checks/bridge.py) covers the final constants only.

[IV.H §30](pdf/H-Maass-ladders.pdf) applies the two-height and isolation estimates to the sharp sum of Hecke traces over primes weighted by log prime. At most one conjugate pair contributes above an error of order $X\exp(-2\sqrt{0.420\log X})$. If the limiting lower zero depth is below 0.420, the exponential rate of the oscillations of either sign recovers it. This deduction depends on the individual-zero proofs, independently of the five-jump calculation.

The §28 check previously halved the endpoint samples before applying an interpolation stencil that already accounts for endpoints. The corrected [integer calculation](results/fifth-jump.txt) gives margin 0.00470141879, still above 0.0047. The intermediate bounds have been revised.

[IV.H §§28–29](pdf/H-Maass-ladders.pdf) combines the zero and its reflected product to give a complex prime test below $t^{0.13}$ for a standard zero of depth at most $0.420$. The Hecke and reciprocal sums can be witnessed on blocks whose logarithms differ by less than $\epsilon\log t$ for any fixed $\epsilon>0$, with ratio of larger to smaller logarithm below any fixed number greater than the golden ratio. The constants may deteriorate with the chosen tolerances. A logarithmically weighted bilinear sum must also survive on a subsequence. Run `python3 checks/fifth-jump.py` for the integer bounds. The proofs await independent review and still allow one exceptional zero.

[IV.H §§26–27](pdf/H-Maass-ladders.pdf) gives a complex prime test below $t^{3/20}$ and simultaneous large sums over integers for the Hecke coefficients and their Dirichlet inverse. The product of the two normalized dyadic maxima is bounded below by a positive constant times $(\log t)^{-2}$ at any sufficiently high standard zero of depth at most $0.420$. The witnesses may be on different scales. These constants are existential. Section 25 retains the explicit imaginary-component bound on its longer interval. Run `python3 checks/fourth.py` for the convolution inequalities. Independent proof review and cancellation at the candidate heights remain open.

[IV.H §25](pdf/H-Maass-ladders.pdf) reduces the necessary prime range to $p\le t^{1/5}$ for a standard zero of depth at most $0.420$. The test uses a partial sum of $\lambda_f(p)\sin(t\log p)\log p/p$ with no auxiliary frequency. The threshold after division by $\log t$ is $4\cdot10^{-11}$, smaller than the longer test in §23. The proof keeps three large jumps and weights pairs according to their sizes. Run `python3 checks/fifth.py` for the interval estimates. Cancellation at the exceptional height remains open.

[IV.H §§21–24](pdf/H-Maass-ladders.pdf) gives three restrictions on a possible standard zero of depth at most $0.420$. A common interval of prime scales must carry correlated standard, square and cube traces. A deeper standard zero must remain after approximate reflection matching in the scaled disk of radius 30000, with scaled ordinate displacement above 0.011. The sine test now needs only primes up to $t^{0.23}$ and implies many dyadic sums of the same sign. The variation estimate in §24 controls exceptions across heights but allows the target height itself to be exceptional. Run `python3 checks/short-phase.py` for the new interval bounds. These are analytic research drafts awaiting independent review.

[IV.H §20](pdf/H-Maass-ladders.pdf) raises the lower limiting standard depth to $0.348$. For a zero of depth at most $0.420$, a short prime sum involving $\sin(t\log p)$ must have nonzero bias for at least one of a fixed list of smooth weights. The primes stop at $t^{73/150}$. The local divisor must also fail reflection symmetry around the target ordinate, counting multiplicity, in a bounded scaled disk. The additional zero is deeper and cannot immediately restart the argument. This leaves the asymmetric case unresolved. Run `python3 checks/asymmetry.py` and `python3 checks/support.py` for the interval and rational checks. The analytic proof awaits independent review.

[IV.H §§18–19](pdf/H-Maass-ladders.pdf) pairs the limiting entire function with its conjugate and divides out a proposed zero. A positive convolution would extend beyond the permitted support at depths up to $0.347$ for the standard function, $0.200$ for the symmetric square and $0.111$ for the cube. For sufficiently large $T$ the draft also proves at most one positive-ordinate standard zero with $(1-\beta)\log\gamma\le 0.420$ in $[T,T^2]$, counted with multiplicity. The arguments use §2 and the phase inputs directly. They supersede the numerical depth bounds below. Section 18 gives the replacement companion ranges. Run `python3 checks/support.py` to reproduce the rational inequalities. The analytic proof awaits independent review.

[VI §7](papers/VI-Hybrid-reductions.tex) derives a positive proportion in ordinary counting measure in a sharp spectral ball. The disk and derivative conclusions hold simultaneously, including under the local conditions of §6. The numerical proportions below remain harmonic. The argument uses a two-sided residue comparison outside a small exceptional set and depends on the hybrid moment estimates in the preceding sections.

[IV.H §§16–17](papers/H-Maass-ladders.tex) bounds zero counts up to scaled depth $(\log T)^\kappa$ for $0<\kappa<1/6$. The exponential constants for the standard, square and cube channels are $4/3,12/5,4$ before an arbitrarily small loss. This permits isolated zeros at bounded scaled depth. For a limiting divisor of depth growth rate $d$, the infimum of positive shifts for unconditional convergence of its zero expansion in Schatten class $S_p$ is $d/p$. The endpoint is open.

Both proofs are research drafts awaiting independent review. Run `python3 checks/edge-counting.py` for finite examples and exponent checks.

[VI §§4–6](papers/VI-Hybrid-reductions.tex) pairs the two root-number terms before bounding the short Weyl cell. The proposed harmonic proportion is $2\theta_*/(1+2\theta_*)-\eta$ with $\theta_*=\log\min(p,\sqrt{pT})/\log(pT^3)$. The same proportion has a zero-free central disk of radius $r/\log(pT^3)$, also under prescribed local trace conditions. See [Wang and Wang](https://arxiv.org/abs/2611.17891) for the fixed-test level result and the hybrid question.

[IV.H §§14–15](papers/H-Maass-ladders.tex) gives lower limiting depths above 0.195, 0.087 and 0.0477, with positive lower bounds on the scaled ordinate displacement of forced companions. Earlier notes retain the constants of their respective drafts.

Run `python3 checks/short-swap.py` for the local identity examples. Run `python3 checks/verify-multichannel.py` followed by `python3 checks/repulsion.py` for the recursive certificates and exclusion inequalities. The analytic arguments require independent review.

## Current manuscripts

| Paper | PDF | Source | Scope |
|---|---|---|---|
| III | [Schatten ladder](pdf/III-Schatten-ladder.pdf) | [TeX](papers/III-Schatten-ladder.tex) | Family moment estimates |
| IV.A | [Frequency and detectors](pdf/A-Frequency-and-detectors.pdf) | [TeX](papers/A-Frequency-and-detectors.tex) | Consolidated reference volume |
| IV.B | [Hermite inversion](pdf/B-Hermite-inversion.pdf) | [TeX](papers/B-Hermite-inversion.tex) | Signed divisor reconstruction |
| IV.C | [Reciprocal variance](pdf/C-Reciprocal-variance.pdf) | [TeX](papers/C-Reciprocal-variance.tex) | Local and global criteria |
| IV.D | [Centered density](pdf/D-Centered-density.pdf) | [TeX](papers/D-Centered-density.tex) | Degree two and degree three centered density with uniform truncation |
| IV.E | [Maass edge](pdf/E-Maass-edge.pdf) | [TeX](papers/E-Maass-edge.tex) | Earlier individual bound |
| IV.F | [Maass clusters](pdf/F-Maass-clusters.pdf) | [TeX](papers/F-Maass-clusters.tex) | Multiscale argument |
| IV.G | [Edge density](pdf/G-Edge-density.pdf) | [TeX](papers/G-Edge-density.tex) | Current pair and multiplicity bounds |
| IV.H | [Maass ladders](pdf/H-Maass-ladders.pdf) | [TeX](papers/H-Maass-ladders.tex) | Individual isolation, multiplicity, companions, density and Schatten convergence |
| V | [Prime phases](pdf/V-Prime-phases.pdf) | [TeX](papers/V-Prime-phases.tex) | Local results and conditional norm estimate |
| VI | [Hybrid reductions](pdf/VI-Hybrid-reductions.pdf) | [TeX](papers/VI-Hybrid-reductions.tex) | Hybrid density, central disks and local conditions in harmonic and ordinary counts |

The earlier [heated Weil forms manuscript](archive/history/originals/Heated-Weil-Forms.pdf) is preserved as a PDF. Its sharp subleading rate needs review in light of the [earlier roadmap](archive/history/Heated-Weil-Forms-Research-Roadmap.md). Separate source files numbered I and II were not identified.

## Reproduce

Use a TeX Live installation with pdfLaTeX, Python 3.11 or later and GNU Make. From the repository root in a virtual environment run

```sh
python3 -m pip install -r requirements.txt
make -B all
make check
```

Each TeX file builds independently. [Checks](checks/) write individual logs to [results](results/). Exact rational checks certify inequalities for specified inputs. Numerical scripts illustrate models. Neither replaces verification of the analytic arguments.

## Revising the series

Use [papers](papers/) for current source and [pdf](pdf/) for the corresponding reading copies. Keep one authoritative proof per result and link related manuscripts. Update the [result index](review/lineage.md) when moving, merging or splitting a paper. Keep mechanical moves and mathematical changes in separate commits where practical. The [six incoming files](archive/incoming/) and [earlier drafts](archive/history/) preserve provenance. Use Git history for subsequent versions.
