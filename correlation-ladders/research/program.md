# Correlation Ladders: Refocused Research Program

**Research program X · Revised 27 December 2026**  
Working roadmap revised after critical review of the initial brainstorm. Preserves the core mathematical results and evaluation standards while pruning speculative multi-field sprawl and decoupling three mathematically distinct tracks.

## Core lesson from the first audit

The original draft grouped three genuinely different mathematical engines under one label ("correlation ladders"):

1. **Fixed observable algebras and multi-lag realizability (X.A)** — operator theory, completely positive / completely positive semidefinite cones, and quantum Markov locality.
2. **Anonymous finite-point heat geometry (Papers VII & VIII)** — elliptic unique continuation, heat embeddings, modular/Siegel theta forms, and inverse spectral geometry.
3. **Relative-motion Markov identifiability (Paper IX)** — extreme-displacement conditioning and triangular Volterra operator factorization.

These three lines share an intuitive theme ("what survives incomplete observation?"), **not** a common proof engine: the one-step defect $D = C_2 - A^2$ plays no role in Papers VII–IX, and the thermal inspection benchmark ([X.B](thermal.md)) already confirmed that generic leakage criteria do not beat domain baselines under calibration drift. Treating them as one monolithic 12-week multi-domain sprint dilutes focus.

**Revised principle.** Separate the standalone pure-mathematics manuscripts from the correlation-algebra program, retire speculative physics/industrial wishlists, and concentrate Program X on the sharpest genuine mathematical seam it uncovered: **how fixed probe algebras (commuting observables) and spatial locality restrict finite-lag correlation tables of reversible dynamics.**

---

## Portfolio structure and priorities

| Track | Scope & mathematical engine | Publication status & immediate goal |
|---|---|---|
| **Track 1 · Standalone Inverse Spectral Geometry** ([Papers VII](../../papers/VII-Fifth-heat-moment.tex) & [VIII](../../papers/VIII-Finite-heat-data.tex)) | Finite-arity heat-matrix uniqueness on analytic/smooth manifolds; fifth heat moment on Milnor's tori | **Highest publication readiness.** Add Witt/Igusa Schottky-form context to Paper VII; prepare Paper VIII as a standalone inverse-spectral-geometry submission. |
| **Track 2 · Correlation Ladders Core (X.A)** ([commuting.md](commuting.md)) | Feasible correlation tables for commuting sign probes ($\mathcal{CP}$ vs. $\mathcal{CPSD}$ vs. $\mathcal{DNN}$), sharp two-lag defect bounds, and local-generator obstructions | **Primary active research target of Program X.** Extend X.A from $p=2$ to general $p \ge 3$, tighten lag-2 defect bounds, and prove local-rate chain obstructions (Q1). |
| **Track 3 · Increment Identifiability** ([Paper IX](../../papers/IX-Diffusion-increments.tex)) | Two-increment Markov recovery without an absolute origin via Volterra/triangular factorization | **Pure-math extension only.** Generalize Theorem 2 beyond rectangular boxes (e.g., triangular/simplex/convex domains); decouple from clinical MRI claims. |
| **Separate · Analytic Number Theory** ([Papers IV.H](../../papers/H-Maass-ladders.tex) & [VI](../../papers/VI-Hybrid-reductions.tex)) | Individual Maass zero depths and hybrid $\mathrm{GL}_3$ nonvanishing | Pause accumulating conditional diagnostics in IV.H §§25–35 (vacuous under GRH); prioritize independent verification of unconditional IV.H §§2, 7, 13, 18–20, 30 and Paper VI. |

---

## 1. Three observation models (retained taxonomy)

Keep these information budgets strictly separate—a theorem in one model never transfers automatically to another:

1. **Calibrated probes (Track 2 / X.A).** Each sensor/observable has a persistent identity across lags, giving matrix moments $C_j = V^* T^j V$.
2. **Anonymous configurations (Track 1 / Papers VII–VIII).** Point identities persist within one configuration across times, but disappear between independent draws.
3. **Relative motion (Track 3 / Paper IX).** Only consecutive displacements $U_j = X_j - X_{j-1}$ (or their Fourier transforms) are observed; absolute origin, orientation, phase, and gain may each be invisible.

Report separately the number of probes, time lags, observations per correlation, moment degree, bandwidth, independent repeats, calibration inputs, and computation.

---

## 2. Foundation of Track 2 (X.A): why unrestricted quantum probes add nothing

