# When does one dynamics fit several observations?

Research manuscript · Program X · 28 December 2026

A table may fit each probe or time separately. Can the same hidden system fit all the observations together? We begin with commuting probes, isolate a three-sign example, vary the number of simultaneous signs and end with the six-outcome example across delays.

## 1. When do commuting probes rule out a reversible model?


Research draft, 27 December 2026. The statements below concern real two-time correlations at equilibrium. They do not distinguish a quantum laboratory from every classical explanation. [Numerical checks](../checks/commuting.py) · [Output](../results/commuting.txt)

### Model and result

Use a finite tracial quantum system (or a finite classical probability space with faithful equilibrium weights), a continuous unital Markov semigroup self-adjoint for the equilibrium inner product, and commuting sign observables with **jointly uniform** distribution on the binary cube. Positivity and self-adjointness give stationarity. Normalize the sampling lag to 1. Write V for the isometry whose columns are the signs, T for the time-one evolution and $C_t=V^*T^tV$. Here T is strictly positive as a Hilbert-space operator. We know the sign algebra but permit arbitrarily many hidden degrees of freedom.

The first result describes the one-lag region for two signs. The second handles any number of signs when the first two observations force closure. The third gives a robust obstruction between those extremes.

#### 1. One lag with two signs

**Proposition.** The closure of the feasible one-lag tables is exactly the set of symmetric positive semidefinite matrices A satisfying $A_{ii}+|A_{12}|\le 1$ for both rows. Every positive definite member is attained on a finite classical probability space. Rational positive definite members are attained with uniform atoms and hence by a finite matrix model with normalized trace.

**Necessity.** Symmetry and positivity follow by compression. For either choice of sign, $|Z_1\pm Z_2|$ has normalized trace 1. Applying the positive evolution to the two order bounds by this absolute value, then testing against the positive and negative sign projections of the row observable, gives the row inequalities. This uses no commutation between input and evolved observables.

**Construction.** Use coordinates $Y=((Z_1+Z_2)/2,(Z_1-Z_2)/2)$ uniform on the four signed axes. In this basis the desired second moment of the conditional mean is $M=FAF^T$, where F has rows (1,1)/2 and (1,−1)/2. Write its entries as p,r,r,q in row order. The two conditions become $p+|r|\le1/2$ and $q+|r|\le1/2$. Indeed $p=(A_{11}+A_{22}+2A_{12})/4$, $r=(A_{11}-A_{22})/4$.

Split M as the sum of outer products of the columns of a lower Cholesky factor, omitting zero columns. If p vanishes only the second axis is needed. For each column v take both signs of $v/\|v\|_1$, each with probability $\|v\|_1^2/2$. Put leftover mass at zero. There is only one column with possibly nonzero coordinate product. Hence the total mass used is $p+q+2|r|\le1$. The random point (x,y) has second moment M, zero mean, and expected absolute coordinates $p+|r|,q+|r|$.

Choose a conditional axis-one probability a between |x| and 1−|y| with expectation 1/2. A constant convex interpolation of these endpoints works, even when they coincide almost surely. Assign the four conditional probabilities $(a+x,a-x,1-a+y,1-a-y)/2$. Their marginal is uniform and the conditional mean is (x,y). Let P denote conditional expectation given the random point. Returning to sign coordinates gives $V^*PV=A$.

To realize A at finite time when positive definite, first perform this construction for $(A-\alpha I)/(1-\alpha)$ with $0<\alpha<\lambda_{\min}(A)$, which preserves the inequalities. Run the conditional resampling generator $(-\log\alpha)(P-I)$. Its lag-one map is $\alpha I+(1-\alpha)P$. The construction allows a conserved hidden label. It asserts no mixing requirement. Rational data and rational α give rational probabilities since column normalization cancels the square roots. Split the resulting positive-mass atoms into equal subatoms and average within each label. On matrices one may pinch to the diagonal and then average there, a trace-preserving completely positive projection. Approximation by rational interior tables gives the same closure for uniform atoms.

#### 2. Arbitrarily many signs with zero defect

**Theorem.** For a symmetric positive definite p-by-p A, the pair $(C_1,C_2)=(A,A^2)$ is feasible if and only if $L=-\log A$ satisfies

$$
L_{ii}\ge\sum_{j\ne i}|L_{ij}| \quad\text{for every i}.
$$

A reversible chain on just the binary cube suffices. No latent variables can relax this test.

**Proof.** The defect is the Gram matrix of $(I-VV^*)TV$. Zero defect gives invariance, and spectral calculus gives $T^t V=V e^{-tL}$ at every positive time. The evolved signs are contractions in operator norm by unital positivity. The norm of a real linear combination of the original signs is its coefficient 1-norm because every sign pattern occurs. Therefore every row of $e^{-tL}$ has absolute sum at most one. Taking the right derivative at zero proves necessity.

Conversely, for each pair i,j exchange the two signs and multiply both by $-\operatorname{sign}(L_{ij})$ at rate $|L_{ij}|$, ignoring zero entries. Flip each individual sign at half its diagonal slack. These involutions preserve the uniform distribution and act on the signs with generator −L. They also define a tracial quantum model by conjugation with permutation unitaries. This proves sufficiency.

**Caution.** For three or more signs the unrestricted one-lag row argument used in §1 does not automatically follow from sign independence. Here exact invariance is what puts the evolved observable inside the sign span.

#### 3. A separation with an explicit error allowance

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

#### 4. Tightening the two-lag defect bound by a factor of 34

The perturbation estimate in §3 leaves a wide gap between its lower bound ($0.00185$) and the resampling upper bound ($0.21141$). Keeping block Hankel and Hausdorff $[0,1]$ constraints closes much of this gap and yields global linear certificates in $(C_1, C_2)$ verified in exact rational arithmetic.

**Half-lag certificate (highest noise tolerance).** Let $M = V^* T^{1/2} V$ and $K = V^* T^{3/2} V$. For any reversible semigroup (classical or quantum) on two commuting uniform signs, $M$ satisfies $M_{11} + M_{12} \le 1$, and the half-integer moment blocks satisfy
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

**Quarter-lag Hausdorff certificate (tightest point bound at $C_1 = A$).** Subdividing to $S_k = V^* T^{k/4} V$ ($k = 0,\dots,8$, with $S_0 = I_2$, $S_4 = C_1$, $S_8 = C_2$), operator monotonicity $0 \preceq T^{1/4} \preceq I$ gives four block Hankel PSD constraints:
$$
H_0 = (S_{i+j})_{0\le i,j\le 4} \succeq 0,\quad
H_1 = (S_{i+j+1})_{0\le i,j\le 3} \succeq 0,\quad
H_2 = (S_{i+j} - S_{i+j+1})_{0\le i,j\le 3} \succeq 0,\quad
H_3 = (S_{i+j+1} - S_{i+j+2})_{0\le i,j\le 3} \succeq 0,
$$
together with the active row-1 bound $\operatorname{tr}(E_1 S_3) \le 1$ at $t = 3/4$. Solving backward for the seven diagonal/subdiagonal $2\times 2$ blocks of $Y_0 \in \mathbb{S}^{10}_{++}$ eliminates $S_1, S_2, S_3, S_5, S_6, S_7$ identically and sets the coefficient of $S_8$ to $I_2$, so any triple $(Y_1, Y_2, Y_3 \in \mathbb{S}^8_{++})$ with $Y_0 \succ 0$ and $\lambda_3 > 0$ yields a global linear inequality $\operatorname{tr}(C_2) - \operatorname{tr}(L_q C_1) \ge c_q$.

