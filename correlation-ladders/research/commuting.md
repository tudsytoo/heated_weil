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

## Scope and literature

[Jia](https://arxiv.org/abs/1605.03502) treats reversible embedding of a full stochastic matrix. Here the observed table is a compression and need not itself be stochastic. [Shahbeigi et al.](https://quantum-journal.org/papers/q-2024-07-10-1404/) and [Korzekwa and Lostaglio](https://doi.org/10.1103/PhysRevX.11.021019) study quantum realizability of stochastic dynamics in broader settings. [Huber and Marić](https://doi.org/10.1186/s40488-019-0091-5) give a related static Bernoulli correlation perspective. The elementary ingredients include conditional expectations, the invariant-subspace criterion for compression, and logarithmic norms. Priority of this combination remains open.

The next problem is the sharp minimum of the defect trace at prescribed A. The explicit resampling construction gives an upper bound, not a minimizer. Compare it against constrained finite chains with uniform sign marginals and against semidefinite relaxations of fractional-time observations.
