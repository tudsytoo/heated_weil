# Finite-temperature KMS-reversible pentagon separation

Working proof and finite-temperature pilot · Program X.A · 27 December 2026  
[Superoperator and statistical checks](../checks/kms-pentagon.py) · [Output](../results/kms-pentagon.txt) · [Tracial predecessor](pentagon.md)

## Motivation and result

[pentagon.md](pentagon.md) established that **five outcomes** are necessary and sufficient for single-lag separation between continuous-time **tracially** reversible ($\beta = 0$) quantum Markov semigroups and the closure of stationary reversible classical hidden Markov models. Physical open quantum systems relax instead to a **finite-temperature Gibbs state** $\sigma = e^{-\beta H}/Z$ ($\beta > 0$) under a **KMS-reversible** Lindbladian, self-adjoint with respect to $\langle A, B \rangle_{\mathrm{KMS}} = \operatorname{Tr}(\sigma^{1/2} A^* \sigma^{1/2} B)$.

We give an explicit, strictly mixing, finite-temperature KMS-reversible Lindbladian on $\mathbb C^5 \otimes \mathbb C^2$ with a non-invasive ($[\sigma, F_i] = 0$) five-outcome projective readout:
* **Necessity of five outcomes persists at all temperatures:** whenever $[\sigma, F_i] = 0$ and $T_t$ is KMS-reversible, the experimental Lüders joint table $J(t)_{ij} = \operatorname{Tr}(F_i \sigma F_i T_t(F_j)) = \langle T_{t/2}(F_i), T_{t/2}(F_j) \rangle_{\mathrm{KMS}}$ is entrywise nonnegative and PSD; for $\le 4$ outcomes, $\mathcal{DNN}_n = \mathcal{CP}_n$ and high-rate classical Poisson resampling attains the closure with arbitrary equilibrium marginals.
* **Sufficiency and natural mixing for $\beta > 0$:** without adding any extra global reset, the KMS register-reset semigroup $T_t = e^{t(E_\beta - I)}$ is **strictly mixing** (unique stationary state $\sigma$) for every $\beta > 0$, and exceeds the universal classical reversible edge bound $p \le 1/2$ for all inverse temperatures
  $$0 \le \beta\omega < (\beta\omega)_c \approx 0.60826855$$
  at an explicit closed-form optimal lag $t_*(\beta)$.
* **Exact TV distance and minimax optimality:** throughout $0 \le \beta\omega \le (\beta\omega)_{\mathrm{TV}} \approx 0.46775210$, the distance-two mass satisfies $f/(2(1-p)) \le 1/8$, so the total-variation distance to the entire classical reversible HMM closure equals **exactly** $p_*(\beta) - 1/2$ and counting adjacent pairs is Neyman–Pearson minimax-optimal. At $\beta\omega = 0.2$ with adversarial TV radius $\varepsilon = 0.002$ per side, size $0.01$ and power $0.95$ require **$115{,}538$ pairs**.

## Hamiltonian, Gibbs state, and KMS-reversible Lindbladian

On $\mathcal H = \mathbb C^5 \otimes \mathbb C^2$, define the pentagon chord unit vectors $n_j = (\cos\frac{2\pi j}{5}, \sin\frac{2\pi j}{5})$ and $u_j = (n_j - n_{j+2})/\|n_j - n_{j+2}\|$ in the $(Z, X)$ plane (modulo $5$). Consider the controlled-field Hamiltonian
$$
 H = \sum_{j=0}^4 |j\rangle\langle j| \otimes \frac{\omega}{2}(u_j \cdot \sigma),
$$
whose Gibbs state at inverse temperature $\beta \ge 0$ is
$$
 \sigma = \frac{e^{-\beta H}}{Z}
        = \frac{1}{5}\sum_{j=0}^4 |j\rangle\langle j| \otimes \rho_j,
 \qquad
 \rho_j = \frac{1}{2}\bigl(I - \gamma\, u_j \cdot \sigma\bigr),
 \qquad
 \gamma = \tanh\!\Bigl(\frac{\beta\omega}{2}\Bigr) \in [0, 1).
