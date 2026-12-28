# Highest-Leverage Next Moves for the Heated Weil Program

> Historical roadmap. The [28 December audit](../review/dec28-audit.md) supersedes its status assessments. The product proof now uses XVII, and XIV claims Born periods only. Journal ratings were speculative.

*Snapshot as of commit `ae98735` (Papers X.A, XI, XII, XIII, XIV).*

Current portfolio calibration (1–10 peer-review scale):
- **Paper XII** (Higher-rank & cusped rigidity): **9.0** (*Annals / Inventiones / JAMS* contender)
- **Paper XI** (Variable negative curvature + sharp counts): **8.0** (*GAFA / JDG / Math. Ann.*)
- **Paper XIV** (Euclidean $\mathrm{AdS}_3/\mathrm{CFT}_2$ boundary correlators): **8.0** (*CMP / JHEP / GAFA*)
- **Program X.A** (Unified `pentagon` + `kms-pentagon` + `trine` + `arity` + `three-sign`): **8.0** (*PRX Quantum / Quantum / CMP*)
- **Paper XIII** ($C^\infty$ Schrödinger & magnetic rigidity): **7.5** (*IMRN / Analysis & PDE*)

---

## Tier 1 — Immediate Conversion (Highest ROI per Hour)

### 1. Paper XII Final Submission Polish (*Math — Low risk, highest prestige ROI*)
`papers/XII-Higher-rank.tex` is mathematically complete (9.0). Remaining §3 items from `review/xii-polish.md`:
- Write an *Annals*-style architectural introduction with a **main-results summary table** (1-point vs. 2-point, compact vs. finite-volume, rank 1 vs. higher rank, sharp finite sample counts).
- Extract the disjoint-primes Strong Approximation step in `Theorem \ref{linked}` into a standalone lemma so a geometry/PDE referee can verify it without hunting through the proof.
- **Why first:** Zero mathematical risk; directly protects the strongest flagship paper.

### 2. Unify Program X.A into One Submission-Ready Paper + Close the Davies / Low-$T$ Gap (*Physics / Quantum Info*)
X.A's strongest pieces (`pentagon`, `kms-pentagon`, `trine`, `arity`, `three-sign`) currently live as separate markdown research notes under `correlation-ladders/research/`.
- **Consolidate** into one tight LaTeX paper targeting *PRX Quantum / Quantum / CMP*.
- **High-leverage physics upgrade:** Extend `kms-pentagon.md` (currently KMS-reversible up to $(\beta\omega)_c \approx 0.608$) to **GNS-reversible (Davies thermal) generators** and/or **all temperatures $\beta \in (0,\infty)$**. Closing the Davies detailed-balance / low-$T$ objection lifts X.A from **8.0 → 8.5+**.

---

## Tier 2 — Biggest Ceiling-Raisers (New Theorems & Flagship Upgrades)

### 3. Paper XIV → Higher-Dimensional $\mathrm{AdS}_{d+1}/\mathrm{CFT}_d$ ($d \ge 3$) + Thermal / Black Hole Correlators (*Physics / Math-Phys*)
`papers/XIV-Boundary-correlators.tex` currently covers $\mathrm{AdS}_3/\mathrm{CFT}_2$ (8.0). Two natural leaps push it to **8.5–9.0** (*CMP / JHEP* standout):
- **All dimensions $d \ge 2$:** Replace $\mathrm{PSL}_2(\mathbb{C})$ Möbius recovery on $\mathbb{CP}^1$ with $\mathrm{SO}^+(d+1,1)$ conformal cross-ratios on $S^d$ (Liouville's theorem makes $d \ge 3$ even more rigid), covering higher-dimensional convex cocompact manifolds and Euclidean wormholes.
- **Thermal / BTZ black hole angle:** Recover bulk horizon geometry or matter hair from a single boundary observer's thermal two-point function $G_\beta(t, x)$ — directly engaging the bulk-reconstruction and black-hole-information literature.

### 4. Higher-Rank Schrödinger Rigidity via Periodic-Flat Transforms (*Math — Bridging XII + XIII*)
`papers/XIII-One-point-potential.tex` recovers $V \in C^\infty(M)$ in negative curvature from $K_t^V(x, x)$ via X-ray injectivity along closed geodesics.
- The higher-rank counterpart — recovering $V$ from $K_t^V(x, x)$ on a locally symmetric space of rank $r \ge 2$ via **flat-torus / periodic-flat Radon transforms** — is a genuinely open, high-prestige geometric inverse problem where the Hadamard/asymptotic machinery of XII + XIII already supplies half the proof.
- Lifts the Schrödinger inverse-problem line from **7.5 → 8.5** (*Duke / GAFA / JDG*).

### 5. Quantitative Stability & Single-Sensor Numerical Reconstruction / Tomography (*Physics / Inverse Problems*)
Papers XI, XIII, and XIV prove sharp *uniqueness*, leaving open the quantitative stability modulus and algorithmic reconstruction from noisy single-sensor data.
- Prove **quantitative stability estimates** (logarithmic vs. Hölder moduli) for recovering geometric parameters (e.g., Schottky / length-spectrum parameters in XIV, geodesic lengths and potential Fourier/Laplace modes in XIII) from noisy $K_t(x, x)$ or $G_\Delta(z, z)$.
- Build a **working single-sensor numerical tomography prototype** demonstrating actual inversion from noisy data, characterizing conditioning, noise thresholds, and the sharp transition between well-posed finite-dimensional recovery and exponentially ill-posed high-frequency inversion.
- Bridges pure spectral rigidity to **inverse problems, quantum chaos, and wave tomography** (*CPAM / Inverse Problems / PRL*).

### 6. Discrete / $p$-Adic Twin: Bruhat–Tits Buildings & Ramanujan Complexes (*Math / TCS*)
Ask the Paper XII question on finite quotients of affine Bruhat–Tits buildings: does the single-vertex (or two-vertex) random-walk return sequence $p_n(x, x)$ determine the complex and break Lubotzky–Samuels–Vishne isospectral Ramanujan complexes locally? High novelty, opening combinatorics, HDX, and $p$-adic group audiences.

---

## Active Execution Track
- **Track 4:** Higher-Rank Schrödinger Rigidity via Periodic-Flat Transforms (bridging XII + XIII).
- **Track 5:** Quantitative Stability & Single-Sensor Numerical Tomography (bridging XI + XIII + XIV to inverse problems).
