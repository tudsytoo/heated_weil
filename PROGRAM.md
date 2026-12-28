# Research program and publication plan

*Light a fire in the dark*

28 December 2026 · [Manuscripts and starting points](README.md) · [Result-level provenance](review/lineage.md)

## Editorial decision

Lead the collection with a question that can be asked without introducing the machinery.

> If I release heat at a single point and watch what returns, can I tell where I am and what potential surrounds me?

The first arrival time measures geometry. At a fixed nonzero arrival the leading singular coefficient sees the geometric weight. Subtracting the known geometric contribution from the next coefficient gives a weighted sum of integrals of the potential. Coincident paths explain why a product geometry can hide information. XV asks how much survives even after those paths are summed.

For a first talk, begin with two opposite cyclic gluings from [XII](papers/XII-Higher-rank.tex). Give the audience the ambiguity before the uniqueness theorem. Then introduce the generic point, show a single transport equation from [XIII](papers/XIII-One-point-potential.tex), and draw the two intersecting time diagonals in [XV](papers/XV-Higher-rank-potential.tex). Finish with the precise common-cover conclusion. Reserve the arithmetic torus argument for a second talk.

## Four independent reading paths

### 1. Inverse geometry and potentials

**Main claim to review first.** On a fixed compact quotient of $\mathrm{SL}_3(\mathbb R)/\mathrm{SO}(3)$, does one generic return curve determine an arbitrary smooth real potential? XV gives a working proof. This case needs neither the arithmetic coupling of distinct simple factors nor the Anosov argument for isolated rank-one factors. It is the best place to falsify or validate the new mechanism.

| Reading | What the reader should take away | Dependency or qualification |
|---|---|---|
| [XI](papers/XI-One-point.tex) | How to pass from unlabelled arrivals to persistent geometric identities | Check the rival families in each theorem |
| [XII](papers/XII-Higher-rank.tex) | Higher-rank alignment and product counterexamples | Sections 2–5 precede the use of XVII |
| [XVII](papers/XVII-Root-synchronization.tex) | Recovery of root magnitudes, synchronization of signs, finite inversion counts | The local root estimate stands alone. The global argument uses XII and generic tori |
| [XIII](papers/XIII-One-point-potential.tex) | How subleading coefficients reveal integrals and how directed observations see magnetic phases | Known metric and specified loop separation |
| [XV](papers/XV-Higher-rank-potential.tex) | One-point potential recovery, finite sampling, simultaneous recovery on a common cover | See [proof dependencies and failure tests](review/XV-fluctuations.md) |
| [XIV](papers/XIV-Boundary-correlators.tex) | A boundary analogue using projective recovery | One-point Born data give chords and periods. Periods have a kernel for thin limit sets. Dense two-point Born data recover compactly supported potentials on a known quotient. |
| [XVI.B](papers/XVI-B-Heat-design.tex) | Optimal site counts and statistical errors | Compare exposure and count budgets |
| [XVI](papers/XVI-Stability-tomography.tex) | Fixed-loop extraction and nonlinear instability | Distinguish exact identifiability, stable coefficient extraction and reconstruction |

**Publication plan.** Keep XI independent. Prepare XII and the global sections of XVII as one geometric paper, ordered by logical dependency. Retain the sharp root estimate and the resolvent identity as a self-contained section or short companion if the independent phase-retrieval literature supports that choice. Combine the common transport argument of XIII with the scalar rigidity proof of XV for an inverse-problems audience. Give the main irreducible-cover proof before products. Keep the magnetic and variable-curvature product extensions in Part II. Review the new insertion argument separately from the scalar variance proof. Treat XIV as its own paper. Submit XVI.B separately after review of the spatial and statistical bounds. It is independent of the long-loop arguments. Keep the fixed-loop extraction estimates with the transport methods.

**How many sites matter?** XV gives generic exact time schedules at one point. XVI.B shows that on a fixed positive time window, retaining a fixed fraction of optimal sensitivity for $n$ modes requires order $n$ locations, even with continuous time records per location under RMS normalization. A spatial net at one time achieves this order. Arbitrarily early times preserve that location threshold under calibrated errors. With Poisson noise, earlier times improve the risk exponent under fixed raw exposure but leave it unchanged under a fixed baseline count budget. Next, incorporate finite detector area and readout cost.

### 2. Arithmetic and the original heated Weil program

