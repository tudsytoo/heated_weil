# A rank-two shell that generates the Maass trace, and its descent to rank one

17 December 2026 · Working proof

The rank-one construction inserts the local traces of a Maass form as external weights. Here the traces come from a **projection onto the form** of a geometrically defined determinant shell. This is a classical spherical Hecke calculation applied to the normalized rank-two cone kernel of the explicit corank model. There is also a precise limitation. The projected limiting prime sum is a signed average of the rank-one limiting prime sums over their scales.

## 1. Definition and scope

Let $\Gamma=\mathrm{PSL}_2(\mathbb Z)$ and $d\mu=y^{-2}dx\,dy$. Let f be a level-one $L^2$-unit Hecke–Maass cusp form with real parameter t and eigenvalue $1/4+t^2$. Both parities are allowed. Write $g_z\in\mathrm{SL}_2(\mathbb R)$ with $g_z i=z$. Use the upper $k=2,b=0$ branch in R (1). Take the two primitive supporting planes to be the first two coordinate directions on each side. Then both heights are one and the frequency block is an invertible two-by-two integral matrix M. With $s_r=r-1-h$, put
$$
K_C(s/2)=\int_{S>0} e^{-\pi\operatorname{tr}(S+S^{-1}CC^t)}
(\det S)^{s/2-3/2}\,dS,\qquad
\Phi_r(C)=K_C(s_r/2)/K_0(s_r/2).
$$
Here $dS$ is Lebesgue measure on the three distinct entries. At $z=w=i$ this is exactly the shape of the coefficient after dividing out the scalar value at zero of the real transform and the finite subgroup factor. The latter is $D_M(-s_r)=\sum_{M\mathbb Z^2\subseteq J\subseteq\mathbb Z^2}[\mathbb Z^2:J]^{-s_r}$. It is uniformly $1+O(e^{-cr})$ since all subgroups of index d in $\mathbb Z^2$ number $\sigma_1(d)$.

We **define** a two-shape deformation by replacing M by $g_z^{-1}M g_w$. This is the natural kernel on the two shape variables. This note does not assume one can recover the projection from a single scalar measurement at unit shape. The variable shapes supply additional information. Nor is the projection an assertion about every term in the unsplit Eisenstein series.

For $q=p^a$ define
$$
\mathcal B_{r,q}(z,w)=\frac1{2\sqrt q}
\sum_{\det M=q}\big(1-p\,1_{p\mid M}\big)
\left|\Phi_r(g_z^{-1} M g_w)\right|^2 .\tag{1}
$$
Here $p\mid M$ means entrywise divisibility. The determinant is positive. The factor two removes $\pm M$. Both restrictions are read off from Smith data. The projected scalar below uses this integral kernel as an operator with measure $d\mu$. The signed subtraction is essential and is more than restricting to matrices of content one.

## 2. Exact Hecke projection

For $a>0$ use instead the radial Gaussian kernel $k_a(z,w)=e^{-a\cosh d(z,w)}$. The identity
$$
\|g_z^{-1} M g_w\|_F^2=2q\cosh d(z,Mw)
$$
follows from the positive determinant and polar decomposition. The value of $|\Phi_r|^2$ is likewise a radial function of this distance at fixed q by orthogonal invariance on both sides.

Let $k_{r,q}(\cosh d)$ be this radial function and put
$$
H_{r,q}(t)=\int_{\mathbb H} k_{r,q}(\cosh d(i,z))\,y^{1/2+it}d\mu(z).
$$
Then
$$
\boxed{\mathcal B_{r,p^a} f
=H_{r,p^a}(t)\big(\lambda_f(p^a)-1_{a\ge2}\lambda_f(p^{a-2})\big)f
=H_{r,p^a}(t)b_f(p^a)f.}\tag{2}
$$
Indeed without the subtraction, decompose the determinant-q matrices modulo sign into right $\Gamma$ cosets. Unfold the w integration in each coset and change variables by the representative. The sum acting on f is $q^{-1/2}\sum f(M^{-1}w)$ over those representatives. Taking adjugates gives the usual left cosets and hence $T_qf$. The radial operator acts on any Laplace eigenfunction by the indicated multiplier: take its circular means, which solve the radial eigenfunction ODE with center value prescribed; use $y^{1/2+it}$ as the model. For the divisible part write $M=pM'$. The action on the half-plane is unchanged, and the real kernel stays at the original determinant parameter q. The ratio of normalizations is $\sqrt{q/p^2}/\sqrt q=1/p$, explaining the coefficient p. This proves (2). All unfoldings converge absolutely for each fixed q by rapid radial decay and boundedness of cusp forms. Including both signs of the determinant indiscriminately could lose odd forms.

For the Gaussian in place of $k_{r,q}$ the integral is elementary. Integrate x first using $\cosh d(i,z)=(x^2+y^2+1)/(2y)$. This gives
$$
H_a(t)=\sqrt{2\pi/a}\int_0^\infty y^{it}e^{-a(y+1/y)/2}\,dy/y
=2\sqrt{2\pi/a}\,K_{it}(a),\tag{3}
$$
where the right side uses the ordinary modified Bessel function.

## 3. Transferring the actual cone kernel

