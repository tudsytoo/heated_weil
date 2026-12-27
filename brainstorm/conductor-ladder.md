# A finite pole cancellation and a corrected phase calculation

Research note for the December audit. The statements below are proof drafts. No claim of a new best constant is made.

## 1. Cancel an integer pole before moving the contour

Let $L=\log Q$. Use an **unnormalized** product $F(1+s/L)$, including the pole factor, with an absolutely convergent Dirichlet series on $\Re s>0$, nonnegative coefficients and first coefficient one. Suppose its only pole in the closed strip $-L/2\le\Re s\le1$ is at zero of order at most the positive integer $a$. Assume polynomial vertical growth away from the pole throughout this strip. Suppose

$$
 |F(1/2+iu/L)|\ll_\epsilon Q^{B/2+\epsilon}(1+|u|)^A.
$$

If a monic polynomial $D$ of degree $m>a$ removes zeros away from the pole with scaled coordinates $-z_j$, $\Re z_j\ge0$, $|z_j|=o(L)$, test

$$
 \frac{s^a F(1+s/L)}{D(s)}
$$

against the bilateral transform $\int \psi(v)e^{sv}dv$ of a fixed nonnegative smooth probability bump supported in $[B+\delta,B+2\delta]$. Assume $k=\mathcal L^{-1}(s^a/D)$ is nonnegative up to $B+2\delta$. On the one-line termwise inversion gives exactly

$$
 \sum_{n\ge1}\frac{c_n}n\int \psi(v)k(v-\log n/L)\,dv
 \ \ge\ \int\psi(v)k(v)\,dv ,
$$

where $k$ is causal. The normalized mass near zero is unnecessary because the original series has an atom of weight one. On the left line $|s^a/D(s)|\ll |s|^{a-m}$ eventually. Integration by parts in the full exponential bounds the test transform by $C_N |s|^{-N}e^{-(B+\delta)L/2}$. Thus the last integral above is $O_\delta(Q^{-\delta/4})$, taking $\epsilon<\delta/4$. This excludes even a lower bound of size $Q^{-o(1)}$. Explicit thresholds require effective input bounds and a specified coordinate range. With nonintegral powers a contour crossing zeros of the pole factor can introduce branches, so this argument is expressly limited to integer powers.

## 2. Two real zeros

