# X.A.2 · A strict hierarchy for reversible binary observations

Working proof, 27 December 2026. [Exact checks](../checks/arity.py) · [Results](../results/arity.txt). This concerns the number of simultaneously specified observables in a table of **two-time** correlations. No high-order temporal moment is assumed. Priority has not been established.

**Main result.** For every k ≥ 3 there is a single time-indexed table whose every proper principal subtable comes from reversible classical dynamics at all times. The full table fails already at times 1 and 2, although each of those two full matrices can be realized separately. Even tracial reversible quantum dynamics cannot fit the pair with jointly uniform commuting signs. Anticommuting signs can. For three signs the conflict survives simultaneous operator errors of .012 per matrix.

## Which data must be fitted together?

A single model must give the same table for every specified lag. For a column of commuting signs with a uniform joint law, the projection for vertex $x$ is the product of $(I+x_i Z_i)/2$. Pairing those projections at time $t$ yields a nonnegative symmetric probability table with equal marginals. Compressing by the sign columns recovers $C_t$. Positivity follows because the trace of a product of positive operators is nonnegative. A separate choice of probability table at each time discards the common semigroup restriction. This is why one-lag fits do not settle the question.

The hierarchy here excludes both classical and commuting tracial quantum fits. Its positive construction permits anticommutation. The [three-sign symmetric slice](three-sign.md) instead proves equality of closures in a restricted one-lag problem. Only the [pentagon](pentagon.md) and [trine](trine.md) constructions in this comparison supply quantum witnesses with a single commuting readout.

## 1. The hidden conserved part

Use the [model of X.A](commuting.md). Write $C_t=V^*T^tV$, where V sends the coordinate vectors to the jointly uniform commuting signs, and T is the time-one map. Scalar products use equilibrium weights or normalized trace. The generator is finite and self-adjoint, so $0<T\le I$ as a Hilbert-space operator. No irreducibility is assumed initially.

Let $P_x$ denote the joint sign projections for cube vertices x. The numbers $J(x,y)=\langle P_x,TP_y\rangle$ are nonnegative by positivity of the map and trace, symmetric by reversibility and have uniform marginals. Even if the evolved projections cease to commute with the originals, for real functions of the original signs one has

$$
\langle g,(I-T)h\rangle=\tfrac12\sum_{x,y}J(x,y)(g(x)-g(y))(h(x)-h(y)).
$$

This identity is a one-step coupling. No classical trajectory for the quantum process is being assumed.

**General reduction.** Put $U=\operatorname{ran}(I-C_1)$. Every pair with positive J has $x-y\in U$, by applying the identity to all linear functions with coefficients perpendicular to U. Every function constant on the intersections of the cube with cosets of U is therefore fixed by T, since $I-T$ is positive semidefinite. Spectral calculus fixes it at every time. Thus for any observed linear combination w, subtracting its average on each such intersection leaves the only part that can decay. In particular the squared norm of that remainder bounds the total loss of correlation for all times. This bound is attained in the infinite-time limit by classical resampling within each intersection.

## 2. Exact rank-one theorem, allowing hidden leakage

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

## 3. Arbitrarily many simultaneous probes can be necessary

Fix k ≥ 3, take v all ones and set $b=5f/4$ and $s=3/5$. Consider

$$
 C_t=I-b(1-s^t)vv^T.
$$

1. **Every proper subset works at every time.** For j < k signs the moving fraction $f_j=2^{1-j}$ is at least 2f. Mix the binary exchange model with a frozen model using moving weight $b/f_j$. This matches all times with one common model for that subset. The models for different subsets need not glue together.
2. **Each full lag works separately.** At times 1 and 2 the coefficients are $f/2$ and $4f/5$, both below f. Choose a single exchange rate separately for each experiment. This does not claim all later full matrices are individually feasible.
3. **The pair fails.** At $c_1=f/2$ the upper endpoint is $3f/4$, strictly below $4f/5$. Ordinary matrix moment positivity misses this. The changing eigenvalue is $1-kb+kb s^t$ with $0<kb<1$. The defect in that direction is $kb(1-kb)(1-s)^2>0$.
4. **An anticommuting realization exists.** Embed the transverse subspace in frozen modes. Send the unit changing direction to a mixture of two orthogonal modes with amplitudes $\sqrt{1-kb}$ and $\sqrt{kb}$ and decay factors 1 and s. Apply the Clifford construction to this isometry.

Here jointly uniform signs are part of the hypothesis. The result does not exclude arbitrary commuting observables with unknown higher equal-time associations. It is not a test of entanglement or a claim of computational quantum advantage.

## 4. A robust test without exact conservation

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

## 5. Higher rank when all fibers are singletons or pairs

**Extension.** Suppose there are p signs and every fiber of the cube parallel to U in §1 contains at most two points. Write $v_F=(x-y)/2$ for a two-point fiber F with endpoints x,y. The exact table criterion is

$$
 C_t=I-2^{1-p}\sum_{F}(1-m_{F,t})v_F v_F^T,
$$

where each scalar sequence independently has the finite spectral representation in §2. Necessity applies to classical systems and to completely positive tracial dynamics. Sufficiency holds by implementing the exchange constructions independently within fibers. For tables specified at only some times, U is computed from the given lag one and the formula must match every supplied time, including one.

**Proof.** The projection onto each fiber is fixed at all times by §1. If a Hermitian observable X is supported in a fiber projection P, then $-cP\le X\le cP$ for some c. Positivity and invariance preserve these bounds, forcing the evolved observable to remain supported in P. Different fibers thus give orthogonal contributions at all lags. The conditional mean on a fiber is fixed. The remaining vector of signs on a pair is exactly its endpoint sign times $v_F$. Its normalized autocorrelation has a positive spectral measure. The uniform weight of each pair gives the stated coefficient. Conversely one can use a separate label law on each pair or the tracial block implementation above. This proof in fact only needs positivity for the support argument.

**Example beyond rank one.** On four signs take U spanned by $(1,1,1,1)$ and $(1,1,-1,0)$. To check this example, note that these directions share the vertex (1,1,1,1) only if its first three signs match (1,1,−1) up to global sign, which fails. More directly, any cube half-difference in U has the form $(a+b,a+b,a-b,a)$ with entries in {−1,0,1}. If $|a|=1$ then b vanishes. If a is zero, b is zero or ±1. The endpoint sets of the two types are disjoint. Thus there is one pair of the first type and two of the second. The outer products are linearly independent, so each aggregate coefficient can be read from the data. The sharp two-lag tests apply separately with capacities 1/8 and 1/4. The directions need not be orthogonal.

**Next obstacle.** Three or more vertices in one fiber permit several contrasts that need not evolve independently. Determine the sharp constraints for a triangle before attempting general cube sections. In experiments measure equal-time sign frequencies as well as the lag tables. A violation without those controls has multiple explanations.
