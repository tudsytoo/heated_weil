# Literature review and referee report

**Paper under review.** *Heated Weil Forms / Paper IV.D: Centered mollification in degree two and regular degree-three windows* (`D-Centered-density.tex`, draft dated 21 December 2026).
**Report date.** 21 December 2026.

---

## 0. Scope and what was checked

- **Companion papers.** The draft does not cite any other paper in the series. The review therefore treats it as self-contained (see major comment M9 on the series header).
- **Internal checks.** I re-derived every displayed estimate, (1)–(7), the Jensen step, the case analysis, the numerical parameter example in "Scope and checks", and the proposition in the last section.
- **External inputs checked against arXiv source.**
  - Blomer–Buttcane, *Global decomposition* (arXiv 1512.01152): Theorem 2 and all of §5, including the equations the draft cites by number.
  - Jutila–Motohashi (arXiv math/0505399): Lemma 7 and its proof, equations (2.1)–(2.2) and (3.7)–(3.19).
  - Blomer–Thorner (arXiv 2410.17158): Theorems 1.1–1.4, §3 and §4.
  - Sun–Wang (arXiv 2412.02416): Theorem 1.1, Proposition 1.3, §§5 and 8.
- **Not checked directly.**
  - Lemmas 8 and 9 of Blomer–Buttcane's GL(3) subconvexity paper (ASENS 2020). Blomer–Buttcane *Global decomposition* §5 imports them, and the draft relies on them through it.
  - The full text of Liu–Streipel (IJNT 2024). I saw only its metadata and abstract.
- **Bibliography flags.** Entries marked ✓ in §4 were checked against the source or publisher metadata during this review. Entries marked † are cited from memory and should be checked before use.

---

## 1. Summary of the claims

**Theorem 1 (degree two).**
- **Family.** All level-one Hecke–Maass cusp forms (both parities) with $T\le t_f\le T+M$, where $M=T^\vartheta$ and $0<\vartheta\le1$.
- **Weights.** Harmonic weights $\omega_f=1/L(1,\mathrm{sym}^2f)$, normalized by $(TM)^{-1}$.
- **Bound.** For $J\subset[-T,T]$ of length $H$, every $0<c<2\vartheta$, and $1/\log T\le\delta<1/2$:
$$\mathbb E_T\,N_f(\delta,J)\ll(H+1)\,\delta^{-1}T^{-c\delta}.$$

**Theorem 2 (degree three, regular window).**
- **Family.** Spherical level-one GL(3) cusp forms with $\mu_\pi\in T\Omega$. Here $\Omega$ is compact and separated from the Weyl walls and from the coordinate hyperplanes.
- **Weights.** $1/\mathcal N(\pi)$, normalized by $T^{-5}$.
- **Bound.** The same shape as Theorem 1 for every $c<1$. In conductor units ($Q\asymp T^3$) this is any exponent below $1/3$.

**Key lemma (anisotropic GL(3) orthogonality).**
- **Statement.** Take polynomials in $A_\pi(m_1,m_2)$ supported on $m_1m_2\le T^{2-\xi}$ and $m_1\le T^{1/2}$. Their weighted mean square is at most the corresponding Haar-$\mathrm{SU}(3)$ mean square, with no $T^\varepsilon$ loss.
- **Proof idea.** In this range every Weyl-element Kloosterman term in the GL(3) Kuznetsov formula is negligible.

**Proposition (last section).** In the SU(3) Haar model, take an *uncentered* mollifier with a linear-in-$\log$ taper from $Y$ to $Y^2$. Then the second moment exceeds $1+cY^{-17/25}/\log Y$ at some height when $\sigma=9/10$. So a bound $1+O(Y^{-4/5}/\log^2Y)$ uniform in height is impossible.

**Architecture of the proof.**
1. **Short-polynomial orthogonality (1).** Family averages of Hecke polynomials shorter than the family size are bounded by their Haar-model ("star model") norm.
2. **Model ratio bound (2).** $\|L_*(s_1)/L_*(s_2)\|_2\ll(2+L_0|s_1-s_2|)^A$ at distance $\beta=1/(10L_0)$ right of $1/2$. This gives the centered bound (4), $\|L_*M_*-1\|_2\ll T^{-a_0u}$, and the mismatched bound (5).
3. **Split.** Write $F-1=LM-1$ as a short part, of length below the family size, plus a remainder. The remainder is rewritten with the functional equation, and the dual sum is truncated at $T^{k/2+e}$.
4. **Conjugation.** The truncated dual sum is conjugated inside the absolute value. The product is then a Hecke polynomial in the standard orientation, which keeps $m_1\le d$ in GL(3). This gives (6): $\mathbb E|F-1|^2\ll T^{-2a_0u}$.
5. **Zero counting.** Use $G=1-(1-F)^2$, which satisfies $\log|G|\le|1-F|^2$. Apply Jensen on disks centered at $5/2+iv$ and integrate over $v$.

**Translation to conductor units.**

| | Analytic conductor $Q$ | Exponent in $T$ | Exponent in $Q$ | Limiting constraint |
|---|---|---|---|---|
| Theorem 1 | $\asymp T^2$ | any $c<2\vartheta$ | any $<\vartheta$ | dual length $T$ × mollifier $T^a$ < family size $T^{1+\vartheta}$ |
| Theorem 2 | $\asymp T^3$ | any $c<1$ | any $<1/3$ | the lemma's range $T^{2-\xi}$, and $m_1\le T^{1/2}$ |

---

## 2. Literature review

### 2.1 Selberg-type density near $\sigma=1/2$ for a single $L$-function

**Selberg (1946).** Selberg proved
$$N(\sigma,T)\ll T^{1-\frac14(\sigma-\frac12)}\log T.$$
The power of $\log T$ matches the total zero count, so the bound is useful down to $\sigma-\frac12\asymp1/\log T$. Selberg proved the analogue for Dirichlet $L$-functions modulo $q$ in a companion memoir.

