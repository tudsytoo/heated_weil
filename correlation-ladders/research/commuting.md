# X.A · When do commuting probes rule out a reversible model?

Research draft, 27 December 2026. The statements below concern real two-time correlations at equilibrium. They do not distinguish a quantum laboratory from every classical explanation. [Numerical checks](../checks/commuting.py) · [Output](../results/commuting.txt)

## Model and result

Use a finite tracial quantum system (or a finite classical probability space with faithful equilibrium weights), a continuous unital Markov semigroup self-adjoint for the equilibrium inner product, and commuting sign observables with **jointly uniform** distribution on the binary cube. Positivity and self-adjointness give stationarity. Normalize the sampling lag to 1. Write V for the isometry whose columns are the signs, T for the time-one evolution and $C_t=V^*T^tV$. Here T is strictly positive as a Hilbert-space operator. We know the sign algebra but permit arbitrarily many hidden degrees of freedom.

The first result describes the one-lag region for two signs. The second handles any number of signs when the first two observations force closure. The third gives a robust obstruction between those extremes.

### 1. One lag with two signs

**Proposition.** The closure of the feasible one-lag tables is exactly the set of symmetric positive semidefinite matrices A satisfying $A_{ii}+|A_{12}|\le 1$ for both rows. Every positive definite member is attained on a finite classical probability space. Rational positive definite members are attained with uniform atoms and hence by a finite matrix model with normalized trace.

**Necessity.** Symmetry and positivity follow by compression. For either choice of sign, $|Z_1\pm Z_2|$ has normalized trace 1. Applying the positive evolution to the two order bounds by this absolute value, then testing against the positive and negative sign projections of the row observable, gives the row inequalities. This uses no commutation between input and evolved observables.

**Construction.** Use coordinates $Y=((Z_1+Z_2)/2,(Z_1-Z_2)/2)$ uniform on the four signed axes. In this basis the desired second moment of the conditional mean is $M=FAF^T$, where F has rows (1,1)/2 and (1,−1)/2. Write its entries as p,r,r,q in row order. The two conditions become $p+|r|\le1/2$ and $q+|r|\le1/2$. Indeed $p=(A_{11}+A_{22}+2A_{12})/4$, $r=(A_{11}-A_{22})/4$.

Split M as the sum of outer products of the columns of a lower Cholesky factor, omitting zero columns. If p vanishes only the second axis is needed. For each column v take both signs of $v/\|v\|_1$, each with probability $\|v\|_1^2/2$. Put leftover mass at zero. There is only one column with possibly nonzero coordinate product. Hence the total mass used is $p+q+2|r|\le1$. The random point (x,y) has second moment M, zero mean, and expected absolute coordinates $p+|r|,q+|r|$.

Choose a conditional axis-one probability a between |x| and 1−|y| with expectation 1/2. A constant convex interpolation of these endpoints works, even when they coincide almost surely. Assign the four conditional probabilities $(a+x,a-x,1-a+y,1-a-y)/2$. Their marginal is uniform and the conditional mean is (x,y). Let P denote conditional expectation given the random point. Returning to sign coordinates gives $V^*PV=A$.

To realize A at finite time when positive definite, first perform this construction for $(A-\alpha I)/(1-\alpha)$ with $0<\alpha<\lambda_{\min}(A)$, which preserves the inequalities. Run the conditional resampling generator $(-\log\alpha)(P-I)$. Its lag-one map is $\alpha I+(1-\alpha)P$. The construction allows a conserved hidden label. It asserts no mixing requirement. Rational data and rational α give rational probabilities since column normalization cancels the square roots. Split the resulting positive-mass atoms into equal subatoms and average within each label. On matrices one may pinch to the diagonal and then average there, a trace-preserving completely positive projection. Approximation by rational interior tables gives the same closure for uniform atoms.

### 2. Arbitrarily many signs with zero defect

**Theorem.** For a symmetric positive definite p-by-p A, the pair $(C_1,C_2)=(A,A^2)$ is feasible if and only if $L=-\log A$ satisfies

$$
L_{ii}\ge\sum_{j\ne i}|L_{ij}| \quad\text{for every i}.
$$