Let $T$ be a positive self-adjoint contraction on a real Hilbert space (the lag-$\tau$ propagator of a reversible semigroup), $V$ an isometry embedding $p$ orthonormal probes, $P = VV^*$, $C_j = V^* T^j V$, $A = C_1$, and $D = C_2 - A^2 = R^* R$ where $R = (I-P)TV$.

### Baseline facts (elementary)

* $0 \preceq D \preceq A - A^2$, with $D = 0$ iff the probe subspace is $T$-invariant.
* For any integer $n \ge 2$, $\|C_n - A^n\| \le \binom{n}{2}\|D\|$ (sharp in the small-defect limit, though loose at large $n$).
* For a single probe with moments $0 < a < 1$, $a^2 \le b \le a$, the classical Hausdorff moment bounds give $b^2/a \le c \le b - (a-b)^2/(1-a)$.

### Starting result B (no-go for unrestricted dichotomic probes)

Given real symmetric $p \times p$ matrices $C_0 = I, C_1, \dots, C_{2m+1}$ with block Hankel matrices $H = (C_{i+j})_{0 \le i,j \le m}$ and $K = (C_{i+j+1})_{0 \le i,j \le m}$, the following are equivalent:

1. $0 \preceq K \preceq H$ and $\ker K = \ker H$.
2. The data are normalized two-time correlations at integer lags of a finite-dimensional, tracially symmetric, continuous-time quantum Markov semigroup with pairwise anticommuting traceless dichotomic observables ($O_a = \sum_i V_{ia}\Gamma_i$, using at most $\lceil \operatorname{rank}(H)/2 \rceil$ qubits and Clifford jump operators $J_i$).

*(Verified in [`checks/quantum-ladder.py`](../checks/quantum-ladder.py) to $4 \times 10^{-16}$.)*

**Strategic implication.** Merely imposing quantum complete positivity and dichotomic probes yields **zero** new constraints beyond classical matrix Hausdorff moment theory. Any genuine physical or quantum restriction must come from:

1. **A fixed commuting probe algebra** (e.g., jointly uniform signs $Z_1, \dots, Z_p$),
2. **Spatial locality** (bounded-range generators on an interaction graph), or
3. **Coherent / non-detailed-balance dynamics** or **nontracial equilibrium**.

---

## 3. Active research agenda (Track 2 — X.A)

### X.A.1 · General $p$ commuting signs at lag 1 ($\mathcal{CP}$ vs. $\mathcal{CPSD}$ vs. $\mathcal{DNN}$)

For $p$ jointly uniform commuting signs $Z_1, \dots, Z_p$ on $\{\pm 1\}^p$ generating the $2^p$-dimensional commutative subalgebra $\mathcal{A}$:

* Pinched to $\mathcal{A}$, any reversible continuous-time classical Markov semigroup $T = S^2$ ($S = e^{(t/2)Q} \ge 0$) induces a $2^p \times 2^p$ **completely positive** doubly stochastic matrix $\widetilde{T} = (E_{\mathcal{A}} S)(E_{\mathcal{A}} S)^T \in \mathcal{CP}_{2^p}^{\mathrm{ds}}$.
* Any tracial quantum Markov semigroup $T = S^2$ ($S = e^{(t/2)\mathcal{L}}$ CP, unital, self-adjoint) induces a **completely positive semidefinite** doubly stochastic matrix $\widetilde{T}_{xy} = 2^p \tau(S(e_x)S(e_y)) \in \mathcal{CPSD}_{2^p}^{\mathrm{ds}}$.
* Both sit inside the SDP-tractable cone of **doubly nonnegative** doubly stochastic matrices $\mathcal{DNN}_{2^p}^{\mathrm{ds}}$.
* For $p = 2$ ($2^2 = 4$), Berman–Shaked-Monderer ensures $\mathcal{CP}_4 = \mathcal{DNN}_4$, and [commuting.md](commuting.md) gives the exact 1-lag region $\{A \succeq 0 : A_{ii} + |A_{12}| \le 1\}$.
* **Status (updated in [commuting.md](commuting.md) §5):** Proved exact $p = 3$ transport and frustrated-triangle ($\le 15/4$) bounds, exact rational $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{DNN}_8^{\mathrm{ds}}$ separation on $\{Z_1, Z_2, Z_3, Z_1 Z_2 Z_3\}$ ($40/9$ vs. $13/3$ certified over all 255 faces), and exact single-qubit pentagon $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{CPSD}_8^{\mathrm{ds}}$ separation on all 7 Walsh signs ($\operatorname{Tr}(H_5 G_5) = 2 - \sqrt{5} < 0$). Remaining open targets: prove/refute 3-sign $\{Z_1, Z_2, Z_3\}$ collapse, and determine whether a **continuous-time** quantum Markov semigroup $e^{t\mathcal{L}}$ (not just a discrete-time PSD channel $\Psi\circ\Psi^*$) can violate a classical $\mathcal{CP}_{2^p}^{\mathrm{ds}}$ inequality.