**The quadratic device.** The method mollifies, sets $h=1-(1-\zeta M)^2=\zeta M(2-\zeta M)$, uses $\log|h|\le\log(1+|1-\zeta M|^2)\le|1-\zeta M|^2$, and applies Littlewood's lemma. See Titchmarsh, ch. 9 (2nd ed.)†. The draft's $G_f=1-(1-F_f)^2$ is exactly this construction.

**Mollifier length.** With a mollifier of length $T^{\theta}$ the method gives exponent $2\theta$ (in conductor units) in place of $1/4$. Later work improved the constant, e.g. Jutila (1983)†. The draft's "$c<2a_*$" is the family analogue of this $2\theta$.

**Fixed GL(2) forms.**
- Luo (1995) proved $N\ll_f T^{1-(\sigma-1/2)/72}\log T$ for level-one holomorphic forms.
- Sankaranarayanan (2007) proved the Maass-form analogue (author list to confirm).
- Beckwith–Liu–Thorner–Zaharescu (2023) treat general GL(2) and apply the result to fractional parts of zeros.
- Cossaboom (arXiv 2609.27715, 2026) proves $N_\pi(\sigma,T)\ll T^{\frac52(1-\sigma)+o(1)}$ by a Guth–Maynard-type argument. This is a different regime (σ well inside the strip), but it shows the field is active.

### 2.2 Families: level, weight, and conductor aspects

**Kowalski–Michel (1999).** They proved a Selberg-type density in the level aspect (weight 2, prime level). From it they deduced that the average analytic rank of $J_0(q)$ is bounded. Kowalski–Michel–VanderKam (2000) refined this. According to Blomer–Thorner, Kowalski–Michel's estimate has a single power of $\log q$, which is optimal.

**Hough (2012).** Hough proved the analogue in the weight aspect. Yin (arXiv 2610.37371, 2026) treats symmetric-square $L$-functions in the weight aspect, via the mollified second moment.

**Blomer (2023).** Blomer proved large-sieve-type orthogonality with **no $\varepsilon$-loss** in the level aspect for GL(n), for lengths $x\le cq$. This is the level-aspect analogue of the draft's (1) and of its GL(3) lemma.

**Blomer–Thorner (2024; Trans. AMS 2026). This is the main competitor.**
- *Level-$q$ GL(m) families* (Theorem 1.1):
$$\frac1{V(q)}\sum_{\pi}\frac{N_\pi(\sigma,T)}{L(1,\pi,\mathrm{Ad})}\ll_B T^m q^{-B(\sigma-\frac12)}F(q)(\log q)^5\qquad(0<B<1).$$
- *Spectral family $\mathcal G(Q)$* (Theorem 1.4): level-one $\mathrm{PGL}_m$ forms with analytic conductor $\le Q$. The bound is $T^mQ^{-B(\sigma-1/2)}(\log Q)^5$ for any $B<1$. Its large-sieve input is Jana (2021).
- *Method.*
  - A first-moment zero detector: Montgomery-type, with $\Gamma(w)Y^w$ and $Y=q^{1-\delta}$.
  - Cauchy–Schwarz of $|L|$ against $|M|$.
  - A mollifier as long as the family ($X\asymp q$).
- *Applications.* Average analytic rank, and equidistribution of $\{\alpha\gamma\}$.
- *Weights.* They stress that inserting the weights is hard but removing them is easy. Removal uses Li's upper bound $L(1,\pi,\mathrm{Ad})\ll\exp(C\log Q/\log\log Q)$.

**Near $\sigma=1$.** Kowalski–Michel (2002)† and Humphries–Thorner (2024), whose bound is $(qT)^{7.15m^2(1-\sigma)+\epsilon}$, treat this complementary regime.

### 2.3 Spectral (eigenvalue) aspect

**GL(2): Liu–Streipel (IJNT 2024).** They prove a twisted second moment of $L(s,f)$ at $1/2+\sigma+i\tau$ over level-one Maass forms. From it they deduce a weighted zero-density estimate in the spectral aspect. I could not check their exponent or window.

**GL(3): Sun–Wang (arXiv 2412.02416, Dec. 2024).**
- *Family.* Generic SL(3,ℤ) forms in balls of radius $M=T^\theta$ ($0<\theta<1$) about a centre $\mu_0$ with $|\mu_{0,i}|\asymp T$. Weights are $h_{T,M}(\mu_j)/\mathcal N_j$, and the test function is the Blomer–Buttcane one.
- *Theorem 1.1.* For $2/\log T<\sigma<1/2$ and $3/\log T<H<T^{\theta_1}$:
$$N(\sigma,H)\ll H\,T^{-\delta\sigma}\log T,$$
  for **some sufficiently small, unspecified** $\delta,\theta_1>0$.
- *Mollifier.* $\sum_{\ell\le L^2}\mu(\ell)A_j(1,\ell)x_\ell\,\ell^{-s}$, with a linear-in-$\log$ taper between $L$ and $L^2$ and $L=T^{\delta}$. Note that this uses squarefree $\ell$ only.
- *Proposition 1.3.* An **uncentered** mollified second moment $\le1+O(T^{-2\sigma\delta})$, uniformly for $|\tau|<T^{\theta_1}$.
- *Zero detection.* Selberg's Lemma 14, the Conrey–Soundararajan argument principle.
- *Applications.* Sun–Wang (arXiv 2502.01288, to appear in *Sci. China Math.*) use this weighted density to make the GL(3) analogue of Selberg's $S(t)$ moment theorem unconditional for generic $\mu_F$. That theorem was previously known only under GRH (Liu–Liu, Ramanujan J. 2021).

**Low-lying zeros of Maass families.** Alpoge–Amersi–Iyer–Lazarev–Miller–Zhang (arXiv 1306.5886), Alpoge–Miller (arXiv 1301.5702) and Čech–Devin–Fiorilli–Matomäki–Södergren (arXiv 2505.18712, level aspect) use related Kuznetsov bookkeeping. They are not density results, but they are natural related references.

