# Return heat and the pentagon model · 28 December 2026

> Later revision on 28 December. The [new proof in XV](XV-fluctuations.md) bypasses the open flat-mean question. This audit records the state before that revision.

Review range [25704ad through 892f846](https://github.com/tudsytoo/heated_weil/compare/25704ad...892f846). I reviewed the twelve intervening commits by following their results through the cumulative source, including the successive replacements of XII §7. The conclusions below are a mathematical self-audit. Independent review of the new proofs remains warranted.

## Main conclusion

[Paper XVII](../papers/XVII-Root-synchronization.tex) is the strongest addition. After XII aligns the lifts, for sources in the identity component the remaining return-heat ambiguity is exactly equality of subgroup counts on finite inversion orbits. Inversion acts once per irreducible lattice block. This can couple several simple geometric factors. An arbitrary rival must itself lie in the identity component after alignment. These statements classify matches following alignment. They give no algorithm for finding an alignment from noisy data.

The local argument has independent content. Inverting a fourth-jet ratio gives an absolute restricted root despite unknown compact holonomy. The ratio equals the trace of a shifted Dirichlet inverse, connecting the geometric argument with the earlier Schatten program. Uniform sign recovery has best universal constant three even at walls. In noisy data, small second derivatives can still make the ratio unstable.

## Findings by commit

| Change | Assessment and disposition |
|---|---|
| 200e702 · XIII | Keep the scalar and directed magnetic arguments. The transport phase and conjugation law used opposite kernel conventions. Use source-first throughout and invert the background gauge in the Livšic step. Require lifts witnessing directed separation. Replace the local bump argument, which can meet repeated arcs, by analytic approximation. |
| fd3559a · XII review | Preserve the roadmap as history. The journal and completeness predictions have no evidentiary role. |
| f0834dd · XII sampling | The parity lower bounds survive. Sharpness requires a corresponding upper bound. Restrict the claims for unanchored transfer and return accordingly. Shared anchored times retain the general sharp count. |
| 56f3941 · complex factors | The rank-one calculation remains a useful check. Equality of one chord or one root does not identify a general compact twist. The new proof uses commutation from a free point of a common flat. |
| a9fffd1 · cusps and discrepancy | Retain the heat-vector spectral argument including continuous spectrum and stabilizer weights. Use local irreducibility in the rank rigidity corollary. The octave argument requires a missing arrival and retains the irreducible-cover hypothesis. |
| 2156e54 · arbitrary products | Replaced the disjoint-prime argument. Galois containment of the Weyl group need not give equality over the original field. Membership of a rival in a connected factor cannot be inferred from a generic source twist alone. XVII uses a split extension for selection, then irreducibility over the original real subfield and a character trivial on the projected difference. Volume closes the heat proof. For tail sets alone the linked-lattice theorem assumes both groups connected-component valued. |
| c8280ee · XII refinements | Keep the countable reduction, wall treatment, doubled-root bookkeeping and small-time cusp estimates. XVII depends only on earlier geometric steps of XII, avoiding circular use of the linked theorem. |
| 27ee122 · XIV | A pole of a group element is ordinary in the chosen chart. Bounded comparison now uses normalized matrices. The original proof assumed separation of pair variables and inferred equality of individual translation lengths too early. Recover projective variables from squared forms, including the circle case, then recover primitive lengths from successive ratios. For finite schedules specify invariant boundary scales and smooth parameter dependence. For pairs use properness off the diagonal. |
| ae98735 · KMS | The channel and optimal lag survive. Complete the spectrum with the perpendicular Pauli direction. Correct the table and distinguish the conditional matching test from exact TV. At inverse temperature times gap 0.48 the former condition fails while the latter equality still holds. The numerical crossing locations for these two tests are estimates. |
| 6d1e257 · roadmap | Archive as a dated proposal. The obsolete strong approximation task is superseded. The higher-rank transform question and uniform stability remain active. |
| 99b462f · XV | Equal squared displacements up to a constant need a separate argument for different powers on one axis. Use large powers and the Jacobi index form. Control arbitrary angular variations in the projection estimate. Include the fixed second endpoint and justify subtraction in the slow-factor magnetic argument. XVII now gives periodic-flat reduction on all closed locally symmetric products. |
| 892f846 · XVI | A bandpass test has zero integral. The original heat lower bound neglected mixed frequencies and the noisy pencil needed a specified compression. Replace with multi-band cancellation, a slit-domain continuation bound, a nonlinear Borsuk–Ulam obstruction, and a compressed symmetric pencil bound. Separate synthetic curves from true closed geodesics. |

### Important limits

- Later revision — XIV now separates the period kernel, the open one-point problem and injectivity from dense boundary pairs. The following entry records the earlier draft.
- XIV recovers **closed-geodesic periods** of the normalized Born response by jumps of the inverse Laplace density. A leading asymptotic at the shortest chord does not justify peeling every later exponential. The cited trapped-set results do not supply the asserted general recovery on the convex core.
- XV leaves periodic-flat injectivity open for irreducible higher rank. The scalar product theorem uses products of negatively curved manifolds. Slice magnetic fields alone do not identify mixed curvature components.
- XVI controls fixed isolated loop observables with smooth priors. Its Sobolev lower bound concerns the whole potential. No matched optimal infinite-dimensional rate follows.
- The highest priority independent checks are the generic-torus selection and descent in XVII, the real projective case of XIV, and the uniform remainder constants in XVI. The new results rely on the alignment theorems of XI and XII where indicated. No formal verification or novelty priority is claimed.

## Verification

Built XII–XVII with pdfLaTeX twice per paper. Ran the six affected numerical scripts and the new [root check](../checks/root-synchronization.py) with one OpenBLAS thread. All completed without assertion failures. The root grid has 117,649 pairs and 48 nonzero equality cases. The 24 jet tests differentiate the hyperbolic formula and independently sum the Dirichlet trace. The XIII numerical magnetic quadrature now requests 1e-10 accuracy to avoid roundoff warnings. The KMS check constructs a classical comparator at the two crossings and between them. Numerical checks test formulas and examples only.

External inputs for XVII include [Lubotzky–Rosenzweig, Theorem 1.1](https://arxiv.org/abs/1205.5290), [Prasad–Rapinchuk, Theorem 1](https://arxiv.org/abs/1707.02508) and [DLMF 4.36](https://dlmf.nist.gov/4.36).
