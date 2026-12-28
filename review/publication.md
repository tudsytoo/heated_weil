# Publication assessment and referee routes

28 December 2026 · [General introduction](../START-HERE.md) · [Manuscripts](../README.md) · [Result index](lineage.md)

## Editorial recommendation

Circulate XVI.B first to an inverse problems analyst and a mathematical statistician. Its main comparison can be checked without accepting any other paper in the series. Circulate the compact simple case of XV separately to a dynamics specialist. Keep a shared research overview, but give each submission its own problem statement, local notation, bibliography, proof dependencies and archive of checks. The common question is which observations retain enough information for recovery. A common theorem spanning the collection has not been established.

This pass examines XVI.B at e435960 and the matrix addition to XV at 33a8aef. Earlier arithmetic, geometry and correlation results are assessed here for presentation and dependencies. Their existing audits are linked below. This is an internal review, not external refereeing or a priority determination.

**Revision note.** The page numbers in the historical assessment refer to its original snapshot. In the new XVI.B, check Theorem 5 by following the complex Duhamel contour, its scale-uniform estimates and the dimension of the joint Taylor span. The old interpolation exponent has been replaced by a stretched exponential upper bound. Sharpness is open.

## First external read — [XVI.B](../pdf/XVI-B-Heat-design.pdf)

**Claim worth testing.** With unrestricted early times and a fixed budget of expected baseline counts, how many distinct spatial sites are necessary to achieve the optimal worst-case risk? Theorem 6 gives the rate. Corollary 7 gives the necessity of the site count. The coefficient enters the generator. Each location is both source and detector. All designs are chosen in advance.

| Reader | Check first | Where a proof could fail |
|---|---|---|
| Elliptic analysis | Lemma 2, p. 2 | The leading positive multiplier and the smoother remainder must persist after averaging over the entire segment joining two potentials. Check the step from form coercivity to the two-sided negative Sobolev estimate. |
| Approximation theory | Theorems 1 and 5, pp. 1 and 5 | The dimension loss must be paid once across sites. Check that the shell estimates are row norms and that the interpolation cost stays independent of the smallest time. |
| Statistics | Theorem 6 and Corollary 7, pp. 6–7 | Confirm that the residual subspace is chosen at zero before constructing alternatives. The perturbation estimate must hold simultaneously at all vertices. Verify the Poisson denominator under each budget. |
| Experimental design | Budget table in §3 | At fixed exposure the free diagonal grows without bound as time decreases. The zero infimum above dimension four identifies a breakdown of the ideal model. Finite-area detectors and dead time remain outside it. |

**Scope of the audit.** The fixed-time gain comes from the two ends of the Duhamel integral. In the early-time proof, the split at scaled time of order one and the two one-row approximations prevent an uncontrolled number of decades of interpolation near zero. In the risk proof the shell cube gives an averaged divergence bound, which suffices for testing signs. I found no counterexample in these steps. The earlier one-third exponent is superseded. The new upper bound also has no matching lower bound. In particular there is no sharp estimate here for an optimal single-site schedule.

**What to claim.** Two-derivative regularity, Sobolev sampling exponents and the usual mildly ill-posed statistical exponent have substantial precedents. Compare [Méhats–Pinaud, Theorem 3.1](https://arxiv.org/pdf/1512.01504), [Matthes–Rott, §5](https://arxiv.org/pdf/2502.21062), [Krieg–Sonnleitner](https://doi.org/10.1016/j.jat.2024.106098), [Nickl, Proposition 2](https://arxiv.org/pdf/1707.01764) and [Aldroubi et al.](https://doi.org/10.1007/s12220-021-00617-0). Lead with the two-potential estimate, the necessity of locations under arbitrary predetermined time allocations and the distinction between counts and exposure. The literature search was targeted. Check competing results again before any novelty statement.

## Second external read — [XV](../pdf/XV-Higher-rank-potential.pdf)

Start at the worked example in §3 and the [independent review questions](XV-fluctuations.md). Ask for separate reports on the fluctuation proof and the matrix extension. The exact sampling count in Theorem 11 follows a general idea in [Sontag, Theorem 2](https://arxiv.org/pdf/math/0111135). Concentrate on establishing heat-specific identifiability and separation of tangent vectors.

**Correction to Proposition 22.** For a product with several factors the simultaneous geodesic flow supplies only one central direction. The previous regularity argument missed the relative time directions. The revised proof uses continuity from endpoint perturbations, accessibility in each factor and [Wilkinson, §9, Theorem C](https://arxiv.org/pdf/0809.4862). A reader should check the isometric extension and its bunching for every finite order. Smoothness holds on a bundle for each fixed positive speed tuple. No joint smoothness in speeds is required. A smooth gauge on the manifold follows in the stated flat and single-factor cases. General descent is open. Compare [Cekić–Lefeuvre](https://arxiv.org/abs/2105.06376) for a different holonomy data model.

## Who can read the rest?

| Area | Entry point and background | Main publication obstacle |
|---|---|---|
| Heat moments and motion | [VII–IX](../PROGRAM.md#3-finite-observations-of-heat-and-motion) offer the most concrete first examples. Probability and linear algebra help. | Give a worked example before the general notation. Separate ideal observations from simulated acquisition. |
| Geometry | [XI–XVII](../PROGRAM.md#1-inverse-geometry-and-potentials) need spectral geometry, with dynamics and Lie theory for the product arguments. | Keep fixed versus unknown geometry explicit. Assemble the global XII and XVII dependencies in proof order before submission. |
| Arithmetic | [Earlier audit](ant-core-audit.md) and [D-Arch](d-arch-reading.md) are specialist reading. | Separate family bounds from individual zeros. Reconstruct the disputed transform and ranges independently. Identify one current statement per paper before circulating. |
| Classical and quantum correlations | [Pentagon](../correlation-ladders/research/pentagon.md) gives a small finite problem. | Specify the classical comparison class and readout assumptions next to each inequality. Distinguish a mathematical witness from a feasible experiment. |

An interested newcomer can work through the [ring puzzle](../START-HERE.md) without calculus. Going directly from that example to the proofs still requires analysis. For a seminar, ask the audience to predict which measurement design wins before revealing the numerical table. For specialists, give one paper and one precise falsification question per reader. The program-wide catalog is a reference for follow-up.

## Reproduce the checks for this review

From the repository root, with the dependencies in the [README](../README.md#build-and-reproduce), use Bash on a system with GNU Make and pdfLaTeX.

```bash
set -eo pipefail
make -B pdf/XV-Higher-rank-potential.pdf pdf/XVI-B-Heat-design.pdf
export OPENBLAS_NUM_THREADS=1
for name in heat-sites heat-budgets matrix-gauge-cauchy loop-variance single-sensor-tomography; do
  python3 "checks/$name.py" | diff -u "results/$name.txt" -
done
```

Small floating-point differences can depend on the platform. Inspect numerical tolerances before interpreting a diff. The torus checks test Fourier multipliers and noise scaling. The matrix script imposes the convergence rate in synthetic inputs. None of these calculations verifies a PDE estimate or a minimax lower bound.

Before submission, identify the responsible authors and contributions, confirm the target venue's disclosure requirements, obtain independent proof reports, and freeze an archive of the reviewed source, bibliography and diagnostics. The drafts still carry a program byline.
