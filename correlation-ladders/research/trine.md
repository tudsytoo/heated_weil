# Continuous-time separation with commuting readouts

**Research draft · Program X.A · 27 December 2026**  
[Exact and numerical checks](../checks/trine.py) · [Output](../results/trine.txt) · [Original question](commuting.md)

The experiment has one fixed six-outcome projective readout. No experimenter selects between incompatible observables. Only the equilibrium table of pairs of readouts at a specified delay is used. We give a finite-time tracially reversible quantum Markov semigroup for which no reversible classical hidden Markov model can give that table. We also determine the exact single-lag threshold along this path, and show how two lags can separate models when neither alone suffices.

The comparison assumes a common time-homogeneous reversible classical process and the same equilibrium observations at each time. Arbitrary nonreversible, externally clocked, or invasive classical models are outside the claim. The physical conclusion is a restriction on a model class. This is not device-independent certification of quantum hardware.
The six-outcome construction below is useful for comparing several lags. The [five-outcome witness](pentagon.md) gives the sharp single-lag count. The comparison with [reversible embedding](https://arxiv.org/abs/1605.03502) requires care because the hidden process may have more states than the recorded alphabet.


## 1. One commutative measurement in a quantum system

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

## 2. A sharp copositive witness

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

## 3. Two time lags are strictly stronger

**Theorem.** For any two distinct positive lags the six-outcome tables above have no joint classical reversible continuous-time realization. In particular for $t=\log 2$ and $2t$ each separate table has a finite classical model, yet no one reversible model fits both.

**Proof.** Take any centered function f of the three-valued register alone. The two measured normalized autocorrelations are $e^{-t_1}$ and $e^{-t_2}$ for $0<t_1<t_2$. For a nonnegative self-adjoint classical generator L (so evolution is $e^{-tL}$), apply strict Jensen to $x=e^{-t_1\lambda}$ with exponent $t_2/t_1$ in the unit spectral measure of f. Equality forces $\lambda=1$ throughout that measure. Thus every centered register indicator tends to zero under long-time evolution.

Let $P_\infty$ denote projection onto invariant functions, the strong limit of the classical semigroup, and $q_{is}=P_\infty f_{is}$ for the outcome indicators. This gives $q_{i+}+q_{i-}=1/3$ almost everywhere. Also $q_{i+}q_{i-}=0$ almost everywhere. Indeed, for nonnegative f,g with zero transition pairing at time t, take $0<s<t$ and $u=\min(f,T_s g)$. Positivity implies
$$
 0=\langle f,T_t g\rangle\ge \langle u,T_{t-s}u\rangle .
$$
Spectral injectivity forces u to vanish. The pairing therefore vanishes for all shorter positive times, hence for all times by analyticity on the positive half-line. Pass to the limit. This applies to opposite outcomes for each fixed index. The same argument covers likelihood readouts, since opposite likelihoods are disjoint on passing to time zero, and the centered register functions have squared norms at most the indicator norms. In the Jensen step any missing norm can be placed at x = 0 to make a probability measure. Equality at a positive mean rules out that extra mass.

Now let $b=\sum_i(f_{i+}-f_{i-})$. Its invariant part is a sum of three numbers each equal to ±1/3, so $\|P_\infty b\|^2\ge1/9$. But the measured autocorrelation of b is $e^{-t}$ at both lags because the three trine vectors sum to zero. The same Jensen argument gives $P_\infty b=0$, a contradiction. This proof only assumes a strongly continuous reversible classical Markov semigroup on an equilibrium probability space.

### A quantitative two-lag test using only the measured delays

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

## 4. A mixing three-bit witness at a single finite time

Use the six-outcome construction on a six-dimensional block and two frozen one-dimensional blocks. On the full eight-dimensional matrix algebra take the trace-preserving conditional expectation onto the direct sum of the preceding range and the two scalars. Label the eight rank-one projections by the three-bit cube. All three signs commute and are jointly uniform. The experiment needs the **full table of the eight outcomes**, equivalently the seven nonconstant Walsh functions and their cross correlations with uniform marginals. It does not solve the projected three-sign problem.

Let the register survival probability at lag one be .01, and add independent global tracial resetting with survival .99. The generator is $\log(100)(E-I)-\log(.99)(R-I)$ with R the global tracial expectation. The expectations commute, and the global reset gives a unique equilibrium. Pair the leading six-by-six block of the conditional table with W, or equivalently extend W by zeros. The result is

$$
 .99\,(98\cdot .01-2)/7+.01\,(9/7)=-.1314 .
$$

Here $9/7=\operatorname{tr}(WJ_6/8)$. The negative margin persists under operator-norm errors strictly below $.1314/\|W\|_*$ in the full conditional matrix. On the three pair-sums W has eigenvalues $6,6,12/7$ and on the differences $4,-2,-2$, so $\|W\|_*=152/7$. In particular .006 is safe. This robustness assertion applies to the single-lag witness, not the exact Jensen argument in §3.

The script exponentiates the 64-dimensional superoperator and checks its equilibrium nullity. The proof uses the projection identities directly. An experimental implementation would require independently calibrated outcomes, uniform equilibrium, and checks on measurement disturbance.

## 5. Context

The static geometry has close precedents in [synchronous correlations with three settings and two outcomes](https://pubs.aip.org/aip/jmp/article/61/5/052201/1022618/Geometry-of-the-set-of-synchronous-quantum) and [correlation matrices and Clifford factorizations](https://arxiv.org/abs/1702.06305). Here a setting is recorded as part of the output of one equilibrium process. It is neither supplied as an external input nor assumed independent of a classical hidden state. The moving setting weights are why a copositive test on six joint outcomes is useful. Priority of the dynamical threshold and the two-lag argument requires a dedicated literature review.
