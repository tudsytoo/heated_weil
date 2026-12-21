# The size of the Maass filtration statistic across a spectral family

17 December 2026 · Working proof

This note uses the **actual coefficients of the explicit depth-one model** in the companion transfer note, especially its bound (5). It gives a collective result. The spectral parameter of the form varies with the testing scale, so none of these theorems establishes a zero-free strip for any specified form. The proof uses classical tools. No priority claim is made.

## 1. Statement

Let $f$ run through the level-one Hecke–Maass cusp basis, **both parities**, with $\Delta f=(1/4+t_f^2)f$ in the positive convention. Use the expansion $\sqrt y\sum_{n\ne0}\rho_f(n)K_{it_f}(2\pi |n|y)e(nx)$ with $L^2$ norm one. Thus $\rho_f(n)/\rho_f(1)=\lambda_f(n)$ for positive n. Write $\omega_f=|\rho_f(1)|^2/\cosh(\pi t_f)$. Constants common to all harmonic weights cancel.

Fix an even nonnegative smooth function g supported on $1/2\le|u|\le3$ and positive on $1\le|u|\le2$. Use the probability weights proportional to $\omega_f h_T(t_f)$, where
$$
h_T(t)=\frac{t^2+1/4}{T^2}\int_\mathbb R g(v/T)e^{-(t-v)^2}\,\frac{dv}{\sqrt\pi}.
$$
This smoothing makes the weight entire, negligible near zero and positive on the window of interest. Denote its expectation by $\mathbb E_T$. Let $D_r=D_r(b_f)$, $X=\sqrt r$, and $w(u)=u\sum_{m\ge1}e^{-4\pi^2m^2u^2}$. Use natural logarithms.

**Claim.** For each fixed $0<\delta<1$, uniformly as $T\to\infty$ with $T^\delta\le X\le T^{2-\delta}$,
$$
\sqrt X\,\mathbb E_T D_r=-B+o(1),\qquad
X\operatorname{Var}_T D_r= I\log X+J+o(1),\tag{1}
$$
where
$$
B=\int_0^\infty w(u^2)\,du=\frac{\Gamma(3/4)\zeta(3/2)}{4(4\pi^2)^{3/4}},\qquad
I=\int_0^\infty w(u)^2du=\frac{\zeta(3/2)L(3/2,\chi_{-4})-\zeta(3)}{32\pi^{5/2}},
\quad J=\int_0^\infty w(u)^2\log u\,du.
$$
Numerically $B=0.05081472$, $I=0.00188704635$, $J=-0.00581930$. The uncentered second moment consequently has constant term $J+B^2$. The formula for I follows by integrating the double sum and using the classical sum-of-two-squares Dirichlet series, removing the axes. The negative bias is caused by the identity term in $b_f(p^2)=\lambda_f(p^2)-1$.

Thus the root mean square on this family is asymptotic to
$\sqrt{I/2}\,r^{-1/4}\sqrt{\log r}$. Chebyshev gives a vanishing harmonic proportion above $r^{-1/4+\epsilon}$ for each paired scale in the stated range. Sections 5–6 discuss simultaneous scales and a limiting law.

## 2. Reduction to a prime polynomial

The elementary finite-place bound $|b_f(q)|\le2q^{1/2}$ follows from local unitarity at finite primes (equivalently use the degree bound for the normalized prime Hecke operator and the Hecke polynomial). By (5) of the transfer note, uniformly in f,
$$
D_r=\frac1X\sum_q\Lambda_0(q)b_f(q)w(q/X)+O_h(X^{-3/2}\log(2X)).\tag{2}
$$
Indeed sum the two error terms of (5) against $2\sqrt q\log q/X$ with arbitrary fixed polynomial decay. The same bound holds for the Gaussian scalar model without the error. Put
$$
a_1=-\sum_p\log p\,w(p^2/X),\qquad
a_{p^j}=\log p\left[w(p^j/X)-w(p^{j+2}/X)\right]\quad(j\ge1),
$$
and all other $a_n=0$. Here p always denotes a prime. The sum in (2) before division by X equals $a_1+\sum_{n>1}a_n\lambda_f(n)$ by the prime-power Hecke relation. With $N=X\log^2 T$, terms involving $q>N$ have negligible cost, even pointwise, in the range of (1). Denote the resulting truncated coefficients by the same symbols.