### 2.4 Kuznetsov and large-sieve inputs

**GL(2).**
- Deshouillers–Iwaniec (1982)† is the original spectral large sieve.
- **Jutila (2000)** gives the short-window version. As quoted in Jutila–Motohashi, Lemma 7:
$$\sum_{K\le\kappa_j\le K+G}\alpha_j\Big|\sum_{N\le n\le2N}a(n)\tau_j(n)\Big|^2\ll(GK+N)(KN)^\varepsilon\|a\|^2.$$
- Jutila–Motohashi (2005) reprove this. Their proof contains the ingredients the draft cites:
  - the test function (3.8), $K^{-2}(r^2+\frac14)\sum_\pm e^{-((r\pm K)/G)^2}$;
  - the bound $\widehat h(x)\ll Gx^2/K$ in (3.10), which truncates large moduli;
  - the localization (3.15) to $|u|\le2\log K/G$ with phase $x\cosh u-2Ku$;
  - the conclusion (3.12) that only $\ell\ll N(GK)^{-1}\log K$ survives.
- **Consequence for the draft.** When $N\ll GK/\log K$, no modulus survives, so the Kloosterman side is negligible and the bound holds with no $\varepsilon$. This is exactly the draft's (1). Motohashi's monograph (Thm. 3.3)† has a refinement.

**GL(3).**
- *Blomer (2013).* Applications of the GL(3) Kuznetsov formula. His spectral large sieve has an $N^2$ term.
- *Buttcane (2016).* The SL(3) spectral Kuznetsov formula.
- *Blomer–Buttcane, Global decomposition (Crelle 2019), Theorem 2.* For $\Omega$ Weyl-invariant, compact and disjoint from the walls:
$$\int_{T\Omega}\frac{|\sum_{N\le n\le2N}a_n\lambda_\pi(n)|^2}{\mathcal N(\pi)}d\pi\ll_\Omega(T^5+T^2N)^{1+\varepsilon}\|a\|^2.$$
  - This is optimal: their Proposition 3 gives a lower bound $T^2N$ when $N\ge T^{3+\delta}$.
  - Their §5 states the Kuznetsov formula for general $\overline{A(m_1,m_2)}A(n_1,n_2)$. The Blomer–Buttcane test function (5.3) uses balls of radius $T^{1-\varepsilon}$.
  - **(5.6):** the long-element transform $\Phi_{w_6}$ is negligible unless
$$\min\left(|y_2|^{1/3}|y_1|^{1/6},\ |y_1|^{1/3}|y_2|^{1/6}\right)\gg T^{1-\varepsilon}.$$
    They note this holds even for $T^\varepsilon$-ball averages. It comes from Lemma 9 of their ASENS paper.
  - **After (5.17):** $\Phi_{w_4}$ and $\Phi_{w_5}$ are negligible for $|y|\le T^{3-\varepsilon}$. This comes from Lemma 8 of their ASENS paper.
- *Young (IMRN 2016)†.* A local version of the GL(3) large sieve.
- *Jana (2021).* Analytic newvectors, and a large sieve for the conductor family $\mathcal G(Q)$.
- *Buttcane–Zhou (2020).* The Plancherel distribution of Satake parameters on GL(3).

### 2.5 Haar ("star") models and ratios

**GL(2).** With harmonic weights, the Kuznetsov diagonal *is* the Sato–Tate (Plancherel) measure. Hence the equality in (1): $\mathbb E_*|P_*|^2=\sum|d_n|^2$. References: Bruggeman†, Sarnak (1987)†, Conrey–Duke–Farmer (1997)†, Serre (1997)†.

**GL(3) and families.** The GL(3) analogue is Buttcane–Zhou (2020). General families are treated by Shin–Templier (2016)† and Matz–Templier†.

**Ratios.** The local computation in the draft's last section (four leading zeta factors) is the local ratios structure of Conrey–Farmer–Zirnbauer (2008)†.

### 2.6 Positioning

| Result | Family | Exponent near $\frac12$ in conductor units | Height range | Logarithmic loss | Weights |
|---|---|---|---|---|---|
| Selberg 1946 | $\zeta$ | $1/4$ (later improved) | $[0,T]$ | $\log T$ | none |
| Blomer–Thorner Thm 1.4, $m=2$ | level 1, $t_f\le\sqrt Q$ | any $B<1$ | $\lvert\gamma\rvert\le T_h$, factor $T_h^2$, $T_h\le Q^{(1-\epsilon)/2}$ | $(\log Q)^5$ | $1/L(1,\mathrm{Ad})$ |
| Blomer–Thorner Thm 1.4, $m=3$ | level 1, $C(\pi)\le Q$ | any $B<1$ | factor $T_h^3$ | $(\log Q)^5$ | $1/L(1,\mathrm{Ad})$ |
| Liu–Streipel 2024 | level 1 GL(2), spectral | not checked | — | — | harmonic |
| Sun–Wang 2024 | generic GL(3), ball radius $T^\theta$ | $\delta_{SW}/3$, with $\delta_{SW}$ small and unspecified | $H<T^{\theta_1}$ | $\log T$ | $h/\mathcal N_j$ |
| **Draft, Thm 1** | level 1 GL(2), $t_f\in[T,T+T^\vartheta]$ | any $<\vartheta$ | any $J\subset[-T,T]$, factor $H+1$ | $\delta^{-1}\le\log T$ | $1/L(1,\mathrm{sym}^2)$ |
| **Draft, Thm 2** | GL(3), $\mu\in T\Omega$ regular | any $<1/3$ | any $J\subset[-T,T]$, factor $H+1$ | $\delta^{-1}$ | $1/\mathcal N(\pi)$ |

**Degree two.** Blomer–Thorner's $\mathcal G(Q)$ for $m=2$ contains the dyadic window $t_f\in[T,2T]$ as a positive proportion (about 3/4, by Weyl's law). So Theorem 1 at $\vartheta=1$ is Blomer–Thorner's exponent, with improved dependence on height and on logarithms. Theorem 1 is genuinely new only for **short windows** $\vartheta<1$. The comparison with Liu–Streipel still has to be made.

