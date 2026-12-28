# Heated Weil forms and inverse spectral problems

**What can you recover from a restricted observation?** A heat curve at one point, an average over a family of automorphic forms, and a table of joint outcomes each suppress different information. These research drafts study what survives, which ambiguities are unavoidable, and which additional measurements resolve them.

[Mathematical revision notes](review/mathematical-revisions.md) · [Program and publication plan](PROGRAM.md) · [Result index](review/lineage.md) · [Detailed revision notes](REVISIONS.md) · [Proof audits](review/) · [Build and reproduce](#build-and-reproduce)

**New to the subject?** Try the [two-sensor puzzle](START-HERE.md). It takes five minutes and assumes no calculus.

**Reviewing a paper?** The [publication assessment](review/publication.md) identifies the strongest claims, related work, unresolved steps and reproducible checks. The numerals track the history of the project. You can start anywhere.

## Start with a question

| Question | First reading | Scope |
|---|---|---|
| How many sensors does stable recovery need? | [XVI.B](pdf/XVI-B-Heat-design.pdf) · [Budget checks](results/heat-budgets.txt) | For $n$ modes and $p$ sites the relative sensitivity is at most $C\exp(-c\sqrt{n/p})$ even with arbitrarily early calibrated observations. Sections 2–3 compare Gaussian precision, count and exposure budgets. |
| Can one point determine both geometry and a potential? | [XV, §3](pdf/XV-Higher-rank-potential.pdf#page=3) · [Review guide](review/XV-fluctuations.md) | Closed locally symmetric spaces of noncompact type. A common cover is needed in general. |
| When do two spaces have identical return heat? | [XI](pdf/XI-One-point.pdf) · [XII](pdf/XII-Higher-rank.pdf) · [XVII](pdf/XVII-Root-synchronization.pdf) | Negative curvature, higher rank, and residual ambiguity on products. |
| How little joint heat data separates spaces? | [VII](pdf/VII-Fifth-heat-moment.pdf) · [VIII](pdf/VIII-Finite-heat-data.pdf) | The Milnor torus pair and reconstruction from finite configurations. |
| How close can a Maass zero lie to the edge? | [IV.G](pdf/G-Edge-density.pdf) · [IV.H](pdf/H-Maass-ladders.pdf) | Logarithmic-scale restrictions, companions and an unresolved isolated case. |
| What can be proved for an automorphic family? | [IV.D](pdf/D-Centered-density.pdf) · [VI](pdf/VI-Hybrid-reductions.pdf) | Centered density, hybrid estimates and nonvanishing. Read the [phase review](review/d-arch-reading.md). |
| Can reversible classical dynamics explain the observed correlations? | [Pentagon](correlation-ladders/research/pentagon.md) · [Finite temperature](correlation-ladders/research/kms-pentagon.md) | Five-outcome witness, distance to a classical model class and statistical tests. |
| Can motion be recovered from relative displacements? | [IX](pdf/IX-Diffusion-increments.pdf) | Joint increments in specified Markov models. The imaging examples are simulations. |

## What one point can tell us

[Manuscript](pdf/XV-Higher-rank-potential.pdf) · [TeX](papers/XV-Higher-rank-potential.tex) · [Checks](checks/loop-variance.py) · [Output](results/loop-variance.txt)

A long loop can have a vanishing average while its integral still fluctuates on the square-root scale. Theorem 3 uses these fluctuations to recover a smooth real potential on a known closed locally symmetric manifold of noncompact type from a generic point's diagonal heat curve. The proof treats both endpoint constraints and simultaneous arrivals. Corollary 7 bounds the squared negative half-order Sobolev norm by an energy of normalized loop integrals on irreducible lattice quotients of rank at least two.

Theorem 8 combines this with XII for unknown geometry. Section 4 separates an error estimate for normalized loop data from a theorem about actual heat observations. For an affine family of dimension $n$, almost every schedule of $2n+1$ positive times suffices on the fixed closed geometry. The inverse bound depends on the schedule and compact parameter set. Theorem 12 treats potentials constant outside a compact set on known irreducible finite-volume quotients of rank at least two.

[Octagon experiment](checks/octagon-returns.cpp) · [Return-word data](results/octagon-returns.txt). Two compact hyperbolic surfaces give an explicit test of pinning and independent reversals.

Theorem 15 treats arbitrary magnetic one-forms on products of closed negatively curved manifolds using directed two-point data. Proposition 22 constructs an intertwiner on the fixed-speed bundle for higher-rank connections. Descent to the manifold requires additional hypotheses. Theorem 24 uses extra low-frequency data on periodic flats. **Whether whole-flat means alone determine the function remains open.** The [review guide](review/XV-fluctuations.md) explains which steps need independent checks.

## Additional entry points

- **Potentials, boundaries and noise** — [XIII on negative curvature and magnetic fields](pdf/XIII-One-point-potential.pdf), [XIV on boundary correlators](pdf/XIV-Boundary-correlators.pdf), [XVI on stability](pdf/XVI-Stability-tomography.pdf).
- **Arithmetic methods** — [Original heated Weil manuscript](archive/history/originals/Heated-Weil-Forms.pdf), [III on Schatten moments](pdf/III-Schatten-ladder.pdf), [IV.A–H and V–VI catalog](REVISIONS.md#current-manuscripts). Earlier versions and superseded constants are documented in the [arithmetic audit](review/research-audit.md).
- **Correlation experiments** — [Program X](correlation-ladders/), [arity and measurement costs](correlation-ladders/research/arity-theme.md), [flat tori](correlation-ladders/research/flat-tori.md), [graphs and function fields](brainstorm/XI-analogues.md).

These are working manuscripts. The [December audit](review/dec28-audit.md) predates the new XV argument. Numerical checks exercise specific formulas or models. No GRH result, general recovery from noisy heat, or clinical imaging validation is claimed.

## Build and reproduce

Use a TeX Live installation with pdfLaTeX, Python 3.11 or later and GNU Make. From the repository root in a virtual environment run

```sh
python3 -m pip install -r requirements.txt
make -B all
make check
python3 correlation-ladders/checks/kms-pentagon.py
```

Each TeX file builds independently. [Checks](checks/) write individual logs to [results](results/). Exact rational checks certify inequalities for specified inputs. Numerical scripts illustrate models. Neither replaces verification of the analytic arguments.

## Revising the series

Use [papers](papers/) for current source and [pdf](pdf/) for the corresponding reading copies. Keep one authoritative proof per result and link related manuscripts. Update the [result index](review/lineage.md) when moving, merging or splitting a paper. Keep mechanical moves and mathematical changes in separate commits where practical. The [six incoming files](archive/incoming/) and [earlier drafts](archive/history/) preserve provenance. Use Git history for subsequent versions.