A reversible chain on just the binary cube suffices. No latent variables can relax this test.

**Proof.** The defect is the Gram matrix of $(I-VV^*)TV$. Zero defect gives invariance, and spectral calculus gives $T^t V=V e^{-tL}$ at every positive time. The evolved signs are contractions in operator norm by unital positivity. The norm of a real linear combination of the original signs is its coefficient 1-norm because every sign pattern occurs. Therefore every row of $e^{-tL}$ has absolute sum at most one. Taking the right derivative at zero proves necessity.

Conversely, for each pair i,j exchange the two signs and multiply both by $-\operatorname{sign}(L_{ij})$ at rate $|L_{ij}|$, ignoring zero entries. Flip each individual sign at half its diagonal slack. These involutions preserve the uniform distribution and act on the signs with generator −L. They also define a tracial quantum model by conjugation with permutation unitaries. This proves sufficiency.

**Caution.** For three or more signs the unrestricted one-lag row argument used in §1 does not automatically follow from sign independence. Here exact invariance is what puts the evolved observable inside the sign span.

### 3. A separation with an explicit error allowance

Set

$$
 B=\begin{pmatrix}.86&.18\\.18&.38\end{pmatrix},\qquad
 A=B^2=\begin{pmatrix}.772&.2232\\.2232&.1768\end{pmatrix}.
$$

The first lag is feasible by §1. Its first row sums to .9952. The target second lag $A^2$ is separately feasible as well. The pair is impossible because its implied half-time matrix B has first row sum 1.04. Anticommuting probes realize the whole sequence $A^n$ by the [Clifford construction](program.md). There is no claim that one must have used those probes.

**Quantitative claim.** At the exact first lag the trace of the defect must be at least 0.0018536. Even allowing each observed matrix to move by 0.0004 in operator norm about A and $A^2$, the commuting model is impossible.

**Proof.** Put $S=T^{1/2}$, $M=V^*SV$, $X=SV-VB$, $R=TV-VA$, and $b=\lambda_{\min}(B)=.32$. From $R=SX+XB$ one has $\|X\|_F\le\|R\|_F/b$ by diagonalizing the left and right multipliers. Expanding the square gives

$$
 B(B-M)+(B-M)B=X^*X-(C_1-A).
$$

The half-lag row inequality forces $\|B-M\|_F\ge .04/\sqrt2$. The same diagonalization with both multipliers B now yields

$$
 2b^3(.04/\sqrt2)\le \|R\|_F^2+b^2\|C_1-A\|_F.
$$

At exact first lag the first term on the right is the defect trace. Otherwise it equals $\operatorname{tr}(C_2-2AC_1+A^2)$. For operator errors at most ε the right side is at most $(2+2\operatorname{tr} A+\sqrt2 b^2)\epsilon$, which is below the required lower bound at ε = .0004. This deterministic allowance does not include a shot-count or calibration guarantee.

### 4. Tightening the two-lag defect bound by a factor of 28

The perturbation estimate in §3 leaves a wide gap between its lower bound ($0.00185$) and the resampling upper bound ($0.21141$). Keeping the half-lag block Hankel constraints closes much of this gap and yields a global linear certificate in $(C_1, C_2)$ with 26 times higher noise tolerance.