**Degree three.** The regular window $\|\mu\|\asymp Q^{1/3}$ has spectral mass $\asymp Q^{5/3}$. A heuristic Weyl-law count suggests $|\mathcal G(Q)|\asymp Q^{2}$ for level-one PGL(3). The count would be dominated by forms with one Langlands parameter of size $\le Q^{1/3}$, i.e. near a coordinate hyperplane. This should be checked against Brumley–Milićević or Jana.
- *If correct.* Blomer–Thorner's average implies on the regular window only $\mathbb E\,N\ll Q^{1/3-B\delta}(\log Q)^5$, which is nontrivial only for $\delta>1/3$. So **Theorem 2 is not implied by Blomer–Thorner.**
- *Against Sun–Wang.* Theorem 2 improves their exponent (explicit instead of small and unspecified), their height range (all of $[-T,T]$ instead of $H<T^{\theta_1}$) and their logarithm ($\delta^{-1}$ instead of $\log T$). It does so for windows of radius $\asymp T$ rather than $T^\theta$.

---

## 3. Referee report

### 3.1 Overall assessment

**Correctness.** I checked the analytic chain (1)–(7), the Jensen step and the last proposition, and found **no fatal error**. The parameter constraints close as claimed. I confirmed this independently on the example $a=0.40$, $b_0=1.93$, $b_1=1.96$, $e=0.04$.
- The two external inputs that carry the weight are:
  - the GL(2) short-polynomial bound (1), which follows from the proof of Jutila–Motohashi's Lemma 7;
  - the GL(3) anisotropic lemma, whose support checks I confirmed against Blomer–Buttcane §5.
- For the lemma, what remains to verify is the uniformity of the imported Blomer–Buttcane negligibility statements and of the truncation of moduli.

**Novelty.**
- **Theorem 2 is the more significant result.** The conjugation of the dual sum is a clean observation that keeps the first GL(3) index short and so permits an $\varepsilon$-free orthogonality lemma. Theorem 2 improves the only directly comparable GL(3) result, Sun–Wang.
- **Theorem 1 at $\vartheta=1$ is essentially Blomer–Thorner Theorem 1.4** for $m=2$, with sharper height and log dependence. The short-window case is its new content.

**Deficiencies.**
1. *Literature.* The three closest results (Blomer–Thorner, Sun–Wang, Liu–Streipel) are not discussed. The classical origin of the main devices is not acknowledged.
2. *Rigor.* At the load-bearing points (the GL(3) lemma, (1), the truncations) the text is a proof sketch.
3. *Last section.* Its purpose is unstated, and it risks being read as contradicting published work.

**Recommendation: major revision.** With the comparisons added, the lemma written out and the scope clarified, Theorem 2 together with the short-window part of Theorem 1 would make a reasonable short paper for a good specialist journal.

### 3.2 Step-by-step verification

