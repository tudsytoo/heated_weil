# A Hecke-weighted filtration of rank-one Eisenstein coefficients

Working proof · 17 December 2026

## Status and scope

This note treats the **explicit depth-one coefficient model** below. The estimates for that model do not require the large-rank arguments in R, the growing-depth argument, or any hypothesis on zeros. Identifying the model with the specified branches of the original Eisenstein expansion uses the project's corank formula. No assertion about all middle projection ranks is needed. Graph filtration explains the source of the multiplier. Only the right-block convention is used below.

Take the Maass form $f$ to be level one, cuspidal, a simultaneous Hecke eigenform, with unitary normalization and trivial central character. Put $b_f(p^a)=\alpha_p^a+\beta_p^a$, $\alpha_p\beta_p=1$. These traces are real. The letter $h$ is an independent fixed nonreal number with $0<\Re h<1$. All asymptotics are for large integer $r$, with $X=\sqrt r$. Write $\Lambda_0(p^a)=\log p$ for the von Mangoldt function and $\Lambda_0(n)=0$ otherwise. Write $G(s)=\pi^{-s/2}\Gamma(s/2)$ and $\Lambda(s)=G(s)\zeta(s)$.

## 1. Coefficients and coherent normalization

Write a nonzero integral rank-one frequency as $N=n u v^t$ with primitive integral columns $u,v$, and $|n|=\operatorname{cont} N$ the gcd of the entries. Put $A=|u|$, $B=|v|$ and $R=|n|AB=\|N\|_F$. Define
$$
p_b=r-h-2b,\quad y_b=p_b+b,\quad
K_R(s)=\int_0^\infty e^{-\pi(T+R^2/T)}T^{s}\,dT/T.
$$
For a lattice L set $H_1(L,z)=G(z)\sum_{w\in L\setminus0}|w|^{-z}/2$, continued by Poisson summation. With $L_u=\mathbb Z^r\cap u^\perp$ and $L_u^*$ its Euclidean dual in its span, put
$$
F_0(u,z)=A^{-z},\qquad F_1(u,z)=A^{-z}H_1(L_u^*,z).
$$
Use the two upper terms of R (1),
$$
Q_b(N;h)=\frac{F_b(u,y_b)F_b(v,y_b)\sigma_{-p_b}(|n|)K_R(p_b/2)}
{\prod_{j=1}^{1+2b}\Lambda(p_b+j)},\qquad b=0,1,
$$
where $\sigma_s(m)=\sum_{d\mid m}d^s$. Let $Q=Q_0+Q_1$. One can also include the two reflected terms $Z_r(2-h)Q(N;2-h)/Z_r(h)$ with $Z_r(h)=\prod_{j=2}^{r+1}\Lambda(j-h)$, interpreting the quotient by continuation. The formulas for $Q_b$ define the model independently of any unfolding.

Define
$$
C_0=G(p_0)/\Lambda(p_0+1),\qquad
C_1=(r-1)^2\frac{G(p_1)\Lambda(p_1+1)}
{\Lambda(p_1+2)\Lambda(p_1+3)},\qquad C=C_0+C_1.
$$
Stirling gives $C_0=\sqrt{2\pi/r}(1+O_h(r^{-1}))$ and $C_1=4\pi^2(1+O_h(r^{-1}))$. The phase and cross term are included by dividing by $|C|^2$.

On the matrix torus with Haar probability let $F$ have Fourier coefficients Q on rank one and zero otherwise. Let $P_q$ average translations by matrices with entries in $q^{-1}\mathbb Z/\mathbb Z$. Its Fourier multiplier is $1_{q\mid n}$. For any function b on prime powers put
$$
A_b(n)=\sum_{q\mid n}q\Lambda_0(q)b(q),\qquad
D_r(b)=\frac{\sum_q q\Lambda_0(q)b(q)\|P_qF\|_2^2}{2r^2 |C|^2 X^2}.
$$
Here and below sums over q are over positive prime powers. The rank-one filtration jump at q on $[I\mid N]$ equals $1_{q\mid n}$ by Smith normal form. Thus this is the same geometric test for every f.

## 2. Quantitative theorem