Let $M = V^* T^{1/2} V$ and $K = V^* T^{3/2} V$. For any reversible semigroup (classical or quantum) on two commuting uniform signs, $M$ satisfies $M_{11} + M_{12} \le 1$, and the half-integer moment blocks satisfy
$$
H_0 = \begin{pmatrix} I & M & C_1 \\ M & C_1 & K \\ C_1 & K & C_2 \end{pmatrix} \succeq 0,
\qquad
H_1 = \begin{pmatrix} M & C_1 \\ C_1 & K \end{pmatrix} \succeq 0.
$$
Choose any positive definite $Y_0 = \bigl(\begin{smallmatrix} Y_{00} & Y_{01} & Y_{02} \\ Y_{01}^T & Y_{11} & Y_{12} \\ Y_{02}^T & Y_{12}^T & I_2 \end{smallmatrix}\bigr) \succ 0$, $Y_1 = \bigl(\begin{smallmatrix} Z_{00} & Z_{01} \\ Z_{01}^T & Z_{11} \end{smallmatrix}\bigr) \succ 0$, and $\lambda > 0$ such that $Z_{11} = -2 Y_{12}$ and $Z_{00} + 2 Y_{01} = \lambda E_1$ where $E_1 = \bigl(\begin{smallmatrix} 1 & 1/2 \\ 1/2 & 0 \end{smallmatrix}\bigr)$. Pairing $\operatorname{tr}(Y_0 H_0) + \operatorname{tr}(Y_1 H_1) + \lambda(1 - \operatorname{tr}(E_1 M)) \ge 0$ eliminates both $M$ and $K$ identically and gives a global linear inequality valid for every feasible pair $(C_1, C_2)$:
$$
\operatorname{tr}(C_2) - \operatorname{tr}(L_{\mathrm{cert}} C_1) \ge c_{\mathrm{cert}},
$$
with $L_{\mathrm{cert}} = -(Y_{11} + Y_{02} + Y_{02}^T + Z_{01} + Z_{01}^T)$ and $c_{\mathrm{cert}} = -(\operatorname{tr} Y_{00} + \lambda)$.

**Certified improvement.** The script [`checks/xa-extensions.py`](../checks/xa-extensions.py) verifies an explicit exact-rational triple $(Y_0, Y_1, \lambda)$ via exact Sylvester leading principal minors (all strictly positive), giving $L_{\mathrm{cert}} = \bigl(\begin{smallmatrix} 2.3579 & 1.0060 \\ 1.0060 & 0.1349 \end{smallmatrix}\bigr)$, $c_{\mathrm{cert}} = -1.5143$, and:
* At $C_1 = A$, $\operatorname{tr}(C_2 - A^2) \ge 65061/1250000 = 0.0520488$ (**28.1×** the bound of §3; the unrounded SDP value is $0.05388$).
* Since $\|L_{\mathrm{cert}}\|_1 < 3$ (certified rationally via $\operatorname{disc}(L_{\mathrm{cert}}) < 9$), any simultaneous operator-norm perturbation $\|C_1 - A\|_\op, \|C_2 - A^2\|_\op \le \epsilon$ changes the left side by at most $5\epsilon$. Thus the commuting model is excluded for every $\epsilon < 0.01041$ (**26×** the §3 allowance of $0.0004$).
* On the upper side, optimizing an 8-state continuous-time reversible Markov chain halves the resampling upper bound to $\operatorname{tr}(C_2 - A^2) \approx 0.10424$.

### 5. General $p$ commuting signs: cone hierarchy and exact $p = 3$ obstructions

Let $\mathcal A \cong \ell^\infty(\{\pm 1\}^p)$ be the commutative subalgebra generated by $p$ jointly uniform commuting signs, with minimal projections $e_x$ ($x \in \{\pm 1\}^p$) of normalized trace $2^{-p}$ and conditional expectation $E_{\mathcal A}$. For any reversible continuous-time semigroup $T = e^{t\mathcal L} = S^2$ ($S = e^{(t/2)\mathcal L}$), the pinched $2^p \times 2^p$ matrix $\widetilde T_{xy} = 2^p \tau(e_x T(e_y))$ satisfies $V^* T V = V^* \widetilde T V$.