| Step | Claim | Status | Notes |
|---|---|---|---|
| **(1)**, GL(2) | $\mathbb E_T\lvert P_f\rvert^2\ll\sum\lvert d_n\rvert^2$ for length $\le T^{1+\vartheta-\xi}$ | **Correct** (standard) | Matches Jutila–Motohashi (3.8), (3.10), (3.12), (3.15). With $G=T^{\vartheta-\epsilon}$: $x=4\pi\sqrt{mn}/\ell\le4\pi T^{1+\vartheta-\xi}\ll KG\,T^{\epsilon-\xi}$, uniformly in $\ell$. The phase derivative is $\gg K$ on $\lvert u\rvert\le2\log T/G$, so integration by parts saves powers of $K/G$. The continuous spectrum is nonnegative and can be dropped. Covering by $O(M/G)$ windows costs nothing. **Ask:** state as a lemma with a precise attribution to the proof of Jutila–Motohashi's Lemma 7. |
| Star equality | $\mathbb E_*\lvert P_*\rvert^2=\sum\lvert d_n\rvert^2$ | Correct | Orthonormality of $\mathrm{tr}\,\mathrm{Sym}^j$ under Haar measure; Hecke relations hold identically in both models. |
| **(2)**, degree 2 | ratio bound | **Correct** | The exact local mean is $\mathbb E\Delta=-(x-y)y$ (expand $1/(1-\lambda x+x^2)=\sum U_j(\lambda/2)x^j$). Then $\mathbb E\lvert1+\Delta\rvert^2\le1+Cp^{-1-2\beta}\min(1,h\log p)$ with $h=\lvert s_1-s_2\rvert$. Also $\sum_p p^{-1-2\beta}\min(1,h\log p)\ll1+\log(2+h/\beta)$. **Ask:** the text says "since $\mathbb E_*\lambda=0$", but the denominator depends on $\lambda$. Give $\mathbb E\lvert1+\Delta\rvert^2=1+2\Re\mathbb E\Delta+\mathbb E\lvert\Delta\rvert^2$ with the exact mean. |
| (2), degree 3 | same bound | Correct | $D(y)-D(x)=(x-y)\big[\mathrm{tr}U-(x+y)\mathrm{tr}\Lambda^2U+x^2+xy+y^2\big]$. Display it. |
| (3) | transform bound | Correct | Residue $-\int P'=1$. |
| **(4)** | $\lVert L_*M_*-1\rVert\ll T^{-a_0u}$ | Correct | Shift to $\Re z=\beta-u$. $T^{a_0\beta}=O(1)$, $\lvert z\rvert\ge\beta$, and $N>A+2$. |
| **(5)** | mismatched bound | Correct | Contour at $\Re z=2\beta$, no pole crossed. The key fact is $T^{2a\beta}=e^{a/5}$. |
| (6), short part | via (1) and (4) | Correct | Extending $V$ to $v<0$ is harmless because $\log N\ge0$. Requires $\int K=V(0)=1$. |
| (7), dual truncation | error $O_B(T^{-B})$ | **Correct** | Exponent bookkeeping at $\Re(s+w)=\frac12-D$: $\chi$ gives $T^{kD}$, the tail gives $T^{-rD}$, $M$ gives $T^{aD}$, $\widehat V$ gives $T^{-b_0D}$. Net $(r+a-b_0)D+O(1)$. $\chi_f$ is holomorphic for $\Re<1$. **Ask:** state that the analytic conductor at heights $\lvert v\rvert\le T+O(1)$ is $\ll T^k$. Make the "up to sign" explicit. |
| Conjugation | $\overline{L_W(1-s-w,\tilde f)}M_f(s+w)$ is a standard-orientation polynomial at $\frac12\pm\beta+iv$ | Correct | Harmless in GL(2). **Essential** in GL(3). |
| Pieri orientation | $m_1\le d$, $m_1m_2\le nd$ | Correct | For $k=2$: $(j+1,1,0)\mapsto A(p,p^j)$ and $(j,1,1)\mapsto A(1,p^{j-1})$. |
| **Lemma** (GL(3)) | all Weyl terms negligible | Support checks **correct**; uniformity to be documented | **$\Sigma_6$:** $\min\le$ geometric mean $=\lvert y_1y_2\rvert^{1/4}\le(m_1m_2n_1n_2)^{1/4}\le T^{1-\xi/2}$, against Blomer–Buttcane (5.6). **$\Sigma_4$:** $D_2\mid D_1$ and $m_2D_1=n_1D_2^2$ give $D_2\ge m_2/n_1$, so the argument is $\le m_1n_1n_2\le T^{5/2-\xi}$. **$\Sigma_5$:** trivially $\le n_1m_1m_2$. **Counting:** $(T/G)^2$ balls × $T^3G^2$ = $T^5$, so no $T^\varepsilon$ loss. **Nonnegativity:** holds on the unitary dual by Weyl invariance and the involution $\mu\mapsto-\bar\mu$. **Still to show:** (a) truncation of $D_1,D_2$ uniformly for polynomially bounded indices; (b) the implied $T^{-B}$ in Blomer–Buttcane ASENS Lemmas 8–9 is uniform for these indices; (c) citation fixes, see M4. |
| Jensen step | — | **Correct** | **Inequalities:** $\log\lvert G\rvert\le\log(1+\lvert1-F\rvert^2)\le\lvert1-F\rvert^2$, and $-\log\lvert G(s_0)\rvert\ll T^{-2a_0}$. The latter needs a coefficient bound with $\theta<1/2$; in degree three the trivial $\theta=1/2$ gives $T^{-2a_0+\varepsilon}$, which suffices. **φ-integral:** gives $L_0^{-1/2}T^{-2a_0q\delta}$. **Each zero:** $\rho^2-\lvert\rho_j-s_0\rvert^2\ge(1-q)\delta$ for $\lvert\gamma-v\rvert\le\sqrt{2(1-q)\delta}$, which gives cost $\delta^{3/2}$ after integration. **Final step:** $\delta L_0\ge1$ turns $\delta^{-3/2}L_0^{-1/2}$ into $\delta^{-1}$. **Note:** the case $q\delta<2\beta$ is empty once $q>1/5$. Say so. |
| Proposition | taper bias $\ge1+cY^{-17/25}/\log Y$ | **Correct** | **Local mean:** $1+p^{-3s}(p^{-2z}-p^{-3z})$, from pairing $\mathrm{Sym}^1$ with $\Lambda^2$ and $\mathrm{Sym}^0$ with $\Lambda^3$. **Taper:** $P_{\rm lin}(p^2)=1$ and $P_{\rm lin}(p^3)=\frac45+O(1/\log Y)$ on $[Y^{2/5},2Y^{2/5}]$. **Singleton sum:** $\asymp Y^{-\frac25\cdot\frac{17}{10}}/\log Y=Y^{-17/25}/\log Y$. **Larger subsets:** $O(\Sigma^2)$. **Conclusion:** sub-torus averaging, Kronecker approximation and $\mathbb E\lvert X\rvert^2\ge\lvert\mathbb EX\rvert^2$ complete the argument. |

### 3.3 Major comments

**M1. Compare with Blomer–Thorner (Trans. AMS 2026; arXiv 2410.17158).** Theorem 1.4 must be stated and compared.
- **For $m=2$.** Theorem 1 at $\vartheta=1$ has the same exponent ($B<1$ in $Q$). The improvements are the factor $(H+1)$ instead of $T_h^2$, $\delta^{-1}$ instead of $(\log Q)^5$, and heights up to $T$. The short-window version $\vartheta<1$ is new.
- **For $m=3$.** Explain why Blomer–Thorner does not imply Theorem 2: the regular window is a thin subfamily of $\mathcal G(Q)$ (see §2.6).
- **Methods.** Blomer–Thorner use a first-moment detector with a mollifier as long as the family. The draft uses Selberg's quadratic detector with mollifier length = family size ÷ dual length. Both give the same GL(2) exponent. A remark on this trade-off would be instructive.

**M2. Compare with Sun–Wang (arXiv 2412.02416) and Liu–Streipel (IJNT 2024).** Sun–Wang is the closest GL(3) result (see §2.3). Theorem 2 gives an explicit exponent, the full height range and a sharper logarithm, but for windows of radius $\asymp T$.
- **Question.** Does the lemma hold on balls of radius $T^\theta$ for every fixed $\theta>0$? The evidence suggests it does:
  - Blomer–Buttcane say (5.6) already holds for $T^\varepsilon$-ball averages.
  - Sun–Wang's truncation lemmas state that the $w_6$ and $w_4$ transforms are negligible unless $D_1D_2\ll PT^{-4+\varepsilon}$, resp. $PT^{-3+\varepsilon}$. Here $P=m_1n_1m_2n_2$, and neither condition depends on $M$.
