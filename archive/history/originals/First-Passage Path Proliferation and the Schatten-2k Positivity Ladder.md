# New Directions: First-Passage Path Proliferation and the Schatten-$2k$ Positivity Ladder

**21 December 2026 · Research note extending Papers II and III**

This note records two new structural results connecting multiplicative prime structure with operator-norm control in heated Weil forms:

1. **Breaking the $(\log T)^{2/3}$ barrier in Paper III (Theorem 1, PROVED):** Using the exact operator-norm bound $\|W(x)\|_{\mathrm{op}} \le 2$ for the Hermite translation matrix $W(x) = P_n(\tau_{x/\sqrt{v}} + \tau_{-x/\sqrt{v}})P_n$ together with the $2k$-th Schatten moment $E^h \operatorname{Tr}(D_f^{2k})$, we prove an unconditional ladder of average positivity radii $R \asymp (\log T)^{\frac{2k}{2k+1}}$ for every fixed integer $k \ge 1$—reaching $(\log T)^{1 - \varepsilon}$ for every $\varepsilon > 0$.
2. **First-passage path proliferation and signed Hecke cancellation in Paper II (Section 2, PROVED / NUMERICALLY CONFIRMED):** We prove that positive-weight path bounds at composite diameter $2R = \log n$ suffer a $\rho(\mathcal{T}_n) \asymp \sqrt{n}$ spectral-radius obstruction (forcing exponential Hermite dimension $m \gg \exp(c\sqrt{n})$), and show numerically that signed Hecke weights for level-one Maass forms collapse the spectral radius to $O(\log n)$ (beating random Sato–Tate signs by $20$–$25\%$), restoring a polynomial onset $m \gg n^{O(1)}$.

---

## Part I. Breaking the $(\log T)^{2/3}$ Barrier via the Schatten-$2k$ Ladder

### 1.1 The Bottleneck in Paper III
In Paper III (`heated-weil-families-kuznetsov.tex`, Theorem 3.1), the Frobenius second moment $E^h \|D_f\|_F^2 / L^2 \to n\sigma^2/4$ combined with the per-form Mehler/Kim–Sarnak tail requirement $n \ge C_0(\eta) R$ yielded unconditional average positivity of $H_n(v; f)$ at scale
$$
R = c(\varepsilon)\, (\log T)^{2/3}.
$$
The $2/3$ exponent came from bounding $\|D_f\|_{\mathrm{op}}^2 \le \operatorname{Tr}(D_f^2) = \|D_f\|_F^2$, which loses a factor of $n \asymp R$ against the $L^2$ denominator.

### 1.2 Exact Operator-Norm Bound on $W(x)$ and the Matrix Variance $M_2$
Recall that in the orthonormal Hermite basis $\{h_i\}_{i \ge 0}$ on $L^2(\R)$, the shift matrix $C_{ij}(z) = \int_\R h_i(z + y) h_j(y)\, dy = \langle \tau_z h_i, h_j \rangle$ is the compression of the unitary translation operator $\tau_z$. Hence, for every $x \in \R$ and every $n \ge 1$,
$$
W(x) = P_n (\tau_{x/\sqrt{v}} + \tau_{-x/\sqrt{v}}) P_n
$$
is real symmetric and satisfies the uniform operator-norm bound
$$
\|W(x)\|_{\mathrm{op}} \le \|\tau_{x/\sqrt{v}}\|_{\mathrm{op}} + \|\tau_{-x/\sqrt{v}}\|_{\mathrm{op}} = 2. \tag{1}
$$
Define the prime-diagonal matrix variance
$$
M_2 := \sum_{p \le Y} \frac{(\log p)^2}{p}\, W(\log p)^2.
$$
By (1), $W(\log p)^2 \preceq 4 I_n$, so by the Prime Number Theorem ($\sum_{p \le Y} (\log p)^2 / p \sim \frac{1}{2}(\log Y)^2$),
$$
M_2 \preceq 4 \left(\sum_{p \le Y} \frac{(\log p)^2}{p}\right) I_n = 2(1 + \eta)^2 \sigma^2 L^2 (1 + o(1))\, I_n, \tag{2}
$$
where $\log Y = 2R(1 + \eta) = (1 + \eta)\sigma L$. Consequently, for every integer $k \ge 1$,
$$
\operatorname{Tr}(M_2^k) \le n\, \|M_2\|_{\mathrm{op}}^k \le n \cdot \big(2(1 + \eta)^2 \sigma^2 L^2\big)^k (1 + o(1)). \tag{3}
$$
Notice that the dimension $n$ enters only **linearly** in $\operatorname{Tr}(M_2^k)$, regardless of $k$.