For fixed h and any fixed M,
$$
\left||\Phi_r(C)|^2-e^{-4\pi^2\|C\|_F^2/r}\right|
\ll_{M,h} r^{-1}(1+\|C\|_F^2/r)^{-M}.\tag{4}
$$
Here and below the integer used for a decay exponent is unrelated to the matrix in (1). To prove (4), take the real matrix gamma law at parameter $u=\Re s_r$, set $V=2\pi S/r$, $Z=2\pi^2 CC^t/r$, and tilt by $(\det V)^{i\Im s_r/2}$ of modulus one. Then $\Phi_r$ is the tilted expectation of $e^{-\operatorname{tr}(V^{-1}Z)}$ divided by the mean tilt. We have $\mathbb E V=(u/r)I$, $\mathbb E\|V-I\|_F^2=O_h(1/r)$ and $\Pr(\|V-I\|>1/2)\ll_h e^{-cr}$. Indeed for each fixed unit v, $v^t Vv$ has law $2/r$ times a gamma of shape $u/2$ and rate one by the determinant Laplace transform. The two coordinate vectors and their normalized sum suffice in dimension two. Positive moments of $\operatorname{tr}V$ are bounded. Near I Taylor-expand the tilted integrand through first order. Two derivatives cost at most a fixed polynomial in $\operatorname{tr}Z$ times $O_h(e^{-c\operatorname{tr}Z})$. Off that neighborhood use $\operatorname{tr}(V^{-1}Z)\ge\operatorname{tr}Z/\operatorname{tr}V$ and Cauchy–Schwarz to retain arbitrary polynomial decay. The mean tilt is $1+O_h(1/r)$ by the same argument. This proves (4) after squaring.

Put $a_q=8\pi^2 q/r$. The circular mean of $y^{1/2+it}$ about i has modulus at most one by Cauchy–Schwarz and the mean-value identity for the positive harmonic function y. Integration of (4) with radial measure $2\pi\,d(\cosh d)$ now gives
$$
|H_{r,q}(t)-H_{a_q}(t)|
\ll_{h,M} (r a_q)^{-1}(1+a_q)^{-M}.\tag{5}
$$
In particular no inverse Bessel factor or division near its zeros is needed.

Define the rank-two measurement
$$
\mathcal R_r(f)=\frac1r\sum_{q=p^a}\log p\,
\frac{\sqrt{a_q}}{2\sqrt{2\pi}}\langle\mathcal B_{r,q} f,f\rangle .
$$
Equations (2)–(5) and (A) of the transfer note give
$$
\boxed{\mathcal R_r(f)=U_t(r)+O_{f,h}(\log(2r)/r),\qquad
U_t(Y)=Y^{-1}\sum_q\Lambda_0(q)b_f(q)K_{it}(8\pi^2q/Y).}\tag{6}
$$
Indeed the total error is bounded by a constant times $r^{-3/2}\sum_q\Lambda_0(q)|b_f(q)|q^{-1/2}(1+q/r)^{-M}$. This probes primes at scale r, while the rank-one measurement at rank r probes scale $\sqrt r$. To compare the same prime scale use rank-one dimension $r^2$.



## 4. A signed descent and a limitation

