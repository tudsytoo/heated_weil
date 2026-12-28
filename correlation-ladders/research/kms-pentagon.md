# Finite-temperature KMS-reversible pentagon separation

Working proof and finite-temperature pilot · Program X.A · 27 December 2026  
[Superoperator and statistical checks](../checks/kms-pentagon.py) · [Output](../results/kms-pentagon.txt) · [Tracial predecessor](pentagon.md)

## Motivation and result

[pentagon.md](pentagon.md) established that **five outcomes** are necessary and sufficient for single-lag separation between continuous-time **tracially** reversible ($\beta = 0$) quantum Markov semigroups and the closure of stationary continuous-time reversible classical hidden Markov models. Physical open quantum systems relax instead to a **finite-temperature Gibbs state** $\sigma = e^{-\beta H}/Z$ ($\beta > 0$) under a **KMS-reversible** Lindbladian, self-adjoint with respect to $\langle A, B \rangle_{\mathrm{KMS}} = \operatorname{Tr}(\sigma^{1/2} A^* \sigma^{1/2} B)$.

We give an explicit, strictly mixing, finite-temperature KMS-reversible Lindbladian on $\mathbb C^5 \otimes \mathbb C^2$ with a non-invasive ($[\sigma, F_i] = 0$) five-outcome projective readout:
* **Necessity of five outcomes persists at all temperatures:** whenever $[\sigma, F_i] = 0$ and $T_t$ is KMS-reversible, the experimental Lüders joint table $J(t)_{ij} = \operatorname{Tr}(F_i \sigma F_i T_t(F_j)) = \langle T_{t/2}(F_i), T_{t/2}(F_j) \rangle_{\mathrm{KMS}}$ is entrywise nonnegative and PSD; for $\le 4$ outcomes, $\mathcal{DNN}_n = \mathcal{CP}_n$ and high-rate classical Poisson resampling attains the closure with arbitrary equilibrium marginals.
* **Sufficiency and natural mixing for $\beta > 0$:** without adding any extra global reset, the KMS register-reset semigroup $T_t = e^{t(E_\beta - I)}$ is **strictly mixing** (unique stationary state $\sigma$) for every $\beta > 0$, and exceeds the universal classical reversible edge bound $p \le 1/2$ at inverse temperatures
  $$0 \le \beta\omega < (\beta\omega)_c \approx 0.60826855$$
  at an explicit closed-form optimal lag (a limiting supremum at zero) $t_*(\beta)$.
* **Exact TV distance and minimax optimality:** whenever $p>1/2$ and the distance-two mass satisfies $f/(2(1-p)) \le 1/8$, the total-variation distance to the entire continuous-time classical reversible HMM closure equals **exactly** $p-1/2$ at the measured lag and counting adjacent pairs is Neyman–Pearson minimax-optimal. At $\beta\omega = 0.2$ with adversarial TV radius $\varepsilon = 0.002$ per side, size $0.01$ and power $0.95$ require **$115{,}538$ independent pairs**.

## Detailed balance and the role of degeneracy

Here reversibility means self-adjointness for the KMS inner product. The comparison class throughout is **continuous-time** stationary classical dynamics satisfying detailed balance, with one fixed emission rule. In the distance statement $p_*$ denotes the optimized lag value. At a specified lag the edge bound uses $p(t)$.

