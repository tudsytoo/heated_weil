# Research audit of the heated Weil manuscripts

21 December 2026 · Revision for independent review

> **27 December 2026 addendum:** See the [adversarial ANT core audit](ant-core-audit.md). The unconditional core of IV.H (§§1–4, 7, 13–14, 16, 18–20, 30) passed line-by-line review with no fatal gaps (12 minor fixes applied). In Paper VI, Theorem 6 (hybrid centered zero density), Lemmas 7–11, §7.1, Corollary 16, and §8 Proposition 17 are unconditionally solid; however, **Theorems 12–15** are now explicitly marked conditional on hypothesis **(D-Arch)** because the dual AFEs $M_1^{(-)}$ and $M_{1,1}^{(-)}$ carry the oscillating phase $\kappa_\infty(\mu)^k = (G_{-\mu}(\frac12)/G_\mu(\frac12))^k$ outside Lemma 4(2) (finding **C1**), and unused Lemma 2 has been removed (finding **C2**).

## Editorial assessment

I would send IV.G and IV.H together for independent analytic review first. Their most interesting interaction is that a forced standard companion at three times the height must lie deeper. This constrains a proposed iteration. IV.D is the strongest family project if the spectral estimates survive review. V contains reusable local calculations. VI is now a research note with explicit hypotheses. None of the drafts has been independently certified for publication or priority.

## IV.G and IV.H · Earlier individual bounds

**Revision.** The [separate-weight tests](IV-GH-tilted-tests.md) supersede the single, pair and companion constants below. The earlier calculations remain useful as the starting point for the new argument.

Use a fixed level-one Hecke–Maass form as in IV.G. For comparable heights use the same $L=\log T$ and write $x=(1-\beta)L$. These are asymptotic tests with no effective starting height here.

| Test | Revised conclusion | Exact lower margin before the indicated final comparison |
|---|---|---|
| Double zero | Excluded for $x\le 1.049$ | 0.00005 after compulsory mass |
| Triple zero | Excluded for $x\le 2$ | 0.0013 after compulsory mass |
| Comparable heights with $L$ times the absolute-ordinate separation at least 25 | Mean depth exceeds 0.2283 | 0.00215 before the pole allowance |
| Same condition with bounded physical separation | Mean depth exceeds 0.253 | 0.00184 before the pole allowance |

The test averages the two exponential kernels. Convexity controls the mean depth, which is stronger than controlling the maximum. For bounded separation the symmetric-square difference frequency costs zero in the normalized limit. The two potentially small zeta frequencies still cost something. The estimate in IV.G bounds their total by $4(1+b^2/4)/(Rh^2)+o(1)$ for scaled separation $h$. The script checks both margins against this bound. Measuring absolute ordinates prevents counting a zero and its conjugate as a separated pair.

The earlier single-zero exclusion at 0.17285 still gives the baseline. At depth at most 0.187 the companion test of IV.H forces all three channels. In particular the standard companion near $3t$ has depth greater than $0.4566-x_0$, hence greater than 0.2696 in the common scale. There is no reason to reapply the first row to that companion. The rational tests verify the polynomial integrals. The disk estimates, limit passage and spectral inputs still require mathematical review.

Three claims in the submitted vertical-density extension should stay out of the abstract.

- **Global optimality.** The supplied numerical account gives no reproducible global dual certificate. Restricting the trace to the tempered interval would also need justification for these forms. The revision uses sufficient polynomials.
- **Divergent repulsion radius.** Marking one more zero increases the residual cost by $\delta_j/[s(\delta_j+s)]$ per unit weight. It remains positive even as one-zero slack tends to zero. The four channels also have different gamma backgrounds. Extending the density normalization in IV.G to a degree $j+1$ lift requires $(j+1)/2$ in place of one. A forced companion by itself gives no common vertical density across ranks.
- **Full Jorgenson–Lang example.** Theta inversion and the Bessel Mellin identity survive. A regularized entire gamma integral differs from an ordinary meromorphic gamma factor. The proposed continuous multiplier decays toward one only at inverse linear speed on the positive axis. A line comparison alone lacks the remaining contour control for an unbounded-domain Rouché argument. The revision gives a separate reflected entire example with a direct half-plane estimate. IV.H gives discrete prime data without automorphy. Combining the properties of two examples into a single counterexample would require another proof.