**Proposition (Cone hierarchy).**
1. In the classical case ($S \ge 0$ entrywise), $\widetilde T = (E_{\mathcal A} S)(E_{\mathcal A} S)^T$ belongs to the cone $\mathcal{CP}_{2^p}^{\mathrm{ds}}$ of $2^p \times 2^p$ **completely positive doubly stochastic** matrices. Conversely, every $\widetilde T = B B^T \in \mathcal{CP}_{2^p}^{\mathrm{ds}}$ ($B \ge 0$) defines a conditional-resampling projection $P_H$ with uniform sign marginal (putting weight $p_k = (\mathbf 1^T b_k)^2/2^p$ on hidden label $k$ with conditional distribution $b_k / (\mathbf 1^T b_k)$), so the closure of classically feasible one-lag correlation matrices is exactly $\{V^* \widetilde T V : \widetilde T \in \mathcal{CP}_{2^p}^{\mathrm{ds}}\}$.
2. In the tracial quantum case ($S$ unital, trace-preserving, self-adjoint, completely positive), $\widetilde T_{xy} = 2^p \tau(S(e_x) S(e_y))$ is a tracial POVM Gram matrix inside the **completely positive semidefinite** cone $\mathcal{CPSD}_{2^p}^{\mathrm{ds}}$.
3. Both cones sit inside the SDP-tractable **doubly nonnegative** doubly stochastic cone $\mathcal{DNN}_{2^p}^{\mathrm{ds}} = \{\widetilde T \succeq 0 : \widetilde T \ge 0,\ \widetilde T \mathbf 1 = \mathbf 1\}$. For $p = 2$, $2^p = 4$ implies $\mathcal{CP}_4 = \mathcal{DNN}_4$ (Berman–Shaked-Monderer), recovering §1.

For $p = 3$, row-wise Rademacher bounds alone ($A_{ii} + |A_{ij}| \le 1$, $\sum_j |A_{ij}| \le 3/2$) and $0 \preceq A \preceq I$ are **no longer sufficient**; two explicit algebraic obstructions enter:

**Theorem ($p = 3$ transport and frustrated-triangle obstructions).**
1. *(Transport bound on $\mathrm{DS}_8$.)* For any symmetric doubly stochastic $\widetilde T$ on $\{\pm 1\}^3$, any distinct indices $i,j,k$, and any $\epsilon \in \{\pm 1\}$,
   $$
   A_{jj} + A_{kk} + 2\epsilon A_{jk} + |A_{ij} + \epsilon A_{ik}| \le 2.
   $$
   *Proof.* For $\epsilon = 1$ and sign $+1$, set $\alpha(x) = (1 + x_j x_k) + \frac12 x_i(x_j + x_k) \ge 0$. On all 64 pairs $(x, y) \in \{\pm 1\}^3 \times \{\pm 1\}^3$, $\alpha(x) + \alpha(y) \ge (x_j+x_k)(y_j+y_k) + \frac12[x_i(y_j+y_k) + (x_j+x_k)y_i]$ (checked directly by cases on $x_j = \pm x_k$). Averaging against $\frac18 \widetilde T_{xy}$ gives $2\mathbb E[\alpha] = 2$. Sign flips cover the other cases. This strictly excludes $A_{\mathrm{ex}} = \bigl(\begin{smallmatrix} .2 & .2 & .2 \\ .2 & .5 & .4 \\ .2 & .4 & .5 \end{smallmatrix}\bigr)$, which has eigenvalues $(0.1, 0.1, 1.0)$ and obeys every pairwise ($\le 1$) and triple ($\le 3/2$) row bound yet gives $2.2 > 2$.