$$
Use the same five orthogonal rank-$2$ readout projections $F_i = |i\rangle\langle i|\otimes \frac{I + u_i\cdot\sigma}{2} + |i-2\rangle\langle i-2|\otimes \frac{I - u_{i-2}\cdot\sigma}{2}$ as in [pentagon.md](pentagon.md). Each $F_i$ commutes identically with $H$ and $\sigma$, so measuring $\{F_i\}$ at $t = 0$ is non-invasive on the equilibrium ensemble ($\sum_i F_i \sigma F_i = \sigma$) and yields uniform marginals $\operatorname{Tr}(\sigma F_i) = \frac{1}{5}(\frac{1-\gamma}{2} + \frac{1+\gamma}{2}) = 1/5$ at every temperature.

Define the Heisenberg-picture register-reset channel
$$
 E_\beta(B) = I_5 \otimes \Bigl(\frac{2}{5}\sum_{j=0}^4 \rho_j^{1/2} B_{jj} \rho_j^{1/2}\Bigr).
$$
1. **Complete positivity and unitality:** $E_\beta$ has explicit Kraus operators $K_{k,j} = \sqrt{2/5}\,|k\rangle\langle j|\otimes\rho_j^{1/2}$, and $\sum_j u_j = 0$ gives $\frac{2}{5}\sum_j \rho_j = I_2$, so $E_\beta(I_{10}) = I_{10}$.
2. **Exact KMS-reversibility:**
   $$
   \langle A, E_\beta(B) \rangle_{\mathrm{KMS}}
   = \frac{2}{25}\operatorname{Tr}\!\Bigl(\Bigl(\sum_{k=0}^4 \rho_k^{1/2} A_{kk}^* \rho_k^{1/2}\Bigr)\Bigl(\sum_{j=0}^4 \rho_j^{1/2} B_{jj} \rho_j^{1/2}\Bigr)\Bigr),
   $$
   which is manifestly Hermitian-symmetric in $A$ and $B$.
3. **Continuous-time generator and natural mixing:** $\mathcal L_\beta = E_\beta - I$ generates a KMS-reversible quantum Markov semigroup $T_t = e^{t\mathcal L_\beta}$. Writing $\rho_j^{1/2} = c_+ I - c_- (u_j\cdot\sigma)$ ($2c_+^2 = \frac{1+\sqrt{1-\gamma^2}}{2}$), averaging over $j \in \mathbb Z_5$ shows that on the $(X, Z)$ Bloch plane,
   $$
   E_\beta(I_5 \otimes n\cdot\sigma) = \eta(\beta)\, I_5 \otimes (n\cdot\sigma),
   \qquad
   \eta(\beta) = \frac{1 + \operatorname{sech}(\beta\omega/2)}{2} \in (\tfrac{1}{2}, 1].
   $$
   For every $\beta > 0$, $\eta(\beta) < 1$ strictly, so $\ker\mathcal L_\beta = \mathbb C I_{10}$ (spectral gap $1 - \eta(\beta) > 0$) and $\sigma$ is the unique stationary state without any auxiliary depolarization channel.

## Exact closed-form joint table and phase transition

Applying $E_\beta$ to $F_i$ gives $E_\beta(F_i) = I_5 \otimes M_i(\beta)$ with
$$
 M_i(\beta) = \frac{1}{5}\bigl(I + w_i(\beta)\cdot\sigma\bigr),
 \qquad
 w_i(\beta) = \sqrt{v}\, n_i - \gamma\sqrt{1 - v}\, n_i^\perp,
 \qquad
 v = \cos^2\!\Bigl(\frac{\pi}{10}\Bigr) = \frac{5+\sqrt{5}}{8}.