The ordinary prime number theorem and partial summation give
$$
a_1=-B\sqrt X+o(\sqrt X),\qquad
\sum_{n>1}|a_n|^2=X(I\log X+J+o(1)).\tag{3}
$$
Indeed $w(0+)=1/(4\sqrt\pi)$ by Poisson and all logarithmic derivatives decay rapidly at infinity. Prime powers of exponent at least two contribute $O(\sqrt N\log^3 N)$ to the squared norm. The correction $w(p^3/X)$ in the prime coefficient changes it by at most $O(N^{1/3}\log^2 N)$ after truncation. For the prime term, partial summation against $\sum_{p\le y}\log p=y+O_A(y/\log^A(2y))$ replaces the sum by $\int_0^\infty w(u/X)^2\log u\,du+o(X)$ (split off $u<\sqrt X$). This yields both constants.

## 3. Trace formula in the required range

Use the positive-index Kuznetsov formula for the full basis. With a fixed conventional normalization and positive absolute constants $c_0,c_1$, it has discrete term $\sum_f\omega_f h_T(t_f)\lambda_f(m)\lambda_f(n)$ plus
$$
c_1\int_\mathbb R\frac{h_T(t)\tau_{it}(m)\overline{\tau_{it}(n)}}{|\zeta(1+2it)|^2}\,dt,\qquad
\tau_{it}(n)=\sum_{ab=n}(a/b)^{it}.
$$
The right side is $H_T\delta_{mn}$ where $H_T=c_0\int t\tanh(\pi t)h_T(t)dt\asymp T^2$, plus the same-sign Kloosterman sum with Bessel transform proportional to
$$
\mathcal H_T(x)=\int_{\mathbb R}J_{2it}(x)t h_T(t)/\cosh(\pi t)\,dt,\qquad x=4\pi\sqrt{mn}/c .
$$
For context see [Alpöge–Miller, Theorem 2.3](https://web.williams.edu/Mathematics/sjmiller/public_html/math/papers/Maass_AlpogeMiller90.pdf) and [Kuznetsov’s trace formula and the Hecke eigenvalues of Maass forms](https://arxiv.org/abs/1202.0189). The continuous coefficients here are in the unitary convention. We give the needed uniform small-argument argument since the range of (1) depends on it.

**Bessel estimate.** For fixed $\eta>0$ and any A the entire Kloosterman contribution is $O_{\eta,A}(T^{-A})$ when $\sqrt{mn}\le T^{2-\eta}$. To see this put $g_T(t)=t\tanh(\pi t)h_T(t)$. Pair t with $-t$. The connection formula for $K_{2it}(\pm ix)$ and its integral representation give, up to an absolute factor,
$$
\mathcal H_T(x)=\mathrm{const}\int_\mathbb R\widehat g_T(v)\cos(x\cosh v)\,dv,\qquad
\widehat g_T(v)=\int_\mathbb R g_T(t)e^{2itv}\,dt .
$$
Indeed the sum of the two K functions is proportional to $(J_{-2it}(x)-J_{2it}(x))/\sinh(\pi t)$. First insert a positive real damping into the two K arguments, then pass to zero by dominated convergence for fixed T and x. The integral on the v side is absolutely convergent after Fourier transformation. On the t side the large-order series for I on compact sets away from zero gives at most exponential growth in $|t|$, absorbed by the Gaussian tails at fixed T. See [DLMF 10.27](https://dlmf.nist.gov/10.27) and [10.32](https://dlmf.nist.gov/10.32).

By differentiating the convolution on the scaled g side, $|\widehat g_T(v)|\ll_B T^2(1+T|v|)^{-B}$. Every fixed polynomial moment of this transform is exponentially small by Fourier inversion and the derivatives at zero. On $|v|\le1$, expand $e^{ix(\cosh v-1)}$ in powers of $v^2$ to degree $M-1$ in $v^2$. The remainder is $O_M((1+x)^M |v|^{2M})$ by the chain rule for the smooth function of $v^2$. Extend the polynomial moments to the line using the rapid tail. The bound is $O_M(T((1+x)/T^2)^M)$ plus an arbitrarily small power of T in the denominator. This is negligible for $x\le 4\pi T^{2-\eta}$.

For the infinite c tail we also need summability. When $x\le1$, shift t to $\Im t=-3/4$. The pole at $-i/2$ is canceled by $h_T$. The Bessel series and Stirling give $\mathcal H_T(x)\ll T^C x^{3/2}$ for some absolute C. For example the shifted order has real part $3/2$ and the leading inverse gamma growth $e^{\pi|\Re t|}$ is canceled by the hyperbolic cosine. Combine this bound with the preceding negligible estimate using exponents $3/4,1/4$ to obtain $O_A(T^{-A}x^{9/8})$. Now even $|S(m,n;c)|\le c$ suffices to sum over c. This proves the estimate; it would be inappropriate to apply the same transform estimate to opposite signs.



## 4. Continuous spectrum and variance

For $1<n\le N$ put $A_f=\sum a_n\lambda_f(n)$ (sum over that interval). In the continuous spectrum the **full** polynomial, including $a_1$, collapses to
$$
a_1+A(t)=\sum_{q\le N}\Lambda_0(q)w(q/X)(q^{it}+q^{-it})
$$
by exactly the same prime-power subtraction. This prevents an unwanted factor of X in the continuous spectrum. The elementary Dirichlet polynomial mean square over $|t|\le4T$ is bounded by
$$
\int_{-4T}^{4T}|A(t)|^2dt
\ll (T+N\log(2N)) X\log^2(2X).
$$
For one sign, integrate pairs of exponentials and use $|\log(n/m)|^{-1}\le N/|n-m|$ and $2|ab|\le |a|^2+|b|^2$. Bound the two signs and the constant separately. The tails of the spectral weight outside this interval are exponentially small. The classical bound $1/|\zeta(1+2it)|\ll\log(2+|t|)$ costs at most two logarithms. Consequently the continuous quadratic contribution divided by $H_T$ is $O_\delta(X T^{-\eta'})$ for some $\eta'>0$, since $N\le T^{2-\delta}\log^2 T$. For the constant test it is $O(T^{-1}\log^2 T)$. For the cross term use Cauchy–Schwarz.

Apply §3 with $\eta=\delta/2$ to the polynomial, to its pairing with 1 and to 1 itself. Summing the negligible errors costs only a polynomial. The discrete normalization is $H_T(1+O(T^{-1}\log^2 T))$. Therefore
$$
\mathbb E_T A_f=o(\sqrt X),\qquad
\mathbb E_T |A_f|^2=\sum_{1<n\le N}|a_n|^2+o(X).
$$
The first error and the relative errors in the second are power-saving up to logarithms. In (2) the error after multiplication by X is $O(X^{-1/2}\log(2X))$, whose cross term with $A_f$ is $o(X)$. Together with (3) this proves (1).

## 5. Simultaneous scales

For $Y$ in the same polynomial range define the continuous scalar process
$$
P_f(Y)=Y^{-1}\sum_q\Lambda_0(q)b_f(q)w(q/Y).
$$
For the derivative in $\log Y$ replace w by $-w-u w'$ in the calculation above. The same estimates hold for the second moment, without needing the precise constants. On each interval $Y\le Z\le 2Y$ the one-dimensional Sobolev inequality gives
$$
\mathbb E_T\sup_{Y\le Z\le 2Y}|P_f(Z)|^2\ll_\delta \log(2Y)/Y.
$$
The calculation may enlarge the endpoints using $\delta/2$. By (2) the same upper bound holds for the supremum of $|D_r|$ over the corresponding integer ranks. Thus for any fixed $\epsilon>0$ the harmonic probability of **any** violation of $|D_r|\le r^{-1/4+\epsilon}$ over $T^\delta\le\sqrt r\le T^{2-\delta}$ tends to zero. Indeed sum $O(Y^{-4\epsilon}\log(2Y))$ over dyadic Y. This does not control a single f at arbitrarily large ranks.

## 6. Short-scale Gaussian limit

Let $X\to\infty$ with $\log X=o(\log T)$ and fix a compact interval of real u. For $Y=Xe^u$ consider
$$
Z_T(u)=\sqrt{Y/\log Y}\,P_f(Y).
$$
The finite-dimensional distributions converge to a centered stationary real Gaussian process with covariance
$$
\mathcal C(v)=e^{-v/2}\int_0^\infty w(x)w(x e^{-v})\,dx.\tag{4}
$$
Convergence also holds in the space of continuous functions on the chosen compact interval. For the actual $D_r$ use the grid $Y=\sqrt r$ and linearly interpolate the normalized values. The covariance is unchanged. In particular $\mathcal C(0)=I$. Doubling X, hence multiplying r by four, gives limiting correlation approximately 0.9000.

**Proof.** Cut each polynomial at $q\le X\log^2(2X)$, enlarging by a fixed factor for the compact interval if needed. The tails tend to zero faster than any power of X even with the local unitarity bound, as do their first two derivatives in u. For each fixed moment order m, products of at most m positive Hecke indices reduce by
$\lambda_f(a)\lambda_f(b)=\sum_{d\mid(a,b)}\lambda_f(ab/d^2)$
to single coefficients of index $T^{o(1)}$, with the total absolute polynomial cost $T^{o(1)}$. For each such index n, (positive-sign) Kuznetsov with the other index one gives
$\mathbb E_T\lambda_f(n)=1_{n=1}+O(T^{-1+o(1)})$
by $|\tau_{it}(n)|\le d(n)$ and §3. Thus every fixed joint moment agrees up to $o(1)$ with that for the independent SU(2) model: choose independent angles with density $(2/\pi)\sin^2\theta\,d\theta$ on $[0,\pi]$, use $\lambda(p^a)=\sin((a+1)\theta_p)/\sin\theta_p$ and extend multiplicatively. These variables have the same product rule and their expectations vanish except at one.

In this model the contribution of higher prime powers has mean $O(1/\sqrt{\log X})$ from squares and variance $o(1)$ on the normalized scale. Indeed each local trace is bounded by two, and only $O(\sqrt X\log(2X))$ primes enter the truncated higher powers, each with total unnormalized weight $O(\log^2(2X))$. Independence across primes and boundedness give convergence to zero in every fixed moment after centering, by expanding products and noting that every surviving prime occurs at least twice. For the prime terms the largest normalized coefficient tends to zero. The sum of squared coefficients is bounded, so the same product expansion retains only pairings in the limit. Partial summation over primes gives (4) for each pair. Gaussian moment determinacy proves the finite-dimensional assertion.

The expected squared norm of $Z_T$ and its first derivative in $L^2$ on the interval is bounded uniformly by the same moment calculation with differentiated weights. Bounded balls in the one-dimensional Sobolev space $H^1$ are relatively compact in the uniform topology, giving tightness. The largest mesh in u tends to zero. Tightness bounds the interpolation error for the continuous process, and (2) bounds the difference from the normalized actual data uniformly on the grid by $O_h(X^{-1}\sqrt{\log X})$. This gives the claimed process convergence.

## Interpretation

The family variance includes a genuine leading constant, and its proof treats prime powers and the continuous spectrum explicitly. It is consistent with the natural critical scale and cannot give a uniformly smaller order in mean square. The short-scale Gaussian theorem uses both parities and harmonic weights. It does not assert independent values at different ranks or a limiting distribution in r for any fixed f. The numerical coefficient tests in the accompanying scripts are checks on (3) and (4), not empirical observations of an entire Maass family.