2. *(Frustrated-triangle bound on $\mathcal{DNN}_8^{\mathrm{ds}}$, separating reversible semigroups from $\mathrm{DS}_8$.)* For every $\epsilon \in \{\pm 1\}^3$ and $W_\epsilon = 2I - \epsilon\epsilon^T$, every $\widetilde T \in \mathcal{DNN}_8^{\mathrm{ds}}$ (hence every classical or tracial quantum reversible semigroup on three commuting uniform signs) obeys
   $$
   \operatorname{tr}(W_\epsilon A) = \operatorname{tr}(A) - 2(\epsilon_1\epsilon_2 A_{12} + \epsilon_1\epsilon_3 A_{13} + \epsilon_2\epsilon_3 A_{23}) \le \frac{15}{4}.
   $$
   *Proof.* Partition $\{\pm 1\}^3$ into the two frustrated vertices $S_3 = \{\pm \epsilon\}$ (where $|\epsilon \cdot x| = 3$) and the six vertices $S_1 = \{\pm 1\}^3 \setminus S_3$ (where $|\epsilon \cdot x| = 1$). Set $\alpha(x) = \frac58 \mathbf 1_{S_1}(x)$ and $v(x) = \sqrt{\frac38}(\mathbf 1_{x=\epsilon} - \mathbf 1_{x=-\epsilon})$. Then $\frac12(\alpha(x)+\alpha(y)) - \frac18 x^T W_\epsilon y - v(x)v(y) \ge 0$ for every $(x, y) \in \{\pm 1\}^3 \times \{\pm 1\}^3$: on $S_1 \times S_1$, $x^T W_\epsilon y \le 5$; on $S_1 \times S_3$, $|x^T W_\epsilon y| = 1 < 5/2$; on $S_3 \times S_3$, $x^T W_\epsilon y = -8 v(x)v(y)$ gives exact equality $0$. Pairing with $\widetilde T \ge 0$, $\widetilde T \succeq 0$, $\widetilde T \mathbf 1 = \mathbf 1$ yields $\operatorname{tr}(W_\epsilon A) \le \sum_x \alpha(x) - v^T \widetilde T v \le 6(5/8) = 15/4$.
   *Sharpness and separation.* Equality $15/4$ is attained in $\mathcal{CP}_8^{\mathrm{ds}}$ by conditioning on the six singletons in $S_1$ plus the uniform pair on $S_3$, giving $A_{\mathrm{cp}} = \bigl(\begin{smallmatrix} 3/4 & 1/4 & 1/4 \\ 1/4 & 3/4 & -1/4 \\ 1/4 & -1/4 & 3/4 \end{smallmatrix}\bigr)$ (for $\epsilon = (1,-1,-1)$). Meanwhile, the symmetric doubly stochastic matrix $\widetilde T_{\mathrm{ds}} = \frac13 I + \frac23 P_*$ (where $P_*$ fixes $S_1$ and swaps $\epsilon \leftrightarrow -\epsilon$) realizes $A_{\mathrm{frust}} = \frac13 \bigl(\begin{smallmatrix} 2 & 1 & 1 \\ 1 & 2 & -1 \\ 1 & -1 & 2 \end{smallmatrix}\bigr)$, which satisfies $0 \preceq A_{\mathrm{frust}} \preceq I$ and every linear $\mathrm{DS}_8$ inequality yet gives $\operatorname{tr}(W_\epsilon A_{\mathrm{frust}}) = 4 > 15/4$. Thus positivity of the full pinched dynamics strictly restricts the $3 \times 3$ correlation region beyond doubly stochasticity and $0 \preceq A \preceq I$.

### 6. Non-extensive local-rate locality bound on interaction graphs (Q1)

Fix a finite interaction graph $G = (V, E)$ with a $d$-level quantum system (or classical bit) at each site $v \in V$. Consider a unital, trace-preserving Heisenberg Lindbladian
$$
\mathcal L = \sum_{v \in V} \mathcal L_v + \sum_{e \in E} \mathcal L_e, \qquad \mathcal L_e = R_e(\Phi_e - I),
$$
where each $\mathcal L_v$ is an arbitrary unital trace-preserving generator supported on site $v$ (with no rate cap), and each edge term has rate $R_e \ge 0$ and unital trace-preserving CP map $\Phi_e$ supported on the two endpoints of $e$.

**Theorem (Local-rate correlation bound).** Let $Z_u, Z_v$ be single-site traceless Hermitian observables with $\|Z_u\|_\infty, \|Z_v\|_\infty \le 1$. Define the $|V| \times |V|$ nonnegative matrix $K$ by $K_{wx} = c_d R_{wx}$ for $\{w, x\} \in E$, $K_{ww} = \sum_{e \ni w} R_e$, and $K_{wx} = 0$ otherwise, where $c_d = 2(1 - d^{-2})$ for $d$-level quantum sites ($c_2 = 3/2$ for qubits) and $c_{\mathrm{cl}} = 1$ for classical bits. Then for all $t \ge 0$,
$$
\bigl|\tau\bigl(Z_u e^{t\mathcal L}(Z_v)\bigr)\bigr| \le \bigl(e^{t K}\bigr)_{uv}.
$$
In particular, the bound is completely independent of system size $|V|$ and single-site dissipation rates, and starts at order $t^{\operatorname{dist}_G(u, v)}$.