- **If it does.** State Theorem 2 for radius-$T^\theta$ balls. This parallels Theorem 1's short windows and gives a direct improvement over Sun–Wang in their own family.
- **Eisenstein spectrum.** Note that Sun–Wang must bound the Eisenstein contributions as error terms, whereas the draft drops them as nonnegative.
- **Liu–Streipel** is the GL(2) spectral-aspect antecedent and must be cited and compared.

**M3. Acknowledge the classical sources of the devices.**
- **Quadratic device.** $G=1-(1-F)^2$ with $\log|G|\le|1-F|^2$ is Selberg's (1946; Titchmarsh ch. 9†). It has been used in families before. The abstract sentence "A zero-preserving quadratic polynomial permits Jensen averaging without a first moment" should credit it.
- **Inequality (1)** is implicit in Jutila–Motohashi's proof of Lemma 7.
- **The star model** is the Plancherel/Sato–Tate interpretation of the Kuznetsov diagonal (Buttcane–Zhou for GL(3)).
- **What is new should be stated.** (i) The centered mean square runs entirely through the Haar model, via the ratio bound (2), so no off-diagonal main term has to be evaluated; the off-diagonal terms are negligible by construction. (ii) The conjugated dual keeps the first GL(3) index short.

**M4. Write out the GL(3) lemma in full.** The draft itself names this as the most important external step, and I agree. Required:
- **Statement.** Give the explicit test function and say which Kuznetsov formula is applied (Buttcane 2016, or Blomer–Buttcane ASENS §3).
- **Imported negligibility statements.**
  - For $\Sigma_4,\Sigma_5$: Blomer–Buttcane ASENS Lemma 8, at $|y|\le T^{3-\varepsilon}$.
  - For $\Sigma_6$: Blomer–Buttcane ASENS Lemma 9, combined with Blomer–Buttcane *Global decomposition* (5.6).
  - State the uniformity in the indices $(m,n)$ in both cases.
- **Truncation.** Show that the moduli truncation goes through for polynomially bounded general indices.
- **Citation fixes** (arXiv v1 numbering):
  - Blomer–Buttcane (5.1) is only the $\Sigma_6$ display. The full Kuznetsov formula is the unnumbered display just before it.
  - The short-element cutoff is stated after (5.17), not (5.16).
  - Check both against the Crelle version.
  - The lemmas used are in the ASENS paper, which must be added to the references.

**M5. Explain what sets the degree-three exponent.** The exponent $1/3$ comes from working in the range where every Kloosterman term is negligible. Readers will ask whether this is structural. Two remarks would help.
1. **The long element is not the final limit.** Blomer–Buttcane Theorem 2 gives $A(1,n)$-orthogonality, with a $T^\varepsilon$ loss, up to $N\asymp T^3$. Extending their long-element analysis to anisotropic indices would allow longer products for fixed $\delta$. But the short-element terms impose $m_1n_1n_2<T^{3-\varepsilon}$ (Blomer–Buttcane never treated them nontrivially, since $m_1=n_1=1$ there). With the draft's parameters this becomes $2a+e+\frac32<3$, i.e. $a<3/4$. So even a full long-element analysis would give only exponent $<1/2$ in $Q$ unless $\Sigma_4$ and $\Sigma_5$ are estimated nontrivially.
2. **Any $T^\varepsilon$ loss forfeits $\delta\asymp\log\log T/\log T$.** This is why the draft stays in the negligible range, and it should be said explicitly.

**M6. Harmonic weights.** State plainly what the results give without weights.
- **Removing the weights.** In an upper bound this costs $\max L(1,\mathrm{Ad}\,\pi)$, resp. $\max\mathcal N(\pi)$. Unconditionally only Li-type bounds $\exp(C\log T/\log\log T)$ are available, as quoted by Blomer–Thorner (1.2).
- **Effect.** This is harmless for fixed $\delta$, but it destroys the $\delta\asymp\log\log T/\log T$ application in "Scope and checks".
- **Clarification.** For "vanishing mass", state the lower bound $\mathbb E^{(3)}_T1\gg_\Omega1$, which comes from the Kuznetsov diagonal.

**M7. Motivate the last section or move it.** The proposition is correct, but its purpose is not stated. If it addresses a published claim, for instance Sun–Wang's Proposition 1.3 (an uncentered bound $\le1+O(T^{-2\sigma\delta})$ with a linear taper, i.e. $1+O(Y^{-4/5})$ at $\sigma=2/5$), say so and add two caveats.
1. **Different mollifier.** Sun–Wang's mollifier is supported on squarefree $\ell$ with coefficients $\mu(\ell)A(1,\ell)$, not the full inverse coefficients $\mu_\pi$. In the SU(3) model, $\mathrm{Sym}^j\otimes\mathrm{std}$ never contains the trivial representation, so their first moment is exactly 1. The bias mechanism of the proposition (pairing $\mathrm{Sym}^1$ with $\Lambda^2$ and $\mathrm{Sym}^0$ with $\Lambda^3$) is therefore absent for their mollifier.
2. **Different height range.** Their claim restricts to $|\tau|<T^{\theta_1}$, while the proposition gives no bound on the height that witnesses the bias. The draft already says it "does not contradict a restricted-height result"; make this prominent.

If the section is aimed at an earlier paper in the series, cite that paper. Otherwise move it to an appendix titled as a remark on uncentered moments, and connect it to the ratios local factors (Conrey–Farmer–Zirnbauer†).

**M8. Rigor and structure.** The draft is a proof sketch at several points. Add:
- an introduction with prior results (the table in §2.6 is a template);
- precise statements of both theorems and of a corollary for $\delta=d\log\log T/\log T$;
- a lemma list: (1), the GL(3) lemma, (2), (4), (5), (6);
- an explicit parameter chain, e.g.
$$c\ \to\ q\ \to\ a_0<a<a_*\ \to\ e\ \to\ b_0,b_1\ \to\ \xi=\min\{r+a_*-b_1,\ a_*-a-e\}\ \to\ \epsilon<\xi/10\ \to\ N,D;$$
- precise family definitions ($\Omega$ Weyl-invariant; counting over Weyl orbits).

