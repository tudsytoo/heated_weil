# Pushing Paper XII to *Annals* / *Inventiones* Territory

Review & polish roadmap · 27 December 2026 · Companion to [Paper XII](../papers/XII-Higher-rank.tex) (`25704ad`)

Paper XII already has *Annals*-caliber **ideas** (the John ellipsoid recovery of the metric in higher rank, the transverse restricted-root Hessian + Dynkin connectedness argument, and the sharp opposite-cyclic-gluing counterexample). What separates a top specialist paper (*GAFA / JDG*) from an ***Annals* / *Inventiones*** paper is completeness of the classification, removal of artificial hypotheses, sharpness of bounds, and airtight referee-proofing.

---

## 1. Four Substantive Mathematical Upgrades

### A. Complete the classification of 1-point rigidity on products (close the gap in §7–§8)
* **Update 1 (Paper XII §7, `Theorem 6`):** Dropped the **rival identity-component restriction** ($\Lambda < \mathrm{Isom}(Y)$ arbitrary in the full isometry group, including factor permutations and non-identity components, even from tail lift distances alone) for any product with an $\mathbb{R}$-split factor.
* **Update 2 (Paper XII §7, `Theorem 7`):** Extended one-point rigidity to **non-split $\mathrm{PSL}_2(\mathbb{C})$ ($\mathbb{H}^3$) factors** (where $M_1 = \mathrm{SO}(2)$ is positive-dimensional, covering all Kleinian/Bianchi-type irreducible products $\mathbb{H}^3 \times \dots \times \mathbb{H}^3$) via the exact $\mathbb{H}^3$ Fermi-coordinate formula (which also rules out orientation-reversing glide-reflections), Margulis arithmeticity, Skolem–Noether, and Strong Approximation at a completely split prime $\mathfrak{P}$ forcing odd valuation $v_{\mathfrak{P}}(\alpha^2) = 1$. Verified to `4.58e-16` in `checks/higher-rank.py`.
* **Remaining open piece of 1A:** Products whose factors *all* have higher-dimensional non-split compact flat stabilizers $M_i$ with no $\mathbb{R}$-split or $\mathrm{PSL}_2(\mathbb{C})$ factor (e.g., $\mathrm{SU}(p,q) \times \mathrm{SU}(p',q')$).

### B. Prove matching lower bounds for the finite sample counts in higher rank (`Theorem 7`) — **DONE**
* **Closed in Paper XII §9 (`Theorem 8`, Sharp finite sample counts):** Using a codimension-$\ge 2$ fixed-point-locus / compact $1$-manifold path-transversality cobordism on $(N_{\mathrm{cfg}} \setminus S)/H$, Paper XII now proves:
  1. **$2d+1$ transfer times ($T_{xy}$)** is universally sharp on **every** closed locally symmetric manifold $M$ of noncompact type ($d \ge 2$), with no restriction on $\mathrm{Isom}(M)$;
  2. **$d+1$ shared times of $(D_x, T_{xy})$** is universally sharp on **every** closed locally symmetric manifold $M$ of noncompact type ($d \ge 2$), with no restriction on $\mathrm{Isom}(M)$;
  3. **$d+1$ return times ($D_x$)** is sharp on every closed locally symmetric manifold $M$ whose isometry group contains no reflections ($\operatorname{codim}\operatorname{Fix}(\sigma) \ge 2$, e.g. odd $|\mathrm{Isom}(M)|$ or $\mathrm{Isom}(M) \subset \mathrm{Isom}^+(M)$).

### C. Drop the "prescribed countable list" restriction for finite-volume / cusped quotients (`Section 10`) — **DONE**
* **Closed in Paper XII §10 (`Theorem 10`, All finite-volume locally symmetric quotients):** Full-curve rigidity (`Theorem 1`, `Theorem 6`, `Theorem 7`) now holds simultaneously against **all** effective finite-volume locally symmetric quotients of noncompact type of dimension $d$ (allowing cusps, torsion, independent factor scales, and punctured hyperbolic surface blocks) via Selberg's lemma, Mostow–Prasad strong rigidity, parabolic escape $d_Y(y, b^k y) \to \infty$ (preserving $\ell(b) = 0$ vs. $> 0$), Fenchel–Nielsen marked length rigidity on punctured surfaces, and Borel density for finiteness of $\mathrm{Isom}(N \backslash Y)$. The $d+1$ / $2d+1$ finite-time counts remain stated for countable lists of fixed finite-volume quotients.

### D. Explicitly connect to **Prasad–Rapinchuk isospectrality** & **Ballmann–Burns–Spatzier Rank Rigidity** — **DONE**
* **Closed in Paper XII §11 (`Corollary 11` & `Corollary 12`):**
  1. **Breaking higher-rank isospectrality locally (`Corollary 11`):** Any globally isospectral / representation-equivalent / weakly commensurable higher-rank pair (Sunada, Vignéras, Lubotzky–Samuels–Vishne, Prasad–Rapinchuk) is separated at a generic point with $\int_R^{2R}|D(s)|\,ds \ge c R^{(d+1)/2}$ and $|\nu|([R, 2R]) \ge c R^{(d+1)/2}$ in every high-frequency octave; on products, generic $D_x$ equality implies genuine commensurability (strictly stronger than weak commensurability).
  2. **Unification via Rank Rigidity (`Corollary 12`):** Combines Paper XI, Paper XII, and Ballmann / Burns–Spatzier Rank Rigidity into a single one-point rigidity theorem across all closed irreducible real-analytic strictly negatively curved families $\mathcal{F}$ together with **all** closed irreducible smooth non-positively curved $d$-manifolds of rank $\ge 2$ ($\mathcal{H}_d$), ruling out cross-matches between $K < 0$ and $\operatorname{rank} \ge 2$ via John ellipsoid local isometry.