**Certified bounds.** The script [`checks/xa-extensions.py`](../checks/xa-extensions.py) checks both certificates via exact `Fraction` Sylvester leading principal minors (all strictly positive) and exact rational cancellation of all intermediate lags:
* **Half-lag certificate (larger certified noise radius):** $L_{\mathrm{cert}} = \bigl(\begin{smallmatrix} 2.3579 & 1.0060 \\ 1.0060 & 0.1349 \end{smallmatrix}\bigr)$, $c_{\mathrm{cert}} = -1.5143$, giving $\operatorname{tr}(C_2 - A^2) \ge 65061/1250000 = 0.0520488$ (**28.1×** §3). Since $\|L_{\mathrm{cert}}\|_1 < 3$ (certified via $\operatorname{disc}(L_{\mathrm{cert}}) < 9$), any simultaneous operator-norm perturbation $\|C_1 - A\|_{\mathrm{op}}, \|C_2 - A^2\|_{\mathrm{op}} \le \epsilon$ changes the left side by at most $5\epsilon$, excluding commuting models for every $\epsilon < 0.01041$ (**26×** §3).
* **Quarter-lag Hausdorff certificate (stronger point bound):** $L_q = \bigl(\begin{smallmatrix} 3.89085 & 1.7841 \\ 1.7841 & 0.1032 \end{smallmatrix}\bigr)$, $c_q = -3.02865$ (`den = 20000`, $\lambda_3 = 2.98315$), giving $\operatorname{tr}(C_2 - A^2) \ge 1571887/25000000 = 0.06287548$ (**33.9×** §3; the unrounded SDP value is $0.06404$). Here $\|L_q\|_1 = 5.20369 < 5.21$ (certified rationally via $\operatorname{disc}(L_q) < 5.21^2$), giving $\epsilon < 0.008721$; the tighter point bound trades a larger dual matrix norm against the half-lag noise radius.
* **Upper bound at the exact first lag.** The 16-state chain is a near match, not by itself a feasible upper bound. For its finite decimal rates, the script also computes the degree-400 exponential Taylor polynomial in rational arithmetic. The generator is negative semidefinite with $\|2Q\|\le100$ by the absolute row sums. The scalar Lagrange remainder on the negative real axis gives operator error at most $100^{401}/401!<10^{-30}$ at either lag. The verified first-lag Frobenius error is below $6\times10^{-8}$ and the second trace relative to $A^2$ is below .101107.

  Write F for that chain's first matrix and take $a=1/50000$. Mix the chain with weight $1-a$ and a correction model of weight a whose first matrix is $B=A+(1-a)(A-F)/a$. Then $\|B-A\|_F<.003$, less than the smallest eigenvalue .1024. The row sums of absolute values change by less than $.003\sqrt2<.0048$, the smallest row slack. Section 1 realizes B classically. The mixture matches A exactly. Its defect trace is below $.101107+2a=.101147$ since each lag-two trace lies in [0,2]. This proves the upper bound for arbitrary classical equilibrium weights. It does not claim that the corrected chain has only 16 states.



#### 5. General $p$ commuting signs: cone hierarchy and exact $p = 3$ separations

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
   *Sharpness and separation.* Equality $15/4$ is attained in $\mathcal{CP}_8^{\mathrm{ds}}$ by conditioning on the six singletons in $S_1$ plus the uniform pair on $S_3$, giving $A_{\mathrm{cp}} = \bigl(\begin{smallmatrix} 3/4 & 1/4 & 1/4 \\ 1/4 & 3/4 & -1/4 \\ 1/4 & -1/4 & 3/4 \end{smallmatrix}\bigr)$ (for $\epsilon = (1,-1,-1)$). Meanwhile, $\widetilde T_{\mathrm{ds}} = \frac13 I + \frac23 P_*$ (where $P_*$ fixes $S_1$ and swaps $\epsilon \leftrightarrow -\epsilon$) realizes $A_{\mathrm{frust}} = \frac13 \bigl(\begin{smallmatrix} 2 & 1 & 1 \\ 1 & 2 & -1 \\ 1 & -1 & 2 \end{smallmatrix}\bigr)$, which satisfies $0 \preceq A_{\mathrm{frust}} \preceq I$ and every linear $\mathrm{DS}_8$ inequality yet gives $\operatorname{tr}(W_\epsilon A_{\mathrm{frust}}) = 4 > 15/4$.

##### 5.1. Exact rational $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{CPSD}_8^{\mathrm{ds}} \subsetneq \mathcal{DNN}_8^{\mathrm{ds}}$ separations and the 3-sign boundary

We pair the three antipodal pairs $\{+x_k, -x_k\}$ ($x_1, x_2, x_3, x_4$ with $x_1 x_2 x_3 = +1$) so an antipodally symmetric matrix has the block form $\widetilde T = \bigl(\begin{smallmatrix} P & Q \\ Q & P \end{smallmatrix}\bigr)$. Setting $S = P+Q$ and $D = P-Q$, membership $\widetilde T \in \mathcal{DNN}_8^{\mathrm{ds}}$ is equivalent to $S \in \mathcal{DNN}_4^{\mathrm{ds}}$, $D \succeq 0$, and $S \ge |D|$ entrywise. The $4\times 4$ orthogonal matrix $H_4 = [U_{\mathrm{rows}}, \frac12\mathbf 1_4]$ maps $D$ bijectively to the correlation matrix $A_4 = H_4^T D H_4$ of the four commuting signs $\{Z_1, Z_2, Z_3, Z_1 Z_2 Z_3\}$, while its top-left $3\times 3$ block is $A_3 = U_{\mathrm{rows}}^T D U_{\mathrm{rows}}$.

To certify copositivity of a rational symmetric $n \times n$ matrix $Q$ with zero floating-point loopholes, we use the exact inductive face criterion: $Q$ is copositive iff $Q_{ii} \ge 0$ for all $i$, and for every subset $S \subseteq \{1,\dots,n\}$ ($|S|\ge 2$) with $\det(Q_{S,S}) \ne 0$, the exact rational solution $y = Q_{S,S}^{-1}\mathbf 1_S$ does **not** have $y_i < 0$ for all $i \in S$. Indeed, if $Q$ failed copositivity on a minimum-cardinality face $S$ attaining $q^{*T} Q q^* = \lambda < 0$ with $q^* > 0$, KKT gives $Q_{S,S} q^* = \lambda\mathbf 1_S$; any nonzero null vector $w$ of $Q_{S,S}$ satisfies $\mathbf 1_S^T w = \lambda^{-1} q^{*T} Q_{S,S} w = 0$, letting $q^* + tw$ reach $\partial\Delta_S$ at value $\lambda < 0$, contradicting minimality.

**Empirical status on 3 signs $\{Z_1, Z_2, Z_3\}$ alone.** Across 30+ random and structured indefinite $3\times 3$ directions $W$ (covering both $(+,+,-)$ and $(+,-,-)$ signatures), primal $\mathcal{DNN}_8^{\mathrm{ds}}$ optimization matched the exact 255-face $\mathcal{CP}_8^{\mathrm{ds}}$ optimum to within $2.5\times 10^{-5}$. This suggests that $\mathcal{CP}_8^{\mathrm{ds}}$ and $\mathcal{DNN}_8^{\mathrm{ds}}$ may collapse upon projection to $\{Z_1, Z_2, Z_3\}$ alone (left open for an analytic proof).

