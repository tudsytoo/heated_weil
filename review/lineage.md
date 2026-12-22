# Result index

Use the identifier in the first column in issues and commit messages. Keep identifiers when moving a result. When splitting, retain the old row as a pointer to the new rows. When merging, point each row at the common destination. Historical letter labels in the original submissions sometimes refer to different papers.

| ID | Current home | Origin and scope | Evidence |
|---|---|---|---|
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
| CONFINEMENT | [IV.G §10](../papers/G-Edge-density.tex) and [IV.H §§9–12](../papers/H-Maass-ladders.tex) | Auxiliary feedback, outer rectangles, three heights, inner exclusion and reverse cube/square implications | [Recursive](../checks/recursive.json) and [reverse SOS](../checks/reverse.json) certificates, [review](IV-GH-confinement.md) |
| TILTED | [IV.G §9](../papers/G-Edge-density.tex) and [IV.H §3](../papers/H-Maass-ladders.tex) | Single, pair and companion improvements, finite radius | [Six exact tests](../checks/verify-tilted.py) and [data](../checks/tilted.json) |
| PAIR | [IV.G](../papers/G-Edge-density.tex) | Vertical-density submission, multiplicities and two heights | [Rational tests](../checks/verify-density.py) |
| REFLECTION | [IV.G](../papers/G-Edge-density.tex) | Continuous model, reflected family, separate theta transform | [Model](../checks/check-model.py) |
| LIFTS | [IV.H](../papers/H-Maass-ladders.tex) | Three forced channels and restriction from PAIR | [Rational tests](../checks/verify-ladders.py) |
| BAND | [IV.H](../papers/H-Maass-ladders.tex) | Short-band criterion and discrete model | Arithmetic cancellation open |
| HANKEL | [IV.H](../papers/H-Maass-ladders.tex) | Remote singular values and tied depths | [Finite example](../checks/hankel.py) |
| ODD | [V](../papers/V-Prime-phases.tex) | Phase removal, odd shifts and translated heat | Local results |
| RATIO | [V](../papers/V-Prime-phases.tex) and [VI](../papers/VI-Hybrid-reductions.tex) | One and two denominators for the mixed moment | [Torus quadrature](../checks/haar.py) |
| HYBRID | [VI](../papers/VI-Hybrid-reductions.tex) | Prime-level cells, $w_4,w_5$ wall removal, exact local $p$-adic $w_6$ evaluation, centered hybrid zero density for all odd $1<p\le T^\beta$, unconditional verification of spectral inputs (S), and unconditional one- and two-piece central nonvanishing ($2/5-\varepsilon$ at $p\asymp T^3$, $3/8-\varepsilon$ at $p\asymp T^2$, $1/3-\varepsilon$ at $p\asymp T^{3/2}$, $3/11-\varepsilon$ at $p\asymp T$) | [Symbolic and scalar tests](../checks/hybrid.py) |

The [archive](../archive/) contains incoming files, historical variants and related notes. The precursor on arithmetic filtrations is in [maass-spectrum](../archive/history/maass-spectrum/). Its scripts and the historical exploratory scripts are preserved outside the active test suite. Some were written to generate or rewrite specific earlier drafts. Run those only in a disposable copy of the relevant old layout. Private Library links in the historical notes have been reduced to their labels.