**M9. The series header.** The header reads "Heated Weil forms / Paper IV.D", but no heated Weil form, Hermite compression or Weil quadratic form appears in the text. Either add an introductory paragraph explaining the connection, or drop the series framing for submission.

### 3.4 Minor comments

1. **Abstract.**
   - "We give the degree-three index calculation explicitly" is vague. Say what is computed (the Pieri bound $m_1\le d$).
   - "Transferring two short Hecke polynomials to independent compact groups" undersells what is new; see M3.
2. **Theorem 1.**
   - Write "all level-one Hecke–Maass cusp forms" (both parities are then automatic).
   - Say that zeros are counted with multiplicity, and spell out the range of $H$.
   - Say whether $J$ may straddle $\pm t_f$-type heights. It cannot, since $J\subset[-T,T]$ and $t_f\ge T$; one sentence suffices.
3. **Theorem 2.** State it in full rather than as "replace…": say that $\Omega$ is Weyl-invariant, and give the $\delta$ range, the $J$ range and the dependence on $\Omega$.
4. **Why the separation from coordinate hyperplanes?** Is it for Stirling uniformity, for the conductor, or for excluding self-dual lifts? Blomer–Buttcane's Corollary 3 assumes the same; explain.
5. **Notation clashes.**
   - $M$ is both the window $T^\vartheta$ and the mollifier $M_f$.
   - $P$ is both the cutoff and the polynomial $P_f$.
   - $\mu$ is the spectral parameter, the inverse coefficient and the Möbius function.
   - $\delta$ clashes with Blomer–Buttcane's $\delta$; $c$ is both the exponent and a generic constant.
   - $\mathbb E$ is used for several different averages; $L_0$ also appears in Jutila–Motohashi with a different meaning.
6. **Paragraph on (1).**
   - "$x\ll KGT^{-\xi+\epsilon}$": add "uniformly in $\ell\ge1$".
   - "Entrywise, so summing costs no logarithmic loss": clarify that each $(m,n,\ell)$ term is $O(T^{-B})$ and the number of pairs is polynomial.
   - "Only the same-sign formula is used": add "(the J-Bessel term; no K-Bessel term arises since $m,n>0$)".
7. **§3.** Display the exact local mean (see the table entry for (2)).
8. **§4.** Define $V$ and $W$ explicitly: smooth, equal to 1 left of the first endpoint, 0 right of the second. Make the sign in (7) explicit.
9. **§5.** Show the φ-integral, give $c_q=\sqrt{2(1-q)}$, and note that the small-$\delta$ case is empty for $q>1/5$.
10. **"Scope and checks".** Name $\xi$ in the example ($\xi=0.04$). Also record the lemma margins: $T^{0.4}\cdot T^{1.96}=T^{2.36}<T^{3-\epsilon}$ for the short elements, and $T^{0.98}$ for the long element.
11. **References.** Give full bibliographic data. "[BB]" refers to *Crelle* (2019), pp. 51–88, DOI 10.1515/crelle-2017-0034. Add Blomer–Buttcane ASENS 2020 for Lemmas 8–9. Blomer–Thorner now appears in Trans. AMS 379 (2026), 7679–7701.

### 3.5 Suggestions

- **S1.** State Theorem 2 on balls of radius $T^\theta$; see M2.
- **S2. Applications.**
  - Sun–Wang (2025) need a weighted GL(3) spectral density with unspecified $\delta$ and heights $<T^{\theta_1}$ for their unconditional $S_F(t)$ moments. An explicit exponent and a full height range may extend the admissible range of $t$ there.
  - An average order-of-vanishing statement in the style of Blomer–Thorner §5 should also be examined.
- **S3. Constant at the $\log\log T/\log T$ scale.** Compare "Scope" ($d>1/(2a_*)$) with Blomer–Thorner's Corollary 1.2. For bounded height their constant is about $5/B$ in units of $\log\log q/\log q$, coming from $(\log q)^5$; yours is $1/(2a_*)$. This is a selling point.
- **S4. Zero detection.** Remark that Littlewood's lemma, or Selberg's Lemma 14 / Conrey–Soundararajan as in Sun–Wang, gives the same result. The disk version avoids the horizontal sides.
- **S5. Numerical check (optional).** A Monte Carlo check of (2) in the SU(2) and SU(3) models with finitely many primes would reassure readers that the constant $A$ is uniform.

### 3.6 Questions for the author

1. What is the intended target of the last section (M7)?
2. Does the GL(3) lemma extend to balls of radius $T^\theta$ (M2)?
3. Why is separation from the coordinate hyperplanes needed (minor 4)?
4. Is there an unweighted corollary you are prepared to state at fixed $\delta$ (M6)?

---

## 4. Bibliography

✓ = checked against the arXiv source or publisher metadata during this review. † = cited from memory; check before use.