Start with the [original manuscript](archive/history/originals/Heated-Weil-Forms.pdf) for motivation, [III](papers/III-Schatten-ladder.tex) for the moment method and the [arithmetic catalog](REVISIONS.md#current-manuscripts) for individual sources. The earlier sharp subleading rate remains flagged for review.

- **Individual zeros.** Present [IV.G](papers/G-Edge-density.tex) and [IV.H](papers/H-Maass-ladders.tex) together. State the current limiting depth bound and its normalization once. Distinguish the lower bound 0.348 from the test regime up to 0.420. In the latter regime the companion restrictions are necessary conditions. A companion may lie deeper, so iteration alone does not exclude the original zero. Extract the shortest proof of the current bound and put the progressively superseded constants, discrete models and computational certificates in an appendix.
- **Families.** Publish [IV.D](papers/D-Centered-density.tex) and [VI](papers/VI-Hybrid-reductions.tex) as a separate argument with a table of harmonic versus ordinary weights, smoothing and uniform parameter ranges. Put the [D-Arch correction](review/d-arch-reading.md) next to the proposition that uses it. Ask for an independent reconstruction of the dual phase and short-cell estimates before relying on the central nonvanishing conclusion.
- **Tools.** Keep IV.A–C and V as references with explicit pointers to the results actually invoked. IV.E–F document the route to the current edge bounds. The [result index](review/lineage.md) preserves their provenance.

The honest link to the geometry work is a shared interest in extracting information from spectral averages. XVII gives a particularly concrete instance through a Dirichlet resolvent trace and its Schatten powers. That identity supplies no new zero exclusion by itself.

### 3. Finite observations of heat and motion

Lead with [VII](papers/VII-Fifth-heat-moment.tex). Milnor's pair gives a concrete experiment in which several spatial moments agree and the next one distinguishes the spaces. Explain the difference between moment degree and graph cycle rank. Follow with [VIII](papers/VIII-Finite-heat-data.tex) on finite heat configurations. A set of attainable joint matrices can encode many placements, even at one time. A single fixed sensor in XI–XV observes a different object.

Give [IX](papers/IX-Diffusion-increments.tex) a separate applied probability audience. Present the ambiguity with one increment before the two-increment reconstruction. List the domain assumptions and the laws actually observed. Move the finite-pulse and mixture experiments after the ideal theorem. The next practical test is a blind comparison against a baseline at matched acquisition time and noise, with held-out physical data before making any imaging claim.

### 4. Classical and quantum reversibility

Begin with the [five-outcome pentagon](correlation-ladders/research/pentagon.md), followed by its [finite-temperature extension](correlation-ladders/research/kms-pentagon.md). Give the classical comparison class, readout convention and sampling model before the witness. Keep the adjacency crossing, exact total variation and the sufficient condition for a minimax adjacency test separate.

Use [trine](correlation-ladders/research/trine.md), [simultaneous probes](correlation-ladders/research/arity.md) and [commuting probes](correlation-ladders/research/commuting.md) for a second paper on which observations have to share a realization. Distinguish a mathematical witness from a laboratory protocol. The meaningful low-temperature target requires an active thermal readout and constraints on degeneracy.

## How to use arity

Arity is useful when the number of arguments sharing a realization is the variable under study. Record the other costs separately. For instance, a single spatial site with an exact continuous-time curve carries infinitely many temporal constraints.

| Example | Held fixed | Resource that changes |
|---|---|---|
| Milnor pair | Two locations and heat time | Spatial moment degree |
| Opposite gluings | Class of product manifolds | A transfer measurement anchored at the return site |
| XV | One point and a known metric | Which normalized fluctuations are retained in processing the full curve |
| Pentagon | One lag and detailed-balance classical competitors | Number of readout outcomes |
| Diffusion | Fixed lags and model class | Jointly observed increments |
| Maass edge | Form and asymptotic normalization | Which channels and scales must obey a common constraint |

Use the word *ladder* only when successive steps have a specified mathematical relation. For each proposed ladder write the map between steps, the information lost there and the obstruction to inversion. See the [arity note](correlation-ladders/research/arity-theme.md).

## Release order and maintenance

1. **Independent review now.** Send the simple higher-rank case of XV, the product extension and the arithmetic papers to separate readers. The review questions differ. The [pentagon](correlation-ladders/research/pentagon.md) and VII are compact examples suitable for parallel review.
2. **Consolidate after review.** Freeze a theorem statement, hypotheses, examples and exact proof dependencies before merging manuscripts. Keep the Roman numerals as permanent citations and update the [lineage table](review/lineage.md) for each move.
3. **Release reproducibly.** Give each submission a short abstract, a dependency list, a counterexample or boundary case, a script manifest and a dated limitations paragraph. Label exact certificates separately from floating-point diagnostics and simulated examples.
4. **Keep an audit trail.** The [December review](review/dec28-audit.md), [XV guide](review/XV-fluctuations.md), [arithmetic audit](review/ant-core-audit.md) and [chronological notes](REVISIONS.md) have different dates and scopes. None constitutes external peer review.

These are editorial priorities. The numbering and authoritative TeX locations remain stable while the arguments are being checked.