Suppose
$$
\sum_{q\le Y}\Lambda_0(q)|b(q)|\ll_b Y\log(2Y)\quad (Y\ge1).\tag{A}
$$
Then
$$
\boxed{D_r(b)=S_b(X)+O_{h,b}\big(X^{-2}\log^2(2X)\big),\qquad
S_b(X)=\frac1{X^2}\sum_{n\ge1} A_b(n)e^{-4\pi^2 n^2/X^2}.}\tag{1}
$$
This applies to $1,b_f,|b_f|^2$ and their fixed linear combinations. Indeed the full unramified Rankin–Selberg logarithmic derivative has coefficients $\Lambda_0(q)|b_f(q)|^2$. At $s=1+1/\log(2Y)$ it is $O_f(\log(2Y))$ by the simple pole. Positivity bounds its partial sum after multiplying by $Y^s$. Absolute convergence for real $s>1$ also follows from the nonnegative log series and Landau's theorem since $L(s,f\times\bar f)$ has positive Dirichlet coefficients and is regular there. Use $2|b_f|\le 1+|b_f|^2$. No pointwise Ramanujan estimate is needed. For level one the Euler identity is $L(s,f\times\bar f)=\zeta(2s)\sum |\lambda_f(n)|^2 n^{-s}$.

**Why this accuracy matters.** Normalizing by the limit $4\pi^2$ instead of C costs a relative term of order $X^{-1}$. The remaining $X^{-2}$ scale uses the divisibility condition on the off-axis frequencies as well as a second-order gamma estimate. The implied constant in (1) for $b_f$ is not asserted uniform in f. The companion note treats families separately.

## 3. Concentration on one or two coordinate directions

Here is an independent fixed-dimensional argument for the coefficient estimates needed in (1). Set $\sigma=r+2$. If W is a rational plane, H(W) is the covolume of its primitive integral lattice. In dimensions $j=1,2$,
$$
\sum_{\dim W=j,\ H(W)>1} H(W)^{-\sigma}\ll e^{-cr}. \tag{2}
$$
Indeed in a pivot chart $(I_j,Y)$ let J be the integrality domain in $\mathbb Z^j$, of index q. Then $H=q\det(I+YY^t)^{1/2}$. At fixed J enlarge to all $r-j=m$ columns in $J^*$. Integrating against the positive definite matrix gamma law proportional to
$e^{-\pi\operatorname{tr}S}(\det S)^{(\sigma-j-1)/2}dS$
bounds the contribution by $q^{-\sigma}\mathbb E\Theta_{J^*}(S)^m$, where $\Theta_L(S)=\sum_{v\in L}e^{-\pi v^tSv}$. The integral follows by replacing S with its congruence by $(I+YY^t)^{1/2}$. For $q=1$ remove $Y=0$.

Cholesky decomposition $S=LL^t$ gives independent diagonal squares $T_i$ of shapes $(\sigma-i+1)/2$ and rate $\pi$. Summing shifted one-dimensional Gaussians successively gives $\Theta_{\mathbb Z^j}\le\prod_i\theta(T_i)$ where $\theta(t)=\sum_{a\in\mathbb Z}e^{-\pi t a^2}$. For shape $a_i$ as above, $\mathbb E\theta(T_i)^m=1+O(e^{-cr})$. Above a small fixed $\eta r$ this is immediate. Below it use $\theta(t)\le 1+t^{-1/2}$, giving the bound
$2^m[\Pr(T_i<\eta r)+\pi^{m/2}\Gamma(a_i-m/2)/\Gamma(a_i)]$.
The first probability beats $4^{-m}$ by choosing $\eta$ small, and $a_i-m/2$ is fixed and positive.

For $q>1$ the coset bound $\Theta_{J^*}/q\le\Theta_{\mathbb Z^j}$ follows by Poisson. Except on an event of probability $O(e^{-cr})$, $S\ge c_0 r I$ by gamma tails for the fixed-dimensional Cholesky entries (strict lower entries are Gaussian). Some coordinate of $J^*/\mathbb Z^j$ projects onto a group of order $a\ge2$ with equal fibers. Thus on the good event $\Theta_{J^*}/q\le\theta(c_0r)^{j-1}\theta(c_0r/a^2)/a\le1/2+O(r^{-1/2})$. On the bad event bound the normalized m-th moment by the bad probability plus $\mathbb E(\Theta_{\mathbb Z^j}^m-1)$. The remaining sum over sublattices is $\sum_J q^{m-\sigma}=\prod_{i=3}^{j+2}\zeta(i)$ by Hermite normal form. The polynomial number of charts is harmless. This proves (2), also with ambient r replaced by $r-1$.

