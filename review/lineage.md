# Result index

[Crosswalk for older citations](../CONTENTS.md) · [Conditional tests §§21–35](../papers/H2-Prime-tests.tex)

Use the identifier in the first column in issues and commit messages. Keep identifiers when moving a result. When splitting, retain the old row as a pointer to the new rows. When merging, point each row at the common destination. Historical letter labels in the original submissions sometimes refer to different papers.

| ID | Current home | Origin and scope | Evidence |
|---|---|---|---|
| LOOP VARIANCE | [XV §3, Theorems 3 and 8](../papers/XV-Higher-rank-potential.tex) | Generic one-point recovery of a potential, joint recovery on a common cover, averaged energy bound | [Review guide](XV-fluctuations.md) · [Diagnostics](../results/loop-variance.txt) |
| FINITE OBSERVATIONS | [XV §4, results 9–11](../papers/XV-Higher-rank-potential.tex) | Finite-length normalized loop estimates and generic finite heat schedules on affine models | [Lattice experiment](../results/octagon-returns.txt) tests the loop mechanism only |
| CUSPS | [XV §4.2, Theorem 12](../papers/XV-Higher-rank-potential.tex) | Fixed irreducible finite-volume geometry of rank at least two | Requires potentials constant off compact sets |
| MAGNETIC PRODUCTS | [XV §§5, 8, Theorem 15](../papers/XV-B-Flat-averages.tex) | Directed two-point data recover arbitrary line connections up to gauge on negatively curved products | The abelian argument uses all regular slopes |
| MATRIX TRANSFER | [XV §8, Proposition 22](../papers/XV-B-Flat-averages.tex) | Smooth intertwiner on each positive speed bundle. Base gauge for flat connections and under the stated single-factor tensor hypothesis | [Review](XV-fluctuations.md) · [Synthetic check](../checks/matrix-gauge-cauchy.py) |
| FLAT BAND | [XV §9, Theorem 24](../papers/XV-B-Flat-averages.tex) | Low-frequency Fourier data on periodic flats for irreducible lattices | Proof draft. Open Problem 23 concerns means alone |
| PERIODIC FLATS AND POTENTIALS | [XV](../papers/XV-Higher-rank-potential.tex) | Regular rays recover periodic-flat averages on closed locally symmetric quotients. On products of negatively curved manifolds these averages determine the potential under the stated genericity conditions. | [Checks](../results/higher-rank-potential.txt) |
| SPATIAL DESIGN | [XVI.B §1, results 1–4](../papers/XVI-B-Heat-design.tex) | Two-sided spatial stability, location threshold, deterministic minimax rate and singular spectrum on closed manifolds | [Circle check](../checks/heat-sites.py) · [Output](../results/heat-sites.txt) |
| EARLY HEAT AND NOISE | [XVI.B §§2–3, results 5–7](../papers/XVI-B-Heat-design.tex) | Root-exponential early-time sensitivity bound and statistical minimax rates with matching site counts | [Torus and noise checks](../results/heat-budgets.txt) |
| STABILITY AND TOMOGRAPHY | [XVI](../papers/XVI-Stability-tomography.tex) | Multi-band wave and fixed-window heat estimates for a fixed loop, a nonlinear instability lower bound for the whole potential, and finite pencil conditioning. | [Checks](../results/single-sensor-tomography.txt) |
| ROOT SYNCHRONIZATION | [XVII](../papers/XII-Higher-rank.tex) | A sharp factor-three estimate, a fourth-derivative Dirichlet trace formula, and a finite inversion-orbit classification of generic return heat matches after alignment for sources in the identity component. | [Checks](../results/root-synchronization.txt) |
| BOUNDARY CORRELATORS | [XIV](../papers/XIV-Boundary-correlators.tex) | Boundary recovery, Born chords, a period kernel and dense-pair linearized recovery | [Checks](../results/ads3-boundary.txt) |
| HIGHER RANK | [XII](../papers/XII-Higher-rank.tex) | Scalar return rigidity, product obstruction and two-site recovery, cusps and irreducible lattices | [Working proof](../pdf/XII-Higher-rank.pdf) · [Checks](../results/higher-rank.txt) |
| POTENTIAL | [XIII](../papers/XIII-One-point-potential.tex) | Generic transfer on known smooth negatively curved metrics and return on analytic ones | [Origin and questions](../brainstorm/XI-one-point-directions.md) |
| ECHO | [XI](../papers/XI-One-point.tex) | Generic pointed rigidity from unmarked loop sets, sharp hyperbolic samples and spectral discrepancy | [Working proof](../pdf/XI-One-point.pdf) |
| PRIME | [Working proof](../correlation-ladders/research/prime-arity.md) | Primitive phase hierarchy and fixed-determinant even trace hierarchy | [Checks](../correlation-ladders/results/prime-arity.txt) |
| TORUS PAIR (formerly PAIR) | [Working proof](../correlation-ladders/research/flat-tori.md) | Generic single-pair reconstruction and local conditioning | [Checks](../correlation-ladders/results/flat-tori.txt) |
| SIGNS | [Working proof](../correlation-ladders/research/three-sign.md) | Permutation-symmetric three-sign closure | [Checks](../correlation-ladders/results/symmetric.txt) |
| THERMAL PENTAGON | [KMS model](../correlation-ladders/research/kms-pentagon.md) | Mixing, conditional testing and exact TV criterion | [Checks](../correlation-ladders/results/kms-pentagon.txt) |
| PENTA | [Working proof](../correlation-ladders/research/pentagon.md) | Five outcomes, exact TV gap and minimax pilot | [Checks](../correlation-ladders/results/pentagon.txt) |
| TRINE | [Continuous-time witness](../correlation-ladders/research/trine.md) | Six outcomes, single-lag threshold and joint two-lag obstruction | [Exact and numerical checks](../correlation-ladders/results/trine.txt) |
| X.A.1–3 | [X.A commuting probes](../correlation-ladders/research/commuting.md) | General-$p$ $\mathcal{CP}/\mathcal{CPSD}/\mathcal{DNN}$ cones, exact $p=3$ transport and frustrated-triangle ($\le 15/4$) bounds, 28× tighter exact rational PSD $p=2$ two-lag certificate ($\epsilon<0.0104$), and non-extensive local-rate chain locality bound | [Rational & 64×64 check](../correlation-ladders/checks/xa-extensions.py), [output](../correlation-ladders/results/xa-extensions.txt) |
| X.A–B | [Correlation Ladders](../correlation-ladders/) | Commuting-probe tests and archived thermal baseline under calibration drift | [Checks](../correlation-ladders/checks/) |
| CORRELATION PROGRAM | [X](../brainstorm/X-correlation-program.md) | Refocused roadmap decoupling inverse spectral geometry (VII–VIII), commuting/local correlation algebras (X.A), and increment identifiability (IX) | [Quantum test](../results/quantum-ladder.txt) |
| SMOOTH HEAT | [VIII §§5–6](../papers/VIII-Finite-heat-data.tex) | Two-time smooth reconstruction, rank-test pairs, band estimates | [Torus](../results/heat-noise.txt) |
| DOWN-CLOSED | [IX §3](../papers/IX-Diffusion-increments.tex) | Two-increment Volterra identification extended from boxes to arbitrary compact down-closed domains (notched boxes, simplices, curved orthant bodies) | [Domain test](../checks/down-closed-recovery.py), [output](../results/down-closed-recovery.txt) |
| THREE POSITIONS | [IX §3](../papers/IX-Diffusion-increments.tex) | Two-increment identification by triangular factorization | [Finite test](../results/three-position.txt) |
| MR MIX | [IX §7](../papers/IX-Diffusion-increments.tex) | Linear discrimination with gain and speed uncertainty | [Grid](../results/robust-mix.txt) |
| FINITE HEAT DATA | [VIII](../papers/VIII-Finite-heat-data.tex) | One-time analytic reconstruction and multi-time smooth theorem under a rank condition | Analytic draft |
| INCREMENTS | [IX](../papers/IX-Diffusion-increments.tex) | Fixed-lag kernel recovery, finite pulse and unknown diffusivity experiments | [Signals](../results/diffusion.txt), [channels](../results/reflecting.txt), [design](../results/paired-design.txt) |
| HEAT MOMENT | [VII](../papers/VII-Fifth-heat-moment.tex) | Milnor pair distinguished by the fifth spatial moment at every positive time; linked to Witt/Igusa genus-4 Schottky form $J_8$ and cycle-rank minimality $g=4$ | [Integer check](../checks/milnor.py) |
| HEAT DECK | [Heat ladder note](../brainstorm/heat-ladders.md) | Four-point correlations for strongly regular graphs | [Enumeration](../checks/heat-deck.py) |
| FINITE POLE | [Conductor note](../brainstorm/conductor-ladder.md) | Cancel integral poles before contour shift and account for phase losses | [Kummer signs](../checks/phase-rungs.py) |
| NEWTON | [IV.H §35](../papers/H2-Prime-tests.tex) | Finite obstruction to the §34 continuous example | [Interval test](../checks/newton.py) |
| RARE EVENTS | [VI §8](../papers/VI-Hybrid-reductions.tex) | Transfer of decay rates under harmonic weight removal (unconditional) | Depends on §3 (Lemma 4), §4 ($\mathcal M_0\sim PH_h$), and §7.1 |
| SCHATTEN | [III](../papers/III-Schatten-ladder.tex) | First-passage proposal and earlier III. High moments and family positivity | Analytic draft |
| DETECT | [IV.A](../papers/A-Frequency-and-detectors.tex) | Frequency manuscript and earlier IV chapters. Includes lower-case internal chapter numbers | Reference volume |
| HERMITE | [IV.B](../papers/B-Hermite-inversion.tex) | Signed spectra, recovery and non-self-dual divisor material also submitted in V | [Numerical inversion](../checks/pencil.py) and [matrix checks](../checks/checks.py) |
| RECIPROCAL | [IV.C](../papers/C-Reciprocal-variance.tex) | Prime variance and reciprocal decomposition | [Local model](../checks/localcheck.py) |
| CENTER-2 | [IV.D](../papers/D-Centered-density.tex) | Harmonic windows in degree two | Proof draft, see referee response |
| CENTER-3 | [IV.D](../papers/D-Centered-density.tex) | Degree-three centered transfer with Mellin--Barnes uniform truncation | Proof draft |
| BIAS | [IV.D appendix](../papers/D-Centered-density.tex) | Unrestricted-height obstruction to the stronger V claim | Analytic model |
| EDGE | [IV.E](../papers/E-Maass-edge.tex) | Individual positive polynomial and joint shifts | [Rational tests](../checks/verify-edge.py) |
| CLUSTER | [IV.F](../papers/F-Maass-clusters.tex) | Companion zeros across scales | [Rational tests](../checks/verify-strip.py) |
| PHASE MINIMUM | [IV.H §§13–14](../papers/H-Maass-ladders.tex) | Single-kernel (.193, .083, .0438) and recursive multichannel phase-minimization depths (.195, .087, .0477) with upgraded reverse implications | [Trace and phase check](../checks/verify-reverse.py), [multichannel check](../checks/verify-multichannel.py), [multichannel data](../checks/multichannel.json) and [feedback](../checks/verify-tilted.py) |
| CONFINEMENT | [IV.G §10](../papers/H-Maass-ladders.tex) and [IV.H §§9–12](../papers/H-Maass-ladders.tex) | Auxiliary feedback, outer rectangles, three heights, inner exclusion and reverse cube/square implications | [Recursive](../checks/recursive.json) and [reverse SOS](../checks/reverse.json) certificates, [review](IV-GH-confinement.md) |
| TILTED | [IV.G §9](../papers/H-Maass-ladders.tex) and [IV.H §3](../papers/H-Maass-ladders.tex) | Single, pair and companion improvements, finite radius | [Six exact tests](../checks/verify-tilted.py) and [data](../checks/tilted.json) |
| PAIR | [IV.G](../papers/H-Maass-ladders.tex) | Vertical-density submission, multiplicities and two heights | [Rational tests](../checks/verify-density.py) |
| REFLECTION | [IV.G](../papers/H-Maass-ladders.tex) | Continuous model, reflected family, separate theta transform | [Model](../checks/check-model.py) |
| LIFTS | [IV.H](../papers/H-Maass-ladders.tex) | Three forced channels and restriction from PAIR | [Rational tests](../checks/verify-ladders.py) |
| BAND | [IV.H](../papers/H-Maass-ladders.tex) | Short-band criterion and discrete model | Arithmetic cancellation open |
| HANKEL | [IV.H](../papers/H-Maass-ladders.tex) | Remote singular values and tied depths | [Finite example](../checks/hankel.py) |
| ODD | [V](../papers/V-Prime-phases.tex) | Phase removal, odd shifts and translated heat | Local results |
| RATIO | [V](../papers/V-Prime-phases.tex) and [VI](../papers/VI-Hybrid-reductions.tex) | One and two denominators for the mixed moment | [Torus quadrature](../checks/haar.py) |
| ORDINARY | [VI §7](../papers/VI-Hybrid-reductions.tex) | Positive proportion in a sharp ball via residue comparison (unconditional; Thm 15 & Cor 16) | Depends on §3, §4 (Prop 6 & Thm 12); numerical fraction lost |
| COUPLED PHASE | [IV.H §§21–22](../papers/H2-Prime-tests.tex) | Common interval and quantitative unmatched companion | [Interval checks](../checks/short-phase.py) |
| FIXED RECTANGLES | [IV.H §34](../papers/H2-Prime-tests.tex) | Two disjoint companion bands and a limitation of linear tests | [Polynomial signs](../checks/rectangles.py) and [continuous comparison](../checks/relaxation.py) |
| ALL SCALES | [IV.H §33](../papers/H2-Prime-tests.tex) | Two-sided counts in every intermediate factor-three band and a shrinking relative depth bound | IV.G §§2–4, IV.H §20 and [constants](../checks/companions.py) |
| COMMON PHASE | [IV.H §31](../papers/H2-Prime-tests.tex) | Two short sums detected at a common prime scale and capped decay law | §§29–30 and [cutoff check](../checks/bridge.py) |
| LOCAL LARGE VALUES | [IV.H §32](../papers/H2-Prime-tests.tex) | Local logarithmic mean and positive measure on fixed and moving lines | §§2 and 20 and [fraction check](../checks/bridge.py) |
| PRIME OSCILLATION | [IV.H §30](../papers/H2-Prime-tests.tex) | Single conjugate pair and recovery of limiting depth below 0.420 | Analytic consequence of §§19–20 and a fixed-depth count |
| FIVE JUMPS | [IV.H §28](../papers/H2-Prime-tests.tex) | Two vanishing identities and complex prime test below 0.13 | [Integer check](../checks/fifth-jump.py) and [results](../results/fifth-jump.txt) |
| SYNCHRONIZATION | [IV.H §29](../papers/H2-Prime-tests.tex) | Nearby logarithmic scales and weighted reciprocal convolution | Analytic deduction from support |
| FOUR JUMPS | [IV.H §26](../papers/H2-Prime-tests.tex) | Complex prime test below exponent 3/20 | [Check](../checks/fourth.py) and [data](../results/fourth.txt) |
| INVERSE | [IV.H §27](../papers/H2-Prime-tests.tex) | Short Hecke sums and their Dirichlet inverse, simultaneous detection | Analytic consequence of the support gap argument |
| FIFTH | [IV.H §25](../papers/H2-Prime-tests.tex) | Three jumps and a frequency-free prime prefix test up to the fifth root | [Interval checks](../checks/fifth.py) and [results](../results/fifth.txt) |
| SHORT SINE | [IV.H §23](../papers/H2-Prime-tests.tex) | Two large jumps, prime cutoff exponent 0.23 and dyadic sums | [Results](../results/short-phase.txt) |
| PRIME VARIATION | [IV.H §24](../papers/H2-Prime-tests.tex) | Variation over disjoint prime intervals for separated heights | Fourier variation theorem and zeta shift, analytic draft |
| ASYMMETRY | [IV.H §20](../papers/H-Maass-ladders.tex) | Standard depth 0.348, sine tests and local reflection asymmetry | [Interval checks](../checks/asymmetry.py) and [results](../results/asymmetry.txt) |
| SUPPORT | [IV.H §18](../papers/H-Maass-ladders.tex) | Individual and multiple zero bounds by positive convolution, revised companion thresholds | [Rational checks](../checks/support.py) |
| ISOLATION | [IV.H §19](../papers/H-Maass-ladders.tex) | At most one standard zero of depth at most 0.420 across a power interval | [Oscillatory integral bounds](../results/support.txt) |
| EDGE COUNT | [IV.H §16](../papers/H-Maass-ladders.tex) | Uniform density for growing scaled depths | Analytic detector and Gram estimate |
| SCHATTEN THRESHOLD | [IV.H §17](../papers/H-Maass-ladders.tex) | Unconditional series abscissa, endpoint undecided | [Finite examples](../checks/edge-counting.py) |
| HYBRID | [VI §§1–4](../papers/VI-Hybrid-reductions.tex) | Hybrid density (Thm 5), dual-phase truncation & cutoffs (Prop 6), short-cell cancellation (Lemma 11), and unconditional nonvanishing (Thm 12: $1/3,5/14,3/8,2/5$ at $p\asymp T,T^{3/2},T^2,T^3$) | [Local check](../checks/short-swap.py), [D-Arch check](../checks/d-arch-check.py), [audit](ant-core-audit.md) |
| CENTRAL DISK | [VI §§5–6](../papers/VI-Hybrid-reductions.tex) | Quantitative disk and derivative bounds under local trace conditions (unconditional; Thms 13–14) | Analytic deduction from the moments |
| SEPARATION | [IV.H §15](../papers/H-Maass-ladders.tex) | Two-sided ordinate confinement and simplicity | [Exact checks](../checks/repulsion.py) |

The [archive](../archive/) contains incoming files, historical variants and related notes. The precursor on arithmetic filtrations is in [maass-spectrum](../archive/history/maass-spectrum/). Its scripts and the historical exploratory scripts are preserved outside the active test suite. Some were written to generate or rewrite specific earlier drafts. Run those only in a disposable copy of the relevant old layout. Private Library links in the historical notes have been reduced to their labels.