$$
Notice the thermal tradeoff: cooling increases the readout polarization $\|w_i(\beta)\|^2 = v + \gamma^2(1-v) \to 1$, while KMS detailed balance contracts the qubit Bloch vector by $\eta(\beta) < 1$ per reset. Because $E_\beta^n(F_j) = I_5 \otimes \frac{1}{5}(I + \eta^{n-1} w_j(\beta)\cdot\sigma)$ for all $n \ge 1$, the exact joint probability table $J(\beta, t)_{ij} = \operatorname{Tr}(\sigma F_i T_t(F_j))$ is
$$
 J(\beta, t)_{ij}
 = \frac{e^{-t}}{5}\delta_{ij}
 + \frac{1 - e^{-t}}{25}
 + \frac{e^{-t(1-\eta)} - e^{-t}}{25\,\eta}\,
   \bigl(v + \gamma^2(1 - v)\bigr)\cos\!\frac{2\pi(i - j)}{5}.
$$
The adjacent-pair probability $p(\beta, t) = 10\,J(\beta, t)_{0,1}$ and distance-two probability $f(\beta, t) = 10\,J(\beta, t)_{0,2}$ are
$$
 p(\beta, t) = \frac{2}{5}(1 - e^{-t}) + \frac{2}{5}\,\frac{e^{-t(1-\eta)} - e^{-t}}{\eta}\, A(\beta),
 \qquad
 A(\beta) = \bigl(v + \gamma^2(1 - v)\bigr)\cos\!\frac{2\pi}{5}.
$$
Setting $\partial_t p(\beta, t) = 0$ gives the unique optimal lag for every $\beta > 0$:
$$
 t_*(\beta) = \frac{1}{\eta(\beta)}\log\!\frac{\eta(\beta) + A(\beta)}{A(\beta)\,(1 - \eta(\beta))}.
$$

| $\beta\omega$ | Gap $1 - \eta$ | Optimal lag $t_*$ | Peak $p_*$ | $f/(2(1-p_*))$ | Exact TV $= p_* - 1/2$? | Minimax $N_{\min}$ ($\varepsilon=0.002$) |
|---:|---:|---:|---:|---:|---|---:|
| $0.0$ | $0$ (needs reset) | $\infty$ | $0.51180340$ | $0.111268$ | Yes | $64{,}737$ |
| $0.2$ | $0.002490$ | $7.53281$ | $0.50984126$ | $0.113899$ | Yes | $115{,}538$ |
| $0.4$ | $0.009836$ | $6.19290$ | $0.50562900$ | $0.121874$ | Yes | $1{,}485{,}692$ ($299{,}361$ at $\varepsilon=0.001$) |
| $0.467752$ | $0.013375$ | $5.88783$ | $0.50385704$ | $0.125000$ | Boundary | — |
| $0.6$ | $0.021686$ | $5.44637$ | $0.50023837$ | $0.131395$ | Lower bound only ($\mathrm{TV} > p_* - 1/2$) | — |
| $0.608269$ | $0.022274$ | $5.42197$ | $0.50000000$ | $0.131819$ | Edge crossing | — |

The script [kms-pentagon.py](../checks/kms-pentagon.py) verifies all of these identities by explicit $100 \times 100$ superoperator exponentiation (`kms_err <= 1.55e-16`, `|num - cf| <= 8.88e-16`, nullity $1$ for all $\beta > 0$).

## Physical scope and open questions

1. **Classical comparison at finite temperature:** The classical upper bound $p \le 1/2$ holds for *every* stationary detailed-balance classical HMM regardless of equilibrium marginal $\pi$ or hidden-state dimension (by midpoint conditioning and $\max_{q\in\Delta_5} 2\sum_i q_i q_{i+1} = 1/2$).
2. **Low-temperature regime ($\beta\omega > 0.6083$):** In this specific register-reset model, KMS contraction $(1 - \eta)$ eventually dominates the polarization boost $w^2 \to 1$. Whether a different KMS-reversible (or GNS-reversible Davies) Lindbladian can preserve single-lag pentagon separation at arbitrarily low temperature $\beta \to \infty$ remains an open question.