**Theorem (Exact 4-sign separation $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{DNN}_8^{\mathrm{ds}}$ on $\{Z_1, Z_2, Z_3, Z_1 Z_2 Z_3\}$).** Take $a = \frac{5}{16}$, $b = \frac{1}{8}$, $c = \frac{1}{18}$, and define
$$
S_{\mathrm{rat}} = \begin{pmatrix} 3/8 & 0 & 5/16 & 5/16 \\ 0 & 3/4 & 1/8 & 1/8 \\ 5/16 & 1/8 & 9/16 & 0 \\ 5/16 & 1/8 & 0 & 9/16 \end{pmatrix},\qquad
D_{\mathrm{rat}} = \begin{pmatrix} 3/8 & 0 & -5/16 & 5/16 \\ 0 & 1/18 & -1/8 & -1/8 \\ -5/16 & -1/8 & 9/16 & 0 \\ 5/16 & -1/8 & 0 & 9/16 \end{pmatrix},\qquad
B_1 = \begin{pmatrix} 1 & 0 & -2 & 2 \\ 0 & -1 & -1 & -1 \\ -2 & -1 & 1 & 0 \\ 2 & -1 & 0 & 1 \end{pmatrix}.
$$
Then $T_{\mathrm{rat}} = \frac12\bigl(\begin{smallmatrix} S_{\mathrm{rat}}+D_{\mathrm{rat}} & S_{\mathrm{rat}}-D_{\mathrm{rat}} \\ S_{\mathrm{rat}}-D_{\mathrm{rat}} & S_{\mathrm{rat}}+D_{\mathrm{rat}} \end{smallmatrix}\bigr) \in \mathcal{DNN}_8^{\mathrm{ds}}$ (its $8\times 8$ support graph contains the triangle-free 5-cycle $(+1, -3, +2, -2, +4)$, a Horn double cover), and its correlation matrix $A_4 = H_4^T D_{\mathrm{rat}} H_4$ satisfies $\operatorname{tr}(W_4 A_4) = \operatorname{tr}(B_1 D_{\mathrm{rat}}) = \frac{40}{9}$ (with $W_4 = H_4^T B_1 H_4$), whereas **every** classical $\widetilde T \in \mathcal{CP}_8^{\mathrm{ds}}$ satisfies $\operatorname{tr}(W_4 A_4) \le \frac{13}{3} = \frac{39}{9}$—an exact rational gap of $+\frac{1}{9}$.

*Proof.* All 15 principal minors of $S_{\mathrm{rat}}$ and all 15 principal minors of $D_{\mathrm{rat}}$ are nonnegative in exact `Fraction` arithmetic, $S_{\mathrm{rat}}\mathbf 1 = \mathbf 1$, and $S_{\mathrm{rat}} \ge |D_{\mathrm{rat}}|$ entrywise. For $\alpha_4 = (\frac{68}{9}, 0, \frac{44}{9}, \frac{44}{9})$, putting $A_0 = \frac12(\alpha_4\mathbf 1^T + \mathbf 1\alpha_4^T)$, the $8\times 8$ matrix $Q_8 = \bigl(\begin{smallmatrix} A_0 - 4B_1 & A_0 + 4B_1 \\ A_0 + 4B_1 & A_0 - 4B_1 \end{smallmatrix}\bigr)$ is certified copositive on all $2^8 - 1 = 255$ faces in [`checks/xa-extensions.py`](../checks/xa-extensions.py). Pairing against any classical mixture $\sum_k p_k q_k = \frac18\mathbf 1_8$ gives $\operatorname{tr}(B_1 D) \le \frac14\sum_i \alpha_{4,i} = \frac{13}{3}$. $\square$

**Why the rational example is outside CPSD as well.** Its off-diagonal support is triangle-free. Ignoring signs the edges connect {1,2} to {3,4}, with one extra edge between the two copies of 2, whose neighbors are disjoint. On such a graph a PSD Gram factorization $T_{ij}=\operatorname{tr}(X_i X_j)$ with positive semidefinite factors would give an ordinary completely positive matrix. Indeed let $P_i$ project onto the range of $X_i$. Nonadjacent vertices have orthogonal ranges, so the neighbors of i have mutually orthogonal ranges. Assign diagonal budget $b_{ij}=\operatorname{tr}(P_j X_i^2)$ to edge ij at i. Its sum is at most $T_{ii}$. Cauchy–Schwarz on $X_i P_j$ and $P_i X_j$ gives $T_{ij}^2\le b_{ij}b_{ji}$. Thus each edge block with these diagonals and the given off-diagonal is a nonnegative PSD two-by-two matrix and has a nonnegative Gram factorization. Adding the leftover diagonal proves complete positivity, contradicting the witness above. This argument uses the full vertex matrix, not merely its projection onto four signs.

**Theorem (Exact single-qubit separation $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{CPSD}_8^{\mathrm{ds}}$ on the full 3-bit algebra $\mathcal{A}_3$).** Embed the five-vertex single-qubit pentagon POVM $M_k = \frac15(I_2 + \cos\frac{2\pi k}{5} X + \sin\frac{2\pi k}{5} Z)$ ($k = 0,\dots,4$) on five cube vertices and the identity on the remaining three, realized by the self-adjoint unital trace-preserving completely positive map $\Phi = \Psi \circ \Psi^*$ on $\mathcal{A}_3 \otimes M_2(\mathbb C)$ with $\Psi_k(X) = \langle v_k|X|v_k\rangle I_2$ on the five vertices (and identity on the other three). Its pinched matrix $T_{\mathrm{pent}} = G_5 \oplus I_3 \in \mathcal{CPSD}_8^{\mathrm{ds}}$ has $(G_5)_{jk} = \frac15(1 + \cos\frac{2\pi(j-k)}{5}) = \frac25\cos^2(\frac{\pi(j-k)}{5})$. For the Horn matrix $H_5$ ($1$ on the diagonal and non-edges of $C_5$, $-1$ on edges of $C_5$):
* `xa-extensions.py` verifies exact copositivity of $H_5$ on all $2^5 - 1 = 31$ faces of $\Delta_5$, so $\operatorname{Tr}(H_5 \widetilde T|_{5\times 5}) \ge 0$ for every classical $\widetilde T \in \mathcal{CP}_8^{\mathrm{ds}}$ (and every convex mixture of classical models on all 7 Walsh signs);
* $\operatorname{Tr}(H_5 G_5) = 2 - \sqrt{5} \approx -0.236068 < 0$.

**Honest continuous-time embeddability boundary.** The map $\Phi = \Psi \circ \Psi^*$ is a discrete-time self-adjoint PSD quantum channel ($T_{\mathrm{pent}} = \Phi$), **not** yet proven to be $e^{t\mathcal L}$ for a continuous-time Lindbladian:
* Single-block POVMs ($d = 2, 3$) tested on the 4-sign witness $B_1$ showed zero quantum excess over $\frac{13}{3}$.
* For commuting dephasing generators diagonal in the five-point Fourier basis, the Horn trace stays above 1/200. The earlier 0.152535 bound was false. Consecutive edge lengths need not agree. For example take diagonal eigenvalues $(0,0,R,R,2R)$ and let R grow. Two adjacent similarities tend to one, the other three and all next-neighbor similarities tend to zero. The trace tends to $1-4(\sqrt5-1)/5$, about .01115.