**Proof.** Let $\mathcal D_w(B) = \tau_w(B) \otimes I_w$ be the partial trace onto $V \setminus \{w\}$, and set $\delta_w = I - \mathcal D_w$. Because $\mathcal D_w$ is a convex combination of $d^2$ single-site Pauli unitaries including $I$ (or two flips on a classical bit), $\|\delta_w\|_{\infty \to \infty} \le c_d$. For $B(t) = e^{t\mathcal L}(Z_v)$, put $f_w(t) = \|\delta_w(B(t))\|_\infty$; then $f_w(0) \le \delta_{wv}$ and $|\tau(Z_u B(t))| = |\tau(Z_u \delta_u(B(t)))| \le f_u(t)$ since $\tau(Z_u \mathcal D_u(B)) = 0$.

Every $\mathcal L_x$ ($x \in V$) and every $\mathcal L_e$ with $w \notin e$ commutes with $\mathcal D_w$, so $X(t) = \delta_w(B(t))$ satisfies
$$
X'(t) = \mathcal L(X(t)) + \sum_{e=\{w, x\} \in E} R_e [\Phi_e, \mathcal D_w](B(t)).
$$
Decompose $B = \mathcal D_x \mathcal D_w(B) + \mathcal D_w(\delta_x B) + \delta_w(B)$. Since $\Phi_e$ is unital and supported on $\{w, x\}$, $[\Phi_e, \mathcal D_w]$ annihilates $\mathcal D_x \mathcal D_w(B)$, sends $\mathcal D_w(\delta_x B)$ to $\delta_w \Phi_e(\mathcal D_w \delta_x B)$ (norm at most $c_d \|\delta_x B\|_\infty = c_d f_x$), and sends $\delta_w(B)$ to $-\mathcal D_w \Phi_e(\delta_w B)$ (norm at most $\|\delta_w B\|_\infty = f_w$). Because $e^{(t-s)\mathcal L}$ is a contraction in $\|\cdot\|_\infty$, Duhamel's formula yields $f_w(t) \le \delta_{wv} + \int_0^t \sum_x K_{wx} f_x(s)\,ds$. Positivity of $K$ and Grönwall's inequality give $f(t) \le e^{tK} e_v$. $\square$

**Verification.** On a 3-qubit chain $1\!-\!2\!-\!3$ with edge rate $R = 1$ at $t = 0.10$ ([`checks/xa-extensions.py`](../checks/xa-extensions.py), full $64 \times 64$ superoperator evolution): a nearest-neighbor swap gives $|C_{13}| = 0.00438 \le 0.00572$ (classical ceiling), a non-Clifford entangling nearest-neighbor jump plus heavy single-site noise (rates $5, 3, 4$) gives $0.00112 \le 0.01291$ (quantum ceiling), while a global commuting $1\!-\!3$ swap at the same edge rate $R = 1$ gives $0.09063$—**7.0× above the quantum nearest-neighbor ceiling** and **15.8× above the classical ceiling**.

## Scope and literature

[Jia](https://arxiv.org/abs/1605.03502) treats reversible embedding of a full stochastic matrix. Here the observed table is a compression and need not itself be stochastic. [Shahbeigi et al.](https://quantum-journal.org/papers/q-2024-07-10-1404/) and [Korzekwa and Lostaglio](https://doi.org/10.1103/PhysRevX.11.021019) study quantum realizability of stochastic dynamics in broader settings. [Huber and Marić](https://doi.org/10.1186/s40488-019-0091-5) give a related static Bernoulli correlation perspective. The cone hierarchy in §5 links to Berman–Shaked-Monderer (*Completely Positive Matrices*) and [Laurent and Piovesan](https://arxiv.org/abs/1312.6643) (the $\mathcal{CPSD}$ cone); the local-rate argument in §6 is a self-contained open-system analogue of [Poulin](https://arxiv.org/abs/1003.3675). Priority of this combination remains open.

Open targets next: (i) determine whether $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{CPSD}_8^{\mathrm{ds}} \subsetneq \mathcal{DNN}_8^{\mathrm{ds}}$ survives projection to $3 \times 3$ matrices $A = V^* \widetilde T V$, and (ii) close the remaining factor-of-two gap between the certified lower bound ($0.05205$) and the 8-state continuous-time upper bound ($0.10424$) for the $p = 2$ two-lag defect.
