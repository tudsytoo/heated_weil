# Paper XV · Guide for an independent reader

28 December 2026 · [Manuscript](../pdf/XV-Higher-rank-potential.pdf) · [Source](../papers/XV-Higher-rank-potential.tex) · [Finite diagnostics](../checks/loop-variance.py) · [Results](../results/loop-variance.txt)

## What changed

The earlier draft recovered the average of a potential on every periodic maximal flat. Those averages may discard information. Section 3 now uses unaveraged integrals of individual based loops, or sums over specific groups of coincident loops. The new claim is that these data already determine the potential. **Open Problem 16 is still open.** Theorem 17 assumes extra nonzero Fourier modes on the flats.

The leanest test case is a compact quotient of $\mathrm{SL}_3(\mathbb R)/\mathrm{SO}(3)$ by a torsion-free lattice. Here there is one lattice block, a two-dimensional flat, no generic-torus selection, no rank-one variance argument and no mixed reversals. Check this case before reading the product extension.

## How to try to break the proof

| Step | What must hold | A useful failure test |
|---|---|---|
| Lemma 2 | The first potential-dependent coefficient is linear in the path integral, with the same weight on reversal. | Check the factor $1/(4r)$ against the precise Riesz normalization of XIII. A single point always supplies both orientations. |
| §3.1 | Every long return between the chosen frame neighborhoods lands in a fixed coset and has exactly the required labels. | Check the order of the factors in $u a_T=g v$. On an irreducible lattice across several simple factors, XVII must give an entire subcoset of generic elements. A sequence of examples would be insufficient. |
| Lemma 4 | Two endpoint restrictions do not change the leading second moment. | After removing logarithmic endpoint intervals, check separately the near diagonal, the reflected diagonal and their intersection. In the near case the three-point estimate must absorb the cluster norm. |
| §3.3 | The endpoint shifts depend on the sampled frame. | Bounding the integrand pointwise costs order $\epsilon T$. The parameter Sobolev argument must control the endpoint-dependent choice at order $\epsilon\sqrt T$ in mean square. The limit in $T$ precedes shrinking the bumps. |
| §3.4 | Vanishing variance in every regular direction annihilates each centered component. | In rank two a density may vanish at zero. Test a positive patch away from zero and choose the normal to a line through it. For a rank-one singleton use the Anosov kernel theorem separately. |
| Corollary 5 | Direction averaging gives an observable lower bound. | Verify that the adjoint-invariant Casimir combination for the actual metric commutes with translations on frames. The norm bound applies after extracting and normalizing arrivals. |
| Theorem 6 | The exceptional set is independent of the rival and of both potentials. | Check countability after alignment, use the intersection lattice to reverse paths, and compare identical label lists before subtracting geometric terms. A Schrödinger large-time limit need not give volume. |
| Theorem 17 | A nearby flat of controlled regular period supports a sufficiently wide frequency cutoff. | Check uniform exponential closing at each frame and the tail of a convolution kernel raised to a growing power. The period parameter is the shortest regular translation, not the volume. |

## Relation to published inputs

The mixing input is [Björklund, Einsiedler and Gorodnik, Theorem 1.1](https://arxiv.org/abs/1701.00945), applied separately on irreducible frame quotients. Applying a strong-gap theorem to the entire reducible product without decomposition would be unjustified. The rank-one argument uses [Guillarmou, Theorem 1.1 and equation (1.1)](https://arxiv.org/abs/1408.4732). The ingredients from XII and XVII remain working proofs within this repository. The new step to review is the passage from conditioned correlations to exact based-loop data.

## What the computations establish

The Gaussian calculation tests the combinatorics of independent block reversals with two pinned endpoints. The matrix calculation tests the proxy geodesic on the universal cover. The Fourier integral tests a density with a zero at the origin. None tests the existence of an appropriate lattice coset or proves the limit theorem. A useful next experiment would sample actual return words on a compact locally symmetric quotient and compare measured loop energy with independent correlation estimates.

## Priority after review

1. Obtain an effective error as a function of the observation neighborhood and the loop length on a fixed compact quotient. Use it to seek a finite set of conditioned measurements on a spectral subspace.
2. For flat means alone, test whether all periodic torus functionals can vanish on a nonzero spherical representation. A statement for individual joint eigenfunctions will still require an argument against cancellation across representations.
3. Keep higher-rank joint recovery separate from the question of full heat equivalence on nonisometric products carrying a common nonconstant potential. Independent reversal changes the path seen by a coupled potential.
