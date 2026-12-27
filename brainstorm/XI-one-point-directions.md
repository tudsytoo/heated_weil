# Pushing Paper XI Further & Future Directions

Brainstorm note · 27 December 2026 · Companion to [Paper XI](../papers/XI-One-point.tex) (`0b1df85`)

Paper XI is already a strong, self-contained paper. Pushing it from an 8–8.5 to a 9+ landmark—and seeing where its machinery naturally goes—splits cleanly into **(1) high-leverage upgrades to Paper XI itself** and **(2) new directions that fall out of its core mechanisms**.

---

## 1. Pushing Paper XI Itself Higher

### A. Highlight the hidden Quantum Chaos / Local Weyl $\Omega$-theorem already inside `Corollary \ref{bands}`
Right now `Corollary \ref{bands}` is framed modestly as a spectral discrepancy. Look at what it actually proves when you divide by the octave width $R$:
$$
\frac{1}{R}\int_R^{2R} |D(s)|\,ds \;\ge\; c\, R^{(d-1)/2}.
$$
Because the local Weyl main term $c_d s^d$ cancels identically between any two points (or any two globally isospectral manifolds, like Sunada/Vignéras pairs), $D(s) = R_x(s) - R_y(s)$ is the **difference of local Weyl remainders**.
* In $d = 2$, this is an **unconditional, every-octave $\Omega(R^{1/2})$ lower bound** on point-to-point eigenfunction-mass fluctuations—matching the exact **Berry random-wave fluctuation scale** $R^{1/2}$ (versus Bérard's $O(R/\log R)$ upper bound).
* Making $c$ and $R_0$ explicit in terms of the first unmatched loop length $a$ and local geometry would turn §6 into a headline result for the microlocal / quantum chaos community (Sogge, Zelditch, Canzani–Galkowski, Wyman–Xi).

### B. Extend to **finite-volume cusped hyperbolic manifolds** ("hearing a hyperbolic knot complement from one point")
Surprisingly little breaks when you allow cusps:
* The heat kernel $K_t(x,x)$ still uniquely determines the full spectral measure $d\mu_x$ (discrete + Eisenstein continuous spectrum) by injectivity of the Laplace transform of positive tempered measures.
* By finite propagation speed, the wave kernel $\cos(s\sqrt{\Delta})(x,x)$ is *still* a locally finite sum over $\Gamma$, so the Hadamard singular support still reads off $\mathcal{L}_M(x)$ with no cancellation.
* For $d \ge 3$, **Mostow–Prasad rigidity** still makes the competitor class countable; in `Lemma \ref{group}`, restricting to loxodromic elements of translation length $> L$ still gives dense axes and north–south dynamics.
* **Payoff:** You get one-point heat rigidity (and sharp $d+1$ / $2d+1$ sample counts) for **all finite-volume hyperbolic 3-manifolds, including hyperbolic knot complements**—a massive boost in visibility.

### C. Drop real-analyticity in $d = 2$ (or make it $C^\infty$ for fixed / locally symmetric competitors)
Real-analyticity is the main technical restriction a referee will poke at. Notice where it is actually used:
* Heat-kernel analyticity in $t > 0$ holds for **every $C^\infty$ metric**, so §2 and §5 (`Theorem \ref{finite}`) do not need metric analyticity.
* `Lemma \ref{group}` (killing normal axis rotations) is purely geometric and **never uses analyticity**.
* Only `Lemma \ref{count}` (turning pointwise matches into a local section $F$) and extending $A$ from a ball $U$ to all of $X$ use analyticity.
* Once you have a local section $F$ on an open set $U$ in $d = 2$, you don't even need analytic continuation of $A$: the triangle inequality on $b^k$ recovers the marked length spectrum, and **Otal / Croke** gives **global $C^\infty$ marked length spectrum rigidity** in dimension 2. Even getting a $C^\infty$ theorem for a fixed source vs. a countable $C^\infty$ list (or $C^\infty$ surfaces with an open-set/Baire-category quantifier) would broaden the paper's reach considerably.

### D. Close the genus-$g$ universal schedule gap ($12g - 9$ vs. $6g - 4$) and add quantitative stability
* In `Theorem \ref{finite}`, normalized hyperbolic $d \ge 3$ is sharp ($d+1$, $2d+1$), whereas genus-$g$ hyperbolic surfaces have a factor-of-2 gap between the universal upper bound ($12g - 9$) and the parameter-count lower bound ($6g - 4$). Narrowing or closing that gap on $\mathcal{M}_g$ is a clean Teichmüller-theory target.
* Because Guillarmou–Lefeuvre actually proves **Hölder stability** for local marked length spectrum rigidity, making the wave-to-length step quantitative on a compact thick part $\mathcal{T}_g(\varepsilon)$ would upgrade qualitative uniqueness to **finite-precision stability**.

---

## 2. Where These Ideas Lead (New Theorems & Bridges)

### 1. **One-Point Rigidity for Potentials $V$ and Magnetic Fields $A$ (No Analyticity Needed)**
This may be the single cleanest immediate spin-off of Paper XI:
* Fix a *known* closed $C^\infty$ negatively curved manifold $M$, and consider the Schrödinger operator $\Delta + V$ ($V \in C^\infty(M)$).
* Adding $V$ does **not** move the singular support $\mathcal{L}_M(x)$, so you can't use lengths alone. Instead, look at the **subleading Hadamard coefficient $u_1(x, \gamma x)$** at each arrival $r = d_X(x, \gamma x)$: along the geodesic $\eta$ from $x$ to $\gamma x$, $u_1/u_0$ is a purely geometric term minus a constant times $\frac{1}{r}\int_0^r V(\eta(s))\,ds$.
* At a generic point $x$ (where all loop lengths in $\mathcal{L}_M(x)$ are distinct, as in §7 of Paper XI), **no two loops interfere**. So the subleading conormal singularity of $K_t^{\Delta+V}(x, x)$ directly reads off $\int_{\gamma_x} V\,ds$ for every $\gamma \in \Gamma$.
* Applying Paper XI's $a^k$-averaging trick ($\lim_{k\to\infty} \frac{1}{k}\int_{(a^k)_x} V\,ds$) recovers the **closed-geodesic X-ray transform** of $V$ on every closed geodesic of $M$.
* By **Guillemin–Kazhdan ($d=2$) and Croke–Sharafutdinov (all $d \ge 2$)**, the closed-geodesic X-ray transform on functions is injective—so **$K_t^{\Delta+V}(x,x)$ at a single generic point $x$ uniquely determines $V$ globally on $M$** (and similarly, the leading holonomy phase $e^{i\int_{\gamma_x} A}$ of a magnetic Laplacian hears the magnetic field $dA$ up to gauge).
* Best of all: **no real-analyticity of $V$ or $M$ is needed**, and it connects Paper XI directly to the Paternain–Salo–Uhlmann geometric inverse problems school.

### 2. **A "Spatial-Arity Phase Transition" Across Curvature Regimes**
Compare [flat-tori.md](../correlation-ladders/research/flat-tori.md) and Paper XI:
* **Negative curvature (Paper XI):** **1 generic point** suffices ($d+1$ times in hyperbolic $d \ge 3$).
* **Flat tori (`flat-tori.md`):** 1 point **fails** in $d \ge 16$ (Milnor's pair), because homogeneity collapses $K_t(x,x)$ to the global heat trace; **1 generic pair (2 points)** suffices ($(d+1)^2$ universal times).
* **Natural unifying question:** What is the **minimum point-arity $k(\mathcal{C})$** needed to hear a manifold in a geometric class $\mathcal{C}$?
  * For products $M_{\mathrm{hyp}} \times \mathbb{T}^k$ or non-positively curved manifolds with flat strips, does $k$ jump from $1$ to $2$ precisely at the appearance of a flat factor?
  * What about **positive curvature** (lens spaces, Zoll manifolds, spherical space forms—where conjugate points destroy the positivity of Hadamard amplitudes and allow cancellation)? Understanding when 1 point vs. 2 points vs. $k$ points suffices defines a clean geometric invariant bridging Paper VIII, `flat-tori.md`, and Paper XI.

### 3. **Higher-Rank Locally Symmetric Spaces ($\mathrm{SL}(n, \mathbb{R})/\mathrm{SO}(n)$) & Bruhat–Tits Buildings**
* Paper XI's `Lemma \ref{group}` is really a **boundary/north–south rigidity theorem** for discrete groups acting on negatively curved spaces.
* In **higher rank** (like $\mathrm{SL}(3,\mathbb{R})/\mathrm{SO}(3)$, which sits right at the heart of the Heated Weil program's $\mathrm{GL}(3)$ work), regular closed geodesics and loxodromic elements still have dense limit-cone directions (Benoist), and **Mostow–Prasad rigidity** still makes the class of irreducible lattices countable. The main new obstacle is that flats have dimension $\ge 2$, so the distance differential norm isn't purely Euclidean $2|u|$ along singular directions—it encodes the Weyl-chamber vector distance. Adapting §4–§5 to higher rank would be a major theorem in symmetric-space geometry.
* In the **discrete / $p$-adic setting** (finite metric graphs, quotients of Bruhat–Tits trees, Ramanujan graphs): the exact analogue of Paper XI asks when the **random-walk / heat return curve $p_t(x,x)$ at one generic vertex (or edge point)** determines a metric graph or $p$-adic Mumford curve. That loops Paper XI right back into **Paper VII** (graphs / Rook–Shrikhande) and **Paper VIII**.

### 4. **Inverse Dynamics for Anosov Flows & Ruelle Resonances**
* Strip away the Laplacian: Paper XI's core theorem (`Theorem \ref{main}`) is purely about the **unlabelled set of return times $\mathcal{L}_M(x)$** of geodesic loops based at a single point.
* In a general contact Anosov flow (or magnetic / Finsler geodesic flow), the analogue of $K_t(x,x)$ is the **local Poincaré return-time spectrum** at a single generic point. Extending Paper XI to **Finsler negative curvature** (where the first-variation norm in §4 becomes the symmetrized Randers/Finsler norm) would test whether one-point return-time rigidity is fundamentally a **symplectic/Anosov** phenomenon rather than a purely Riemannian one.

---

## Top Two Next Moves

1. **Fastest high-impact theorem (Paper XII or an added section):** **One-point Schrödinger potential $V$ & magnetic field $dA$ rigidity** on a known $C^\infty$ negatively curved manifold via subleading Hadamard singularities + $a^k$-averaging + Croke–Sharafutdinov. It is short, $C^\infty$, unconditional, and genuinely surprising.
2. **Highest-prestige upgrade to Paper XI itself:** Add **finite-volume cusped hyperbolic manifolds** (Mostow–Prasad + knot complements) and explicitly frame `Corollary \ref{bands}` as an **every-octave $\Omega(R^{(d-1)/2})$ local Weyl remainder / Berry-scale fluctuation theorem** (even on isospectral pairs).