**Corrected certificate.** In Fourier coordinates let $a_i=\sqrt{t/2}\,v_i$ collect the real diagonal entries of the commuting Hamiltonians times the indicated scale. Put $x_i=\exp(-\|a_i-a_{i+1}\|^2)$ and define $y_i$ with i+2 instead, cyclically. The dephasing map multiplies Fourier matrix units by the corresponding Gaussian similarities. Expanding the original site projections, the pinched matrix is circulant with Fourier eigenvalues 1, the average of x twice and the average of y twice. The Horn matrix has matching eigenvalues $1,1-\sqrt5,1+\sqrt5$ with multiplicities 1,2,2. Hence
$$
 \operatorname{Tr}(H_5 T)=1-\frac{2(\sqrt5-1)}5
 \left(\sum_i x_i-\frac{3+\sqrt5}2\sum_i y_i\right).
$$
For either ordering u,v of consecutive similarities, weighted Cauchy–Schwarz on the sum of the two displacement vectors gives $y_i\ge u^{1+1/r}v^{1+r}$ for any positive r. Bin [0,1] into 256 equal intervals including 1 in the last. For a directed pair of bins use the first upper endpoint minus 2.618 times a lower bound for y. Use both lower endpoints, smaller first, maximizing the bound over powers of two from 1 to 64. The script rounds roots downward by integer square roots with scale $2^{24}$. Since $2.618<(3+\sqrt5)/2$, these edge weights overestimate the expression in parentheses. Two max-plus squarings give the maximum four-step weight between each pair of bins. Adding the closing edge and maximizing gives $515/256$. Since $\sqrt5<2.2361$, the claimed positive bound follows. This is a restricted dephasing result only.

The [trine construction](trine.md) now gives a continuous-time separation using a register reset and a commuting readout. The [pentagon construction](pentagon.md) settles the five-outcome question and proves minimality for a single lag.