### X.A.2 · Sharp lag-2 defect bounds and two-lag feasibility ($p = 2$)

In [commuting.md](commuting.md) §3, $A = B^2$ with $B = \bigl(\begin{smallmatrix}.86 & .18\\ .18 & .38\end{smallmatrix}\bigr)$ has individually feasible $A$ and $A^2$, yet forces $\operatorname{tr}(C_2 - A^2) \ge 0.0018536$.

* **Status (updated in [commuting.md](commuting.md) §4):** Exact rational half-lag PSD dual yields $\operatorname{tr}(C_2 - A^2) \ge 0.0520488$ (**28.1×**) and certified operator-norm noise allowance $\epsilon < 0.01041$ (**26×**); exact rational quarter-lag Hausdorff $[0,1]$ dual pushes the point bound to $\operatorname{tr}(C_2 - A^2) \ge 0.06287548$ (**33.9×**, unrounded SDP $0.06404$); corrected mixture gives an upper bound of $0.101147$, leaving a **$1.61\times$** gap.

### X.A.3 · Local-rate locality bounds on interaction graphs (Q1)

Replace the extensive global generator norm $M$ in the naive bound $|C_{ij}(t)| \le \sum_{k \ge r} (Mt)^k / k!$ by **local-rate bounds** depending only on local interaction strengths and path counts between sites at graph distance $r$.

* **Status (resolved in [commuting.md](commuting.md) §6):** Universal Hilbert–Schmidt $L^2(\tau)$ proof yields $|\tau(Z_u e^{t\mathcal{L}}(Z_v))| \le (e^{tA})_{uv}$ with **zero diagonal** and $A_{wx} = R_{wx} + 2\|H_{wx}\|_{\mathrm{op}}$ (universal $c = 1$ for all $d \ge 2$, both coherent and dissipative, independent of $|V|$ and single-site noise), refuting any jump-rate quantum advantage above $c = 1$ and separating global $1\!-\!3$ swap ($0.09063$) from the universal nearest-neighbor ceiling ($0.00501$, **18.1×**) on a 3-qubit chain at $Rt = 0.10$.

### X.A.4 · Shot-budgeted missing-probe vs. non-Markovianity test (Q2 — optional experimental anchor)

Keep one clean, narrow experimental testbed: on 1–2 qubits, distinguish (a) Markovian dynamics with an unobserved coherent/dissipative mode from (b) genuine environmental memory (controlled ancilla + causal break), using explicit shot-noise and state-preparation/readout error budgets.

---

## 4. Standalone pure-math tracks (decoupled from Program X)

### Track 1 · Inverse spectral geometry & lattice heat moments

* **Paper VII ([VII-Fifth-heat-moment.tex](../../papers/VII-Fifth-heat-moment.tex)):** Explicitly connect $M_m^\Lambda(t)$ to the specialization $\Theta_{m-1,\Lambda}(\tau G_{A_{m-1}})$ of the genus-$(m-1)$ Siegel theta series and Witt/Igusa's classical genus-4 Schottky form $J_8$ (which explains $m \le 4$ identically while isolating what is new: an intrinsic geodesic-free heat observable and a strictly positive two-term level-5 eta-product identity for all $t > 0$). Ready for short-note submission.
* **Paper VIII ([VIII-Finite-heat-data.tex](../../papers/VIII-Finite-heat-data.tex)):** Polish Theorems 1–3 and Corollary 7 for standalone journal submission. Treat one-time smooth reconstruction (G1) and quantitative flat-torus stability (G2) as separate long-term open problems rather than short sprints.

### Track 3 · Increment identifiability (Paper IX theoretical core)

* **Paper IX ([IX-Diffusion-increments.tex](../../papers/IX-Diffusion-increments.tex)):** Theorem 2's Volterra-operator triangular factorization recovers $(m, p, q)$ from just two increments on rectangular boxes.
* **Target:** Extend Theorem 2 to **non-box domains**—starting with simplices / triangular domains and convex polytopes (or smoothly bounded domains via exposed supporting faces)—where nested lower rectangles fail, and separate this clean mathematical theorem from the exploratory MRI simulations.

