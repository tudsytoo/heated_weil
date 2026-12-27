# Adversarial Audit of the Unconditional ANT Core (IV.H & Paper VI)

27 December 2026 · Independent line-by-line referee audit

This report audits the unconditional core of [`papers/H-Maass-ladders.tex`](../papers/H-Maass-ladders.tex) (IV.H §§1–4, 7, 13–14, 18–20, 30, plus §16 and IV.G dependencies) and all sections of [`papers/VI-Hybrid-reductions.tex`](../papers/VI-Hybrid-reductions.tex) (Paper VI §§1–8), cross-checked against [`review/research-audit.md`](research-audit.md), [`review/lineage.md`](lineage.md), and the companion verification scripts in [`checks/`](../checks/).

## Executive verdict

| Manuscript | Category (C) — validity-breaking gaps | Category (A) — unconditionally solid core | Category (B) — minor fixes |
|---|---|---|---|
| **IV.H (`H-Maass-ladders.tex`)** | **None found.** | §§1–4, 7, 13–14, 16, 18–20, 30 (depth bounds $.348/.200/.111$, isolation at $.420$, sine test $< \sqrt t$, reflection asymmetry, single-oscillation PNT Theorem 25 + Corollary). Minimal spine (§§2, 7, 13, 18–20, 30) is independent of §§9–15. | 12 minor items (B1–B11 patched in this PR; B12 noted). |
| **Paper VI (`VI-Hybrid-reductions.tex`)** | **C1 (CLOSED unconditionally):** omitted oscillating archimedean phase $\kappa_\infty(\mu)^k = (G_{-\mu}(\frac12)/G_\mu(\frac12))^k$ in dual AFEs $M_1^{(-)}$ and $M_{1,1}^{(-)}$ is now proved unconditionally in **Proposition 6** (`prop:d-arch`), restoring **Theorems 12–15** unconditionally. **C2 (removed):** 3 proof errors in unused Lemma 2 ($S_{w_6}^{(p)}$ for $p^2 \mid m_1$). | **All §§1–8 unconditional** after Proposition 6: §1 (Lemma 1 & centered $w_4/w_5$ wall), §2 (Prop 2), §3 (**Theorem 5** — hybrid centered zero density), §4 (**Proposition 6** dual-phase truncation & cutoffs, Lemmas 7–11, **Theorem 12** hybrid central nonvanishing), §5 (**Theorem 13** central disk), §6 (**Theorem 14** local traces), §7 (**Theorem 15** ordinary counting, **Corollary 16** exceptional-zero exclusion), and §8 (**Proposition 17** decay-rate transfer). | 7 minor items (B1–B7 patched). |

---

## Part 1 · `papers/H-Maass-ladders.tex` (IV.H)

### External inputs check (unconditionality)
All external inputs imported via IV.F §2 and IV.G §2 hold unconditionally for a fixed level-one Hecke–Maass cusp form $f$, **without** assuming Ramanujan or Kim–Sarnak:
1. Real spectral parameter (Roelcke–Selberg $\lambda_1 > 1/4$); note $(\mathrm{sgn}^\epsilon)^2 = 1$ makes $\mathrm{Sym}^2 f$ spherical at $\infty$ for both even and odd level-one Maass forms.
2. Cuspidality of $\mathrm{Sym}^2 f$ (Gelbart–Jacquet 1978) and $\mathrm{Sym}^3 f$ (Kim–Shahidi, *Duke Math. J.* 112 (2002), 177–197 / *Ann. Math.* 155 (2002)); level 1 rules out nontrivial finite-unramified character self-twists.
3. Rankin–Selberg simple poles and $\Re s = 1$ nonvanishing (Jacquet–Shalika 1981); exact prime-power identities $X^2-1=X_1^2-1$, $X^4-2=(X_2^2-1)+2(X_1^2-1)$, $X^6-5=(X_3^2-1)+4(X_2^2-1)+4(X_1^2-1)$ eliminate centered moments over all $p^r$ without Ramanujan.
4. Critical-line exponents $(\mu_1, \mu_2, \mu_3) = (1/3, 3/5, 1)$: Jutila–Motohashi [1], Lin–Nunes–Qi [2, Cor. 1.2], and Phragmén–Lindelöf convexity.
5. Vinogradov–Korobov zero-free region [6] and Thorner–Zaman $\mathrm{GL}_n$ log-free density [3, Thm 1.2].

