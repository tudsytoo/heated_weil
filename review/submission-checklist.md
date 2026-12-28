# Submission Checklist: Papers VII, VIII, and IX

*Prepared 27 December 2026. Covers the three working drafts. VII and VIII need reconciliation with the separate corrections list. IX has undergone internal review only.*

---

## Summary Table

| Paper | Title | Primary arXiv | Secondary arXiv | MSC 2020 | Target Journals | Verification Scripts |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Paper VII** ([TeX](../papers/VII-Fifth-heat-moment.tex), [PDF](../pdf/VII-Fifth-heat-moment.pdf)) | *The fifth heat moment distinguishes Milnor's tori at every positive time* | `math.NT` | `math.DG`, `math.SP` | `58J53, 11F46, 11F27, 58J35` | *Proc. Amer. Math. Soc.*, *Bull. Lond. Math. Soc.*, *J. Number Theory*, *Int. J. Number Theory* | `checks/milnor.py` (`results/milnor.txt`) |
| **Paper VIII** ([TeX](../papers/VIII-Finite-heat-data.tex), [PDF](../pdf/VIII-Finite-heat-data.pdf)) | *How many points determine a manifold from heat?* | `math.DG` | `math.AP`, `math.SP` | `58J53, 58J35, 35R30, 53C24` | *Inverse Problems*, *Int. Math. Res. Not. (IMRN)*, *Comm. Partial Differential Equations*, *J. Geom. Anal.* | `checks/heat-noise.py` (`results/heat-noise.txt`) |
| **Paper IX** ([TeX](../papers/IX-Diffusion-increments.tex), [PDF](../pdf/IX-Diffusion-increments.pdf)) | *Recovering restricted motion from increments without an absolute origin* | `math.PR` | `math.ST`, `math.AP`, `physics.med-ph` | `60J05, 45D05, 62G05, 92C55` | *SIAM J. Imaging Sci.*, *Inverse Problems*, *Bernoulli*, *J. Magn. Reson.* (for theory + synthetic study split if desired) | `checks/three-position.py`, `checks/down-closed-recovery.py`, `checks/diffusion.py` (+ `reflecting.py`, `paired-design.py`, `robust-mix.py`) |

---

## Per-Paper Readiness Details

### Paper VII — Fifth Heat Moment on Milnor's Tori
- **Main theorem:** $M_m^{\mathcal D}(t) = M_m^{\mathcal E}(t)$ for $1 \le m \le 4$, while $M_5^{\mathcal D}(t) - M_5^{\mathcal E}(t) = 10\,321\,920\,\eta(\tau)^{50}\eta(5\tau)^{14} + 129\,024\,000\,\eta(\tau)^{44}\eta(5\tau)^{20} > 0$ for all $t > 0$ ($\tau = 4\pi i t$).
- **Classical context included:** §4 places the identity directly in the Witt–Kneser–Igusa theory of degree-$g$ Siegel theta series and the genus-4 weight-8 Schottky form $J_8$ (cycle rank $g = 4$ is minimal over all connected graphs; $J_8$ has strictly constant sign on the entire $A_4$-ray $\tau(I_4 + \mathbf J_4)$, which therefore avoids the genus-4 Jacobian locus).
- **Standalone packaging:** MSC 2020 and keywords added; References [1]–[9] complete with publishers/years; zero internal repository jargon required to read the paper.
- **Verification:** `checks/milnor.py` (exact integer arithmetic through Sturm bound $N_5 = 16$) verified against `results/milnor.txt`; `pdf/VII-Fifth-heat-moment.pdf` builds cleanly with zero LaTeX errors or warnings.

### Paper VIII — Finite Heat Data on Closed Manifolds
- **Main theorems:**
  - Theorem 1 (real-analytic, single time $t > 0$): $n = d(d+1)/2 + d + 3$ vertices determine $(M, g)$ up to isometry.
  - Theorem 4 & Corollary 9 (smooth $d \ge 2$ under local diagonal rank condition): triples at all times (Theorem 4), sharpened to just $2$ vertices at the $d$ rank-test times (Corollary 9), determine $(M, g)$ up to isometry.
  - Theorem 5 (arbitrary smooth $d \ge 2$, two known times $0 < t < t'$): $n = d^2 + 2d + 3$ vertices determine $(M, g)$ up to isometry.
  - Theorem 10 (spectral band stability without a spectral gap): explicit ridge-regularized generalized eigenvalue bounds on an $r$-net.
- **Standalone packaging:** MSC 2020 and keywords added; companion Paper VII referenced formally as `[7]` with full title; Reference `[2]` (Dym & Gortler) updated to *Found. Comput. Math.* (2024).
- **Verification:** `checks/heat-noise.py` verified against `results/heat-noise.txt`; `pdf/VIII-Finite-heat-data.pdf` builds cleanly with zero LaTeX errors or warnings.

### Paper IX — Recovering Restricted Motion from Increments
- **Main theorems:**
  - Theorem 1 (3 increments, general compact $K \subset \mathbb R^d$ with a unique directional maximizer): joint law of $(U_1, U_2, U_3)$ determines $K$ and $Q$ up to common translation.
  - Theorem 2 (2 increments): identifies the full Markov triple law up to translation on finite sets and on any affine image of a compact down-closed domain in $\mathbb R_{\ge 0}^d$ (boxes, $d$-simplices, non-convex notched boxes, curved orthant bodies) with positive regular densities, via exact $d$-dimensional Volterra factorization.
  - §§5–7: Honest synthetic feasibility study on 6-site and reflecting-comb models under matched energy/slew caps, explicitly stating limits (not a scanner protocol or clinical claim).
- **Standalone packaging:** MSC 2020 and keywords added; companion Paper VIII referenced formally as `[5]`; `Related work` standardized to `References` with complete author/journal/arXiv metadata for `[1]` (Demberg et al., *Phys. Rev. E* 2017), `[2]` (Ordinola Santisteban & Özarslan, arXiv:2106.16181), and `[3]` (Özarslan et al., *J. Chem. Phys.* 2023, arXiv:2301.00116).
- **Editorial option before submission:** Consider whether to submit §§1–4 as a pure probability/inverse-problems paper (to *Bernoulli* or *Inverse Problems*) or the full paper §§1–7 as a theory + waveform-design study (to *SIAM J. Imaging Sci.*).
- **Verification:** `checks/three-position.py`, `checks/down-closed-recovery.py`, and `checks/diffusion.py` verified cleanly; `pdf/IX-Diffusion-increments.pdf` builds cleanly with zero LaTeX errors or warnings.

---

## Pre-Upload Final Checks (Author Action Items)
1. Confirm author affiliation, email/ORCID, and any acknowledgments/funding statements to add to each `.tex` header before arXiv upload.
2. Decide whether to strip the top repository banner (`HEATED WEIL FORMS / PAPER VII–IX`) or replace it with a standard `\title`/`\author`/`\date` block for arXiv/journal templates (e.g., `amsart` for *PAMS*/*IMRN* or `siamart` for *SIIMS*).
3. Attach the exact verification scripts (`checks/milnor.py`, `checks/heat-noise.py`, `checks/three-position.py`, `checks/down-closed-recovery.py`, `checks/diffusion.py`) as ancillary files (`anc/`) on arXiv if desired.