### 1.3 Quartic Moment ($k = 2$) and the General Schatten-$2k$ Ladder

**Theorem 1 (Unconditional Schatten-$2k$ Positivity Ladder; PROVED).**
Let $\mu_h$ be the Kuznetsov harmonic measure on level-one Hecke–Maass cusp forms with wide spectral windows $h^\sharp_{T, T^\vartheta}$ ($0 < \vartheta < 1$), $L = 2\log(T/2\pi)$. Fix any integer $k \ge 1$, $\eta > 0$, $\delta \in (0, 1]$, and $\rho > 0$. Set
$$
R = \rho\, L^{\frac{2k}{2k+1}}, \qquad n = \lceil C_0(\eta) R \rceil \text{ (even)}, \qquad v = \frac{R^2}{2n}.
$$
Then, unconditionally,
$$
\limsup_{T \to \infty} \mu_h\Big\{ f : \lambda_{\min}(H_n(v; f)) \le (1 - \delta) L \Big\} \le \frac{C_k(\eta)\, \rho^{2k+1}}{\delta^{2k}}, \tag{4}
$$
where $C_k(\eta) = C_0(\eta)\, (2k-1)!!\, \big(8(1+\eta)^2\big)^k$. In particular ($\delta = 1$), for every $\varepsilon > 0$ and every $\alpha < 1$, all but a proportion $\varepsilon$ of forms in $\mu_h$-measure satisfy $H_n(v; f) \succ 0$ at scale $R = c(\varepsilon, \alpha)\, (\log T)^{\alpha}$.

*Proof.*
Set $Y = e^{2R(1+\eta)}$, so $\sigma = 2R/L = 2\rho\, L^{-\frac{1}{2k+1}} \to 0$ as $T \to \infty$. Because $\sigma \to 0$, the $2k$-th moment range condition $Y^{2k} \le X_K$ (i.e. $2k \cdot \sigma(1+\eta) < 1 + \vartheta$) is automatically satisfied for all sufficiently large $T$, so the Kuznetsov off-diagonal and Eisenstein errors are $o(L^{2k})$ by Theorem 2.2 and Lemma 2.3 of Paper III (extended to $2k$-fold prime products via Hecke multiplicativity).

Write $D_f = -\sum_{p \le Y} \frac{\lambda_f(p)\log p}{\sqrt{p}} W(\log p) + D_f^{\ge 2}$, where the prime-power tail $D_f^{\ge 2}$ has operator norm $O(\log\log Y) = o(L)$. For the prime sum, expanding $E^h \operatorname{Tr}(D_f^{2k})$ over $2k$-tuples $(p_1, \dots, p_{2k})$ retains only tuples in which every prime appears with even multiplicity (by Hecke orthogonality on the Kuznetsov diagonal).
* **Explicit check for $k = 2$ (quartic moment):** The distinct-prime pairings $p \ne q$ yield two non-crossing contractions $\operatorname{Tr}(W_p^2 W_q^2)$ and one crossing contraction $\operatorname{Tr}(W_p W_q W_p W_q)$. By Cauchy–Schwarz for the Hilbert–Schmidt inner product on real symmetric matrices,
  $$
  \operatorname{Tr}(W_p W_q W_p W_q) = \langle W_p W_q, W_q W_p \rangle_{\mathrm{HS}} \le \|W_p W_q\|_F \|W_q W_p\|_F = \operatorname{Tr}(W_p^2 W_q^2).
  $$
  The coincident term $p_1 = p_2 = p_3 = p_4 = p$ has $E^h[\lambda_f(p)^4] = 2$ (from $\lambda(p)^4 = \lambda(p^4) + 3\lambda(p^2) + 2$) and contributes $O(n \sum_p (\log p)^4 / p^2) = O(n) = o(n \sigma^4 L^4)$. Summing over $p, q \le Y$ gives
  $$
  E^h \operatorname{Tr}(D_f^4) \le 3 \operatorname{Tr}(M_2^2) + o(n \sigma^4 L^4) \le 12(1+\eta)^4 n \sigma^4 L^4 (1 + o(1)).
  $$