### Section-by-section summary
- **§§1–2 (Lemma 3, support & zeros):** Solid. Linear mass bound, $r \ge 2$ vanishing via Cauchy–Schwarz, three-lines interpolation on $-L/2 \le \Re s \le 1$, Paley–Wiener–Schwartz support $[0, b_j]$, Hurwitz + Hadamard.
- **§3 (Theorem 1, finite radius $D = 4\,000\,000$):** Solid. IV.G (3), (10)–(11) signs and convergence verified; `verify-tilted.py` and `verify-ladders.py` exact rational certificates pass.
- **§4 (Theorem 2, short prime test $< 2/3$):** Solid (depends on §2 only).
- **§7 (Discrete Euler model & $\zeta'/\zeta = o(L)$):** Solid. Disjoint bands $L_n = 2^{n^2}$, semicircle orthogonality, Borel–Cantelli, and explicit scope disclaimer.
- **§§13–14 (Phase minimization & recursive multichannel optimization):** Solid. Exact rational certificates pass (`verify-reverse.py`, `verify-multichannel.py`). Note `L1_round1` in §14 has a narrow but exact rational margin (`+0.000007`), and §14's `.1950` bound is superseded by §18's `.347` and §20's `.348`.
- **§§18–20 (Theorem 11, Lemma 12, Theorem 13, Theorem 14 & Corollaries):** Solid. Frullani/subordinator construction, causal truncation, $1.57 < \pi/2$ positivity, one-jump splitting on $[.18, .825]$, and reflection-before-real-part step all check out.
- **§30 (Theorem 25 & Corollary, single-oscillation PNT):** Solid. Enlarged window disjointness, lower density $\ge .229$, explicit formula (26), and $-2\sqrt D$ recovery check out (with §16 or [3, Thm 1.2]).

### Category (B) items and disposition
- **B1 (patched):** Clarified prime powers $p^r$ ($r \ge 1$) with $X = \alpha_p^r + \beta_p^r$, $\theta = r t \log p$ in §13 (L451) and §14 (L507).
- **B2 (patched):** Disambiguated bare `(10)` and `(11)` references to `IV.G (10)` (L126) and `IV.G (11)` (L485).
- **B3 (patched):** Cited Gelbart–Jacquet, Kim–Shahidi (`[7]` and *Duke Math. J.* 112), and Jacquet–Shalika directly in §2 L75, and noted $(\mathrm{sgn}^\epsilon)^2 = 1$ makes $\mathrm{Sym}^2 f$ spherical at $\infty$.
- **B4 (patched):** Noted $C_{f,k,\epsilon}$ (L97) and "$N$ depending only on $f$" (L100) in Lemma 3.
- **B5 (patched):** Updated stale cross-revision remarks at L31 (Reading Guide), L55 (§1), and L296 (§8) to reflect Theorem 11 (`.347/.200/.111`) and §20 (`.348`).
- **B6 (patched):** Noted explicitly in §7 (L280) that the comparison shift $\delta = L_1^{-4/5}$ holds uniformly for all frequencies $\omega \in [2, t_1^C]$, matching its invocation in §19 (L783).
- **B7 & B8 (patched):** Noted in §30 (L1387) that finitely many low-lying/real zeros $|\gamma| \le 1$ fall into the $1 - \beta > 3/s$ bucket eventually, and that $|\rho| \ll e^{Cs} = o(h^{-1})$ justifies $W(\rho) = 1 + O(h|\rho|)$.
- **B9 (patched):** Kept `C` as an `iv.mpf` interval throughout the loop in `checks/asymmetry.py` (L64–70) with explicit `lo >= 1` check when `hi > 1`.
- **B10 (patched):** Added explicit `assert`s in `checks/verify-reverse.py` (cosine-rounding allowance `10^-7`, `u <= 13`), `checks/verify-multichannel.py` (`u <= 13`), and `checks/support.py` (cosine-rounding allowance `10^-7`, `5 * .447214^2 > 1`).
- **B11 (patched):** Added "(vacuously $+\infty$ if only finitely many such zeros exist)" to Theorem 11 (L701).
- **B12 (noted):** `L1_round1` in §14 has exact rational margin `+0.000007`; superseded by §§18–20.

---

## Part 2 · `papers/VI-Hybrid-reductions.tex` (Paper VI)

> *Numbering note:* Removing unused Lemma 2 shifted §2–§3 down by 1 (hybrid zero density is now Theorem 5), while inserting Proposition 6 (`prop:d-arch`) at the start of §4 restores the original numbering for §§4–8 (Lemmas 7–11, Theorems 12–15, Corollary 16, Proposition 17).

### Category (C1) — Omitted oscillating archimedean phase $\kappa_\infty(\mu)^k$ in dual AFEs $M_1^{(-)}$ and $M_{1,1}^{(-)}$ *(CLOSED)*
In the dual half of the approximate functional equation for $L(\frac12, \pi)^k$ ($k \in \{1, 2\}$), shifting $w \to -w$ produces
$$\frac{G_{-\mu}(\tfrac12+w)^k}{G_\mu(\tfrac12)^k} = \kappa_\infty(\mu)^k \cdot \frac{G_{-\mu}(\tfrac12+w)^k}{G_{-\mu}(\tfrac12)^k}, \qquad \kappa_\infty(\mu) := \frac{G_{-\mu}(\tfrac12)}{G_\mu(\tfrac12)}.$$
- Lemma 3(2) (formerly Lemma 4(2)) uses matched denominators $G_\mu(\frac12)^a G_{-\mu}(\frac12)^b$, which covers $M_1^{(+)}$, $M_2$ (where $\kappa_\infty(\mu)\kappa_\infty(-\mu)=1$ cancels), and $M_{1,1}^{(+)}$, **but not $M_1^{(-)}$ or $M_{1,1}^{(-)}$**.
- At every regular center $\mu^0 = i r^0 \in T\Omega$, Stirling gives $\kappa_\infty(ir) = \exp(i\Phi_{\mathrm{phase}}(r) + O(T^{-1}))$ with $\Phi_{\mathrm{phase}}(r) = \sum_{j=1}^3 r_j\log|r_j| - \frac\pi4\sum_{j=1}^3\operatorname{sgn}(r_j)$. Along the hyperplane $r_1+r_2+r_3=0$, $\sum v_j = 0$ cancels $\log T$, so tangential derivatives satisfy $D_v \Phi_{\mathrm{phase}}(r) = \sum v_j \log|r_j/T| = O_\Omega(\|v\|)$ (bounded, $O(1)$!) and $D_v^m \Phi_{\mathrm{phase}}(r) = O_{m,\Omega}(T^{-(m-1)}\|v\|^m)$ for $m \ge 2$.
- **Resolution (Proposition 6, `prop:d-arch`, verified in `checks/d-arch-check.py`):**
  1. **Tube holomorphicity & uniform modulus truncation:** Multiply by $\mathcal R_w(\mu)^k := \prod_{j=1}^3 \prod_{n=0}^{10} ((\frac12+w+\mu_j+2n)/T)^k$ (using the Gamma recurrence $\Gamma(z)\prod_{n=0}^{10}(z+n)=\Gamma(z+11)$ to make $\mathcal R_w(\mu)^k G_{-\mu}(\frac12+w)^k/G_\mu(\frac12)^k$ holomorphic on the entire tube $|\Re\mu_j|\le21$ with $O(e^{\frac{3\pi k}{4}|v|}(1+\|r\|_2)^{O(1)})$ growth!) and compensate by the degree-$K$ Taylor polynomial $T_{w,k,K}(w'\mu)$ of $\mathcal R_w(\mu)^{-k}$ at $\mu^0$. This approximates $H_w^{(k)}$ to $O_A(e^{-v^2/2}T^{-A}(1+\|\mu\|_2)^{-A})$ on $\max_j|\Re\mu_j|\le\frac{5}{14}$, and IV.D Lemma 2 applies verbatim on $|\Re\mu_j|\le20$ to establish uniform modulus truncation for $\max(D_1,D_2)>(pT)^B$.
  2. **Off-diagonal cutoffs ($w_4, w_5$ and $w_6$):** Localizing to $R_0 = T^{\delta/10}$ bumps on $\Re\mu=0$ and shifting the flat Mellin--Barnes contour `[BB, (5.8)]` to the pole-avoiding $L^1$ half-integer lines $(-C_0-\frac12, -C_0-\frac12)$ in Region I ($|y_1|,|y_2|\le T^{2-\delta}$) and $(-2C_0+\frac12, -C_0-\frac12)$ in Regions II--III ($\max(|y_1|,|y_2|)>T^{2-\delta}$), every piece (double residues, single residues, and all sub-regions 4A--4D of the double line, as well as $w_4, w_5$) has either a pointwise saving $T^{-\delta C_0}$ or an explicit directional phase gradient $\gg \delta\log T$ (since $D_v(k\Phi_{\mathrm{phase}})=O_{k,\Omega}(1)$ cannot cancel $\delta\log T$). Thus **Theorems 12–15 are now unconditional**.

### Category (C2) — Three proof errors in unused Lemma 2 ($S_{w_6}^{(p)}$ when $p^2 \mid m_1$)
The old Lemma 2 (L69–87 of the 27 Dec draft) was never invoked anywhere in §§2–8 (superseded by Lemma 11). While its stated identity holds numerically (`checks/hybrid.py`), it omitted definitions of $Y_j, Z_j$ and summation ranges, and its proof had three algebraic errors: (1) on $S_{\mathrm{cop}}$ for $(1, b), b \ge 3$, shifting $B_2 \mapsto B_2 + p^{b-1}t$ leaves the summand invariant mod 1 (needs $p^{b-2}t$); (2) on $S_{\mathrm{div}}$ for $a=2, b \ge 3$, shifting $(C_1, C_2) \mapsto (C_1 + pt, C_2 - p^{b-1}t)$ leaves the summand invariant mod 1 (needs $(\beta_2, C_2) \mapsto (\beta_2 + p^{b-2}t, C_2 - \beta_1 p^{b-2}t)$); (3) on $S_{\mathrm{div}}$ for $a, b \ge 3, p \mid \beta_1$, undefined $k$ vs $k'$ and a missing quadratic term in $(C_1 - \beta_1 k')^{-1}$ when $2v_p(\beta_1) + v_p(\beta_2) < a-1$.
- **Disposition in this PR:** Removed unused Lemma 2 from Paper VI §1 (retaining the numerical sanity test in `checks/hybrid.py` as historical record).

### Category (B) items (all patched in this PR)
- **B1:** Allowed $M_0 \ge 19$ in Lemma 4 to be chosen sufficiently large in terms of $A, \beta, K_0$ after fixing $B$, and noted that $Q_{w,K}(w'\mu)$ preserves `[BB, (5.6), (5.17)]` for the matched tests.
- **B2:** Defined $G_\mu(s)$ explicitly at first use; noted the negligible off-diagonal cross-terms $w_1 \ne w_2$ in Lemma 4(2); enlarged the splitting radius from $G\sqrt{A\log T}$ to $G\sqrt{(2A+10)\log T}$.
- **B3:** Defined $\mathcal N(\pi)$ at first use (§3) and stated $\epsilon < \frac32\eta$ in Lemma 5's single-ball bound.
- **B4:** Added the self-contained 2-line derivation of the $L(\sigma, \pi\times\widetilde\pi)$ bound for $\sigma > 1$ in Prop 9(3) from $-L'/L(\sigma) \le (\sigma-1)^{-1} + C\log C(\pi)$ and the $5/14$ bound.
- **B5:** Stated the clean order of operations between Lemma 8, Lemma 10, and $\widetilde h_w$ replacement; cited IV.D Lemma 4 for old cusp forms in Lemma 10; noted $\Re(1-s-z) > 5/14$ for $\pi \notin \mathcal U$ in Lemma 8.
- **B6:** Noted $P_\pi(y) \ge 1$ in §7.1 (L517) to justify absorbing the $+1$.
- **B7:** Fixed typos at L55 ($\gamma_{11}, \gamma_{32}, \gamma_{12}$), L174 ($A_{\widetilde\pi}(1,n)$), L205 (grammar), and L342 ($Q^{\varepsilon'/2}$).