- ✓ L. Alpoge, N. Amersi, G. Iyer, O. Lazarev, S. J. Miller, L. Zhang, *Maass waveforms and low-lying zeros*, arXiv:1306.5886.
- ✓ L. Alpoge, S. J. Miller, *Low-lying zeroes of Maass form L-functions*, arXiv:1301.5702.
- ✓ O. Beckwith, D. Liu, J. Thorner, A. Zaharescu, *A zero density estimate and fractional imaginary parts of zeros for GL₂ L-functions*, Math. Proc. Cambridge Philos. Soc. 174 (2023), 605–630.
- ✓ V. Blomer, *Applications of the Kuznetsov formula on GL(3)*, Invent. Math. 194 (2013), 673–729.
- ✓ V. Blomer, *Density theorems for GL(n)*, Invent. Math. 232 (2023), 683–711 (arXiv:1906.07459).
- ✓ V. Blomer, J. Buttcane, *Global decomposition of GL(3) Kloosterman sums and the spectral large sieve*, J. reine angew. Math. (2019), 51–88, DOI 10.1515/crelle-2017-0034 (arXiv:1512.01152).
- ✓ V. Blomer, J. Buttcane, *On the subconvexity problem for L-functions on GL(3)*, Ann. Sci. ÉNS (4) 53 (2020), 1441–1500 (arXiv:1504.02667).
- ✓ V. Blomer, J. Thorner, *Zeros of L-functions in families near the critical line*, Trans. Amer. Math. Soc. 379 (2026), 7679–7701 (arXiv:2410.17158).
- † F. Brumley, D. Milićević, *Counting cusp forms by analytic conductor* (for $|\mathcal G(Q)|$).
- ✓ J. Buttcane, *The spectral Kuznetsov formula on SL(3)*, Trans. Amer. Math. Soc. 368 (2016), 6683–6714.
- ✓ J. Buttcane, F. Zhou, *Plancherel distribution of Satake parameters of Maass cusp forms on GL₃*, IMRN 2020, 1417–1444.
- ✓ M. Čech, L. Devin, D. Fiorilli, K. Matomäki, A. Södergren, *Low-lying zeros in families of Maass form L-functions: an extended density theorem*, arXiv:2505.18712.
- ✓ J. B. Conrey, K. Soundararajan, *Real zeros of quadratic Dirichlet L-functions*, Invent. Math. 150 (2002), 1–44.
- † J. B. Conrey, W. Duke, D. Farmer, *The distribution of the eigenvalues of Hecke operators*, Acta Arith. 78 (1997).
- † J. B. Conrey, D. Farmer, M. Zirnbauer, *Autocorrelation of ratios of L-functions*, Commun. Number Theory Phys. 2 (2008).
- ✓ C. Cossaboom, *Zero density estimates for GL₂ automorphic L-functions*, arXiv:2609.27715.
- † J.-M. Deshouillers, H. Iwaniec, *Kloosterman sums and Fourier coefficients of cusp forms*, Invent. Math. 70 (1982).
- † D. Goldfeld, A. Kontorovich, *On the GL(3) Kuznetsov formula with applications to symmetry types of families of L-functions*.
- ✓ B. Hough, *Zero-density estimate for modular form L-functions in weight aspect*, Acta Arith. 154 (2012), 187–216 (arXiv:1109.1771).
- ✓ P. Humphries, J. Thorner, *Zeros of Rankin–Selberg L-functions in families*, Compos. Math. 160 (2024), 1041–1072.
- ✓ S. Jana, *Applications of analytic newvectors for GL(n)*, Math. Ann. 380 (2021), 915–952 (arXiv:2001.09640).
- ✓ M. Jutila, *On spectral large sieve inequalities*, Funct. Approx. Comment. Math. 28 (2000), 7–18.
- † M. Jutila, *Zeros of the zeta-function near the critical line*, in: Studies in Pure Mathematics (to the memory of P. Turán), 1983.
- ✓ M. Jutila, Y. Motohashi, *Uniform bound for Hecke L-functions*, Acta Math. 195 (2005), 61–115 (arXiv:math/0505399).
- ✓ E. Kowalski, P. Michel, *The analytic rank of J₀(q) and zeros of automorphic L-functions*, Duke Math. J. 100 (1999), 503–542.
- † E. Kowalski, P. Michel, *Zeros of families of automorphic L-functions close to 1*, Pacific J. Math. (2002).
- ✓ E. Kowalski, P. Michel, J. VanderKam, *Non-vanishing of high derivatives of automorphic L-functions at the center of the critical strip*, J. reine angew. Math. 526 (2000), 1–34.
- ✓ X. Li, *Upper bounds on L-functions at the edge of the critical strip*, IMRN 2010, 727–755 (arXiv:0904.0850).
- ✓ S. Liu, S. Liu, *A GL₃ analog of Selberg's result on S(t)*, Ramanujan J. 56 (2021), 163–181.
- ✓ S.-C. Liu, J. Streipel, *The twisted second moment of L-functions associated to Hecke–Maass forms*, Int. J. Number Theory 20 (2024), 849–866, DOI 10.1142/S1793042124500441.
- ✓ W. Luo, *Zeros of Hecke L-functions associated with cusp forms*, Acta Arith. 71 (1995), 139–158.
- † J. Matz, N. Templier, *Sato–Tate equidistribution for families of Hecke–Maass forms on SL(n,ℝ)/SO(n)*.
- † Y. Motohashi, *Spectral Theory of the Riemann Zeta-Function*, Cambridge Tracts 127 (1997).
- ✓ A. Sankaranarayanan, *Zero-density estimate of L-functions attached to Maass forms*, Acta Arith. 127 (2007), 273–284 (author list to confirm).
- † P. Sarnak, *Statistical properties of eigenvalues of the Hecke operators* (1987).
- ✓ A. Selberg, *Contributions to the theory of the Riemann zeta-function*, Arch. Math. Naturvid. 48 (1946), 89–155.
- ✓ A. Selberg, *Contributions to the theory of Dirichlet's L-functions*, Skr. Norske Vid.-Akad. Oslo I (1946), no. 3.
- † J.-P. Serre, *Répartition asymptotique des valeurs propres de l'opérateur de Hecke T_p*, JAMS 10 (1997).
- † S.-W. Shin, N. Templier, *Sato–Tate theorem for families and low-lying zeros of automorphic L-functions*, Invent. Math. (2016).
- ✓ Q. Sun, H. Wang, *A zero-density estimate for L-functions associated with GL(3) Hecke–Maass cusp forms*, arXiv:2412.02416.
- ✓ Q. Sun, H. Wang, *On an unconditional GL₃ analog of Selberg's result*, arXiv:2502.01288 (to appear, Sci. China Math.).
- † E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd ed. (rev. D. R. Heath-Brown), ch. 9.
- ✓ S. Yin, *A zero-density estimate for the symmetric square L-functions in the weight aspect*, arXiv:2610.37371.
- † M. P. Young, *Bilinear forms with GL₃ Kloosterman sums and the spectral large sieve*, IMRN (2016).