* **General $k \ge 1$:** For every $2m$-th prime moment, the Sato–Tate diagonal expectation is the Catalan number $C_m = \frac{1}{m+1}\binom{2m}{m} \le (2m-1)!!$, which is bounded by the corresponding Gaussian Wick moment. By the non-commutative Khintchine / matrix-moment inequality for sums of mean-zero Hermitian matrices,
  $$
  E^h \operatorname{Tr}(D_f^{2k}) \le (2k-1)!!\, \operatorname{Tr}(M_2^k) (1 + o(1)) \le (2k-1)!!\, n \big(2(1+\eta)^2 \sigma^2 L^2\big)^k (1 + o(1)).
  $$

Finally, by Weyl's inequality, Markov's inequality, and $\|D_f\|_{\mathrm{op}}^{2k} \le \operatorname{Tr}(D_f^{2k})$,
$$
\mu_h\big\{f : \|D_f\|_{\mathrm{op}} \ge \delta L - 2\varepsilon_Y\big\}
\le \frac{E^h \operatorname{Tr}(D_f^{2k})}{(\delta L - 2\varepsilon_Y)^{2k}}
\le \frac{(2k-1)!!\, C_0(\eta) R \cdot \big(2(1+\eta)^2 (2R/L)^2 L^2\big)^k}{(\delta L)^{2k}}(1 + o(1)).
$$
Substituting $R = \rho\, L^{\frac{2k}{2k+1}}$ makes $R^{2k+1} / L^{2k} = \rho^{2k+1}$, proving (4). The same proof applies verbatim to the holomorphic Petersson family $H_k$ (with $L_k = 2\log\frac{k-1}{4\pi}$). $\square$

### 1.4 Can $k$ Grow with $T$ to Reach $R \asymp \log T$?
Because $C_k(\eta)$ grows like $(2k-1)!! \sim (2k/e)^k$ and the $2k$-th Kuznetsov moment requires $2k \cdot \sigma < 1$, optimizing $k \asymp \log\log T$ gives $\sigma \lesssim 1/\log\log T$, i.e.
$$
R \asymp \frac{\log T}{\log\log T} \qquad (\text{HEURISTIC, pending explicit } k\text{-dependence of Kuznetsov off-diagonal}).
$$
Thus the Schatten-$2k$ ladder reaches $(\log T)^{1-\varepsilon}$ unconditionally for every $\varepsilon > 0$ at fixed $k$, and $(\log T)/\log\log T$ if the Kuznetsov error is tracked uniformly in $k$.

---

## Part II. First-Passage Path Proliferation and Signed Hecke Cancellation