The Mellin multipliers of the two scalar weights, with measure $x^{s-1}dx$, are
$$
m_1(s)=\frac{\Gamma((s+1)/2)\zeta(s+1)}{2(2\pi)^{s+1}},\qquad
m_2(s)=2^{s-2}(8\pi^2)^{-s}
\Gamma((s+it)/2)\Gamma((s-it)/2).
$$
These hold on $\Re s>0$ for real t. Both are nonzero there. Thus the Mellin transform $\int_0^\infty U_t(Y)Y^{-s}dY$ equals $m_2(s)(-L'/L)(s,f)$ for $\Re s>1$, and it detects exactly the same nontrivial zeros in that half-plane's continuation as rank one does. For $1/2\le\theta<1$, $\mathcal R_r=O_{f,h,\epsilon}(r^{\theta-1+\epsilon})$ for every $\epsilon>0$ is equivalent to the absence of zeros with real part greater than $\theta$. Use the same contour and interpolation argument as in the rank-one case. Differentiating the smooth kernel gives $U_t'(Y)\ll_f\log^2(2Y)/Y$ for $Y\ge2$ by (A) and the small- and large-argument Bessel estimates. The lower bound alone suffices by the negative-residue argument, since $m_2(s)>0$ for positive real s.

Put
$$
k_t(v)=\frac1{2\pi i}\int_{(c)}\frac{m_2(s)}{m_1(s)}v^{-s}\,ds,\qquad c>0.
$$
The ratio is holomorphic in $\Re s>0$ and decays at least as a polynomial times $e^{-\pi|\Im s|/4}$ on each fixed vertical strip inside it, at fixed t. Contour shifts give $k_t(v)\ll_{\epsilon,t}v^{-\epsilon}$ near zero and arbitrarily fast power decay at infinity. Mellin inversion gives
$$
K_{it}(8\pi^2x)=\int_0^\infty k_t(v)w(x/v)\,dv/v,\qquad
U_t(Y)=\int_0^\infty k_t(v) S_{b_f}(Yv)\,dv.\tag{7}
$$
The second integral has measure **dv** because $S$ already contains the inverse scale. Both exchanges are absolute by (A) and Gaussian decay. For $t\ne0$ the Bessel function changes sign infinitely often at zero by its small-argument expansion. Since w is positive, no everywhere nonnegative scale kernel can give the first identity. This concerns the universal scalar convolution, not every possible relation between the full automorphic spaces.

For a version directly in terms of the Eisenstein models let $D^*(y)=D_{\lfloor y^2\rfloor}(b_f)$ when $\lfloor y^2\rfloor$ exceeds a fixed threshold depending on h, and zero below. Then
$$
\boxed{\mathcal R_r(f)=\int_0^\infty k_t(v)D^*(rv)\,dv+O_{f,h,\epsilon}(r^{-1+\epsilon}).}\tag{8}
$$
Indeed $S_{b_f}(y)-D^*(y)\ll_{f,h}y^{-2}\log^2(2y)$ above threshold, by the rank-one transfer and differentiation ($S'_{b_f}(y)\ll_f\log(2y)/y$). Below threshold the difference is bounded. Integrate these two errors after $y=rv$ using the estimates for k, and apply (6). This gives a quantitative relation across Fourier ranks with a remainder smaller than the critical-line signal. It also explains why applying positivity to this particular descent does not immediately improve a bound.

## 5. Additional rank-one cancellation from completing a plane

This section is about two **supports within rank one**, distinct from the invertible rank-two block. Write $S(X)=S_{b_f}(X)$ and
$$
M(X)=2\sum_q\frac{\Lambda_0(q)b_f(q)}q w(q/X)^2 .
$$
Then the exact identity
$$
2S(X)+M(X)=\frac{1}{2X^2}
\sum_{v\in\mathbb Z^2\setminus\{0\}}
 A_{b_f}(\gcd(v_1,v_2))e^{-4\pi^2|v|^2/X^2}\tag{9}
$$
simply restores the missing two axes. In the actual transfer model $M(X)$ is approximated by $rD_r^{12}$ after multiplication by $(r-1)|C/C_1|^2/r$ with error $O_{f,h}(r^{-1}\log^2(2X))$ by the proof of (6) in that note. Thus the combination in (9) can be formed at precision well below $X^{-1/2}$.

Put $z=(s+1)/2$ and $B(s)=-L'(s,f)/L(s,f)$. The Mellin transform with $X^{-s}dX$ of (9) is
$$
\frac{\Gamma(z)}{(2\pi)^{s+1}}\zeta(z)L(z,\chi_{-4})B(s).\tag{10}
$$
Initially $\Re s>1$. This follows by summing over $v=qv'$ and using the square-lattice Epstein series. There is a pole at $s=1$ with residue $B(1)/(8\pi)$ when $B(1)\ne0$. At zero the axis multiplier $m_1$ had residue $1/(4\sqrt\pi)$, but the multiplier in (10) is regular. Thus the $B(0)/X$ contribution cancels when B is regular there. This is an exact residue statement and does not assert that these are the only singularities. The additional Dedekind zeta factor in (10) could mask a zero signal unless its nonvanishing is supplied. The axis and Bessel detectors individually have no such ambiguity in $\Re s>0$.

## Sources for the projection

The standard ingredients are the [spherical mean calculation](https://www.math.uni-bonn.de/people/assing/lectures/trace_formula.pdf), the [Hecke pretrace setup](https://users.renyi.hu/~gharcos/supnorm.pdf) and the [Mellin transform of K, DLMF 10.43.19](https://dlmf.nist.gov/10.43.E19). Formula (8) concerns the two specified observables and makes no priority claim for spherical Hecke projection.


## 6. Positive averaging across ranks

There is a way around the sign of $k_t$, if we smooth **both** observables before comparing them. Write $a=8\pi^2$, $b_t(x)=K_{it}(a x)$ in this section only, $g(x)=K_0(x)$, and use multiplicative convolution $(F*G)(x)=\int F(x/v)G(v)\,dv/v$. The two smoothing weights
$$
H=w*g,\qquad P_t=b_t*g
$$
are strictly positive for every $x>0$ and every real t. For H this is immediate. For the other weight the identity is
$$
\boxed{P_t(x)=\int_0^\infty K_{it}(a x/v)K_0(v)\,\frac{dv}v
=\frac12\int_0^\infty e^{-v}K_{it/2}\left(\frac{a x}{2v}\right)^2\,\frac{dv}v.}\tag{11}
$$
Indeed the Mellin transform of the left side is $m_2(s)2^{s-2}\Gamma(s/2)^2$. For the right side use
$$
\int_0^\infty u^{s-1}K_\nu(u)^2du
=2^{s-3}\frac{\Gamma(s/2)^2\Gamma(s/2+\nu)\Gamma(s/2-\nu)}{\Gamma(s)}
$$
for $\Re s>2|\Re\nu|$. This follows by multiplying two Schläfli integrals
$$K_\nu(u)=\tfrac12(u/2)^\nu\int_0^\infty y^{-\nu-1} e^{-y-u^2/(4y)}dy,$$
integrating u, then using the sum and the ratio of the two y variables for the gamma and beta integrals. The scale change contributes $(2/a)^s$ and integration against $e^{-v}$ restores $\Gamma(s)$. The transforms agree. The square is real and cannot vanish for almost all v. Also $0<P_t\le P_0$ by $|K_{it}|\le K_0$. Both H and $P_0$ have at most cubic logarithmic growth at zero and faster than polynomial decay at infinity by their defining integrals.

By commutativity of convolution,
$$
\boxed{\int_0^\infty H(v)U_t(Yv)\,dv
=\int_0^\infty P_t(v) S_{b_f}(Yv)\,dv.}\tag{12}
$$
This is the same weighted prime sum with common test $w*b_t*g$. Its Mellin multiplier is $m_1(s)m_2(s)2^{s-2}\Gamma(s/2)^2$, which has no zeros for $\Re s>0$ and is positive on $s>0$. The same one-sided criterion therefore survives this averaging. The two sides have different known masses, $\int H(v)dv=\pi/96$ and $\int P_t(v)dv=\pi^2/(4a\cosh(\pi t/2))$. They are positive weights, not normalized probabilities.

Let $\mathcal R^*(y)=\mathcal R_{\lfloor y\rfloor}$ above a sufficiently large fixed threshold and zero below. The errors in (6), the derivative bound, and the small-v growth give
$$
\int H(v)\mathcal R^*(Yv)\,dv
=\int P_t(v)D^*(Yv)\,dv+O_{f,h,\epsilon}(Y^{-1+\epsilon}).\tag{13}
$$
For example the error integral on $1/Y\le v\le1$ on the left costs at most $Y^{-1}$ times a fixed power of $\log(2Y)$. The right side costs the same or less. This identity compares explicit finite-rank data with **positive** weights on both sides. The signed dependence on f remains.

### Removing the entrywise subtraction at critical precision

In (1) omit the factor $1-p1_{p\mid M}$ and call the resulting measurement $\mathcal R^+$. The kernel now has nonnegative values at every pair of shapes, and the eigenvalue in (2) uses $\lambda_f(p^a)$. Its difference from the corrected trace vanishes at primes and equals $\lambda_f(p^{a-2})$ otherwise. The elementary degree bound $|\lambda_f(p^j)|\le(j+1)p^{j/2}$ gives
$$
\sum_{p^a\le Z,\ a\ge2}\log p\,|\lambda_f(p^{a-2})|
\ll \sqrt Z\log^3(2Z)
$$
by bounding $p^{(a-2)/2}\le\sqrt Z/p$ and summing $a\le\log Z/\log p$. This works also for the continuous Hecke characters. In the Gaussian kernel use $|K_{it}(x)|\le K_0(x)$ and partial summation. In the cone error (5) one needs a further $q^{-1/2}$ and gets only a power of a logarithm in the partial sum. Thus the cost of using $\mathcal R^{+*}$ instead of $\mathcal R^*$ in (13) is $O_{f,h,\epsilon}(Y^{-1/2+\epsilon})$. The criterion for any $\theta\ge1/2$ survives. This precision does not suffice for reading off individual critical-line residues.

## 7. A counterexample to uniform positivity on the mean-zero quotient

A nonnegative kernel need not be positive semidefinite. Here the failure is large and calculable. Consider the rank-two **Gaussian** operator with the same normalization as (6), no subtraction, integrated in scale against H. Call it $\mathcal A_Y$. On the Eisenstein continuum with parameter t its multiplier is
$$
E_Y(t)=\frac1Y\sum_q\Lambda_0(q)\tau_{it}(q)\,(w*P_t)(q/Y),\quad
\tau_{it}(p^j)=\sum_{\ell=0}^j p^{it(j-2\ell)}.
$$
This is the usual normalized Hecke eigenvalue on the continuous spectrum, or follows directly from the two constant-term powers of an Eisenstein series. The Gaussian kernels are integrable radial operators composed with finite Hecke sums. They have summable operator norms at each fixed Y by rapid decay for $q/Y$ large and the polynomial Hecke degree bound, also after scale integration. For the scale-integrated norm one can dominate by the constant eigenfunction of the nonnegative radial and Hecke kernels; the corresponding Bessel order is $1/2$ and the extra factor at small argument is at most $O(x^{-1/2})$.

For any fixed real c, take $t_Y=c/\log Y$. Then
$$
\boxed{\lim_{Y\to\infty} E_Y(t_Y)=\frac{\cos c}{768}.}\tag{14}
$$
Indeed the powers $j\ge2$ cost $o(1)$ by their count and $|\tau_{it}(p^j)|\le j+1$. On each compact interval in $p/Y$ bounded away from zero, $\tau_{it_Y}(p)=2\cos(t_Y\log p)\to 2\cos c$ uniformly and $w*P_{t_Y}\to w*P_0$ uniformly by dominated convergence. The ordinary prime number theorem applies. For the omitted tails use Chebyshev's bound and the majorant $w*P_0$, of at most polynomial logarithmic growth at zero and rapid decay at infinity. The mass is
$$
\int_0^\infty(w*P_0)(x)dx=m_1(1)m_2(1)\widehat g(1)
=\frac1{48}\frac{\pi}{2a}\frac\pi2=\frac1{1536}.
$$
This proves (14). Continuity in t gives actual $L^2$ spectral packets arbitrarily close to this value. Taking $c=\pi$ rules out even a lower bound tending to zero on the entire orthogonal complement of the constants. In particular an argument via uniform positivity after simply deleting the constant function cannot prove the desired cuspidal estimate.

This obstruction persists for the H-averaged discrete cone operators above. In (5) use $|\tau_{it}(q)|\le a'+1$ for $q=p^{a'}$, with absolute constants uniform in real t. In rounding the scale, $|x K'_{it}(x)|\le xK_1(x)$ follows by differentiating the integral representation. These bounds give $O_h(Y^{-1}\log^C(2Y))$ for the multiplier error uniformly in the real continuum after scale averaging. The obstruction involves parameters approaching zero and says nothing adverse about a fixed cusp form. It isolates an essential next requirement: the argument must see the cuspidal subspace or separate out the full continuous spectrum.


## 8. Removing the continuum without losing cusp forms

The obstruction is not confined to small t. At any fixed real t the same prime number theorem argument gives
$$
E_Y(t)=2\Re\left[Y^{it}m_1(1+it)m_{2,t}(1+it)\widehat g(1+it)\right]+o_t(1).
$$
Here $m_{2,t}$ denotes the multiplier $m_2$ with parameter t. None of these factors vanishes. For any fixed nonzero t there are therefore negative subsequences, even if we restrict Y to integers. An archimedean cutoff alone near a given cusp parameter still leaves continuous packets.

Use the [Lindenstrauss–Venkatesh annihilator, §2](https://arxiv.org/abs/math/0503724)
$$
B_\ell=T_\ell-2\cos\big((\log\ell)\sqrt{\Delta-1/4}\big)
$$
for each prime $\ell$, with normalized Hecke operators. The cosine is entire in $\Delta-1/4$. It exactly matches the Eisenstein eigenvalue at each t and matches the constant eigenvalue $\sqrt\ell+1/\sqrt\ell$. All operators commute. Define
$$
C=\sum_{\ell\ \mathrm{prime}}\ell^{-3} B_\ell^2,\qquad
c_f=\sum_\ell \ell^{-3}|\lambda_f(\ell)-2\cos(t_f\log\ell)|^2.
$$
The degree bound gives norm convergence. We use the standard full-level fact that the cuspidal spectral parameters are real. Every cusp eigenvalue $c_f$ is strictly positive: equality would identify all Euler factors with those of $\zeta(s+it_f)\zeta(s-it_f)$. This product has a pole at $1+it_f$ by nonvanishing on the one-line, or a double pole if $t_f=0$, contradicting entireness. No uniform lower bound on $c_f$ is needed. Hence the kernel of C is exactly the sum of constants and the continuous subspace.

Consider the scalar, defined without choosing a cusp form,
$$
\boxed{\mathcal E(Y)=\sum_\ell\ell^{-3}\|B_\ell\mathcal A_Y\|_{\rm HS}^2
=\sum_f c_f |a_f(Y)|^2,\qquad
a_f(Y)=\frac1Y\sum_q\Lambda_0(q)\lambda_f(q)(w*P_{t_f})(q/Y).}\tag{15}
$$
The Hilbert–Schmidt norm squares integrate the absolute squares of the filtered kernels over the product quotient, including the cusp. The spectral equality follows from (2) with the subtraction omitted, applied to the Gaussian. Finiteness is proved below. The prime $\ell$ used for filtering is independent of the shell q.

**Criterion.** For $1/2\le\theta<1$ the following assertions are equivalent.

1. Every level-one Hecke–Maass cusp L-function is zero-free in $\Re s>\theta$.
2. For every $\epsilon>0$, $\mathcal E(Y)\ll_\epsilon Y^{-2(1-\theta)+\epsilon}$ for $Y\ge2$.

In particular the GRH target is $Y^{-1+\epsilon}$. Statement 2 implies 1 by isolating each positive summand, removing the prime-power correction at cost $O_f(Y^{-1/2}\log^C(2Y))$, and using the nonvanishing multiplier in (12). This direction involves no exchange of residues over an infinite family.

**Uniform estimates for the reverse direction.** In each summand replace $\lambda_f(q)$ by $b_f(q)$, denoting the resulting eigenvalue by $a_f^0(Y)$. In the integral for $K_{it}(x)$ translate the full integration line by $i\varphi\operatorname{sign}t$ with $0<\varphi<\pi/2$, obtaining
$|K_{it}(x)|\le e^{-\varphi |t|}K_0(x\cos\varphi)$.
The prime-power estimate in §6 therefore gives
$$
|a_f(Y)-a_f^0(Y)|\ll_\varphi e^{-\varphi |t_f|}Y^{-1/2}\log^C(2Y).
$$
The same argument and the degree bound give a crude $O(e^{-\varphi|t_f|}(1+Y)^2)$ estimate for $a_f$, which proves square summability by the Weyl upper bound $\#\{t_f\le R\}=O((1+R)^2)$.

For $a_f^0$, Mellin inversion on the line two has integrand
$$
Y^{s-1}m_1(s)m_{2,t_f}(s)\widehat g(s)(-L'/L)(s,f).
$$
In any fixed closed vertical strip inside $\Re s>0$ the product of the three multipliers is bounded by $O(e^{-c(|\Im s|+|t_f|)})$ for some $c>0$ by Stirling. Under assertion 1 shift to $\theta+\epsilon'$ with small fixed $\epsilon'>0$. The local partial fraction bound gives logarithmic or polynomial growth for the logarithmic derivative uniformly in $|t_f|+|\Im s|$ at this fixed distance from zeros. For instance the unit-window zero count is $O(\log(3+|t_f|+|\Im s|))$ by the completed log derivative at $2+i\Im s$ and Stirling. Subtract its partial fractions there to bound the distant-zero tails by a sum of reciprocal squares. No trivial gamma pole occurs in this strip. Absorbing logarithms into the exponential gives $a_f^0(Y)\ll_{\epsilon'} e^{-c'|t_f|}Y^{\theta-1+\epsilon'}$. Sum the squares and take $2\epsilon'<\epsilon$. This proves assertion 2.

**An unconditional benchmark.** The classical [Hoffstein–Ramakrishnan Theorem C(3)](https://www.its.caltech.edu/~dinakar/papers/siegelZeros%26CuspForms-HR.pdf) gives a uniform standard zero-free region for these forms. It yields
$$
\mathcal E(Y)\ll \exp(-c\sqrt{\log Y})\qquad(Y\ge2).\tag{16}
$$
In fact for this smooth test one can improve the exponent. Put $L=\log(3Y)$, take $|t_f|\le L^2$ and truncate the line two at heights $\pm L^2$. Shift that rectangle to $1-c_0/\log(3L)$ with $c_0$ small. The conductor parameter of a level-one form in this range is polynomial in L. The region cited above therefore leaves distance $\gg1/\log(3L)$ from zeros throughout the rectangle, using the region up to height $L^2+1$. The local partial fractions cost at most $O(\log^2(3L))$. The horizontal and original tail terms cost $O(e^{-cL^2}Y)$ times an exponential in $-|t_f|$ after reducing c. For $|t_f|>L^2$ use the crude bound. Summing gives the sharper
$$
\boxed{\mathcal E(Y)\ll\exp\left(-c_1\frac{\log(3Y)}{\log(3\log(3Y))}\right).}\tag{17}
$$
This is a consequence of a known zero-free region. It is slower than every fixed power asymptotically.

### Replacing the Gaussian by the finite cone measurement

The same criterion and benchmark hold for $\mathcal A_Y$ constructed from $\mathcal R^{+*}$ with smoothing H. To justify this in Hilbert–Schmidt norm, (5) may be multiplied by $(1+|t|)^{-M'}$ for each fixed $M'$, with constants depending on $M'$. Here are details. In (4) choose $C=\sqrt q\,\mathrm{diag}(e^{d/2},e^{-d/2})$, where d is distance. The same error bound holds after any fixed number of d derivatives, since the differentiated exponential has polynomial factors in the two positive diagonal contributions to $\operatorname{tr}(V^{-1}Z)$; their sum times exponential decay absorbs all such polynomials. The Taylor argument in V on its good set is uniform with these derivatives. Both functions are even in d. Applying the radial Laplacian $-(\partial_d^2+\coth d\,\partial_d)$ repeatedly preserves the bound. Near zero use $F'(d)/d=\int_0^1 F''(ud)\,du$ for even F; the weights $1+a_q\cosh d$ are comparable on $0\le d\le1$. Integration by parts against the radial eigenfunction yields the extra powers of $(1/4+t^2)^{-1}$, with vanishing boundary terms. Using the elementary bound $|\lambda_f(q)|\le d(q)\sqrt q$ in (5) now gives an error $O_{h,\epsilon,M'}((1+|t_f|)^{-M'}r^{-1/2+\epsilon})$ after summation. Rounding the Gaussian scale costs the same by differentiating the translated integral above. Integration against H preserves this error order, and the omitted tiny scales cost $O_{h,\epsilon}(Y^{-1+\epsilon})$ with rapid spectral decay. Thus the two square roots of the filtered energies differ by at most $O_{h,\epsilon}(Y^{-1/2+\epsilon})$, as needed.

This construction removes the explicit continuous-spectrum obstruction. A new geometric proof of a fixed power saving in (15), independent of an assumed fixed strip, remains open.


## 9. An exact growth exponent and a test for one zero

Here is a sharper formulation than the pointwise equivalence. Let
$$
M_f(s)=m_1(s)m_{2,t_f}(s)2^{s-2}\Gamma(s/2)^2,\qquad
J(R)=\int_1^R\mathcal E(Y)\,dY,\qquad
\Theta=\sup_{f,\rho}\Re\rho,
$$
where the supremum runs over level-one Hecke–Maass cusp forms and their nontrivial standard L-function zeros. By the functional equation $1/2\le\Theta\le1$. The following statements use the Gaussian or the finite cone energy, with the same answer.
$$
\boxed{\lim_{R\to\infty}\frac{\log(1+J(R))}{\log R}=2\Theta-1.}\tag{18}
$$
More precisely, a single zero $\rho=\beta+i\gamma$ with $\beta>1/2$ gives
$$
J(R)\gg_{f,\rho} R^{2\beta-1}
$$
for **all sufficiently large R**. No rightmost-zero assumption, spacing hypothesis or simplicity is required. For the cone version constants may also depend on h.

### Proof of the lower bound

Fix this f and let m be the multiplicity. Choose a sufficiently large integer N and define
$$
\Psi(s)=\frac{L(s,f)}{(s-\rho)^m(s+2)^N},\qquad
\psi(v)=\frac1{2\pi i}\int_{(2)}\Psi(s)v^{-s}\,ds.
$$
The singularity at $\rho$ is removable and $\Psi(\rho)\ne0$. On $1/4\le\Re s\le2$ take N large enough for $O_f((1+|\Im s|)^{-3})$ decay by standard polynomial vertical-strip growth. For $v>1$ shift the contour arbitrarily far right. Absolute convergence makes L uniformly bounded there, and integration of the denominator gives at most a polynomial in the new real part times $v^{-\Re s}$. Thus $\psi$ is supported in $(0,1]$. Shifting left to $1/4$ gives $\psi(v)\ll v^{-1/4}$ at zero. In particular $\psi\in L^2(dv)$ and its Mellin transform is $\Psi$ on $\Re s>1/4$.

Use the corrected eigenvalue $a_f^0$ of §8, with coefficient $b_f(q)$ rather than $\lambda_f(q)$. Mellin inversion gives
$$
\int_0^1\psi(v)a_f^0(Rv)\,dv
=\frac1{2\pi i}\int_{(2)}R^{s-1}M_f(s)
\frac{-L'(s,f)}{(s-\rho)^m(s+2)^N}\,ds .
$$
The factor $v^{s-1}$ in this identity explains the measure dv. All other zeros cancel algebraically. The contour shifts to $1/4$ with just one simple pole, even when m is large. Its residue is
$$
-m M_f(\rho)\Psi(\rho) R^{\rho-1}.
$$
It is nonzero by the gamma and zeta factors. The new integral is $O_{f,\rho}(R^{-3/4})$. Passing to $a_f$, or the finite cone measurement, costs $O_{f,\rho,\epsilon}(R^{-1/2+\epsilon})$ by §§6–8 and the bound on $\psi$. The range $v<1/R$ costs $O(R^{-3/4})$ since the eigenvalues stay bounded at small scales. Take $\epsilon<\beta-1/2$. Cauchy–Schwarz now gives
$$
R^{\beta-1}\ll_{f,\rho}\left|\int_{1/R}^1\psi(v)a_f(Rv)\,dv\right|
\le \|\psi\|_2\left(\frac{J(R)}{R c_f}\right)^{1/2}.
$$
This proves the asserted lower bound. It is a test constructed with knowledge of a putative zero, not an algorithm for locating one.

Taking the supremum gives the lower limit in (18), including the trivial case $\Theta=1/2$. The upper limit follows by integrating the criterion in §8 at $\theta=\Theta$ if $\Theta<1$, and from (17) otherwise. In particular subpolynomial growth $J(R)=O_\epsilon(R^\epsilon)$ for all $\epsilon>0$ is already equivalent to GRH for the family. One fixed estimate $J(R)\ll R^{1-\delta}$ would give $\Theta\le1-\delta/2$.

## 10. The endpoint and a mean that counts multiplicities

Under GRH for the specified family there is **no epsilon loss** in the pointwise bound. Moreover
$$
\mathcal E(Y)\ll Y^{-1},\qquad
J(R)=\mathfrak C\log R+o(\log R),\quad 0<\mathfrak C<\infty .\tag{19}
$$
Write $m_f(\gamma)$ for the order at $1/2+i\gamma$, set to zero when there is no zero. With the **unsubtracted** shells of (15), the constant is
$$
\mathfrak C=\sum_f c_f\left[
\left|\left(\tfrac12-m_f(0)\right)M_f(1/2)\right|^2
+\sum_{\gamma\ne0}m_f(\gamma)^2|M_f(1/2+i\gamma)|^2
\right].\tag{20}
$$
The inner sum lists distinct nonzero ordinates of both signs. The one-half shift is a prime-square contribution. It prevents a central cancellation even if the root number is positive.

**Uniform explicit formula.** Under the stated hypothesis shift the corrected integral from two to $1/4$. At that line the local partial fraction bound is uniform up to a power of $\log(3+|t_f|+|\Im s|)$, since the distance to the critical line is fixed. To perform the shift for each f choose heights in $[n,n+1]$ separated from the zero ordinates by $\gg1/\log(3+n+|t_f|)$, using the unit-window zero count. Exponential decay of $M_f$ kills the horizontal integrals. The result is
$$
\sqrt Y\,a_f^0(Y)=-\sum_\gamma m_f(\gamma)M_f(1/2+i\gamma)e^{i\gamma\log Y}
+O(e^{-c|t_f|}Y^{-1/4}).
$$
The series of absolute values is $O(e^{-c|t_f|})$ by Stirling and the same zero count, after decreasing c. All estimates here are for $Y\ge2$.

**Returning the prime squares.** Put $V_t=w*P_t$. The difference $\sqrt Y(a_f-a_f^0)$ contains
$$
\frac1{\sqrt Y}\sum_p\log p\,V_{t_f}(p^2/Y)
\longrightarrow\int_0^\infty V_{t_f}(u^2)\,du
=\tfrac12 M_f(1/2)
$$
by the ordinary prime number theorem. The bound is $O(e^{-c|t_f|})$ by Chebyshev and the translated K integral. For the higher powers use the [Kim–Sarnak bound](https://aif.centre-mersenne.org/article/AIF_2019__69_4_1459_0.pdf) $\vartheta=7/64$. The individual correction $\lambda_f(p^{a-2})$ is $O((a+1)q^\vartheta)$ for $a\ge3$. There are $O(Z^{1/3}\log(2Z))$ such powers below Z. Thus their contribution is $O_\epsilon(e^{-c|t_f|}Y^{-1/2+1/3+\vartheta+\epsilon})$, which tends to zero. This use of a pointwise Satake bound is separate from the rank-one transfer.

For the finite cone variant the same bound on $\lambda_f(q)$ improves the normalized error of §8 before the square-root rescaling to $O_{h,\epsilon,M'}((1+|t_f|)^{-M'}Y^{-1+\vartheta+\epsilon})$. To see this directly, sum (5) with the factor $\sqrt{a_q}$ against $d(q)q^\vartheta\log q/Y$, using $d(q)\ll_\epsilon q^\epsilon$, then smooth over scales. Rounding uses the derivative bound with the same Hecke estimate. Hence after rescaling the error tends to zero with a square-summable uniform majorant.

**Averaging.** The expansions of $\sqrt Y\,a_f$ now have a bounded, square-summable envelope in f. They imply the pointwise bound in (19). Average their squared moduli in $dY/Y$ and use orthogonality of the distinct exponentials in $\log Y$ in the long-interval limit. Absolute convergence for each f and the Weyl upper bound justify passing both sums through the limit. This proves (20). Its central summand is strictly positive for each f since $m_f(0)$ is integral and $M_f(1/2)>0$.

**Dichotomy.** Either the logarithmic asymptotic (19) holds or one zero forces at least a fixed positive power of growth for J at every sufficiently large cutoff. In particular $J(R)\gg\log R$ holds without assuming GRH, by this case split. The unknown issue is the upper bound. An independent proof of $J(R)\ll\log R$ would settle the stated family. Neither the zero-isolating test nor the conditional asymptotic supplies that proof.


## 11. Localizing the test and sampling at integer scales

An individual off-line zero forces the same lower bound in a much smaller interval. For some fixed $D=D(f,\rho)>0$,
$$
\boxed{\int_{R/(D\log^2 R)}^R\mathcal E(Y)\,dY
\gg_{f,\rho} R^{2\beta-1}.}\tag{21}
$$
The important point is that the Mellin test may depend on the cutoff R, while its norm and its value at the selected zero remain under control.

**Construction.** Take a nonnegative, nonzero smooth function $h_0$ compactly supported in $(1/2,1)$ and let H here denote the Mellin transform of $v^{-i\gamma}h_0(v)$. In particular $H(\rho)>0$. With $n=\lfloor\log R\rfloor$ replace the test multiplier of §9 by
$$
\Psi_n(s)=\frac{L(s,f)H(s)}{(s-\rho)^m}
\left(\frac{8n}{8n+s}\right)^{8n}.
$$
On $\Re s\ge1/4$ the last factor has modulus at most one. Thus the inverse Mellin kernel $\psi_n$ is supported in $(0,1]$, is uniformly $O_{f,\rho}(v^{-1/4})$ there and has bounded $L^2(dv)$ norm. Also $\Psi_n(\rho)\to L^{(m)}(\rho,f)H(\rho)e^{-\rho}/m!\ne0$. The residue calculation and the error terms of §9 are uniform in n.

Shift the kernel inversion to $\Re s=-n$. No pole is crossed. On this line $|H(s)|\ll2^n$. The degree-two functional equation gives
$$
|L(-n+iu,f)|\le [C_f(n+|u|)]^{2n+1}.
$$
Indeed the two gamma quotients have, after conjugation in modulus, real parts differing by $n+1/2$ in each quotient. Use the gamma recurrence for n steps and the bounded half-step ratio on a fixed line, or reflection and Stirling. More explicitly each ratio reduces in modulus to
$|\Gamma((1+n+\kappa+iv)/2)/\Gamma((-n+\kappa+iv)/2)|$
with $\kappa=0,1$, $v=u\pm t_f$. Reflection bounds the reciprocal denominator by $|\Gamma((2+n-\kappa-iv)/2)|e^{\pi|v|/2}/\pi$ up to an absolute constant. Stirling in the right half-plane cancels this exponential up to $e^{O(n)}$ since $|v|(\pi/2-\arctan(|v|/(n+O(1))))=O(n+1)$. The dual Dirichlet series is absolutely bounded. The last factor of $\Psi_n$ contributes
$(8/7)^{8n}(1+u^2/(7n)^2)^{-4n}$.
After integrating in $u/n$, absorbing polynomial and fixed exponential factors, this proves
$$
|\psi_n(v)|\le (C_{f,\rho} n^2 v)^n.
$$
For each shift, horizontal edges vanish by rapid strip decay of H. Taking D large makes the kernel $O(R^{-2})$ on $0<v<1/(D\log^2 R)$. The eigenvalues are bounded there as functions of $Y=Rv$ by (17) and the small-scale estimate. The remaining Cauchy–Schwarz argument gives (21). This reasoning does not require an effective value of D for the family.

**Integer-scale consequence.** For any fixed $\eta>0$ set $U_R=R/(\log R)^{2+\eta}$ and
$$
J_\eta^{\rm disc}(R)=\sum_{U_R\le j\le R,\ j\in\mathbb N}\mathcal E(j).
$$
Then
$$
\lim_{R\to\infty}\frac{\log(1+J_\eta^{\rm disc}(R))}{\log R}=2\Theta-1.
$$
To see this, write the Gaussian spectral vector as $(\sqrt{c_f}\,a_f(Y))_f$. Its derivative in $Y$ has $\ell^2$ norm $O_\epsilon(Y^{-1+\vartheta+\epsilon})$ by the bound for $\lambda_f(q)$, the differentiated translated Bessel integral and Weyl counting. The bound for the differentiated common kernel follows by differentiating the Bessel factor before convolution, using $xK_1(x)$ at the rescaled argument. Replacing the vector on each unit interval by its value at the left endpoint therefore costs $o(1)$ in $L^2([U_R,R];\ell^2)$ since $2\vartheta<1$. The finite cone vectors differ by the same order in norm at each scale by §10. The two partial intervals at the ends cost $o(1)$ by (17). Thus the square roots of the discrete and continuous window energies differ by $o(1)$. Apply (21), since $(\log R)^\eta$ eventually exceeds each fixed D. The upper limit follows from §8.

**Critical case on short windows.** Under GRH the expansion in §10 is a uniformly convergent series of vector exponentials in $\log Y$, up to a norm error tending to zero. Indeed its coefficients are absolutely summable even after summing over f by exponential decay. The same averaging argument holds on any translates of intervals with lengths tending to infinity, by first keeping finitely many frequencies. Consequently
$$
J_\eta^{\rm disc}(R)\sim(2+\eta)\mathfrak C\log\log R.
$$
On the other hand each off-line zero forces growth at least $R^{2\beta-1}$ in this same moving window. This gives a test with an explicit family-independent cutoff and no dependence on the early ranks.

## 12. The remaining geometric question

Can one bound the sum of the squared norms in (15) over the window of §11 directly on the product of modular surfaces? Squaring introduces pairs of determinant shells and the cross terms of the Hecke–wave filter. Estimating each of the four expanded terms before cancellation risks restoring the continuum of §7 or even an infinite Hilbert–Schmidt norm. A useful next experiment is to truncate the modular cusp at finite height, keep the combination intact, and prove uniform bounds for **pairs** of shells as the height increases. A power saving for those sums would be new arithmetic input. Formula (21) is a lower-bound diagnostic for such an argument, not that input.

