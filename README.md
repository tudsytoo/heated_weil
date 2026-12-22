# Heated Weil forms

Research manuscripts · 21 December 2026

Start with the [research audit](review/research-audit.md) and [result index](review/lineage.md). For individual Maass zeros read IV.G and IV.H together. For family density read IV.D. VI establishes centered hybrid zero density and unconditional one- and two-piece central nonvanishing after verifying the spectral inputs (S). These are working proofs and models. Neither GRH nor a zero-free region beyond logarithmic scale is claimed.

## Latest revision

See the [confinement update](review/IV-GH-confinement.md) and [earlier ranking](review/IV-GH-tilted-tests.md). IV.H §14 upgrades phase-minimization into a recursive multichannel optimization giving lower limiting depths above 0.195, 0.087 and 0.0477 for the standard, square and cube channels, and Paper VI closes the spectral inputs (S) unconditionally. Run `python3 checks/verify-multichannel.py`, `python3 checks/verify-reverse.py`, `python3 checks/verify-tilted.py`, and `python3 checks/hybrid.py` to verify the finite inequalities.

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
| IV.H | [Maass ladders](pdf/H-Maass-ladders.pdf) | [TeX](papers/H-Maass-ladders.tex) | Phase minimization, depth bounds, companions and Hankel spectra |
| V | [Prime phases](pdf/V-Prime-phases.pdf) | [TeX](papers/V-Prime-phases.tex) | Local results and conditional norm estimate |
| VI | [Hybrid reductions](pdf/VI-Hybrid-reductions.pdf) | [TeX](papers/VI-Hybrid-reductions.tex) | Centered hybrid zero density and unconditional one- and two-piece central nonvanishing |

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