Write $m_u$ for the number of coordinate two-planes containing u. It is $r-1,1,0$ according as the support size is one, two, or larger. Let $W_u^\circ$ be the sum in (2) over noncoordinate two-planes containing u. We need
$$
\left|F_1(u,y_1)/\Lambda(y_1)-m_u\right|^2
\le r^{O_h(1)}(1+A)^{O_h(1)} W_u^\circ. \tag{3}
$$
For $\Re z>r$ the divided function equals the sum of $H(W)^{-z}$ over two-planes containing u. Project modulo the primitive line to see this, counting unoriented primitive vectors of $L_u^*$. Apply three lines on $[-2,\sigma]$ to $F_1(u,z)-m_u\Lambda(z)$ after multiplying by
$\prod_{i\in\{0,1,r-1\}}(z-i)/(2\sigma-i-z)$.
Poisson continuation of the rank-one Epstein sum has only possible simple poles at $0,r-1$, and the completed zeta has only $0,1$. The cleared function is bounded on the closed strip for fixed r and lattice by splitting its theta integral at one. The right boundary bound is $\Lambda(\sigma) W_u^\circ$. The left bound is
$A^3\Lambda(r+1)O(r)+m_u\Lambda(3)$
by the Epstein reflection $F_1(u,z)=A^{1-z}H_1(L_u,r-1-z)$ and (2) for lines in dimension $r-1$ after an injective coordinate projection of $L_u$. Such projection decreases lengths and the full vector sum is bounded by that on the integer lattice. Undoing the multiplier and the gamma ratio costs a polynomial at $y_1=r-1-h$. The exponent on $W_u^\circ$ after squaring exceeds one for large r. This proves (3), also for $2-h$.

For $b=0$ the squared noncoordinate error is bounded by $A^{-\sigma}$ on nonaxis lines since $2\Re p_0\ge\sigma$. In particular after coherent summation we may replace $F_0$ by the axis indicator and $F_1/\Lambda$ by $m_u$, at exponentially small cost in squared norm with any fixed polynomial weight in R. To see this, majorize the squared product error by expanding one error weight and one full weight, using (3) or its line counterpart. Sum over the containing planes first. For any fixed pair of planes of dimensions at most two, pivot entries determine N, so at most $(1+2Y)^4$ integral matrices of norm at most Y occur. At least one plane sum gains $e^{-cr}$ by (2), the other costs a polynomial. The normalized kernel $K_R(p_b/2)/G(p_b)$ is $\ll_{h,M}(1+R/X)^{-M}$ for every fixed M by gamma moments. All remaining factors after extracting the gamma normalizations are polynomial in r and R by Stirling and $|\sigma_{-p_b}(|n|)|\le\zeta(\Re p_b)$. Dyadic summation with M large proves the claim. Cauchy–Schwarz handles interference. The reflected terms obey the same polynomial bounds before the factor $|Z_r(2-h)/Z_r(h)|\le e^{-(1-\Re h)r\log r+O_h(r)}$, by multiplying the shifted Stirling ratios (any zero in the numerator only helps).

## 4. The extra factor from divisibility

Uniformly in $R\ge0$ and for any fixed M,
$$
\frac{K_R(p_b/2)}{G(p_b)}
=e^{-2\pi^2 R^2/r}+O_{h,M}\left(r^{-1}(1+R/X)^{-M}\right). \tag{4}
$$
To verify it, take T gamma of shape $\Re p_b/2$ and rate $\pi$, $U=2\pi T/r$, $v=\Im p_b/2$. The ratio is $\mathbb E[U^{iv}e^{-z/U}]/\mathbb E U^{iv}$ with $z=2\pi^2 R^2/r$. On $[1/2,2]$ use Taylor to first order at one. The first two derivatives are $O_{h,M}((1+\sqrt z)^{-M})$. Use $\mathbb E(U-1)=O_h(r^{-1})$ and $\mathbb E(U-1)^2=O_h(r^{-1})$. On the complement use the exponential gamma tail, Cauchy–Schwarz and bounded fixed positive moments to retain polynomial decay in $\sqrt z$. The denominator is $1+O_h(r^{-1})$.