---

## 2. Five Referee-Proofing Fixes Inside the Current Proof

An *Annals* referee will scrutinize these five compressed passages in [XII-Higher-rank.tex](../papers/XII-Higher-rank.tex):

1. **Ambient representation charts for countable reduction (§2, lines 144–199):**
   * Expand the 10-line sketch into a self-contained lemma. Explicitly justify: (i) why two valid marked quotients lying on the same ambient analytic patch have identical marked translation lengths even though the patch need not lie inside the valid representation locus, (ii) how non-orientable surface blocks and disconnected components of $\mathrm{Isom}(X)$ are handled, and (iii) why the product cover is fixed before descending to the finite quotient.
2. **Contraction & Gauss-decomposition bookkeeping (`Lemma 2`, lines 212–264):**
   * Explicitly state that $\theta$ fixes $o$ and $\mathfrak{a}^+$, hence preserves $-\mathfrak{a}^+$ and normalizes $N^\pm$ and $MA$; verify quantitatively that $c_j \to 1$ keeps both parenthesized factors in $a_{t_j}(v_j \theta c_j \theta^{-1}) = (u_j^{-1} c_j)\exp(D_j)m_j$ inside the open Bruhat cell $N^- A M N^+$; and add the 1-line $\mathrm{CAT}(0)$ justification that $p_j$ minimizes displacement of $g_j$ globally on $X$, not just on $F_j$.
3. **Wall limits & opposition conjugation in the John ellipsoid (`Lemma 3`, lines 280–326):**
   * Spell out the exact two-step limit: Howe–Moore mixing gives $(kH, l(-H))$ in the closure for *regular* unit $H \in \mathfrak{a}^+$, then continuity of the $K$-action passes to the wall limit $H \to H_i$; for $D_x$, choosing $k_0 \in N_K(\mathfrak{a})$ representing $w_0$ (so $k_0 H_i = -H_i$) and setting $l = k k_0^{-1}$ explicitly produces the contact gradient $-2kH_i$.
4. **Intrinsic root spaces in the transverse Hessian (§6, lines 419–475):**
   * Add one explicit sentence noting that because $h_j$ preserves the *same* maximal flat $F_j$ and $p_j$ minimizes both $f_{g_j}$ and $f_{h_j}$, the restricted root decomposition $\bigoplus_\alpha \mathfrak{p}_\alpha$ of $T_{p_j} F_j^\perp$ is intrinsic to $(X, F_j, p_j)$ and shared by $g_j$ and $h_j$. Also spell out the nonreduced ($BC_r$) case where both $\alpha$ and $2\alpha$ are roots.
5. **Local spectral measure & wave continuation with cusps (§10, lines 760–775):**
   * The heat-regularized vector $e^{-\epsilon \Delta/2}\delta_x$ trick is very slick; add a brief reference/check that the local small-time diagonal bound $K_\epsilon(x,x) \lesssim_x \epsilon^{-d/2}$ holds uniformly on compact subsets of a finite-volume cusped quotient (standard via finite propagation / local parametrix), yielding polynomial growth of the spectral measure and rigor for the cosine wave distribution.

---

## 3. Positioning & Presentation for an *Annals* Board

* **Reframe the introduction as a grand-arc story:** Contrast (i) global spectral non-rigidity (Sunada, Vignéras, Prasad–Rapinchuk), (ii) rank-1 local rigidity (Wyman–Xi, Paper XI), and (iii) the higher-rank obstruction (flats + compact twists + opposite cyclic gluings) and its exact resolution.
* **Include a clean main-results summary table:** Irreducible vs. product vs. irreducible-lattice-on-product vs. cusped; 1-point $D_x$ vs. transfer $T_{xy}$ vs. anchored $(D_x, T_{xy})$; exact sample counts and obstructions.
* **Drop "working proof for review" tone:** Replace the terse end-of-section sketches with full numbered lemmas and complete bibliography (adding Prasad–Rapinchuk, Lubotzky–Samuels–Vishne, Ballmann / Burns–Spatzier, Guillarmou–Lefeuvre, and Selberg's lemma).

---

## Highest-ROI Single Move

Closing **1A** (dropping the $\mathbb{R}$-split / identity-component restrictions on irreducible lattices in products to obtain a *complete classification* of 1-point rigidity across all closed locally symmetric spaces of noncompact type) + **1B** (sharpness of $d+1$ in higher rank) + tightening the **5 proof spots** in §2 above. That combination gives XII a serious shot at *Annals / Inventiones / JAMS*.