The estimate below is background on locality. For Frobenius light cones and their dependence on the interaction model see [Chen and Lucas](https://arxiv.org/abs/2105.09960). We include the short argument to fix the normalization. It plays no role in proving a gap between attainable sets.

#### 6. Universal $L^2(\tau)$ local-rate locality bound on interaction graphs (Q1)

Fix a finite interaction graph $G = (V, E)$ with a $d$-level quantum system (or classical bit, $d \ge 2$) at each site $v \in V$. Consider a unital, trace-preserving Heisenberg Lindbladian
$$
\mathcal L = \sum_{v \in V} \mathcal L_v + \sum_{e \in E} \mathcal L_e, \qquad \mathcal L_e = i[H_e, \cdot] + R_e(\Phi_e - I),
$$
where each $\mathcal L_v$ is an arbitrary unital trace-preserving generator supported on site $v$ (with no rate cap; self-adjointness is **not** required), each $H_e$ is Hermitian supported on $e$, and each edge jump has rate $R_e \ge 0$ and unital trace-preserving CP map $\Phi_e$ supported on the two endpoints of $e$.

**Theorem (Universal $L^2(\tau)$ local-rate correlation bound).** Let $Z_u, Z_v$ be single-site traceless observables with $\|Z_u\|_2, \|Z_v\|_2 \le 1$ (where $\|B\|_2 = \sqrt{\tau(B^* B)}$). Define the $|V| \times |V|$ **zero-diagonal** nonnegative matrix $A$ by $A_{wx} = R_{wx} + 2\|H_{wx}\|_{\mathrm{op}}$ for $\{w, x\} \in E$ and $A_{ww} = 0$ (and $0$ for non-edges). Then for all $t \ge 0$,
$$
\bigl|\tau\bigl(Z_u e^{t\mathcal L}(Z_v)\bigr)\bigr| \le \bigl(e^{t A}\bigr)_{uv}.
$$
In particular, the constant $c = 1$ is **universal across all local dimensions $d \ge 2$** (both classical and quantum), completely independent of system size $|V|$ and single-site dissipation rates, and starts at order $t^{\operatorname{dist}_G(u, v)}$.

**Proof.** Let $\mathcal D_w(B) = \tau_w(B) \otimes I_w$ and $\delta_w = I - \mathcal D_w$. Because $\mathcal D_w$ and $\delta_w$ are orthogonal projections in $L^2(\tau)$, $\|\delta_w\|_{2\to 2} = 1$. For $B(t) = e^{t\mathcal L}(Z_v)$, put $g_w(t) = \|\delta_w B(t)\|_2$; then $g_w(0) \le \delta_{wv}$ and $|\tau(Z_u B(t))| = |\tau(Z_u \delta_u B(t))| \le g_u(t)$ by Cauchy–Schwarz since $\tau(Z_u \mathcal D_u B) = 0$.

Every $\mathcal L_x$ ($x \in V$, including $x = w$ because $\mathcal L_w \mathcal D_w = \mathcal D_w \mathcal L_w = 0$) and every $\mathcal L_e$ with $w \notin e$ commutes with $\delta_w$ and is $L^2$-dissipative ($\operatorname{Re}\langle Y, \mathcal L_x(Y)\rangle_2 \le 0$ by Kadison–Schwarz for unital TP CP semigroups). For an edge $e = \{w, x\} \ni w$, decompose $B = \mathcal D_x \mathcal D_w B + \mathcal D_w \delta_x B + \delta_w B$. Because $\mathcal L_e$ is unital and supported on $\{w, x\}$, we have $\mathcal L_e(\mathcal D_x \mathcal D_w B) = 0$; by dissipativity, $\operatorname{Re}\langle \delta_w B, \mathcal L_e(\delta_w B)\rangle_2 \le 0$; and by orthogonality $\delta_w B \perp \mathcal D_w \delta_x B$, the $-I$ term in $R_e(\Phi_e - I)$ drops out. Applying Cauchy–Schwarz with $\|\Phi_e\|_{2\to 2} \le 1$, $\|[H_e, Y]\|_2 \le 2\|H_e\|_{\mathrm{op}}\|Y\|_2$, and $\|\mathcal D_w \delta_x B\|_2 \le g_x$ gives
$$
\frac12 \frac{d}{dt} g_w^2 = \operatorname{Re}\langle \delta_w B, \delta_w \mathcal L(B)\rangle_2 \le \sum_{e=\{w,x\}\in E} (R_e + 2\|H_e\|_{\mathrm{op}})\, g_w g_x.
$$
Setting $g_{w,\varepsilon} = \sqrt{g_w^2 + \varepsilon^2}$ ($\varepsilon > 0$) yields $g_\varepsilon' \le A g_\varepsilon$ pointwise, so $g_\varepsilon(t) \le e^{tA} g_\varepsilon(0)$ by quasimonotone comparison; letting $\varepsilon \downarrow 0$ finishes the proof. $\square$

*Remark (tighter nonlinear jump bound).* When $H_e = 0$, orthogonality $\delta_w B \perp \mathcal D_w \delta_x B$ yields $\|\delta_w B + \mathcal D_w \delta_x B\|_2^2 \le g_w^2 + g_x^2$, giving $\frac{d}{dt} g_w \le \sum_{e=\{w,x\}} R_e(\sqrt{g_w^2 + g_x^2} - g_w)$.

**Resolution of the $c_2 = 3/2$ question and verification.** The earlier $L^\infty$-based factor $c_d = 2(1 - d^{-2})$ ($c_2 = 3/2$ for qubits) and diagonal term $+\sum_{e\ni w} R_e$ were purely proof artifacts: **no** local two-qubit jump generator can exceed $c = 1$ (and $e^{tA}$ matches the leading-order $t^2/2$ asymptotics of nearest-neighbor swap on a 3-site chain). On a 3-qubit chain $1\!-\!2\!-\!3$ with edge rate $R = 1$ at $t = 0.10$ ([`checks/xa-extensions.py`](../checks/xa-extensions.py), full $64 \times 64$ superoperator evolution): the universal $L^2$ ceiling drops **$2.58\times$** from $0.012907$ to $0.005008$ (tighter than the earlier classical bound $0.005724$), bounding both nearest-neighbor swap ($0.004384$) and non-Clifford entangling nearest-neighbor jumps plus heavy single-site noise ($0.001119$), while a global commuting $1\!-\!3$ swap gives $0.090635$—**18.1× above the universal nearest-neighbor ceiling**. A combined coherent Hamiltonian plus dissipative nearest-neighbor test ($R_e = 0.5$, $2\|H_e\|_{\mathrm{op}} = 0.707$) gives $0.000300 \le 0.007303$.

### Scope and literature

[Jia](https://arxiv.org/abs/1605.03502) treats reversible embedding of a full stochastic matrix. Here the observed table is a compression and need not itself be stochastic. [Shahbeigi et al.](https://quantum-journal.org/papers/q-2024-07-10-1404/) and [Korzekwa and Lostaglio](https://doi.org/10.1103/PhysRevX.11.021019) study quantum realizability of stochastic dynamics in broader settings. [Huber and Marić](https://doi.org/10.1186/s40488-019-0091-5) give a related static Bernoulli correlation perspective. The cone hierarchy in §5 links to Berman–Shaked-Monderer (*Completely Positive Matrices*) and [Laurent and Piovesan](https://arxiv.org/abs/1312.6643) (the $\mathcal{CPSD}$ cone); the local-rate argument in §6 is a self-contained open-system analogue of [Poulin](https://arxiv.org/abs/1003.3675). Priority of this combination remains open.

Open targets next: (i) prove or refute collapse of $\mathcal{CP}_8^{\mathrm{ds}}$ and $\mathcal{DNN}_8^{\mathrm{ds}}$ upon projection to the 3-sign matrix $\{Z_1, Z_2, Z_3\}$ alone, (ii) improve the finite-shot cost of [the trine test](trine.md), and (iii) close the remaining $1.61\times$ gap between the certified quarter-lag Hausdorff lower bound ($0.06288$) and the corrected mixture upper bound ($0.101147$) for the $p = 2$ two-lag defect.


## 2. Three independent signs at one lag — exact symmetric slice


Assume three jointly uniform commuting binary signs. Work with the closed set of one-lag tables A and allow arbitrary hidden dimensions. Suppose A is permutation invariant, possibly after changing the signs of some probes. Write λ for the eigenvalue on the all-ones direction and μ for the repeated eigenvalue on contrasts after making those changes.

**Theorem.** The classical reversible closure, tracial quantum reversible closure and doubly nonnegative doubly stochastic relaxation coincide on this slice. The region is
$$
 0\le\mu\le1,\qquad
 \frac{(4\mu-3)_+^2}{4\mu}\le\lambda\le1
$$
with lower endpoint zero at μ = 0. In particular a one-lag separation using these three signs alone would have to break this symmetry.

### Necessity

Average the eight-state relaxation over permutations and global sign reversal. Pair each vertex with its negative, choosing positive representatives +++ and the three vertices with exactly one minus. In the normalized even and odd pair bases the transition matrix splits into blocks S and D. Both are PSD, S is stochastic and $S\ge |D|$ entrywise. By symmetry write
$$
 D=\begin{pmatrix}x&y\mathbf1^T\\y\mathbf1& (z-w)I_3+wJ_3\end{pmatrix},
 \qquad b=z+2w,\qquad t=|y|.
$$
The sign columns in the odd basis are the four representative rows divided by two. Thus $\mu=z-w$, $4\lambda=3x+6y+b$. Positivity gives $xb\ge3t^2$. A low row of S gives $1\ge t+z+2|w|$, hence $t\le1-\mu$ and $b\ge4\mu-3+3t$. Also both eigenvalues lie in [0,1] by contraction.

For $\mu>3/4$ put $a=4\mu-3>0$. Then
$$
 4\lambda\ge b-6t+9t^2/b\ge a^2/(a+3t)\ge a^2/\mu .
$$
The middle inequality uses monotonicity in b for $b\ge3t$. No assumptions on the sign of w or y are needed.

### Sufficiency

Construct classical conditional laws on the cube. Each produces the nonnegative Gram matrix of an equilibrium resampling limit as in [X.A](commuting.md). Denote the high vertex by H and the three low representatives by $L_i$.

* For $3/4\le\mu\le1$, give each law $\mu\delta_{L_i}+(1-\mu)\delta_{-H}$ and its reflection weight $1/(8\mu)$. Spend the leftover probability on the symmetric pair of high vertices, putting equal conditional mass on each. The marginal is uniform. The contrast directions receive eigenvalue μ. The normalized sum has conditional mean $(4\mu-3)/\sqrt3$ on each unreflected low law and zero on the leftover law. This yields the claimed lower curve.
* For smaller μ mix the endpoint at 3/4 with the uniform conditional law to obtain λ = 0.
* To obtain λ = 1 with μ = 0 condition on the sum of the signs. Mix with singleton conditioning to vary μ up to one. Mix vertically to fill the region.

The argument determines the closure. It does not establish finite-time attainment of every boundary point. Averaging a nonsymmetric table destroys information, so this theorem does not settle the general three-sign question.

### Noise and design

The lower curve has derivative $4-9/(4\mu^2)$ above 3/4 and zero below, hence is 7/4-Lipschitz. A downward violation exceeding $11\eta/4$ excludes every table within operator error η after averaging. Because all three model classes satisfy the same inequality, this is a consistency check, not a quantum witness. A search for a strict advantage should explicitly penalize proximity to the permutation-invariant slice.


## 3. A strict hierarchy for reversible binary observations


Working proof, 27 December 2026. [Exact checks](../checks/arity.py) · [Results](../results/arity.txt). This concerns the number of simultaneously specified observables in a table of **two-time** correlations. No high-order temporal moment is assumed. Priority has not been established.

**Main result.** For every k ≥ 3 there is a single time-indexed table whose every proper principal subtable comes from reversible classical dynamics at all times. The full table fails already at times 1 and 2, although each of those two full matrices can be realized separately. Even tracial reversible quantum dynamics cannot fit the pair with jointly uniform commuting signs. Anticommuting signs can. For three signs the conflict survives simultaneous operator errors of .012 per matrix.

### Which data must be fitted together?

A single model must give the same table for every specified lag. For a column of commuting signs with a uniform joint law, the projection for vertex $x$ is the product of $(I+x_i Z_i)/2$. Pairing those projections at time $t$ yields a nonnegative symmetric probability table with equal marginals. Compressing by the sign columns recovers $C_t$. Positivity follows because the trace of a product of positive operators is nonnegative. A separate choice of probability table at each time discards the common semigroup restriction. This is why one-lag fits do not settle the question.

The hierarchy here excludes both classical and commuting tracial quantum fits. Its positive construction permits anticommutation. The [three-sign symmetric slice](three-sign.md) instead proves equality of closures in a restricted one-lag problem. Only the [pentagon](pentagon.md) and [trine](trine.md) constructions in this comparison supply quantum witnesses with a single commuting readout.

### 1. The hidden conserved part

Use the [model of X.A](commuting.md). Write $C_t=V^*T^tV$, where V sends the coordinate vectors to the jointly uniform commuting signs, and T is the time-one map. Scalar products use equilibrium weights or normalized trace. The generator is finite and self-adjoint, so $0<T\le I$ as a Hilbert-space operator. No irreducibility is assumed initially.

Let $P_x$ denote the joint sign projections for cube vertices x. The numbers $J(x,y)=\langle P_x,TP_y\rangle$ are nonnegative by positivity of the map and trace, symmetric by reversibility and have uniform marginals. Even if the evolved projections cease to commute with the originals, for real functions of the original signs one has

$$
\langle g,(I-T)h\rangle=\tfrac12\sum_{x,y}J(x,y)(g(x)-g(y))(h(x)-h(y)).
$$

This identity is a one-step coupling. No classical trajectory for the quantum process is being assumed.

**General reduction.** Put $U=\operatorname{ran}(I-C_1)$. Every pair with positive J has $x-y\in U$, by applying the identity to all linear functions with coefficients perpendicular to U. Every function constant on the intersections of the cube with cosets of U is therefore fixed by T, since $I-T$ is positive semidefinite. Spectral calculus fixes it at every time. Thus for any observed linear combination w, subtracting its average on each such intersection leaves the only part that can decay. In particular the squared norm of that remainder bounds the total loss of correlation for all times. This bound is attained in the infinite-time limit by classical resampling within each intersection.

### 2. Exact rank-one theorem, allowing hidden leakage

Suppose $I-C_1$ has rank one. At least one nontrivial edge has positive coupling, so the range is spanned by a vector v with entries in {−1,0,1}. Let k count its nonzero entries, $f=2^{1-k}$ and $\rho=kf$. Then the complete table at positive times must have the form

$$
 C_t=I-f(1-m_t)vv^T,\qquad
 m_t=\sum_a p_a s_a^t,\quad p_a\ge0,\quad \sum p_a=1,\quad 0<s_a\le1 .
$$

The sum is finite. Conversely every such table is realized by a finite reversible classical system with arbitrary equilibrium weights. The all-constant table has rank zero. For finitely many observed lags the criterion means existence of such an interpolation.

**Proof.** Negate selected signs so the active v entries are all positive. With spectator signs held fixed, the only different cube points whose difference is parallel to v are the all-plus and all-minus active configurations. Their combined probability is f. Set $u=v/\sqrt k$, $w=Vu$. Write $w=g+h$ where g is w on those configurations and zero elsewhere. Its squared norm is ρ. The remainder h is constant on each fiber and is fixed. The same is true of all linear combinations transverse to u. The spectral measure of g divided by ρ gives the stated formula, since $g\perp h$ and T is self-adjoint.

Conversely choose a hidden static label a of law p independent of the cube. At each label and spectator setting exchange the two aligned endpoints at symmetric jump rate $-\log(s_a)/2$, leaving everything else fixed. The antisymmetric endpoint mode decays as $s_a^t$. This realizes the formula. Rational label probabilities can be implemented with uniform copies.

**Normalized trace with arbitrary real weights.** On the aligned pair tensored with a maximally mixed ancilla, the endpoint sign has two equal multiplicities. The observable $\sum_a\sqrt{p_a}\Gamma_a$ for sufficiently many anticommuting Pauli strings is also a balanced Hermitian involution. Unitarily identify them and use the [jump construction in Program X](program.md) to decay each string by its prescribed factor. Extend each jump unitary by the identity on the complementary subspace and repeat identically for each spectator configuration. All original observed signs remain commuting. This gives the same autocorrelation and a finite tracial realization without rationality restrictions.

**Two-lag decision rule.** Write $C_j=I-c_j vv^T$ with $0<c_1<f$. The exact range is

$$
 c_1<c_2\le 2c_1-c_1^2/f .
$$

Indeed $m_1^2\le m_2<m_1$. Conversely use a distribution supported at 1 and $(m_1-m_2)/(1-m_1)$ with weights chosen to give mean $m_1$. The minimum defect trace at this first lag is therefore

$$
 \min\operatorname{tr}(C_2-C_1^2)=k c_1^2(1/f-k).
$$

It is attained by a single exchange rate. For k ≥ 3 the minimum is strictly positive. Thus even a memoryless reversible system **must** leak out of this probe space. This solves a nonzero-defect case, not the arbitrary-rank problem from X.A.

### 3. Arbitrarily many simultaneous probes can be necessary

Fix k ≥ 3, take v all ones and set $b=5f/4$ and $s=3/5$. Consider

$$
 C_t=I-b(1-s^t)vv^T.
$$

1. **Every proper subset works at every time.** For j < k signs the moving fraction $f_j=2^{1-j}$ is at least 2f. Mix the binary exchange model with a frozen model using moving weight $b/f_j$. This matches all times with one common model for that subset. The models for different subsets need not glue together.
2. **Each full lag works separately.** At times 1 and 2 the coefficients are $f/2$ and $4f/5$, both below f. Choose a single exchange rate separately for each experiment. This does not claim all later full matrices are individually feasible.
3. **The pair fails.** At $c_1=f/2$ the upper endpoint is $3f/4$, strictly below $4f/5$. Ordinary matrix moment positivity misses this. The changing eigenvalue is $1-kb+kb s^t$ with $0<kb<1$. The defect in that direction is $kb(1-kb)(1-s)^2>0$.
4. **An anticommuting realization exists.** Embed the transverse subspace in frozen modes. Send the unit changing direction to a mixture of two orthogonal modes with amplitudes $\sqrt{1-kb}$ and $\sqrt{kb}$ and decay factors 1 and s. Apply the Clifford construction to this isometry.

Here jointly uniform signs are part of the hypothesis. The result does not exclude arbitrary commuting observables with unknown higher equal-time associations. It is not a test of entanglement or a claim of computational quantum advantage.

### 4. A robust test without exact conservation

Let $u$ be the normalized all-ones vector, $Q=I-uu^T$, $d=u^T(I-C_1)u$, $e=u^T(I-C_2)u$ and $\epsilon=\operatorname{tr}(Q(I-C_1))$. Define g,h as before, with no rank assumption. Let L be the maximum of zero and

$$
 \frac{(w(x)-w(y))(h(x)-h(y))}{\|Q(x-y)\|^2}
$$

over cube pairs with nonzero denominator. On pairs with zero denominator the numerator vanishes. The coupling identity gives $\langle h,(I-T)w\rangle\le L\epsilon$. Hence $d\le \sqrt{\rho(2d-e)}+L\epsilon$ by Cauchy–Schwarz. The tangent bound $\sqrt{\rho z}\le z+\rho/4$ gives the linear certificate

$$
 e-d-L\epsilon\le\rho/4.
$$

For three signs L = 1/2 by enumerating the 64 ordered pairs. For example flipping one bit between opposite non-extreme levels achieves equality in the ratio. The target has $d=3/8$, $e=3/5$, $\epsilon=0$. Its violation is 3/80. Each matrix moving by at most η in operator norm changes the left side by at most $3\eta$, so η = .012 is insufficient to repair it. This is a deterministic error budget, not a shot estimate.

**Mixing extension.** For every fixed k the violation is $kf/20>0$ and L is finite. Multiplying every nonzero-time table by $e^{-\delta t}$ for sufficiently small positive δ preserves the strict violation by continuity. Add global resampling to each classical realization, or tracial depolarization to the quantum realization. These commute with the original dynamics and act as the indicated factor on centered probes. This makes each realization mixing, including each separately fitted full lag. The hierarchy therefore survives loss of the exact conservation laws used to discover it. Its margin decreases exponentially with k.

### 5. Higher rank when all fibers are singletons or pairs

**Extension.** Suppose there are p signs and every fiber of the cube parallel to U in §1 contains at most two points. Write $v_F=(x-y)/2$ for a two-point fiber F with endpoints x,y. The exact table criterion is

$$
 C_t=I-2^{1-p}\sum_{F}(1-m_{F,t})v_F v_F^T,
$$

where each scalar sequence independently has the finite spectral representation in §2. Necessity applies to classical systems and to completely positive tracial dynamics. Sufficiency holds by implementing the exchange constructions independently within fibers. For tables specified at only some times, U is computed from the given lag one and the formula must match every supplied time, including one.

**Proof.** The projection onto each fiber is fixed at all times by §1. If a Hermitian observable X is supported in a fiber projection P, then $-cP\le X\le cP$ for some c. Positivity and invariance preserve these bounds, forcing the evolved observable to remain supported in P. Different fibers thus give orthogonal contributions at all lags. The conditional mean on a fiber is fixed. The remaining vector of signs on a pair is exactly its endpoint sign times $v_F$. Its normalized autocorrelation has a positive spectral measure. The uniform weight of each pair gives the stated coefficient. Conversely one can use a separate label law on each pair or the tracial block implementation above. This proof in fact only needs positivity for the support argument.

**Example beyond rank one.** On four signs take U spanned by $(1,1,1,1)$ and $(1,1,-1,0)$. To check this example, note that these directions share the vertex (1,1,1,1) only if its first three signs match (1,1,−1) up to global sign, which fails. More directly, any cube half-difference in U has the form $(a+b,a+b,a-b,a)$ with entries in {−1,0,1}. If $|a|=1$ then b vanishes. If a is zero, b is zero or ±1. The endpoint sets of the two types are disjoint. Thus there is one pair of the first type and two of the second. The outer products are linearly independent, so each aggregate coefficient can be read from the data. The sharp two-lag tests apply separately with capacities 1/8 and 1/4. The directions need not be orthogonal.

**Next obstacle.** Three or more vertices in one fiber permit several contrasts that need not evolve independently. Determine the sharp constraints for a triangle before attempting general cube sections. In experiments measure equal-time sign frequencies as well as the lag tables. A violation without those controls has multiple explanations.


## 4. Continuous-time separation with commuting readouts


**Research draft · Program X.A · 27 December 2026**  
[Exact and numerical checks](../checks/trine.py) · [Output](../results/trine.txt) · [Original question](commuting.md)

The experiment has one fixed six-outcome projective readout. No experimenter selects between incompatible observables. Only the equilibrium table of pairs of readouts at a specified delay is used. We give a finite-time tracially reversible quantum Markov semigroup for which no reversible classical hidden Markov model can give that table. We also determine the exact single-lag threshold along this path, and show how two lags can separate models when neither alone suffices.

The comparison assumes a common time-homogeneous reversible classical process and the same equilibrium observations at each time. Arbitrary nonreversible, externally clocked, or invasive classical models are outside the claim. The physical conclusion is a restriction on a model class. This is not device-independent certification of quantum hardware.
The six-outcome construction below is useful for comparing several lags. The [five-outcome witness](pentagon.md) gives the sharp single-lag count. The comparison with [reversible embedding](https://arxiv.org/abs/1605.03502) requires care because the hidden process may have more states than the recorded alphabet.


### 1. One commutative measurement in a quantum system

Let $n_1,n_2,n_3$ be three unit vectors in the X,Z plane with pairwise dot product $-1/2$. Write $P_{is}=(I+s n_i\cdot\sigma)/2$ for the qubit projections, $s=\pm1$. In the six-dimensional system use the projections

$$
 F_{is}=|i\rangle\langle i|\otimes P_{is}.
$$

They are pairwise orthogonal, sum to the identity, and each has normalized trace 1/6. Let E replace the three-level register by the maximally mixed register while preserving the qubit, so $E(B)=I_3\otimes \operatorname{Tr}_{3}(B)/3$ with partial trace over the register. This trace-preserving conditional expectation is self-adjoint, unital and completely positive. Its idempotence gives a continuous-time semigroup with generator $E-I$ (I denotes the identity map here),

$$
 T_t=e^{-t} I+(1-e^{-t})E .
$$

Use normalized trace τ and let $K(t)_{is,ju}=6\tau(F_{is}T_t F_{ju})$. The actual joint probabilities are K/6. Direct computation gives

$$
 K(t)=rI_6+(1-r)G,\qquad r=e^{-t},\qquad
 G_{is,ju}=\frac{1+s u\,n_i\cdot n_j}{6}.
$$

The quantum model is a reversible reset of one register. The commutative readout algebra is not invariant under E. This distinction is essential.

For a reversible classical model with readout indicators f, splitting the lag at its midpoint gives $K_{ab}=6\langle T_{t/2} f_a,T_{t/2} f_b\rangle$. Thus K is a **completely positive matrix in the real nonnegative Gram sense**. This holds for arbitrary equilibrium state spaces and also for readout probabilities in place of indicators. In finite matrix dimension an integral of nonnegative outer products belongs to the same cone by compactness after normalizing vectors. Matrix complete positivity here differs from complete positivity of a quantum map.

### 2. A sharp copositive witness

For any nonnegative vector q on the six outcomes write $a_i=q_{i+}+q_{i-}$ and $d_i=q_{i+}-q_{i-}$. Define the symmetric matrix W by

$$
 q^T W q=3\sum a_i^2-\frac57(\sum a_i)^2
                 +(\sum d_i)^2-\sum d_i^2 .
$$

This is nonnegative. For fixed a the expression is affine in each d separately, so a minimum occurs at $d_i=s_i a_i$. Seven times the quadratic form there has matrix $14I+7ss^T-5J$ with J all ones. For all signs equal this is positive definite. For two signs equal, permute and change global sign to take $s=(1,1,-1)$. The vector $(2,2,3)$ is in the kernel, the antisymmetric direction has eigenvalue 14 and the remaining eigenvalue is 34. Thus W is copositive. The script checks all principal minors for all eight choices over exact rationals.

Direct pairing gives

$$
 \operatorname{tr}(WI_6)=96/7,\quad \operatorname{tr}(WG)=-2/7,
 \quad \operatorname{tr}(WK(t))=(98r-2)/7.
$$

Consequently **every lag beyond $\log49$ excludes a reversible classical realization**, even with hidden states. Equality is the exact boundary of the nonnegative Gram cone on this segment.

To see sharpness, use six probability vectors q. Choose a minority index i and a common sign for the two other indices. Put mass 3/7 on the opposite sign at i and mass 2/7 on the common sign at each of the other indices. They average to the uniform law and direct expansion gives

$$
 \sum_q qq^T=K_*=(I_6+48G)/49 .
$$

For $1/49<r<1$, let the hidden label be uniform over these six vectors and draw the observed outcome conditionally according to q. Keep the label fixed and resample the outcome at Poisson times. With no-refresh probability $(49r-1)/48$ at the observation delay, the result is exactly K(t). This construction is tailored to one lag.

At equality the Gram decomposition exists but a finite reversible continuous-time chain with deterministic labels cannot attain it at finite time. Within each communicating class the positive-time transition probabilities are strictly positive. Opposite outcomes at a common index never communicate, so each class uses at most one sign per index. The midpoint conditional probability vectors must all annihilate the witness quadratic form. By the kernel calculation they use all three indices and are identical throughout each class. The midpoint operator is invertible there, so a nonconstant indicator cannot be mapped to that constant. The equality boundary is therefore approached rather than attained in this finite model.

### 3. Two time lags are strictly stronger

**Theorem.** For any two distinct positive lags the six-outcome tables above have no joint classical reversible continuous-time realization. In particular for $t=\log 2$ and $2t$ each separate table has a finite classical model, yet no one reversible model fits both.

**Proof.** Take any centered function f of the three-valued register alone. The two measured normalized autocorrelations are $e^{-t_1}$ and $e^{-t_2}$ for $0<t_1<t_2$. For a nonnegative self-adjoint classical generator L (so evolution is $e^{-tL}$), apply strict Jensen to $x=e^{-t_1\lambda}$ with exponent $t_2/t_1$ in the unit spectral measure of f. Equality forces $\lambda=1$ throughout that measure. Thus every centered register indicator tends to zero under long-time evolution.

Let $P_\infty$ denote projection onto invariant functions, the strong limit of the classical semigroup, and $q_{is}=P_\infty f_{is}$ for the outcome indicators. This gives $q_{i+}+q_{i-}=1/3$ almost everywhere. Also $q_{i+}q_{i-}=0$ almost everywhere. Indeed, for nonnegative f,g with zero transition pairing at time t, take $0<s<t$ and $u=\min(f,T_s g)$. Positivity implies
$$
 0=\langle f,T_t g\rangle\ge \langle u,T_{t-s}u\rangle .
$$
Spectral injectivity forces u to vanish. The pairing therefore vanishes for all shorter positive times, hence for all times by analyticity on the positive half-line. Pass to the limit. This applies to opposite outcomes for each fixed index. The same argument covers likelihood readouts, since opposite likelihoods are disjoint on passing to time zero, and the centered register functions have squared norms at most the indicator norms. In the Jensen step any missing norm can be placed at x = 0 to make a probability measure. Equality at a positive mean rules out that extra mass.

Now let $b=\sum_i(f_{i+}-f_{i-})$. Its invariant part is a sum of three numbers each equal to ±1/3, so $\|P_\infty b\|^2\ge1/9$. But the measured autocorrelation of b is $e^{-t}$ at both lags because the three trine vectors sum to zero. The same Jensen argument gives $P_\infty b=0$, a contradiction. This proof only assumes a strongly continuous reversible classical Markov semigroup on an equilibrium probability space.

#### A quantitative two-lag test using only the measured delays

Take $t=\log 2$, $r=1/2$. Suppose a classical reversible model matches each of the two conditional tables at t and 2t to operator error at most η, with uniform equilibrium outcomes. Allow a stochastic readout. Draw an equilibrium hidden state X and its reported label Y. Write $q_{is}(X)=(T_t f_{is})(X)$ for the predicted outcome probabilities at t. Put $a_i=q_{i+}+q_{i-}$ and $d_i=q_{i+}-q_{i-}$.

For any real vector z on the labels in the kernel of G, put $q_z=\sum z_{is} q_{is}$. By reversibility,

$$
 \mathbb E (q_z-rz(Y))^2
 =z^T(\widehat K(2t)-2r\widehat K(t)+r^2 I)z/6
 \le 2\eta\|z\|^2/6.
$$

This identity uses the actual label Y in the last term, even for a noisy readout. Apply it to the three centered setting indicators and the aggregate sign. Define $a_i^0=1/6+\mathbf1_{\{Y\text{ has setting }i\}}/2$ and let b(Y) be the sign of Y. Then
$$
 \sum_i \mathbb E (a_i-a_i^0)^2\le4\eta/3,\qquad
 \mathbb E(\sum_i d_i-b(Y)/2)^2\le2\eta .
$$
Also $\mathbb E q_{i+}q_{i-}=\widehat K(2t)_{i+,i-}/6\le\eta/6$. Choose $s_i$ to match the sign of $d_i$. Then $|d_i-s_i a_i|^2\le4q_{i+}q_{i-}$. The three ideal setting masses are a permutation of $(4,1,1)/6$. No signed sum of these is closer than 1/6 to either possible value of $b(Y)/2$. Taking the probability-space 2-norm and applying the triangle inequality and Cauchy–Schwarz yields
$$
 1/6\le (2+\sqrt2+\sqrt6)\sqrt\eta .
$$
This fails at η = .0008. Each lag separately lies strictly inside the classically attainable segment. The joint distance is positive even allowing hidden variables of arbitrary dimension. This certificate assumes the stated calibration and equilibrium marginals. It is not a finite-shot confidence statement.

### 4. A mixing three-bit witness at a single finite time

Use the six-outcome construction on a six-dimensional block and two frozen one-dimensional blocks. On the full eight-dimensional matrix algebra take the trace-preserving conditional expectation onto the direct sum of the preceding range and the two scalars. Label the eight rank-one projections by the three-bit cube. All three signs commute and are jointly uniform. The experiment needs the **full table of the eight outcomes**, equivalently the seven nonconstant Walsh functions and their cross correlations with uniform marginals. It does not solve the projected three-sign problem.

Let the register survival probability at lag one be .01, and add independent global tracial resetting with survival .99. The generator is $\log(100)(E-I)-\log(.99)(R-I)$ with R the global tracial expectation. The expectations commute, and the global reset gives a unique equilibrium. Pair the leading six-by-six block of the conditional table with W, or equivalently extend W by zeros. The result is

$$
 .99\,(98\cdot .01-2)/7+.01\,(9/7)=-.1314 .
$$

Here $9/7=\operatorname{tr}(WJ_6/8)$. The negative margin persists under operator-norm errors strictly below $.1314/\|W\|_*$ in the full conditional matrix. On the three pair-sums W has eigenvalues $6,6,12/7$ and on the differences $4,-2,-2$, so $\|W\|_*=152/7$. In particular .006 is safe. This robustness assertion applies to the single-lag witness, not the exact Jensen argument in §3.

The script exponentiates the 64-dimensional superoperator and checks its equilibrium nullity. The proof uses the projection identities directly. An experimental implementation would require independently calibrated outcomes, uniform equilibrium, and checks on measurement disturbance.

### 5. Context

The static geometry has close precedents in [synchronous correlations with three settings and two outcomes](https://pubs.aip.org/aip/jmp/article/61/5/052201/1022618/Geometry-of-the-set-of-synchronous-quantum) and [correlation matrices and Clifford factorizations](https://arxiv.org/abs/1702.06305). Here a setting is recorded as part of the output of one equilibrium process. It is neither supplied as an external input nor assumed independent of a classical hidden state. The moving setting weights are why a copositive test on six joint outcomes is useful. Priority of the dynamical threshold and the two-lag argument requires a dedicated literature review.