On the axes the coordinate amplitude is therefore
$C e^{-2\pi^2 n^2/r}+O_{h,M}(r^{-1}(1+|n|/X)^{-M})$ since the divisor sums differ from one exponentially little. Off axis, for support sizes $s,t\in\{1,2\}$, only $b=1$ contributes and the amplitude is $O_{h,M}(r^{2-s-t}(1+R/X)^{-M})$. For any $Y\ge1$,
$$
\sum_{n\le Y} A_{|b|}(n)\le Y\sum_{q\le Y}\Lambda_0(q)|b(q)|\ll_b Y^2\log(2Y).
$$
For a fixed nonaxis support of size $m=st\ge2$, counting even matrices of unrestricted rank on that support gives
$$
\sum_{0<R\le Y} A_{|b|}(\operatorname{cont} N)
\le (3Y)^m\sum_{q\le Y}\frac{\Lambda_0(q)|b(q)|}{q^{m-1}}
\ll_b Y^m\log^2(2Y).
$$
For the first inequality every entry is a multiple of q, with at least one nonzero. Partial summation of (A) proves the last bound. After summing the $O(r^{s+t})$ supports, dividing by the normalization and summing shells, this costs
$$
\ll r^{4-s-t}X^{st}r^{-3}\log^2(2X)
=r^{-1}\log^2(2X)
$$
in each nonaxis case. The two signs and $r^2$ placements on axis give exactly (1). This is stronger than estimating the multiplier by its pointwise maximum.

**Useful uniform version.** Define $w(x)=x\sum_{m\ge1}e^{-4\pi^2m^2x^2}$ and
$$
w_r(q)=\frac{q}{2r^2|C|^2 X}\|P_q F\|_2^2.
$$
For every fixed M and every positive integer q,
$$
|w_r(q)-w(q/X)|\ll_{h,M}(r^{-1}+(X q)^{-1})(1+q/X)^{-M}.\tag{5}
$$
On the axes sum the error in (4) over the progression with step q. For support $(1,2)$ or $(2,1)$, the weight before counting is $O(q/(rX))$ and there are $O((X/q)^2)$ points with rapid-decay adjustment. For $(2,2)$ use $O(q/(r^2 X))$ times $O((X/q)^4)$. When $q>X$, sum the decaying lattice majorant with four extra powers and use $R\ge q$. The exponentially small errors of §3 allow the same decay by applying larger polynomial weights. This proves (5). It applies to the coefficients themselves, independently of f.

## 5. A secondary coefficient from off-axis frequencies

