# Paper VI Next Theorems Roadmap: Reaching 9.0–9.3 / 10 Significance

Paper VI (Scope A, `heated-weil-paper-vi-hybrid-gl3.tex`) establishes two unconditional hybrid $(p, T)$ results on $\Gamma_0(p)$ ($Q = p T^3$) with $\theta_*(p, T) = \frac{\min(\log p,\, \frac{1}{2}\log(pT))}{\log p + 3\log T}$:
- **Log-free short-window zero density:** $Q^{-(\theta_*(p, T) - \varepsilon)\delta}$ (reaching $Q^{-(1/2-\varepsilon)\delta}$ at $T = 1$).
- **1-piece central non-vanishing:** $\ge \frac{\theta_*(p, T)}{1 + \theta_*(p, T)} - \varepsilon$ (reaching $1/3 - \varepsilon$ at $T = 1$).

Two limitations currently keep it at **~8.6–8.8 / 10** rather than **9.0+**:
1. At $T = 1$, the 1-piece non-vanishing proportion is $1/3 - \varepsilon$, below Wang–Wang's $1/2 - \varepsilon$.
2. In the spectral-dominant regime $p \ll T$, $\theta_*(p, T) \to 0$ because the unbalanced corner ($n_a \approx p T^3, n_b \approx 1$) of the Combined AFE forces $w_4, w_5$ to cap $Y_2 \ll p\,T^{-\varepsilon}$.

Below are the three next theorems to push Paper VI into **9.0–9.3 / 10** territory.

---

## 1. Hybrid 2-Piece Holomorphic Mixed Moment $M_{1,1}(p, T)$ *(Fastest Path to 9.1 / 10)*

Upgrade Theorem 2 from a 1-piece mollifier to the 2-piece functional-equation mollifier
$$\widehat{M}_\pi := M_\pi + \varepsilon(\pi)\frac{\gamma_{\mu_\pi}(1/2)}{\gamma_{-\mu_\pi}(1/2)}\overline{M_\pi}, \qquad L(\tfrac{1}{2}, \pi)\widehat{M}_\pi = 2\Re\bigl(L(\tfrac{1}{2}, \pi) M_\pi\bigr),$$
and evaluate the **hybrid holomorphic mixed moment**
$$M_{1,1}(p, T) := c_{\mathrm{cusp}} \sum_{\pi \in \mathcal{B}(p)} \frac{h_T(\mu_\pi)}{L(1, \pi, \mathrm{Ad})}\, L(\tfrac{1}{2}, \pi)^2 M_\pi(\tfrac{1}{2})^2.$$

* **Key simplification from the full $\mathrm{GL}_3$ M\"obius mollifier:** Because $L(s, \pi)^2 M_\pi(s)^2$ has no $\widetilde{\pi}$ factors, using the full $\mathrm{GL}_3$ inverse Euler factor $\mu_\pi(a) = \mu(r_1)\mu(r_3)A_\pi(r_1, r_2)$ makes the local diagonal factor at every unramified prime $q \ne p$ equal to **identically $1$** (eliminating Wang–Wang's residual Euler product and finite-prime patch $Q_0$).
* **Resulting hybrid non-vanishing proportion:**
  $$\frac{2\theta_*(p, T)}{1 + 2\theta_*(p, T)} - \varepsilon,$$
  matching **$1/2 - \varepsilon$ ($50\%$)** at $T = 1$, **$2/5 - \varepsilon$ ($40\%$)** at $p = T^3$, and **$1/3 - \varepsilon$ ($33.3\%$)** at $p = T$.
* **Technical ingredients required:**
  - An asymmetric approximate functional equation for $L(\frac{1}{2}, \pi)^2$ (with $Q = p T^3$, balancing the dual term where the diagonal vanishes).
  - Blomer–Comtat's ramified root-number identity at $p$.
  - Hybrid oldform and Eisenstein bounds (simultaneous power saving in $p$ and $T$).

---

## 2. Breaking the $w_4, w_5$ Unbalanced Wall for $p < T$ *(Unifies Paper V & Paper VI Uniformly)*

