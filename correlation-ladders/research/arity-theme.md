# How many observations must be kept together?

**Arity as a research question** · 27 December 2026

The useful common question is **which observations must share a single realization before two explanations become distinguishable?** A convincing answer includes a lower-order ambiguity, an observable that resolves it, and an account of the resources held fixed.

Use *arity* for the number of arguments in a specified joint measurement. Record a separate budget for the number of probes whose tables must fit jointly, lag count, moment degree, bandwidth and repeats. Do not compress these into a universal index. In particular a matrix of pairwise measurements on k probes still has correlation order two.

| System | What changes | What is held fixed | Strength of the claim |
|---|---|---|---|
| [Rook and Shrikhande graphs](../../brainstorm/heat-ladders.md) | 3 to 4 anonymous vertices | All times and full within-tuple heat matrices | Exact for this pair |
| [VII](../../papers/VII-Fifth-heat-moment.tex) | Fourth to fifth spatial moment | Same two locations in the integral, one heat time | Exact for Milnor's pair. Graph cycle rank is a separate structural parameter |
| [VIII](../../papers/VIII-Finite-heat-data.tex) | Vertices and shared times | Entire attainable ranges | General sufficient bounds. Minimality remains open |
| [IX](../../papers/IX-Diffusion-increments.tex) | One increment to the joint pair | Fixed lags, ideal displacement law | A sharp worst-case distinction in the stated models |
| [Simultaneous probes](arity.md) | k−1 to k probes | Correlation order two | All proper subtables may work at every time while the whole table fails at two |
| [Trine](trine.md) | One lag to two | Same six-outcome readout | Exact for an early-lag pair. A different single late lag suffices |

### A precise way to ask the question

Fix a null model class C, an observation family and a cost for each allowed block. For an alternative M define the discrepancy on blocks S by

$$
 d(S)=\inf_{N\in C}\max_{b\in S}\|O_b(M)-O_b(N)\|.
$$

A tolerance-dependent task is to minimize cost subject to $d(S)>2\epsilon$. The factor two allows error ε under both hypotheses. One common N must fit all blocks. Reversing the infimum and maximum can erase the effect. Exact infeasibility can also have zero distance from the feasible set, as at the trine boundary. In that case no positive tolerance is certified.

### A practical research target

Use the trine experiment to compare earlier joint readings with a late single reading. Price delay, preparation, measurement disturbance, calibration and statistical uncertainty separately. The two-lag error allowance is .0008 in operator norm. Turn it into a finite-shot cost and compare with the late single-lag witness before claiming an experimental improvement.

The [pentagon](pentagon.md) settles the minimum of five readout outcomes for robust one-lag separation and gives exact minimax testing under a TV budget. The [three-sign calculation](three-sign.md) closes the permutation-symmetric case. The asymmetric case remains open.

### What must stay fixed across observations?

On [flat tori](flat-tori.md) a generic displacement retained across times identifies the metric and the pair. At [good primes](prime-arity.md) the same prime must index every trace. A shared random sign preserves even parity but erases odd parity. At a classical reversible midpoint the shared conditional distribution forces a mixture of independent pairs with equal laws. A useful test in each problem is to identify exactly which shared variable a proposed averaging step discards. Only the last setting uses the classical nonnegative Gram cone.

### Editorial recommendation

Use this question as the title of a synthesis paper or seminar. Keep individual proofs in their natural literatures. The geometry and quantum results share a precise quantifier issue. They have different mechanisms. Paper VI belongs in the analytic number theory sequence until a specific lower-order impossibility and higher-order resolution are proved there.