There is a more precise statement at fixed f. Write
$$
B(s)=\sum_q \Lambda_0(q)b(q)q^{-s}
=\frac{c_b}{s-1}+d_b+O(s-1)
$$
near one. Assume (A) and that, after subtracting the possible pole, B extends continuously to the line $\Re s=1$ with polynomial growth uniformly on $1\le\Re s\le 2$. This follows for $-\zeta'/\zeta$ and the logarithmic derivative of a fixed level-one cusp form from the standard zero-free region at large heights, the local partial fraction formula and nonvanishing on the line. A possible fixed exceptional zero strictly below one does not matter. Equivalently these boundary facts may be taken as analytic inputs. Put
$$
W(x)=x^2\left(\sum_{m\ne0}e^{-4\pi^2m^2x^2}\right)^2,\qquad
W_0=\frac1{4\pi},\quad
J=\int_0^\infty \big(W(x)-W_0\,1_{x<1}\big)\frac{dx}{x}.
$$
If $D_r^{12}$ denotes the part of D on supports $(1,2),(2,1)$ together, then
$$
rD_r^{12}(b)=\frac{c_b\log X+d_b}{8\pi}+\frac{c_b J}2+o(1). \tag{6}
$$
In fact the entire correction satisfies
$$
\boxed{r(D_r(b)-S_b(X))=
\frac{c_b\log X+d_b}{8\pi}+
c_b\left(\frac J2-\frac{3+\Re h}{48}\right)+o(1).} \tag{7}
$$
In particular for fixed $f$ and fixed real $\xi$, take $b(q)=b_f(q)q^{-i\xi}$. Then
$$
\lim_{r\to\infty} rD_r^{12}(b)
=\lim_{r\to\infty}r(D_r(b)-S_b(\sqrt r))
=-\frac1{8\pi}\frac{L'}{L}(1+i\xi,f).
$$
This is boundary recovery. Its proof uses regularity on that boundary. It gives no nonvanishing in the strip.

**Off-axis calculation.** The two mixed supports have $2r\binom r2=r^2(r-1)$ placements. On each, a frequency is an ordered pair of nonzero signed entries. Its amplitude after the coordinate restriction is $C_1/(r-1)$ times the normalized kernel and divisor sum. Thus by (4) and the preceding absolute estimates
$$
rD_r^{12}(b)=\frac{r}{2(r-1)}\left|\frac{C_1}{C}\right|^2
\sum_q\frac{\Lambda_0(q)b(q)}q\,W(q/X)+o(1).
$$
The prefactor differs from $1/2$ by $O_h(1/X)$ and the absolute sum is $O_b(\log^2(2X))$. Poisson gives $W(x)=(1/(2\sqrt\pi)-x+O(e^{-1/(4x^2)}))^2$ at zero. Its Mellin transform has principal part $W_0/s$ and constant J there. Apply Mellin inversion to $B(1+s)\widehat W(s)X^s$ to get (6). For clarity, on shifting to the boundary one can subtract the two Laurent terms multiplied by $e^{s^2}$, with Mellin inverses $1+o(1)$ for $e^{s^2}/s$ and $\log X+o(1)$ for $e^{s^2}/s^2$ by shifting these two integrals left. The remainder is integrable on the imaginary axis and tends to zero after Fourier integration by Riemann–Lebesgue. Rapid decay of $\widehat W$ on vertical lines follows by integrating the Mellin integral of $xW'(x)$ repeatedly by parts.

On $(2,2)$ there are $O(Y^2\log(2Y))$ rank-one matrices of norm at most Y for fixed supports, by writing one factor primitive and summing over its length in dyadic intervals. Restricting to q-divisible matrices replaces Y by $Y/q$. Hence after multiplying D by r the cost is $O_{h,b}(r^{-1}\log^3(2X))$, negligible for (7).

**Axis correction.** Put $z=2\pi^2 n^2/r$. In the Taylor proof of (4) keep the quadratic term. The complex normalized moments of $U-1$ are exactly $-(2b+h)/r$ and $2/r+O_h(r^{-2})$ for branch index $b=0,1$ (here b indexes the branch only). The absolute third moment costs $O_h(r^{-3/2})$ by the gamma fourth moment. Thus branch 1 contributes
$$
e^{-z}\left(1+\frac{z^2-(4+h)z}{r}\right)
+O_{h,M}\big(r^{-3/2}(1+|n|/X)^{-M}\big).
$$
The difference between its correction and branch 0's is multiplied by $C_0/C=O_h(r^{-1/2})$. After squaring and subtracting the Gaussian leading term, r times the axis correction is the scalar sum $S_b$ with test $e^{-2z}(2z^2-2(4+\Re h)z)$ replacing $e^{-2z}$, up to $o(1)$ by (A). For any of these Gaussian polynomial tests $\phi(n/X)$ this limit is
$c_b\zeta(2)\int_0^\infty x\phi(x)\,dx$ by the same boundary argument applied to $\widehat\phi(s+1)\zeta(s+1)B(s)$. For the correction test the integral including $\zeta(2)$ equals $-(3+\Re h)/48$. This proves (7).

**Numerical check.** For $h=0.63+3i$ and $b(q)=1$, $c_b=1$, $d_b=-\gamma$, the predicted limit after subtracting $\log r/(16\pi)$ from $r(D_r-S_b)$ is $-0.20849891$. In the coordinate model, quadrature gives $-0.19282646,-0.20061818,-0.20456315,-0.20571730$ at $r=4096,16384,65536,131072$. This checks the constants for the zeta test only. The scripts omit exponentially small divisor corrections, noncoordinate Epstein remainders and the reflected terms.


## 6. Detection and the limits of positivity

For $b=b_f$ the scalar Mellin identity in the convention $X^{-s}dX$ is
$$
\int_0^\infty S_b(X)X^{-s}\,dX
=\frac{\Gamma((s+1)/2)}{2(2\pi)^{s+1}}\zeta(s+1)
\left(-\frac{L'}{L}(s,f)\right)\qquad(\Re s>1).
$$
This follows by setting $x=n/X$ and then using absolute convergence from (A). The prefactor is nonzero for $\Re s>0$. For $1/2\le\sigma_0<1$ the following are equivalent for this fixed f.

- $L(s,f)$ has no zeros in $\Re s>\sigma_0$.
- $|D_r(b_f)|\ll_{f,h,\epsilon}r^{(\sigma_0-1)/2+\epsilon}$ for all $\epsilon>0$.
- $D_r(b_f)\ge-C_{f,h,\epsilon}r^{(\sigma_0-1)/2+\epsilon}$ for all $\epsilon>0$.

The first implies the second by inverse Mellin shift to $\sigma_0+\epsilon$ and (1). Stirling dominates the polynomial bound for the logarithmic derivative in a fixed zero-free substrip. To prove the last implies the first, interpolate to all X by (1) and $S_b'(X)=O_b(\log(2X)/X)$ from (A). For $\alpha>\sigma_0$ the function $S_b(X)+C X^{\alpha-1}$ is eventually nonnegative. Its transform over $[1,\infty)$ differs from the displayed expression plus $C/(s-\alpha)$ by an entire function. Any zero of real part greater than $\alpha$ forces the abscissa of convergence to be greater than $\alpha$. By Landau it must be a real singularity. A real zero there would have **negative** residue, impossible for this transform as s approaches from the right. This argument chooses the lower bound deliberately to cover potential real zeros. The upper bound alone would require controlling real zeros separately.

For real u define the positive completion
$$
D_r(|1+u b_f|^2)=D_r(1)+2uD_r(b_f)+u^2D_r(|b_f|^2).
$$
The two diagonal terms both tend to $1/48$ by the boundary calculation and the simple poles of zeta and Rankin–Selberg (with their standard nonvanishing on the rest of the line). The discriminant only gives $|D_r(b_f)|\le\sqrt{D_r(1)D_r(|b_f|^2)}$. Even if the diagonals were known exactly, positivity of this matrix alone allows a fixed nonzero off-diagonal. Indeed the artificial choice $b(q)=1$ saturates the inequality while preserving the full algebra $P_mP_n=P_{\operatorname{lcm}(m,n)}$. This example does not satisfy the cusp-form hypotheses. It tests what follows from the projector algebra without Hecke cancellation.

More generally the projector algebra is diagonal in the Fourier basis. A universal quadratic-form comparison $\sum a_q P_q\le\sum d_q P_q$ on all rank-one data is exactly the set of scalar divisor inequalities $\sum_{q\mid n}(d_q-a_q)\ge0$ for each positive n, by testing one-entry modes. Here coefficients are real and sums can be read first on finite Fourier support. Any gain must use the special state F or extra arithmetic structure. The companion family calculation uses Hecke orthogonality.

## References and dependencies

- For the original matched expansion compare [Terras, 1977 seminar paper, displays (9)–(12)](https://www.numdam.org/item/SDPP_1976-1977__18_2_A4_0.pdf). The explicit normalization and selection of branches here refer to R and the corank note linked above.
- Standard analytic inputs include the classical Hecke relations, Rankin–Selberg theory and the fixed-form zero-free region. See [Lemke Oliver and Thorner, §§2–3](https://lemkeoliver.github.io/papers/15-AutoLFZDE.pdf) for the automorphic framework and references, and [Goldfeld and Li](https://doi.org/10.1093/imrn/rnx087) for related Rankin–Selberg regions. The boundary assumption for (6)–(7) is stated explicitly and is not used in (1).
- See [Landau's theorem](https://mathworld.wolfram.com/LandausOscillationTheorem.html) for the real-singularity principle. All claims on zero exclusion above are equivalences. No new fixed-form exclusion estimate is proved.

