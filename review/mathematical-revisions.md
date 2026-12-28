# Mathematical revisions · 28 December 2026

The review covered e435960. These revisions start from 1ad4ff2, which had already replaced XV’s incomplete transversality argument and added literature to XVI.B. The texts are working proofs. The supplied reports, proposed proof rewrites and this revision pass used AI assistance. The checks below are internal. They do not constitute external peer review.

## Results most in need of external scrutiny

1. **[XVI.B, Theorem 5](../papers/XVI-B-Heat-design.tex)**. At one site the small and large scaled-time tails each cost a single row. The middle interval costs order log squared in inverse error. In particular the relative sensitivity upper bound becomes $C\\exp(-c\\sqrt{n/p})$ for $p$ sites and $n$ modes. Check the three-leg integral for the uncalibrated derivative, the real scale factor applied after approximation and the simultaneous rank budget across all sites. There is no matching lower bound for sparse sites. The fixed positive window has a different exponent.
2. **[XIV, Born chords and periods](../papers/XIV-Boundary-correlators.tex)**. On a known quotient the one-point linearization gives long power chords. Periods can miss an infinite-dimensional space of potentials even within the core when its interior is nonempty and the limit set dimension is below one. The dense-pair argument extends the response by continuity, isolates individual jumps for generic pairs and uses [Graham, Guillarmou, Stefanov and Uhlmann](https://arxiv.org/abs/1709.05053). It requires the pair-indexed data. The full one-point potential question is open. The Schottky schedule proof now checks smoothness for smoothly chosen scales via nonvanishing word determinants.
3. **[XV, Section 3](../papers/XV-Higher-rank-potential.tex)**. Check the one-block mixing hypotheses and constants, summation across the compact factors and uniform control over the box of shifts before evaluation at random endpoints. The order is first long time, then small bumps. The projection–slice argument varies the direction. The finite-volume perturbation argument is for constants plus compactly supported functions on an irreducible quotient. The fixed-speed proof in Proposition 22 uses [Wilkinson, Section 9](https://arxiv.org/abs/0809.4862). A base gauge for general nonflat products remains open.

## Other changes by manuscript

| Paper | Revision and scope |
|---|---|
| [VII](../papers/VII-Fifth-heat-moment.tex) | Separate the classical low-genus coincidence from the rank-four witness, normalize the Schottky form and state the consequence on its imaginary ray. |
| [VIII](../papers/VIII-Finite-heat-data.tex) | Separate the counts by hypotheses and prove the fixed finite moment obstruction using high-dimensional surface moduli. The obstruction is for unrestricted topology in each dimension at least two. |
| [IX](../papers/IX-Diffusion-increments.tex) | In Theorem 1 the cap event forces only the middle point. Full support on the next step and weak continuity are needed to extend disintegration. In Theorem 2 the finite pivot requires two positive endpoint masses. In the continuum the two Volterra inverses preserve the same orthants. The ratio and its adjoint therefore reduce to multiplication, and normalization fixes that multiplier. Null appendages of the represented set are invisible. The manuscript now specifies the support convention. |
| [X](../correlation-ladders/README.md) | Identify the Horn functional, the static pentagon matrix, the continuous-time null, the simple-spectrum GNS obstruction and a perturbative KMS separation with simple spectrum. Separate the binary compatibility result from the commuting-readout separation. The notes remain modular. |
| [XI](../papers/XI-One-point.tex) | State source and competitor quantifiers, justify visible arrivals and persistent matches, expand the labelled-axis proof and distinguish almost-every-source schedules from schedules valid for every source. The lower bound is worst-case. |
| [XII](../papers/XII-Higher-rank.tex) | Include the exact jet and generic torus descent in Section 7. Its geometric inputs come from Sections 2–5. The asymptotic estimate alone would not imply torsion. Add the moving-chamber observation, common spectral multiplicities, incidence lemma and finite-volume references. |
| [XIII](../papers/XIII-One-point-potential.tex) | Replace an unsupported exponential remainder by convergence on two half-strips. Successive powers require only a vanishing error. Extract the gauge criterion and finite-family schedules, specify simplicity and leave the global sign question open. |
| [XVI](../papers/XVI-Stability-tomography.tex) | Add the finite-dimensional Lipschitz result, several-site obstruction and sharper compressed-pencil error. Keep the stronger hypothesis for invertibility. Remove the illustrative fit table from the theorem paper. No sharp modulus is asserted for the single loop. |
| [XVII](../papers/XVII-Root-synchronization.tex) | Add the line nearisometry consequence, separate the coset refinements, justify the centralizer for every final sample, count inversion fibres and exhibit equal orbit support with different multiplicities. |

## Verification and limits

All eleven edited TeX sources were run through two pdfLaTeX passes. Final logs had no undefined citations, unresolved references or multiply defined labels. The old shared theorem counters were retained for XI–XVII.

The following targeted checks ran successfully. Run from the repository root with the project dependencies installed.

```bash
set -e
for name in ads3-boundary diffusion fifth fifth-jump heat-budgets heat-noise heat-sites higher-rank higher-rank-potential loop-variance matrix-gauge-cauchy milnor one-point-schrodinger revision-identities root-synchronization single-sensor-tomography
do
  python3 "checks/$name.py"
done
for name in arity kms-pentagon pentagon quantum-ladder trine
do
  python3 "correlation-ladders/checks/$name.py"
done
```

[Additional checks](../checks/revision-identities.py) and [observed output](../results/revision-identities.txt) cover a complex matrix derivative, pencil perturbations, inversion counts, mixed product traces and a simple-spectrum KMS example. The mixed traces check the averaging algebra only. The [quadrature comparison](../results/higher-rank-potential.txt) uses two resolutions. None of these tests establishes a mixing estimate on an irreducible higher-rank quotient. The matrix gauge script's imposed intertwiner and matched monodromy remain algebraic consistency examples.

The separate HEAT-CORRECTIONS list referenced in the editorial overview was unavailable. VII and VIII address the items specified in the supplied overview. Further reconciliation with that list remains pending. References were selected for the arguments and comparisons retained in the manuscripts. The review's full reading lists and every historical priority assertion have not been independently verified. The other arithmetic drafts and proposed archival reorganization are outside this revision.
