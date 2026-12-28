# Heated Weil | What can a limited measurement tell us?

You have fifty readings. Would you spend them watching one spot for longer or moving the thermometer around?

**[Try the five-minute ring puzzle](START-HERE.md)** · No calculus required.

![Two sites sampled repeatedly and fifty sites sampled once give very different weakest responses in a circle model.](figures/sampling.svg)

In this example each plan faces the change it would find hardest to detect. The two changes can differ. [See the calculation](checks/heat-sites.py) or jump to the [mathematical result](pdf/XVI-B-Heat-design.pdf).

Heated Weil began with heat-weighted questions about zeros of L-functions. Today these working manuscripts study what survives when a measurement hides some of the information. Each subject has its own methods. The Roman numerals record the history of the drafts.

## Start with a question

| Question | First read | Where to go next |
|---|---|---|
| How much can one thermometer reveal? | [How many sites are needed?](pdf/XVI-B-Heat-design.pdf) | [Known geometry](pdf/XIII-One-point-potential.pdf) · [Unknown geometry](pdf/XI-One-point.pdf) · [Higher rank](pdf/XII-Higher-rank.pdf) · [Boundary data](pdf/XIV-Boundary-correlators.pdf) |
| Can two spaces sound identical and still be distinguished? | [The fifth heat moment](pdf/VII-Fifth-heat-moment.pdf) | [Reconstruction from sets of heat matrices](pdf/VIII-Finite-heat-data.pdf) |
| What changes when observations have to fit together? | [Motion without an origin](pdf/IX-Diffusion-increments.pdf) | [Five outcomes at one lag](correlation-ladders/research/five-outcomes.md) · [Several probes and times](correlation-ladders/research/shared-observations.md) |
| How close can a zero come to the edge? | [A guide to the two thresholds](EDGE.md) | [Depth and isolation](pdf/H-Maass-ladders.pdf) · [Consequences for a hypothetical zero](pdf/H2-Prime-tests.pdf) · [Family averages](pdf/D-Centered-density.pdf) |

**Checking a proof?** [Dependencies and limits](PROGRAM.md) · [Result index and checks](review/lineage.md) · [Where the papers moved](CONTENTS.md) · [Arithmetic catalog](REVISIONS.md#current-manuscripts)

## What one point can tell us

![A trajectory and its reversal occupy two strips in the time square.](figures/diagonals.svg)

[Manuscript](pdf/XV-Higher-rank-potential.pdf) · [TeX](papers/XV-Higher-rank-potential.tex) · [Checks](checks/loop-variance.py) · [Output](results/loop-variance.txt)

A long loop can have a vanishing average while its integral still fluctuates on the square-root scale. Theorem 3 uses these fluctuations to recover a smooth real potential on a known closed locally symmetric manifold of noncompact type from a generic point's diagonal heat curve. The proof treats both endpoint constraints and simultaneous arrivals. Corollary 7 bounds the squared negative half-order Sobolev norm by an energy of normalized loop integrals on irreducible lattice quotients of rank at least two.

Theorem 8 combines this with XII for unknown geometry. Section 4 separates an error estimate for normalized loop data from a theorem about actual heat observations. For an affine family of dimension $n$, almost every schedule of $2n+1$ positive times suffices on the fixed closed geometry. The inverse bound depends on the schedule and compact parameter set. Theorem 12 treats potentials constant outside a compact set on known irreducible finite-volume quotients of rank at least two.

[Octagon experiment](checks/octagon-returns.cpp) · [Return-word data](results/octagon-returns.txt). Two compact hyperbolic surfaces give an explicit test of pinning and independent reversals.

In the [flat averages and magnetic recovery companion](pdf/XV-B-Flat-averages.pdf), Theorem 15 treats arbitrary magnetic one-forms on products of closed negatively curved manifolds using directed two-point data. Proposition 22 constructs an intertwiner on the fixed-speed bundle for higher-rank connections. Descent to the manifold requires additional hypotheses. Theorem 24 uses extra low-frequency data on periodic flats. **Whether whole-flat means alone determine the function remains open.** The [review guide](review/XV-fluctuations.md) explains which steps need independent checks.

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

## Editorial history

[Revision notes](review/mathematical-revisions.md) · [Proof audits](review/) · [Earlier publication assessment](review/publication.md) · [Release preparation](RELEASE.md)

The figures are included as vectors. Run **python draw.py** inside **figures/** with matplotlib and NumPy to regenerate them. Run **make verify** after building. **make packages** prepares individual source archives locally.

## Revising the series

Use [papers](papers/) for current source and [pdf](pdf/) for the corresponding reading copies. Keep one authoritative proof per result and link related manuscripts. Update the [result index](review/lineage.md) when moving, merging or splitting a paper. Keep mechanical moves and mathematical changes in separate commits where practical. The [six incoming files](archive/incoming/) and [earlier drafts](archive/history/) preserve provenance. Use Git history for subsequent versions.