---

## 5. Explicitly pruned / retired items

To prevent scope sprawl, the following items from the initial brainstorm are **removed from the active roadmap**:

* **Broad theoretical physics wishlist** (holography, CFT bootstrap, quantum chaos/Krylov statistics, non-Abelian gauge holonomies, Mori–Zwanzig chains). *One narrow exception:* if a lattice QCD collaborator wishes to test $D = C_2 - A^2$ on existing Euclidean correlator matrices against GEVP, treat it as a standalone side test.
* **Industrial & medical hardware portfolio** (knee MRI economics, battery/laminate inspection, seismology, optical scattering, molecular kinetics).
* **Thermal leakage sensor selection ([X.B `thermal.md`](thermal.md)):** Recorded as a completed synthetic negative/baseline result (calibration drift caused 48.2% false positives before projection, and the generic heat-leakage criterion showed no advantage over a regular sensor grid). Do not build hardware around this heuristic.

---

## 6. Milestone sequence (replacing the 12-week multi-domain sprint)

1. **Completed (Paper VII polish):** Siegel theta / Schottky form $J_8$ context and references added to Paper VII; `checks/milnor.py` verified.
2. **Completed (Track 2 / X.A core sprint):** Exact $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{CPSD}_8^{\mathrm{ds}} \subsetneq \mathcal{DNN}_8^{\mathrm{ds}}$ separations on 4 signs and all 7 Walsh signs, universal $L^2$ local-rate Q1 bound ($c = 1$), exact rational half-lag ($\epsilon < 0.01041$) and quarter-lag Hausdorff ($0.06288$, **33.9×**) duals, and corrected mixture upper bound ($0.101147$).
3. **Completed (Track 3 / Paper IX math extension):** Theorem 2 extended to arbitrary affine images of compact down-closed domains in $\mathbb{R}_{\ge 0}^d$ with machine-precision verification.
4. **Next (Open X.A targets & submission prep):** Resolve 3-sign collapse and continuous-time Lindbladian embeddability inside $\mathcal{CPSD}_{2^p}^{\mathrm{ds}}$; close the $1.61\times$ lag-2 gap; package Papers VII, VIII, and IX for submission; complete the adversarial audit of IV.H and Paper VI (branch `ant-core-audit`).

---

## 7. Shared evaluation rules & literature map

* Fix the prediction or decision target before running any optimization; report certified residuals and negative results verbatim.
* Pair every positive uniqueness/realizability theorem with an explicit sharpness counterexample (invisible summand, rank deficiency, non-Markovian or nonlocal control).
* Key literature checkpoints before claiming priority:
  * **Matrix moments & block quadrature:** Kimsey–Woerdeman / Dyukarev ([1701.04246](https://arxiv.org/abs/1701.04246)), block Gaussian quadrature ([2407.21505](https://arxiv.org/abs/2407.21505)).
  * **Completely positive & CPSD cones:** Berman & Shaked-Monderer (*Completely Positive Matrices*), Laurent & Piovesan ([1312.6643](https://arxiv.org/abs/1312.6643), CPSD cone for quantum correlations).
  * **Clifford / quasi-free Lindbladians & locality:** Prosen / Barthel–Zhang ([2112.08344](https://arxiv.org/abs/2112.08344)), Poulin ([1003.3675](https://arxiv.org/abs/1003.3675), open-system Lieb–Robinson bounds).
  * **Quantum stochastic realizability & Markovianity:** Jia ([1605.03502](https://arxiv.org/abs/1605.03502)), Korzekwa & Lostaglio (*PRX* 2021), Shahbeigi et al. (*Quantum* 2024), Pollock et al. ([1801.09811](https://arxiv.org/abs/1801.09811)).
  * **Schottky form & Milnor tori:** Witt (1941), Igusa (*J. Fac. Sci. Univ. Tokyo* 1981), Mohades ([2611.29403](https://arxiv.org/abs/2611.29403)).
  * **Inverse spectral geometry:** Bérard–Besson–Gallot (1994), Krupchyk–Kurylev–Lassas ([0709.2171](https://arxiv.org/abs/0709.2171)), Wang–Wyman–Xi (*BLMS* 2026).
  * **MR diffusion propagators:** Laun et al. (2011), Demberg et al. (*PRE* 2017), [2106.16181](https://arxiv.org/abs/2106.16181), [2301.00116](https://arxiv.org/abs/2301.00116).