Take nonprincipal real characters modulo $q$ at height zero and $L=\log q$. For two zeros of one character use $F=\zeta L_\chi$. For two distinct characters use $F=\zeta L_{\chi_1}L_{\chi_2}L_{\chi_1\chi_2}$. At prime powers the logarithmic coefficients have signs given by $1+\chi$ and $(1+\chi_1)(1+\chi_2)$, respectively. This also covers primes dividing $q$. In the second case the product character is nonprincipal. The [Petrow–Young Weyl bound](https://arxiv.org/abs/1908.10346) gives $B=1/3$ and $B=1$ respectively. Imprimitive corrections on the critical line are $q^{o(1)}$ by the product of $1+p^{-1/2}$ over primes dividing $q$. The zeta factor costs polynomial vertical growth there.

For depths $0<x\le y$, counted with multiplicity, use $D=(s+x)(s+y)$. Then

$$
 k(v)=\frac{y e^{-yv}-x e^{-xv}}{y-x},
 \qquad k(v)=e^{-xv}(1-xv)\quad(x=y).
$$

The first sign change is at $v_*=\log(y/x)/(y-x)$ with the continuous convention $1/x$. On bounded depth ranges this proves $v_*\le B+o(1)$ by compactness, since a fixed excess would leave a fixed positive margin on a smaller bump interval. Equivalently the logarithmic mean of the two depths is at least $1/B-o(1)$. In particular the larger depth is at least $3-o(1)$ or $1-o(1)$ respectively.

There is also a moving-range consequence. If $x\to0$ with $\log(1/x)=o(L)$ then

$$
 \liminf\frac{y}{\log(1/x)}\ge 1/B.
$$

Otherwise pass to a sequence with $y\le (1/B-\epsilon)\log(1/x)$ and choose $\delta$ so $(B+2\delta)(1/B-\epsilon)<1$. Bounded $y$ is already excluded since the kernel tends uniformly on compact intervals to a positive exponential along any convergent subsequence. For $y\to\infty$ the kernel on the whole test range is at least $e^{-y(B+2\delta)}/2=Q^{-o(1)}$, a contradiction. This extra argument is needed because a fixed zero box alone does not give logarithmic repulsion.

## 3. Real plus arbitrary, with nonprincipal twists

Let $\chi_1$ be real nonprincipal and $\chi_2,\chi_1\chi_2$ nonprincipal. Take

$$
 F(w)=\zeta(w)^2 L(w,\chi_1)^2
 \prod_{\psi\in\{\chi_2,\chi_1\chi_2\}}
 L(w+i\gamma,\psi)L(w-i\gamma,\bar\psi).
$$

Here $|\gamma|=q^{o(1)}$ may also be bounded. At unramified prime powers the logarithmic numerator is $(1+\chi_1)|1+\chi_2 e^{-i\gamma\log n}|^2$. At primes dividing $q$ it is two. Thus $B=2$, $a=2$, and $D=(s+x)^2(s+y)^2$ removes a real zero and a centered arbitrary zero. The case $\chi_2=\chi_1$ has an extra principal character and is excluded from this proof.

For bounded depths the kernel is $v\,\mathbb E[g(vU)]$ for $U=h x+(1-h)y$ with $h$ of density $6h(1-h)$ on the unit interval and $g(t)=e^{-t}(1-t+t^2/6)$. The tangent at $3-\sqrt3$ minorizes $g$ on $[0,\infty)$ by convexity through $5-\sqrt5$ and comparison to the negative tangent thereafter. Hence $x+y\ge3-\sqrt3-o(1)$. For $x\to0$, $\log(1/x)=o(L)$, the same moving argument gives $\liminf y/\log(1/x)\ge1/2$. Indeed the kernel is the convolution of $v e^{-yv}$ with $\delta_0-2x e^{-xv}dv+x^2 v e^{-xv}dv$. Its negative contribution is bounded by $xv^2$, so a fixed slack in the claimed exponent again suffices.

## 4. The separated pair in the audit

For arbitrary characters a vanished cross term is not pointwise positivity. The four centered terms have sum bounded below by $-4|\cos((\gamma_1-\gamma_2)\log n/2)|$, whose limiting mean is $-8/\pi$, not $-2$. Even with two opposite phases giving zero cross cosine, taking their midpoint at angle $\pi$ gives sum $-2\sqrt 2$. Thus the proposed row 4 needs additional hypotheses or a different argument.

Here is a replacement under $|\gamma_i|\le q^{o(1)}$ and $L|\gamma_1-\gamma_2|\to\infty$ for the same nonprincipal character. Center at each ordinate, normalize at scaled argument one and include each conjugate reflection. The compactness proof of [IV.H §2](../papers/H-Maass-ladders.tex) applies with absolute coefficients bounded by one, support length $1/3$ per factor and the Weyl bound. In detail, the zeta prime-power mass is $O(V)$ on $[0,V]$ by Chebyshev, giving the uniform Euler logarithm bound on $\Re s\ge1$. The denominator and its reciprocal cost powers of $L$. Three-lines interpolation to $-L/2$ and Paley–Wiener give the asserted limiting support. The limiting phase mean follows by approximating absolute cosine by trigonometric polynomials. For any nonzero fixed harmonic the Laplace transform is a scaled logarithmic derivative of zeta at $1+s/L+i k(\gamma_1-\gamma_2)$. It vanishes by the simple pole near zero, nonvanishing on compact subsets of the rest of the one-line, and the classical Vinogradov–Korobov logarithmic derivative estimate at large height as used in IV.H §7. Vague convergence follows by exponential tilting. One may majorize using all prime powers including the ramified ones.

Thus the limiting product has real density bounded below by $-8/\pi$. Apply IV.H §18 with $m=4$, $B=4/3$ and $a=8/\pi$. If both depths are at most $.550$, the inverse kernel is positive through a neighborhood of $B$, using the larger equal depth in both factors and the positive correction for smaller depths. This excludes such a sequence. For a single real nonprincipal character and $L|\gamma|\to\infty$, use just the conjugate pair with density bounded below by $-4/\pi$, $m=2$, $B=2/3$. This excludes depth at most $.900$. These are asymptotic deductions. The [interval check](../checks/phase-rungs.py) verifies the two Kummer signs. Neither is a general zero-free region for all characters.

## 5. What to try next

* Replace the common $\log q$ normalization by the sum of the three primitive log conductors in the biquadratic product. Optimize over quadratic subfields before introducing higher powers. Check the imprimitive corrections relative to that new scale or use primitive factors with explicit local compensation.
* For complex characters optimize a nonnegative polynomial on the actual cyclic subgroup of values together with the height phase. Keep a ledger of poles for every principal twist. An escaping squared-character zero has no automatic real coordinate, so removing it must retain its imaginary shift.
* For general automorphic families the pole ratio needs uniform Laurent data and control of the full positive jump measure. An upper bound for the pole measure alone does not establish the small-jump step. The phase averaging in IV.H is a limiting assertion. It does not imply the finite discrete positivity required in the audit.
* For VI try squarefree levels with exactly two primes first. Expand the four local choices of the two ramified insertions and compare their archimedean arguments and compatibility conditions before claiming tensorization. For exact weight removal target conditional expectation of the residue against the mollified moments, which is weaker than approximation against every bounded observable.

The classical literature on unrestricted families, exceptional real zeros and pairs with special character relations has different quantifiers. A priority comparison must match the hypotheses, ranges and conductors before claiming an improved record.