**GNS obstruction.** Suppose the faithful state $D$ has simple spectrum, the effects commute with $D$, and the generator is a GNS-symmetric dissipator $L$ plus $i[K,\cdot]$ with $[K,D]=0$. Then the stationary Lüders statistics at *all* lags are classical. Indeed the Hilbert–Schmidt adjoint obeys $L^*(DY)=DL(Y)$ and $L^*(YD)=L(Y)D$ by GNS symmetry and adjoint preservation. Eliminating $L^*$ gives $L(DYD^{-1})=DL(Y)D^{-1}$. Thus the commutant of $D$ is invariant. It is diagonal by simplicity, and the Hamiltonian commutator vanishes there. The restricted semigroup is stochastic and self-adjoint for the diagonal equilibrium weights. Each Lüders update there multiplies by the corresponding emission probability, proving the claim by induction. This is the modular covariance argument of Alicki and [Carlen–Maas](https://arxiv.org/abs/1609.01254), specialized to a commutative fixed algebra.

**Simple spectrum under KMS symmetry.** Start at any strictly separating positive temperature and a finite witnessing lag. Allow positive register weights $\pi_j$ near $1/5$ summing to one and replace the common polarization by $\gamma_j=\gamma/(5\pi_j)$. Then $\sum\pi_j\gamma_j u_j=0$, so the reset
$$
 E(B)=I_5\otimes2\sum_j\pi_j\rho_j^{1/2}B_{jj}\rho_j^{1/2}
$$
is unital. It is completely positive by the same block Kraus formula, and the KMS pairing of $A$ with $E(B)$ is twice the Hilbert–Schmidt pairing of the two weighted block sums. Thus symmetry persists. The eigenvalues of the state are $(\pi_j\pm\gamma/5)/2$ and are distinct off finitely many proper hyperplanes. Strict edge separation persists by continuity of the matrix exponential. Strict mixing also persists by the isolated simple stationary eigenvalue and the spectral gap at the starting model. This constructs a nondegenerate Gibbs state by taking its negative logarithm as Hamiltonian in inverse-temperature units. The readout remains commuting, though its marginals need no longer be uniform.

The [block-algebra check](../../checks/revision-identities.py) uses weights 0.198 through 0.202, polarization based on inverse temperature times frequency 0.2, and lag 6. It gives edge probability 0.50926223 and ten distinct equilibrium eigenvalues. This is a numerical illustration of the perturbation argument.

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
1. **Complete positivity and unitality:** $E_\beta$ has explicit Kraus operators $K_{k,j} = \sqrt{2/5}\,|k\rangle\langle j|\otimes\rho_j^{1/2}$, using $E(B)=\sum K B K^*$, and $\sum_j u_j = 0$ gives $\frac{2}{5}\sum_j \rho_j = I_2$, so $E_\beta(I_{10}) = I_{10}$.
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
   The remaining Pauli direction $Y$ anticommutes with every chord and has eigenvalue $\sqrt{1-\gamma^2}$. The range is contained in the four-dimensional register-independent space, so there are no other nonzero eigenvalues. Assume $\omega>0$.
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
Here $n_i^\perp$ denotes clockwise rotation by $\pi/2$. Notice the thermal tradeoff: cooling increases the readout polarization $\|w_i(\beta)\|^2 = v + \gamma^2(1-v) \to 1$, while KMS detailed balance contracts the qubit Bloch vector by $\eta(\beta) < 1$ per reset. Because $E_\beta^n(F_j) = I_5 \otimes \frac{1}{5}(I + \eta^{n-1} w_j(\beta)\cdot\sigma)$ for all $n \ge 1$, the exact joint probability table $J(\beta, t)_{ij} = \operatorname{Tr}(\sigma F_i T_t(F_j))$ is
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
| $0.0$ | $0$ (needs reset) | $\infty$ | $0.51180340$ | $0.109889$ | Yes | $64{,}737$ |
| $0.2$ | $0.002490$ | $7.53281$ | $0.50984126$ | $0.113899$ | Yes | $115{,}538$ |
| $0.4$ | $0.009836$ | $6.19290$ | $0.50562900$ | $0.121874$ | Yes | $1{,}485{,}692$ ($299{,}361$ at $\varepsilon=0.001$) |
| $0.467752$ | $0.013370$ | $5.90002$ | $0.50389864$ | $0.125000$ | Yes (testing boundary) | — |
| $0.485918$ | $0.014403$ | $5.82952$ | $0.50341574$ | $0.125860$ | TV boundary (rounded) | — |
| $0.6$ | $0.021686$ | $5.44637$ | $0.50023837$ | $0.131395$ | Strict inequality ($\mathrm{TV} > p_* - 1/2$) | — |
| $0.608269$ | $0.022265$ | $5.42197$ | $0.50000000$ | $0.131802$ | Edge crossing | — |

The script [kms-pentagon.py](../checks/kms-pentagon.py) checks three positive temperatures by explicit $100 \times 100$ superoperator exponentiation (`kms_err <= 1.55e-16`, `|num - cf| <= 8.88e-16`, nullity $1$ at those three temperatures).

## Physical scope and open questions

1. **Classical comparison at finite temperature:** The classical upper bound $p \le 1/2$ holds for *every* stationary continuous-time detailed-balance classical HMM regardless of equilibrium marginal $\pi$ or hidden-state dimension (by midpoint conditioning and $\max_{q\in\Delta_5} 2\sum_i q_i q_{i+1} = 1/2$).

The optimized edge probability decreases strictly. Write $g=1-\eta$, so $A=(v+4g(1-g)(1-v))\cos(2\pi/5)$. At fixed lag the temperature-dependent term is proportional to
$$
 A\int_0^t e^{-gs+s-t}\,ds.
$$
Its logarithmic derivative in $g$ is $A'/A$ minus the weighted mean of $s$, which is at least $t/2$ because the weight increases. At the optimum $t_*>\log 5$ from $\eta\ge1/2$, $A<0.31$, $g\le1/2$, whereas $A'/A\le4(1-v)/v<0.43$. Apply the envelope derivative. The endpoint at $g=0$ is the tracial supremum and the sample at $0.6$ is still above half. Substitution at $0.7$ gives less than half. This proves uniqueness of the edge crossing.

## Two different thresholds

For $p>1/2$ the exact TV distance equals $p-1/2$ **if and only if** $f\le1/8$. Indeed, equality forces the classical comparator to attain the edge maximum and dominate the observed table on all nonedges. Every midpoint distribution in an attaining mixture must itself maximize adjacency. At a maximum each occupied vertex has neighboring mass $1/2$ by the simplex multiplier equation. Full support is impossible by summation. On the remaining paths this forces an edge or a three-vertex path with center mass $1/2$ and leaf masses $a,1/2-a$ (four consecutive positive vertices contradict the endpoint equations). The distance-two mass is at most $2a(1/2-a)\le1/8$. Conversely, choose this product to give the observed $f$ and average the path distribution's outer product over rotations. This classical closure table has edge mass $1/2$, identical distance-two mass and all surplus on the diagonal, giving equality.

To make the likelihood ratio depend only on adjacency we instead need a classical table with distance-two mass $f/[2(1-p)]$. When this is at most $1/8$ the same construction works. For independent identically distributed pair draws and TV contamination of each one-pair law by at most $\varepsilon$, move mass between the two events preserving both conditional distributions. This yields least favorable Bernoulli parameters $1/2+\varepsilon$ and $p-\varepsilon$ when ordered. The randomized upper-tail test is uniformly valid by monotonicity and optimal on that simple pair by Neyman–Pearson. If the parameters overlap there is no such discrimination in this regime. Sample counts use numerical binomial tails. The two scalar equations have numerical crossings near **0.46775210** (conditional matching) and **0.48591791** (TV equality). Use the inequalities directly, without assuming uniqueness of either numerical crossing.

## Low temperature

With unrestricted degeneracy the low-temperature existence question has a simple solution. Add an independent thermal two-level system to a zero-energy tracial pentagon. Use the sum of the independent generators, with a small tracial depolarizing reset on the pentagon and a Gibbs reset on the thermal factor. Each generator is self-adjoint for its stationary inner product and their product semigroup is mixing and KMS reversible. Read only the pentagon. At a fixed finite lag giving strict tracial violation, continuity allows sufficiently small positive reset rate, independently of temperature. This leaves open the physically stronger question of a fixed nondegenerate Hamiltonian with an active thermal readout.
