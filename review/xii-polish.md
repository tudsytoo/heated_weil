# Pushing Paper XII to *Annals* / *Inventiones* Territory

Review & polish roadmap · 27 December 2026 · Companion to [Paper XII](../papers/XII-Higher-rank.tex) (`25704ad`)

Paper XII already has *Annals*-caliber **ideas** (the John ellipsoid recovery of the metric in higher rank, the transverse restricted-root Hessian + Dynkin connectedness argument, and the sharp opposite-cyclic-gluing counterexample). What separates a top specialist paper (*GAFA / JDG*) from an ***Annals* / *Inventiones*** paper is completeness of the classification, removal of artificial hypotheses, sharpness of bounds, and airtight referee-proofing.

---

## 1. Four Substantive Mathematical Upgrades

### A. Complete the classification of 1-point rigidity on products (close the gap in §7–§8)
Right now there is an unfinished middle ground:
* Irreducible cover $X$ $\implies$ 1-point $D_x$ succeeds (`Theorem 1(2)`).
* Reducible cover $X$, reducible lattice $\implies$ 1-point $D_x$ fails (`Section 8`, cyclic gluing on $S_1 \times S_2$).
* Reducible cover $X$, **irreducible lattice** $\Gamma$ $\implies$ `Theorem 6` only proves 1-point rigidity when **one simple factor is $\mathbb{R}$-split** *and* **the rival lies in $\mathrm{Isom}(X)^0$**.

An *Annals* referee will immediately ask for the **complete dichotomy**:
* **Drop the $\mathbb{R}$-split and identity-component hypotheses in `Theorem 6`** (or prove an exact necessary-and-sufficient condition in terms of the commensurator $P$ and factor sign-flips).
* *Concrete angle:* On a product $X = X_1 \times X_2$, the global identity $f_{g_j}(x_1, x_2)^2 = f_{h_j}(x_1, x_2)^2$ splits additively as $f_{g_{j,1}}(x_1)^2 + f_{g_{j,2}}(x_2)^2 = f_{h_{j,1}}(x_1)^2 + f_{h_{j,2}}(x_2)^2$ on all of $X_1 \times X_2$, which forces $f_{g_{j,i}} \equiv f_{h_{j,i}}$ **separately on every factor** (not just split ones). Pushing that factorwise identity with Margulis/Borel density to classify exactly when independent factor signs can occur would turn XII into a **definitive classification theorem**.

### B. Prove matching lower bounds for the finite sample counts in higher rank (`Theorem 7`)
In Paper XI, the $d+1$ and $2d+1$ counts are **provably sharp** (via mod-2 degree / $\mathrm{Sym}^2(M)\setminus\Delta$ cobordism on Belolipetsky–Lubotzky trivial-isometry manifolds). In Paper XII, `Theorem 7` only gives **upper bounds**:
* Prove that **$d+1$ return times** (for irreducible higher-rank quotients) and **$2d+1$ transfer times** cannot be lowered, using arithmetic higher-rank lattices with trivial isometry group (e.g., Belolipetsky–Lubotzky / Prasad–Yeung).
* Test whether **$d+1$ shared times** for anchored $(D_x, T_{xy})$ on products is sharp (or whether $(D_x, T_{xy})$ beats $2d+1$ while still hitting a topological floor). Sharpness turns a clean theorem into a quotable headline.

### C. Drop the "prescribed countable list" restriction for finite-volume / cusped quotients (`Section 10`)
Currently, `Theorem 1` handles *all* closed locally symmetric $d$-manifolds simultaneously (including variable factor scales and Teichmüller deformations of surface factors), whereas `Section 10` (cusps and torsion) restricts to a **fixed countable list** so it can skip the deformation argument.
* Upgrading `Section 10` to **all finite-volume locally symmetric $d$-manifolds simultaneously** (using Mostow–Prasad rigidity for rank $\ge 2$ and $d \ge 3$, plus real-analytic Teichmüller charts for punctured hyperbolic surfaces and variable factor scales) removes the main structural asymmetry in the paper.

### D. Explicitly connect to **Prasad–Rapinchuk isospectrality** & **Ballmann–Burns–Spatzier Rank Rigidity**
Two short, high-impact corollaries would dramatically widen the audience an *Annals* board sees:
1. **Breaking higher-rank isospectrality locally:** Explicitly apply `Theorem 1` + §9 to globally isospectral (even representation-equivalent / weakly commensurable in the sense of Prasad–Rapinchuk and Lubotzky–Samuels–Vishne) higher-rank locally symmetric spaces: *global heat traces and invariant-operator spectra coincide, yet a single generic point separates them with $\Omega(R^{(d+1)/2})$ local spectral discrepancy in every high-frequency octave $[R, 2R]$.*
2. **Unifying with Rank Rigidity:** Note (or combine with XI in a unified theorem) that by **Ballmann / Burns–Spatzier Rank Rigidity**, any closed irreducible real-analytic non-positively curved manifold of rank $\ge 2$ is automatically locally symmetric—so XI + XII together resolve one-point heat rigidity across the full rank-$\ge 2$ + strictly negative-curvature landscape.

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