The short-band result in IV.H is a necessary signal for a bounded-depth sequence. The next substantive target is a uniform bound for that signal for actual Hecke coefficients at the resonant heights. The Hankel singular values recover the depths from a limiting profile. Knowing that profile satisfies a determinant identity alone gives no upper bound on the signal. These results leave the logarithmic scale and Maass GRH open.

## IV.D · Response to the referee

- **M1–M3.** Added the conductor and window comparison, Selberg's quadratic detector and the role of character orthogonality. At full degree-two width the conductor exponent coincides with the comparison in the report. The potentially valuable differences concern short spectral windows, interval length and logarithms. A full literature priority claim remains premature.
- **M4–M5.** Specified the regular tests and both index restrictions. The proof needs uniform truncation of both moduli before applying transform support. The reference to the spectral large sieve does not by itself verify that uniformity for every index in this argument. The degree-three theorem now assumes UT. The limit $a<1/2$ arises from the length of the dual product. No extension to arbitrary small balls was made.
- **M6–M9.** Defined Weyl-orbit counting and harmonic mass, separated the shrinking-displacement corollary and moved the uncentered obstruction to an appendix. Vanishing normalized mass need not be a vanishing fraction without a lower mass estimate. The relation to the individual papers is motivational. The report recommends a major revision and the degree-three issue is still open.

For the next proof pass establish a uniform tail bound per entry for polynomial indices on the balls used in IV.D. Check admissibility and the short-element support constants at the same time. Only then shrink the radius.

## V · What survives non-self-duality

The submitted proof under phase removal is about Young's inequality for an approximate functional equation. The replacement uses unitary modulation and independence of prime logarithms. The norm lower bound of full exponential size is stated with the prime first-moment input it actually uses. Higher powers share the prime phase. Constrained Sobolev edges require their own argument.

IV.B is the home of the signed Hermite theorems. The new V proves the odd-moment expansion, retaining the effect of inverse powers in Stirling's series. The archimedean criterion detects symmetry of the shifts only. An even centered heat weight kills an odd symbol identically. Translation gives an explicit observable instead. A zero at ordinate zero cancels in the signed difference. No universal three distinct minima or global self-duality criterion is asserted.

The full reciprocal can have an uncentered Haar bias at least of order $Y^{-17/25}/\log Y$ in IV.D's example. This exceeds the proposed error $Y^{-4/5}/\log^2Y$. The example allows unrestricted heights and says nothing adverse about a result with a different mollifier and height restriction. The rank and functoriality extrapolations from the submission are left in the archive.

## VI · Hybrid and mixed moments

Keep the congruence and compatibility argument. Its bounds include the subpower factor and depend on the lower relation between the prime and spectral aspects. The transform and modulus sum, variable gamma weights, oldform orthogonalization, continuous spectrum and signed first moment are separate obligations. The contragredient retains two local parameters. Omitting the ramified inverse can cost order $p^{-1/2}$ at the center. This can be handled in a centered mean square. It does not settle the global estimate.

The roadmap's identically-one holomorphic diagonal fails at independent shifts. The four-variable Schur formula in VI gives $1-4y^3+y^6$ when both denominator arguments are zero and both numerator arguments equal $y$. The numerical torus check is independent of the character calculation. The correction is summable strictly to the right of one third, which is useful for a contour approach.

The first target should be $p\asymp T$, $Y\le Y_*^{1-\epsilon}$, regular centers and a power margin. Seek a centered square before optimizing the endpoint. For nonvanishing, evaluate the signed first moment and positive second moment with a common normalization. A further upper bound on the real holomorphic second moment gives a two-piece improvement. The balanced 1/5 and 1/3 figures are conditional predictions. Fixed spectral parameter is outside the proposed growing-$T$ argument.

The incoming Python file checks a normalized sine, symbolic cells and scalar smoothing and Möbius models. The revised script asserts the minors explicitly. No script evaluates a hybrid automorphic moment. See the [result index](lineage.md) for the division between computations and proofs.