Paper VI currently requires $p \ge T^\alpha$ ($\alpha > 0$) because $w_4, w_5$ cap $Y_2 \ll p\,T^{-\varepsilon}$ whenever $n_a \asymp p T^3, n_b \asymp 1$.

* **Theorem to prove:** Directly bound the narrow unbalanced tail $n_a \in [p^2 T^3 / Y_2^2,\, p T^3]$ in $w_4, w_5$ (using Blomer's explicit Ramanujan–Kloosterman factorization of $S_{w_4}, S_{w_5}$ together with the tight support restriction $n_b n_1^2 D_2^3 \le Y_2^2 T^\varepsilon / p^2$)—or switch smoothly to a balanced dyadic split of the Combined AFE—so that $w_4, w_5$ are controlled all the way up to the $w_6$ ceiling $Y_2 \ll p^{1/2} T^{1/2 - \varepsilon}$.
* **Payoff:** Replaces $\theta_*(p, T)$ with the pure $w_6$ exponent
  $$\theta_{w_6}(p, T) = \frac{\frac{1}{2}\log(pT)}{\log p + 3\log T} \;\in\; \left[\frac{1}{6},\, \frac{1}{2}\right]$$
  **uniformly across the entire $(p, T)$ quadrant ($p \ge 1, T \ge 1$)** with no $p \ge T^\alpha$ restriction.
  - At $p = T^{1/2}$: log-free zero density jumps from $Q^{-1/7}$ to $Q^{-3/14}$.
  - At $p = T^{1/4}$: log-free zero density jumps from $Q^{-1/13}$ to $Q^{-5/26}$.
  - At $p = 1$: seamlessly recovers $Q^{-(1/6-\varepsilon)\delta}$ without needing a separate individual-AFE proof.

---

## 3. Breaking the $w_6$ Stationary-Phase Wall in the Hybrid Regime *(Moonshot: 9.3–9.5 / 10)*

At $p = T$ ($Q = p^4$), $w_6$ currently caps $Y_2 = Q^{1/4}$, even though the Blomer–Buttcane spectral large sieve $(T^5 + T^2 N)^{1+\varepsilon}$ indicates the diagonal should dominate up to $Y_2 = Q^{1/2}$ ($\theta_Q = 1/2$ across the entire hybrid plane).

* **Theorem to prove:** Apply Blomer–Buttcane's global Kloosterman decomposition (adapted to $\Gamma_0(p)$) in the active $w_6$ window $|y_1 y_2| \in [T^4,\, T^{4 + 2\delta}]$ to get a power-saving bound for some explicit $\delta > 0$.
* **Payoff:** Pushes the uniform hybrid zero-density exponent strictly past $Q^{-(1/4-\varepsilon)\delta}$ at $p = T$ (beating the $\mathrm{GL}_2$ diagonal-only benchmark $Q^{-1/4}$) and pushes 2-piece non-vanishing strictly past $1/3$ at $p = T$.
* **Difficulty:** Requires bounding the $\Gamma_0(p)$ global Kloosterman bilinear form against the oscillating $w_6$ Whittaker transform.

*(Note: Skip removing the harmonic weight $L(1, \pi, \mathrm{Ad})^{-1}$ in Paper VI, as that requires degree-8 adjoint second-moment control.)*

---

## Recommended Route to a 9.1–9.2 / 10 Paper VI

Combine **#1 (Hybrid 2-Piece Mixed Moment $M_{1,1}(p, T)$)** and **#2 (Eliminating the $p < T$ $w_4, w_5$ wall)** to obtain a single, seamless theorem valid for **all** $p \ge 1, T \ge 1$ simultaneously:
- **Log-free zero density:** $Q^{-(\theta_{w_6}(p,T) - \varepsilon)\delta}$ with $\theta_{w_6} \in [1/6, 1/2]$ everywhere (reaching $Q^{-(1/2-\varepsilon)\delta}$ at $T = 1$).
- **2-piece central non-vanishing:** $\ge \frac{2\theta_{w_6}(p,T)}{1 + 2\theta_{w_6}(p,T)} - \varepsilon$ everywhere (reaching $1/2 - \varepsilon$ at $T = 1$, $40\%$ at $p = T^3$, $33.3\%$ at $p = T$, and $25\%$ uniformly down to $p = 1$).