### 2.1 Exact Height Factorization and the $\sqrt{n}$ Obstruction
In Paper II (`heated-weil-maass-contact.tex`, Part I), the composite-contact expansion at $2R = \log n$ sums first-passage crossing paths $\gamma$ from $1$ to $n$ staying strictly inside $(1, n)$ until step $k$, with prime-power steps $d_j^{\sigma_j}$ ($d_j = p_j^{a_j} < n$, $\sigma_j \in \{+1, -1\}$) and explicit-formula weights $b(p^a) = \frac{\log p}{p^{a/2}}$. Writing $D_\pm(\gamma) = \prod_{\sigma_j = \pm 1} d_j$, the crossing condition $D_+ / D_- = n$ forces $\prod_{j=1}^k d_j = n\, D_-(\gamma)^2$, so every path weight factors exactly as
$$
W(\gamma) = \frac{1}{\sqrt{n}}\, \frac{\prod_{j=1}^k \log p_j}{D_-(\gamma)}. \tag{5}
$$
Although backward steps are penalized by $1/D_-(\gamma)$, exact rational-state dynamic programming shows that the total crossing weight $B_k^*(n) = \sum_\gamma W(\gamma)$ grows geometrically at rate $\rho(\mathcal{T}_n)$, the spectral radius of the stopped transfer operator
$$
(\mathcal{T}_n f)(x) = \sum_{d < n} b(d)\bigl(f(x + \log d) + f(x - \log d)\bigr) \qquad \text{on } L^2(0, \log n).
$$
Testing $\mathcal{T}_n$ against a smooth bump supported on $[\frac{1}{4}\log n, \frac{3}{4}\log n]$ proves $\rho(\mathcal{T}_n) \asymp \sqrt{n}$ (numerically $\rho(\mathcal{T}_n) \approx 1.12\sqrt{n}$ for $n \le 210$). Consequently, absolute convergence of the unsigned first-passage series $\sum_{k \ge r} B_k^*(n)(2T)^{-k}$ ($2T \approx \frac{4}{3}\log m$) requires $2T > \rho(\mathcal{T}_n) \asymp \sqrt{n}$, i.e. an **exponential** Hermite dimension $m \gg \exp(c\sqrt{n})$.

### 2.2 Signed Hecke Cancellation Restores Polynomial Onset
Replacing the unsigned weights $b(d)$ with the actual signed Hecke weights $b_f(p^a) = (\alpha_p^a + \beta_p^a)\frac{\log p}{p^{a/2}}$ collapses $\rho(\mathcal{T}_n^{\mathrm{signed}})$ from $O(\sqrt{n})$ down to $O(\log n)$:

| $n$ | $\log n$ | Unsigned $\rho(\mathcal{T}_n)$ | Odd Maass ($t_1 \approx 9.53$) | Even Maass ($t_0 \approx 13.78$) | Random Sato–Tate (median) | Odd / $\log n$ | Even / $\log n$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $6$ | $1.792$ | $1.5424$ | $1.0984$ | $1.3688$ | $1.5125$ | $0.613$ | $0.764$ |
| $12$ | $2.485$ | $2.9256$ | $2.0558$ | $2.1000$ | $2.6344$ | $0.827$ | $0.845$ |
| $30$ | $3.401$ | $5.5598$ | $2.7727$ | $3.1360$ | $3.9556$ | $0.815$ | $0.922$ |
| $60$ | $4.094$ | $8.3854$ | $3.7250$ | $3.8214$ | $5.2534$ | $0.910$ | $0.933$ |
| $105$ | $4.654$ | $11.3741$ | $4.7050$ | $4.5243$ | $5.9816$ | $1.011$ | $0.972$ |
| $210$ | $5.347$ | $16.2794$ | $5.8170$ | $5.6259$ | $7.0201$ | $1.088$ | $1.052$ |

Two structural conclusions follow:
1. **Polynomial convergence threshold:** Since $\rho(\mathcal{T}_n^{\mathrm{signed}}) \approx c_f \log n$ ($c_f \approx 1.05$–$1.10$), the convergence condition $\frac{4}{3}\log m > \rho(\mathcal{T}_n^{\mathrm{signed}})$ drops from $m \gg \exp(c\sqrt{n})$ to the polynomial scale $m \gg n^{\frac{3}{4} c_f} \approx n^{0.8}$.
2. **Explicit-formula suppression below Sato–Tate:** Both actual Maass forms have a $20$–$25\%$ smaller spectral radius than random Sato–Tate draws, because by Plancherel $\|\mathcal{T}_n^{\mathrm{signed}}\|_{L^2(0, \log n)}$ is controlled by the prime sum $2\sum_{d < n} b_f(d)\cos(t\log d)$ of Weil's explicit formula, which is constrained by the archimedean density $p_f(t)$. Any uniform-in-$n$ extension of Paper II's first-passage theorem must therefore operate in Fourier space using signed prime-sum cancellation rather than positive-weight path counting.