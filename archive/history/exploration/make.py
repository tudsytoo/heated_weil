from pathlib import Path
def read(p):return Path(p+'.tex').read_text()
def part(p,i,j):return '\n'.join(read(p).splitlines()[i-1:j])+'\n'
pre=Path('pre').read_text().replace(r'\begin{document}',r'''\setlength{\emergencystretch}{2em}
\newtheorem{proposition}[theorem]{Proposition}
\begin{document}''').replace('Research manuscript for independent review','Andrew R. Sinton \\quad / \\quad Revised research draft for independent review')
def save(name,s):
 Path('Revised/'+name+'.tex').write_text(pre+s.strip()+'\n\\end{document}\n')
s=read('Centered-density')
s=r'''\heading{IV.D}{Centered density}{Centered mollification in degree two\\ and regular degree-three windows}

\noindent\textbf{Abstract.} We estimate the squared error of a smoothed reciprocal approximation by transferring two short Hecke polynomials to independent compact groups. The dual polynomial is conjugated inside an absolute value before transfer. A zero-preserving quadratic polynomial permits Jensen averaging without a first moment. We give the degree-three index calculation explicitly. Both claims are for harmonic sums, with no conclusion for a preassigned form.

\begin{theorem}[Degree two]
'''+s.split(r'\begin{theorem}',1)[1].split(r'\paragraph{Limits')[0]
s=s.replace('the proposed bound is','we obtain').replace('Kim--Sarnak','the local parameter bound').replace('with an absolute exponent','with a fixed exponent').replace('Since $\\E_*\\lambda=0$', 'Since $\\E_*\\lambda=0$')
s=s.replace(r'\section{An elementary',r'''\section{A degree-three short polynomial inequality}
Let $\Omega$ be a fixed compact set of imaginary triples of sum zero, separated from the Weyl walls and coordinate hyperplanes. Use spherical level-one cuspidal forms with $\mu_\pi\in T\Omega$. Write
\[
 \E_T^{(3)}X=T^{-5}\sum_{\mu_\pi\in T\Omega}
 \frac{X_\pi}{\mathcal N(\pi)}
\]
in the spectral normalization of Blomer--Buttcane [BB, Section 5], with the discrete measure understood in their convention. This is a mass bound and requires no division by an asymptotic for the number of forms. Put $\lambda_\pi(n)=A_\pi(1,n)$.

\begin{theorem}[Degree three, regular region]
In the first theorem replace $\E_T$ by $\E_T^{(3)}$, use the standard degree-three $L$-function, and take any $0<c<1$. In conductor notation $Q\asymp T^3$ this gives any exponent below $1/3$ in $Q$.
\end{theorem}

\begin{lemma}[Anisotropic range]
For fixed $\xi>0$, polynomials in $A_\pi(m_1,m_2)$ supported on
\[
 m_1m_2\le T^{2-\xi},\qquad m_1\le T^{1/2}
\]
satisfy (1) with $\E_T^{(3)}$ and the independent $\mathrm{SU}(3)$ model.
\end{lemma}
\begin{proof}
Use the same-sign Hermitian spectral pairing in [BB, (5.1)] with the Weyl invariant test (5.3). Use balls of radius $G=T^{1-\epsilon}$, $0<\epsilon<\xi/10$ sufficiently small. The fixed pole-killing polynomial is normalized to be comparable to one at each regular center after scaling. The test is nonnegative on the unitary spectrum. Indeed each squared factor is real before squaring there, by Weyl invariance and stability of the parameter multiset under $\mu\mapsto-\bar\mu$. On the imaginary plane it majorizes a fixed positive constant on the smaller ball. Its diagonal integral is $O_\Omega(T^3 G^2)$ by Gaussian decay and the spectral density. Use $O_\Omega((T/G)^2)$ balls. This accounts for the total normalization without losing $T^\epsilon$. Continuous terms are discarded only for the whole nonnegative square.

Here are the support checks for two indices $m,n$ in the range. For the long element the arguments have absolute values
\[
 |y_1|=m_1 n_2 D_2/D_1^2,\qquad |y_2|=m_2 n_1 D_1/D_2^2 .
\]
The minimum in [BB, (5.6)] is at most the geometric mean
$(|y_1 y_2|)^{1/4}\le T^{1-\xi/2}$, strictly below $T^{1-\epsilon}$. For the two short elements the arguments in (5.1) are bounded by
\[
 m_1m_2 n_2/(D_1D_2),\qquad n_1m_1m_2/(D_1D_2).
\]
For the first, $D_2\mid D_1$ and $m_2D_1=n_1D_2^2$, so $D_2\ge m_2/n_1$ and the argument is at most $m_1 n_1 n_2$. Both bounds are therefore at most $T^{5/2-\xi}$. Apply the short-element cutoff after [BB, (5.16)], at $T^{3-\epsilon}$. As in [BB, Section 5.2] truncate the moduli at a sufficiently large power first, taking the fixed pole-killing order sufficiently large for polynomial indices. On the truncated range arbitrary savings absorb the trivial Kloosterman estimates, the covering number and the polynomial count of matrix entries. The diagonal is precisely character orthogonality by the unramified Schur polynomial formula. This proves the lemma.
\end{proof}

\paragraph{Why the first index stays short.}
At $p$, $\lambda_\pi(p^j)$ represents $\mathrm{Sym}^j$ and $\mu_\pi(p^k)$ represents $(-1)^k\Lambda^k$ for $0\le k\le3$. Here $\mu_\pi(p^k)$ denotes the inverse coefficient, distinguished from the spectral triple by its argument. A constituent in their product has a Young diagram of size $j+k$ extending a row of length $j$ by a vertical strip. For rows $r_1,r_2,r_3$, its indices are $m_1=p^{r_2-r_3}$, $m_2=p^{r_1-r_2}$. Thus $m_1\mid p^k$ and $m_1m_2\le p^{j+k}$. By multiplicativity the reduction of $\lambda_\pi(n)\mu_\pi(d)$ has $m_1\le d$, $m_1m_2\le nd$. This argument needs the standard orientation of $\lambda_\pi$, including after the dual step below.

\section{An elementary''')
s=s.replace(r'Use $L',r'Use $L').replace('Choose $0<a_0<a<\\vartheta$',r'''For degree three the same estimate holds. Write $D(x)=\det(I-xU)$ for $U\in\mathrm{SU}(3)$. The difference $D(y)/D(x)-1$ is $(x-y)(\mathrm{tr}\,U+O(|x|+|y|))$ uniformly for $|x|,|y|\le2^{-1/2}$, by expanding the determinant and bounding the reciprocal. The trace has zero Haar mean. This proves the same local bound, and $\mathrm{Sym}^j$ are again orthonormal characters. This step estimates a centered error and never assumes the uncentered mollified mean equals one.

Let $k=2,3$ denote the degree. Write $r=k/2$ and set $a_*=\vartheta$ in degree two and $a_*=1/2$ in degree three. Choose $0<a_0<a<a_*$''')
s=s.replace(r'1+a<b_0<b_1<1+\vartheta',r'r+a<b_0<b_1<r+a_*').replace(r'0<e<\vartheta-a',r'0<e<a_*-a').replace('endpoints $1,1+e$','endpoints $r,r+e$').replace(r'$\E_T|',r'$\E_T|')
s=s.replace(r'\quad (2\beta',r'\quad (2\beta').replace('First take the coefficients',r'In this proof $\E_T$ denotes the appropriate mass in either degree. First take the coefficients')
s=s.replace('L(1-s-w,f)',r'L(1-s-w,\widetilde f)').replace('^{2\\beta}', '^{k\\beta}').replace('terms $n>T$','terms $n>T^r$').replace('T^{-D+O(1)}','T^{-rD+O(1)}').replace('T^{2D}', 'T^{kD}').replace(')^{2D}', ')^{kD}').replace('(1+a-b_0)D','(r+a-b_0)D').replace('Coefficients are real, and','Unitarity gives $\\overline{\\lambda_{\\widetilde f}(n)}=\\lambda_f(n)$, and').replace('T^{1+e+a}','T^{r+e+a}')
s+=r'''\paragraph{Scope and checks.}
For bounded $H$ take $\delta=d\log\log T/\log T$ with $d>1/(2a_*)$. Choose $c$ close enough to $2a_*$ to obtain vanishing mass. For fixed $\delta\log T$ the bound still allows order $\log T$. No nonvanishing proportion at the center follows. At fixed displacement retain any stronger bound proved by a different method.

The three length margins are independent. For instance in degree three $a=0.40$, $b_0=1.93$, $b_1=1.96$, $e=0.04$ give primal length $T^{1.96}$, dual length $T^{1.94}$ and discarded exponent $-0.03D+O(1)$. The endpoint $a=1/2$ is not included. In checking this draft the most important external step is uniform modulus truncation and transform support for the regular balls in the lemma. The proof requires no assertion that every multi-index product below the conductor is negligible.

\section*{References}
\small
[JM] M. Jutila and Y. Motohashi, \href{https://arxiv.org/abs/math/0505399}{Uniform Bound for Hecke L-Functions}, (2.2), (3.8)--(3.15).\\[4pt]
{[BB]} V. Blomer and J. Buttcane, \href{https://arxiv.org/abs/1512.01152}{Global decomposition of GL(3) Kloosterman sums and the spectral large sieve}, Sections 5.1--5.3.\\[4pt]
D. Goldfeld, \emph{Automorphic Forms and L-Functions for the Group GL(n,R)}, for unramified coefficients and functional equations. See also V. Blomer and J. Thorner, \href{https://arxiv.org/abs/2410.17158}{Zeros of automorphic L-functions in families near the critical line}, for a different family normalization and density method.
'''
save('D-Centered-density',s)
f='Paper-IVf'
s=r'''\heading{IV.B}{Signed spectra}{Signed Hermite spectra and recovery\\ of divisor multiplicities}
\noindent\textbf{Abstract.} We determine the exponential rates of both Hermite edges for conjugation-invariant signed divisors. A determinant of evaluation vectors gives the missing normalization for recovering multiplicities from eigenvalue products. At a generic center all positive rates separate. We apply the construction to standard and contragredient Maass functions, then distinguish asymmetry of the infinite place from global self-duality.

'''+part(f,27,63).replace('explicit formula of III and IV','explicit formula').replace('contour argument of IVe','contour argument of Paper IV.A').replace("III's physical compression","the physical oscillator compression").replace("IVe's","Paper IV.A's")
s+=r'''
\paragraph{General signed data.}
For the remainder of the spectral argument allow any locally finite conjugation-stable set $\mathcal Z$ in $|\Im w|\le B_0$ with nonzero real weights $m_w=m_{\bar w}$. Assume the sum of absolute weights in unit real-part intervals is $O(\log(3+|\Re w|))$. Use the first line of (1) as the definition of the form. Integer weights cover zeros, poles with negative order, and differences. Combine orders at a coincident node and remove zero weights first. The heat identities still hold with signed weights, but a positivity implication for ordinary zeros need not survive subtraction.
'''
s+=part(f,64,114).replace('4\\pi m_w\\sum','4\\pi |m_w|\\sum').replace('F_w\\pm F_{\\bar w}','F_w\\pm\\mathrm{sgn}(m_w) F_{\\bar w}').replace('sum m_w K_w','sum |m_w| K_w').replace(r'$|x|\le1/2$',r'$|x|\le B_0$')
s+=r'''
\section{Recovering the coefficients from the two edges}
Choose an index $k$ with $b_k>b_{k+1}$. Take the first $k$ pairs, writing $w_i$ for the representative below the real axis. Let $E_k$ be the $2k$ by $n$ evaluation matrix on these nodes and their conjugates, in pair order, so a row has entries $h_{j,s,u}(w)$, $0\le j<n$. Write $\Gamma_k=E_kE_k^*$.

\begin{theorem}[Multiplicity products]
Set $P_0=1$ and
\[
 P_k(R)=\frac{\prod_{i=1}^k\lambda_i^+\lambda_i^-}
 {(2\pi)^{2k}\det\Gamma_k}.
\]
Then for every $0<\eta<b_k-b_{k+1}$,
\[
 P_k(R)=\prod_{i=1}^k |m_{w_i}|^2
 \left(1+O_\eta(e^{-\eta R})\right). \tag{7}
\]
When the positive rates are simple, $\sqrt{P_k/P_{k-1}}\to |m_{w_k}|$. Ties give a product for a complete cluster.
\end{theorem}
\begin{proof}
The leading form is $H^{(k)}=2\pi E_k^* J E_k$, with $J$ block diagonal with blocks $\left(\begin{smallmatrix}0&m_w\\m_w&0\end{smallmatrix}\right)$. The rows have full rank for $n\ge2k$ by Gaussian times polynomial interpolation. The nonzero eigenvalues are those of $2\pi\Gamma_k^{1/2}J\Gamma_k^{1/2}$, with inertia $(k,k)$. Taking the absolute determinant proves the identity exactly for this leading form. Its least nonzero absolute eigenvalue is $\exp((b_k+o(1))R)$ by the preceding theorem applied to the finite divisor. The discarded form has norm at most $\exp((b_{k+1}+o(1))R)$ by the same proof. Weyl's perturbation inequality bounds every relative error by $\exp(-(b_k-b_{k+1}+o(1))R)$. There are only $2k$ factors.
\end{proof}

\paragraph{Identifiability from exact spectral data.}
For $x>0$ the minimizing $a$ in (4) is real analytic in $u$, since $\ell''>0$. The rate curve is real analytic, strictly decreasing in $|u-\gamma|$ and has its unique maximum at $\gamma$. Its maximum is strictly increasing in $x$ by differentiation at the minimizer. Thus two distinct pairs give distinct analytic functions. On a compact center interval only finitely many can be nonnegative by the $a=1$ bound. Crossings and zero thresholds are isolated there. Varying $u$ over open intervals, the ordered rates separate locally except at these points. Each positive analytic branch determines its unique continuation, hence its center and displacement. Each pair is visible near its own center since $B_C(x,0)>0$. Thus the exact limiting rate curves followed by (7), with the recovered locations treated as exact, determine all off-axis absolute orders. This is an iterated limit. Small errors in the nodes can cause large errors in the Gram determinant at finite $R$. There is no assertion of stable numerical analytic continuation.

\paragraph{Signs with matrix access.}
If the form itself is available, let $v=E_k^*\Gamma_k^{-1}e$ for $e$ equal to one on both members of the $i$th pair and zero elsewhere. Then
$v^*Hv/(4\pi)=m_{w_i}+O_\eta(e^{-\eta R})$.
Indeed $v$ is the minimum norm interpolant. The Lagrange construction above divided by $\sqrt{K_w}$ bounds its squared norm by $\exp((-b_i+o(1))R)$. Multiply by the discarded norm. The determinant alone loses the signs. At zero rate neither exponential separation argument applies.

\section{Degree three and the contragredient}
For a level-one spherical degree-three cusp form $\pi$ let
$L_\infty(s)=\prod_j\Gamma_{\R}(s+\mu_j)$ with $\Gamma_\R(v)=\pi^{-v/2}\Gamma(v/2)$ and $\sum\mu_j=0$. Take $c_\pi(p^a)$ to be the sum of the $a$th powers of the parameters of the specified standard Euler product. With the plus Fourier transform the archimedean multiplier and forward/backward shift coefficients are
\[
 p_\pi(t)=-3\log\pi+\sum_j\Re\psi((1/2+\mu_j+it)/2),
 \qquad \frac{\log p}{p^{a/2}}(c_\pi(p^a),\overline{c_\pi(p^a)}).
\]
These follow from the two vertical contours as in IV.A, reflecting to the contragredient on the left. The functional equation and unitarity give $m_\pi(w)=m_\pi(\bar w)$, $m_{\widetilde\pi}(w)=m_\pi(-w)$. The signed form
$\Delta=Q_\pi-Q_{\widetilde\pi}$ has weights $m_\pi(w)-m_\pi(-w)$. Consequently (5) and (7) apply to precisely the unbalanced pairs. Coincident contributions cancel algebraically. For a pair at height $\gamma\ne0$, centering at $\gamma$ suppresses the opposite height since $B_C(x,0)>B_C(x,2\gamma)$. Other pairs may still dominate.

At $u=0$ frequency reflection is diagonal with entries $(-1)^j$ and takes $\Delta$ to $-\Delta$. Thus every finite compression has exactly symmetric spectrum. Real physical tests give zero difference. Central cancellation for a real odd test survives even without self-duality, since its bilateral transform satisfies $\overline{F_g(\bar z)}=F_g(z)$ and $F_g(-z)=-F_g(z)$. The full form is Hermitian and has real diagonal values.

\begin{proposition}[Archimedean difference]
If $\mu_j=i\nu_j$ with $\nu_j$ real, then
\[
 p_\pi(t)-p_\pi(-t)=2\nu_1\nu_2\nu_3 t^{-3}+O_\pi(|t|^{-5}).
\]
Its integral on the positive half-line is
$-4\sum_j\Im\log\Gamma(1/4+i\nu_j/2)$ with the branch real at positive real arguments.
\end{proposition}
\begin{proof}
Stirling including the term $-1/(12z^2)$ gives
$g(v)=\Re\psi(1/4+iv/2)=\log(|v|/2)-1/(24v^2)+O(v^{-4})$ with differentiable expansion. Sum $g(t+\nu_j)-g(t-\nu_j)$. The linear terms vanish, and $\sum\nu_j^3=3\nu_1\nu_2\nu_3$. For the integral use primitive $2\Im\log\Gamma(1/4+iv/2)$ and pair the endpoints at height $X$. Their combined upper contribution is $2g(X)\sum\nu_j+O_\pi(X^{-2})$.
\end{proof}
This coefficient tests archimedean self-duality only. On GRH the inequality $-(Q_\pi+Q_{\widetilde\pi})\preceq\Delta\preceq Q_\pi+Q_{\widetilde\pi}$ follows by adding the two positive forms. For a meromorphic extension one must combine orders before (5). For instance the completed shifted zeta factors of a Saito--Kurokawa product in centered coordinates are at $z$ and $1+z$. Their outer poles are at $z=\pm1$. One cannot use a pole pair at $\pm1/2$.

\paragraph{Unrestricted norms.}
Kronecker phase removal applies to complex prime coefficients by conjugating the physical shifts by modulations. The sharp absolute first-moment lower bound used for degree two is not assumed for degree three. Indeed a second moment alone need not supply it. For squares and higher powers write $R_p$ for the maximum parameter modulus. Unitarity gives $R_p\le |c_\pi(p)|+2$ since the moduli are either one or $R_p,1,R_p^{-1}$. Thus for $R_p\le p^\theta$, $\theta<1/2$, the absolute weights for $a\ge2$ are bounded by
$3(|c_\pi(p)|+2)^2(\log p)p^{-1-(a-2)(1/2-\theta)}$.
With the prime second-moment upper bound, powers above two are summable and squares up to $e^D$ cost $O_\pi(1+D)$.
'''
s+=part(f,115,149).replace('Write $b=', 'Return to level-one degree two. Write $b=').replace("III's deterministic","Paper III's deterministic").replace('as used in IV','as in IV.A')
s+=part(f,192,209)+r'''
\section*{Sources}
For the explicit formula and sampling convention see IV.A. For the unramified standard and dual conventions see D. Goldfeld, \emph{Automorphic Forms and L-Functions for the Group GL(n,R)}. The Hermite argument uses Mehler summation and finite-dimensional min--max. For the prime tail use the oscillator estimate in III or the following direct bound. On the range of the first $n$ modes, diagonal Mehler and a Gaussian tail integral bound the compressed shift of length $l\ge 2(1+\eta)R$ by $O_a(\exp(n[a-\tanh(a)(l/(2R))^2]))$ for small fixed $a>0$, since one test argument is outside $[-l/2,l/2]$. Choose $(1+\eta)^2\tanh(a)>a$ and then $C$ large enough that this defeats the absolute scalar weights $O((1+l)e^l)$ per unit bin.
'''
save('B-Signed-spectra',s)
g='Paper-IVg'
s=r'''\heading{IV.C}{Prime and reciprocal sums}{Short prime variance and a local\\ reciprocal transform for Maass zeros}
\noindent\textbf{Abstract.} We recover the rightmost zero displacement from close prime pairs and from the smoothed coefficients of the reciprocal function. The latter also records the order of the locally dominant pole. An exact convolution reduces a Gaussian variant of the prime test to a short differentiated factor times a long reciprocal polynomial. These identities isolate the arithmetic estimates still needed for a zero restriction.
'''+part(g,27,200)
s+=r'''
\section{The reciprocal transform on a bounded height interval}
Write $\mu_f(n)$ for the Dirichlet coefficients of $1/L(s,f)$ and define
\[
 R_T(u)=\sum_{n\ge1}\frac{\mu_f(n)}{\sqrt n}
       e^{-(\log n)^2/(4T)}e^{-iu\log n},\qquad
 B_I=\max\left(0,\sup_{z=x+i\gamma,\ x>0}
              (x^2-\mathrm{dist}(\gamma,I)^2)\right).
\]
The supremum over an empty list is interpreted as $-\infty$.
\begin{theorem}[Local reciprocal growth]
For each compact interval $I$ of positive length,
\[
 \lim_{T\to\infty}T^{-1}\log\left(1+\int_I |R_T(u)|^2du\right)=2B_I .
 \tag{10}
\]
The maximum of $|R_T|^2$ gives the same limit. If one positive-displacement zero $\rho=1/2+x+i\gamma$ of order $m$ is uniquely dominant on a compact subinterval with exponent uniformly positive, then, writing $q=x+i(\gamma-u)$,
\[
 R_T(u)=2\sqrt{\pi T}\,e^{Tq^2}
 \frac{m(2Tq)^{m-1}}{L^{(m)}(\rho,f)}\big(1+O(T^{-1})\big). \tag{11}
\]
Dominance compares distinct locations only.
\end{theorem}
\begin{proof}
Gaussian inversion on $\Re w=1$ gives
\[
 R_T(u)=\frac{2\sqrt{\pi T}}{2\pi i}
 \int_{(1)}\frac{e^{Tw^2}}{L(1/2+iu+w,f)}\,dw .
\]
For a fixed interval choose two fixed absolute heights outside $I$ by more than two, avoiding all zero ordinates. Move only the intervening segment to $\Re w=\epsilon$, with $0<\epsilon<1/2$ avoiding the finitely many relevant displacements. The unchanged tails cost exponentially little by absolute convergence. The connecting segments do also by compactness and the height gap. The new vertical integral is $O_{\epsilon,I,f}(e^{T\epsilon^2})$ after the normalization. There is no bound on inverse derivatives at infinitely many zeros in this argument.

The residue at $w=q$ is $e^{Tq^2}$ times a polynomial in $T$ of degree $m-1$ with leading coefficient $m(2q)^{m-1}/L^{(m)}(\rho,f)$, by the local Taylor expansion. This proves (11) upon taking $\epsilon$ sufficiently small. For (10) take the upper bound over all residues and send $\epsilon$ down to zero. When $B_I>0$, choose a closed subinterval near a maximum with a single strictly dominant exponent arbitrarily close to $B_I$. Adding $u^2$ reduces comparisons to finitely many distinct affine functions, so such an interval exists, even when the maximum is at an endpoint. Apply (11) there. When $B_I=0$ the lower bound is automatic.
\end{proof}

In particular at a point of strict positive dominance,
\[
 m=\tfrac12+\lim_{T\to\infty}
 \frac{\log|R_T(u)|-T\Re(q^2)}{\log T}.
\]
This recovers the order on exposed branches. Nodes below the upper envelope may be invisible. In contrast, the determinant result of IV.B resolves separate spectral levels. The reciprocal criterion requires only bounded intervals one at a time. Specifically, GRH is equivalent to subexponential energy on each $[-j,j]$, $j=1,2,\ldots$, even along separate unbounded sequences of times.

\section{Retaining the shift average in the inverse decomposition}
Put $h=e^{-\sqrt T}$ and $d\omega_h=h e^{-h^2u^2}du/\sqrt\pi$. This measure changes the tent kernel into a Gaussian. Denote by $A(u)$ the fully weighted complex prime-power sum, so
\[
 A(u)=\sum_{d,m\ge1}\frac{\mu_f(d)\lambda_f(m)\log m}{\sqrt{dm}}\,
 e^{-(\log(dm))^2/(4T)}e^{-iu\log(dm)} . \tag{12}
\]
The identity is coefficientwise $-L'/L=(1/L)(-L')$. The real part is the sum with cosines including powers. The explicit formula and the local lower bound used for (2) give
\[
 \lim_{T\to\infty} T^{-1}\log(1+\|\Re A\|_{L^2(\omega_h)}^2)=2b^2 .
\]
Indeed the Gaussian density is bounded above by a constant times $h/(1+h^2u^2)$ and below by a constant times $h$ on each fixed compact for large $T$. The gamma term has polynomial norm.

\begin{proposition}[Long differentiated factor]
For fixed $\epsilon>0$, multiply (12) by $\phi(\log m/T)$ inside the sum, where $\phi$ is smooth, zero below $\epsilon$ and one above $2\epsilon$. The resulting complex sum has $L^2(\omega_h)$ norm $O_{B,\epsilon,f,\phi}(e^{-BT})$ for every fixed $B>0$.
\end{proposition}
\begin{proof}
Polynomial coefficient bounds give total absolute mass $\le e^{O_f(T)}$ by summing over unit logarithmic intervals. Terms with $d>e^{AT}$ cost $O(e^{-(B+1)T})$ for $A$ sufficiently large. For a fixed remaining $d$, take the Mellin transform in $m$ of the product of the cutoff and Gaussian. On the line $\Re w=-K$ this transform is bounded by
\[
 O_{K,N,\epsilon,\phi,A}\left(T^{O_N(1)} e^{-K\epsilon T}
 (1+|\Im w|)^{-N}\right)
\]
by integration by parts in $\log m$. Move to this line against $-L'(1/2+iu+w,f)$, entire with polynomial growth on fixed vertical strips. For $|u|\le e^{2\sqrt T}$ this costs $e^{o(T)}$ at fixed $K$ after choosing $N$ sufficiently large. Take $K$ large after $A$ to absorb the sum over $d$. The complementary Gaussian probability defeats the absolute sum.
\end{proof}

\begin{corollary}[Reduction to complex shifts of a single inverse sum]
Let $w_m=1-\phi(\log m/T)$ and $l_m=\log m$. Then up to the preceding norm error,
\[
 A(u)=\sum_{m\le e^{2\epsilon T}}
 \frac{\lambda_f(m)\log m}{\sqrt m}\,w_m
 e^{-l_m^2/(4T)}e^{-iu l_m}
 R_T\left(u-i\frac{l_m}{2T}\right). \tag{13}
\]
If $b>0$, the maximum of the $L^2(\omega_h)$ norms of these shifted reciprocal sums is at least $\exp((b^2-\epsilon-o(1))T)$ for every sufficiently small fixed $\epsilon$.
\end{corollary}
\begin{proof}
Expand the Gaussian square in (12). The cross term is $d^{-l_m/(2T)}$, giving exactly the negative imaginary shift. By Rankin--Selberg and Cauchy--Schwarz the sum of absolute outer coefficients is $\le e^{(\epsilon+o(1))T}$. Use the triangle inequality and the real-part rate.
\end{proof}
A subexponential upper bound for the maximum in (13) at arbitrarily small fixed $\epsilon$ would suffice for GRH. The difficulty is obtaining such a bound arithmetically. Direct contour movement encounters the very poles in (11). Neither the decomposition nor the family bound in IV.D provides this estimate for one form.

'''
s+=part(g,201,205)
s=s.replace('IVe','IV.A').replace('IVf','IV.B').replace('inputs of IV.', 'inputs of IV.A.').replace('estimates of IV give','estimates of IV.A give')
save('C-Prime-variance',s)
def block(code,title,t):
 return r'''
\clearpage\normalsize
\setcounter{section}{0}\setcounter{theorem}{0}\setcounter{equation}{0}
\markright{\small Heated Weil forms \quad / \quad '''+code+r''' \qquad '''+title+r'''}
\phantomsection\addcontentsline{toc}{part}{'''+code+' '+title+r'''}
\noindent{\color{ink}\Large\sffamily\bfseries '''+code+' '+title+r'''}\par\medskip
'''+t
def old(x,first=25):return '\n'.join(read('Paper-'+x).splitlines()[first-1:-1])+'\n'
s=r'''\heading{IV.A}{Reference volume}{Frequency-restricted cancellation,\\ finite detectors and family bounds}
\noindent\textbf{Abstract.} The first six chapters give individual tests, sharp feasibility thresholds, harmonic family estimates and their links to zero counts. The last chapter treats heat observables on a larger family range. The unrestricted translation norm forgets prime signs. A derivative constraint recovers the ordered displacement exponents. We separate this fixed-form limit from the family results.

\paragraph{Guide.} Chapter IV develops the explicit formula and the two-packet argument. IVa gives ordered rates, translated blocks and the exact threshold. IVb and IVc treat the second sine and the odd step, respectively. IVd and IVe give the disk and heat tests, with two zero-density methods. IVh supplies a uniform first-excited-state estimate and the finite prime-variance calculation. Chapter numbers preserve the internal citations, with local equation, section and theorem numbering in each chapter. Paper III is included as a separate supporting paper.

\paragraph{Companion articles.} IV.B develops the signed spectrum in degrees two and three. IV.C treats prime correlations and reciprocal coefficients. IV.D gives an independent centered mollification argument in both degrees. None of the family statements excludes an exceptional individual form.

\paragraph{Relation to the literature.} The fixed-form questions concern exponential growth at both signed edges. Compare the screw-function approach of \href{https://arxiv.org/abs/2606.09096}{Suzuki} and the smallest-eigenvalue problem for zeta studied by \href{https://arxiv.org/abs/2612.11934}{Connes}. For central nonvanishing see \href{https://arxiv.org/abs/1810.07991}{Balkanova, Huang and S\"odergren}. We make no claim here for an exact central nonvanishing proportion.

\clearpage
\setcounter{tocdepth}{1}\tableofcontents
'''
s+=block('IV','Two edges and a packet criterion',old('IV'))
s+=block('IVa','Ordered rates and the threshold',old('IV-Extension'))
s+=block('IVb','The odd mode and dense tests',old('IVb'))
s+=block('IVc','Dyadic quotients and one-sided moments',old('IVc'))
s+=block('IVd','Translated disks and fixed displacement',old('IVd'))
e=old('IVe')
e=e[:e.index('Write $a=rq^2$')]+r'''For these products every proper divisor is $\le Y$, so only the term $a=an$ is missing in the inverse convolution. Exactly
\[
 A_f(s)=-\sum_{Y<m<2Y}\mu_f(m)m^{-s}V(m/Y).
\]
Write $m=rq^2$ for coprime squarefree $r,q$, giving $\mu_f(m)=\mu(r)\lambda_f(r)$ and zero otherwise. At index $r$ the coefficient is bounded by $Y^{-u}r^{-1/2}\sum_{Y<rq^2<2Y}q^{-1}\ll Y^{-u}r^{-1/2}$. Squaring and applying (6) gives
\[
 \E|A_f|^2\ll L_0 Y^{-2u},\qquad |\E A_f|\ll Y^{-u}.\tag{7}
\]
'''+e[e.index('On the middle line $M_Y$'):]
e=e.replace('L_0^7Y','L_0^2Y').replace(r'7/(2(1+\vartheta))',r'3/(1+\vartheta)').replace(r'7/(1+\vartheta)',r'6/(1+\vartheta)').replace('without a further comparison.', 'without a further comparison. The positive average in IV.B gives one such comparison, subject to a scale restriction.').replace('Here and below','Here and below')
s+=block('IVe','Heat signs and shrinking strips',e)
v=part(f,150,186).replace("The following uses the short Hecke orthogonality lemma of III with the continuous spectrum retained through each even moment.",r'''Use the state and dilation identity (2) of IV.B. Fix $0<\rho<8(1+\vartheta)/(39k)$ for the integer moment parameter $k$ below.''').replace('L/(16k)',r'\rho L')
v=v.replace('D_0=L/(4k)$. Beyond that point $l\\ge4s$, so the Gaussian is at most $e^{-l}$',r'D_0=\sigma L/(2k)$ with $39k\rho/8<\sigma<1+\vartheta$. For $s\le\rho L$ and $l>D_0$ the Gaussian is at most $e^{-\sigma l/(8k\rho)}$')
v=v.replace('cosine integral in (1)','cosine integral in IV.B (1)').replace('Formula (2)','Formula (2) of IV.B')
v=v[:v.index('Indeed the Hecke expansion')]+r'''Indeed the $k$th power has indices at most $e^{kD_0}\le T^\sigma$. Apply the short orthogonality argument of IV.D (1) to its absolute square. In this Gaussian window we also have the sharp upper factor $1+o(1)$ times its independent semicircle moment, plus negligible error. Use the weight itself in the proof there, with $G=M$, retaining the continuous contribution until after forming the square. Its mass at index one is $O(T^{-1}\log^2 T)$ relative to the diagonal by the zeta bound in IVe. Thus the cuspidal normalizer is asymptotic to that diagonal. The model variables for the two sums are centered, independent across primes and bounded. Their moments have the stated order by the scalar subgaussian inequality.

'''+v[v.index('On each unit rectangle'):]
v+=r'''
\begin{corollary}[Failure somewhere on the scale interval]
For $u=0$, $S=\rho L$, and the same fixed $k,\rho$,
\[
 \mu\{\inf_{1/4\le s\le S}Q_f(h_{1,s,0})\le0\}
 \le\left(\frac{1+\sqrt{1+5/k}}{2}k!+o(1)\right)(4\rho/L)^k .
\]
\end{corollary}
\begin{proof}
The preceding rectangle proof for the square sum alone gives expected supremum to power $2k$ of order $O_k(\log L)$ at $u=0$, using only $O(\log L)$ intervals and its bounded coefficient square sum. Thus the probability it exceeds $L^{3/4}$ is $o(L^{-k})$. The deterministic errors are $O(1+\sqrt L)$ apart from the negligible family tail. Put $y=\sqrt{s/S}$, $X=X_1(s,0)/\sqrt s$, $Z=s\partial_s X_1(s,0)/\sqrt s$ and $Y=y\,dX/dy=2Z-X$. Failure therefore requires $yX\ge(1-o(1))L/(2\sqrt S)$ somewhere outside the discarded set.

In the independent model, for each fixed $0<y\le1$, the limiting variances of $X,Z$ are $1,3/2$ with covariance $1/2$. Indeed putting $x=l^2/(2s)$ replaces $l\,dl/s$ by $dx$, and the two kernels become $(1-x)e^{-x/2}$ and $(3x-x^2)e^{-x/2}/2$. Integrate their products by the prime number theorem, using $\int_0^\infty x^j e^{-x}dx=j!$. The largest normalized coefficient tends to zero and squared sums stay bounded even down to $s=1/4$. The moment expansion as in IVc gives independent limiting Gaussian variables $X,Y$ of variances $1,5$ through degree $2k$.

For the probabilists' Hermite polynomial let $W(y)=y^k H_k(X)$. Its derivative is $ky^{k-1}(H_k(X)+H_{k-1}(X)Y)$. Transfer the two squares by the preceding argument. Their limiting upper bounds are $k!y^{2k}$ and $(k^2+5k)k!y^{2k-2}$, with constant multiples as uniform dominators. Apply $2\max W^2\le W^2(y_0)+W^2(1)+2\int_{y_0}^1 |WW'|dy$, $y_0=1/(2\sqrt S)$, and Cauchy--Schwarz. The initial term tends to zero and the expected maximum is at most $(1+\sqrt{1+5/k})k!/2+o(1)$. On failure the leading monomial gives $W^2\ge(1-o(1))(L/(2\sqrt S))^{2k}$ since all lower powers are uniformly smaller there. Markov completes the proof.
\end{proof}

\section{The diagonal in a finite family window}
Use the energy in IV.C (1) with heat parameter $\tau$, tent width $0<h\le1$, and primes truncated at $l_p\le \sigma L/2$ for a fixed $0<\sigma<1+\vartheta$. As $\tau,T\to\infty$, its harmonic mean is
\[
 \tau(1-e^{-\sigma^2L^2/(8\tau)})+
 o(\min(\tau,L^2)).
\]
The distinct-prime portion alone is $o(1)$, uniformly in $h$. In particular the full main term $\tau$ is justified for $\tau=o(L^2)$.

\begin{proof}
Apply the same-sign entrywise estimate above at indices $p,q\le T^\sigma$. The geometric error is negligible even after absolute summation. To subtract the continuous part in the full energy, use the probability integral in IV.C (1) with complex exponentials. At each modulation the Eisenstein polynomial has coefficients $p^{ir}+p^{-ir}$ times the fixed scalar weights. Each of the two ordinary Dirichlet polynomials has coefficient square sum $O(L^2)$. On each interval of length $M$ its squared integral is $O((M+T^\sigma\log T)L^2)$ by integrating each cross term, using $1/|\log(p/q)|\ll T^\sigma/|p-q|$ and the harmonic sum. Sum the Gaussian tails in such intervals and use $|1/\zeta(1+2ir)|\ll\log(3+|r|)$. After division by $TM$ this is power saving, uniformly in the modulation. The continuous diagonal alone costs $O(L^4/T)$. The cusp normalization changes either diagonal by $o(1)$. Finally partial summation against $\sum_{p\le x}\log p\sim x$ gives the integral of $v e^{-v^2/(2\tau)}$ up to $\sigma L/2$, with relative error tending to zero by truncating first at fixed multiples of $\sqrt\tau$ when needed.
\end{proof}
This calculation concerns the truncated statistic. It does not justify extrapolation to the full prime sum on the scale $\tau\asymp L^2$.
'''
s+=block('IVh','Excited states and the truncated variance',v)
s=s.replace(r'\setcounter{tocdepth}{1}',r'\setcounter{tocdepth}{1}').replace('The last chapter','The last chapter')
save('A-Frequency-and-detectors',s)
save('III-Schatten-ladder',r'''\heading{III}{Family positivity}{High moments and average positivity\\ of heated Weil forms}
'''+old('III'))
def edit(name,fn):
 path=Path('Revised/'+name+'.tex');path.write_text(fn(path.read_text()))
edit('A-Frequency-and-detectors',lambda t:t.replace('[colorlinks=true','[hypertexnames=false,colorlinks=true').replace('The first six chapters','The first six chapters').replace('The next target is a direct prime-side bound','A further target is a direct prime-side bound').replace('For bounded height the next useful target is to bound the mean logarithm directly on the left arc of the Jensen circle, reducing the losses in (7) and (8).','For a different approach to the mean logarithm on the left arc see Paper IV.D.').replace('the cosine integral in (1)','the cosine integral in IV.B (1)').replace('The grid size causes no additional loss.',r'''The grid size causes no additional loss. Using IV.D instead gives a vanishing bound for $c>1/\vartheta$ here, by applying its degree-two result at displacement $\delta/2$.''').replace('Theorem 5 controls','The excited-state theorem controls').replace('The first six chapters give individual tests','The first six chapters give individual tests'))
extra=r'''
\section{Constrained spectra and the shifted zeta example}
For $\pi$ as above let $T_\pi$ be the prime translation operator compressed to an interval of length $D$ as in IV.A, and let $T_{\rm diff}=T_\pi-T_{\widetilde\pi}$. Use either the ordinary weights or their difference, respectively. Order the positive displacements of distinct surviving nodes by the thresholds
\[
 \alpha_j=\sup(\{0\}\cup\{a>0:\#\{w=-ix+\gamma:x\ge a,\ m_w\ne0\}\ge j\}).
\]
The same notation applies to the signed weights of the difference.
\begin{proposition}
For either translation operator, both constrained $j$th edges of IV.A, Chapter IVa, have logarithmic rate $\alpha_j$ if $\liminf DB(D)>j\pi$ and $\log\log(3+B(D))=o(D)$. The statement also holds for the positive and negative eigenvalues after normalization by an energy comparable to $\int\log(2+|t|)|\widehat g(t)|^2dt$. Under GRH for $\pi$ and fixed $B>0$ the ordinary upper and lower limits of Chapter IV, equation (4), hold with $p_\pi,m_\pi$ in place of the degree-two data. For $s=\pm1$ the difference satisfies
\[
 \lim_{D\to\infty}\frac1D\sup_{\|g\|=1,\ \|g'\|\le B}
 s\langle T_{\rm diff}g,g\rangle
 =\sup_{\mu\in\mathcal P_B}\int (s[m_\pi(-t)-m_\pi(t)])_+\,d\mu(t),
\]
where tests are in $H_0^1(I_D)$ and $m_\pi(t)$ here is the line multiplicity.
\end{proposition}
\begin{proof}
The sampling upper bound of IVa (3) uses the unit-bin count with absolute weights. Kill the fewer than $j$ nodes above a trial exponent by imposing evaluations on a $j$-plane. The smooth archimedean symbols grow at most logarithmically. For the reverse inequality use the rescaled Dirichlet modes and interpolating measures of IVa, Section 3, on the union of retained nodes. Multiply the phase at each reflected target by its weight sign. This makes its contribution have the prescribed sign. The high-node absolute sum and derivative Gram estimates are unchanged. Min--max with the stated form denominator gives the compact version. Under GRH use the wave packets of Chapter IV, Section 5. For the difference drop unfavorable atoms in the upper bound, applying the same tail estimate to absolute multiplicities. In the lower bound move any unfavorable frequency to a nearby nonresonant point after creating strict budget slack. The bounded gamma difference disappears on division by $D$.
\end{proof}

\begin{corollary}[Outer poles of a shifted product]
Consider the signed divisor of
$\Lambda_\zeta(z)\Lambda_\zeta(1+z)\Lambda_f(1/2+z)$,
where $\Lambda_\zeta(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ and $f$ is a cuspidal degree-two form with the usual strip and reflection. This is the shifted product arising in the Saito--Kurokawa factorization with these completions. The negative Hermite edge at $u=0$ has rate $B_C(1,0)$. For the signed divisor form on $I_D$ the maximum negative part over unit tests with derivative budget $B(D)\ge\pi/D$ has logarithmic rate one, without GRH.
\end{corollary}
\begin{proof}
The outer poles at $z=\pm1$ are simple and all other nodes have $|\Re z|<1$. Combine orders at zero. The rate is strictly increasing in positive displacement at fixed ordinate and maximal at zero ordinate. Local finiteness and the large-ordinate bound isolate the leading pair. For the interval use (3) of IVa with strip bound one, applying its unit-piece proof to the zero sum. For unrestricted derivative budgets it is enough here to bound the negative maximum for finite or sub-double-exponential budgets as specified below. For a direct bound with arbitrary budget, use the positivity of the on-line terms and control high-frequency off-line pairs only if an energy bound is available. The rigid normalized cosine at the threshold has transform
\[
 F_D(z)=\sqrt{2/D}\,(2\pi/D)\cosh(zD/2)/(z^2+\pi^2/D^2).
\]
The outer pair contributes $-2F_D(1)^2\asymp -e^D/D^3$ in magnitude and sign. After scaling by $D^3e^{-D}$ each other fixed term tends to zero. Outside the unit disk they are dominated by a constant times $|z|^{-4}$, summable by the local count. This proves the lower rate.
\end{proof}
'''.replace(r'$B(D)\ge\pi/D$ has',r'$B(D)\ge\pi/D$ and $\log\log(3+B(D))=o(D)$ has').replace('For unrestricted derivative budgets it is enough here to bound the negative maximum for finite or sub-double-exponential budgets as specified below. For a direct bound with arbitrary budget, use the positivity of the on-line terms and control high-frequency off-line pairs only if an energy bound is available.',r'For the prescribed budgets the energy is at most $\log(2+B(D))=e^{o(D)}$ up to a constant, giving the upper rate.').replace(r'$-2F_D(1)^2\asymp -e^D/D^3$ in magnitude and sign',r'$-2F_D(1)^2$, negative of order $e^D/D^3$')
edit('B-Signed-spectra',lambda t:t.replace(r'\section{A prime-only',extra+r'\section{A prime-only').replace(r'\tag{7}',r'\tag{6}').replace('(7)','(6)').replace(r'\tag{6}.' ,r'\tag{6}.').replace(r'{4R}.\quad} \tag{6}',r'{4R}.\quad} \tag{7}').replace('inner limit in (6)','inner limit in (7)').replace('subsequences in (6)','subsequences in (7)').replace(r'\section*{Sources}',r'''\paragraph{A multi-pair check.}
With $C=2$, $u=0$, nodes $0.5-0.38i,1.3-0.235i,0.25-0.12i$ and their conjugates of weights $3,-2,1$, the first two recovered absolute orders using the full matrix are
\[
\begin{array}{c|cc}
 R&\sqrt{P_1}&\sqrt{P_2/P_1}\\\hline
 8&3.011195&1.946271\\
 16&3.004475&1.998553\\
 24&3.000401&2.000130\\
 40&3.000004&2.000026
\end{array}
\]
The script \texttt{checks.py} includes the lower-rate pair in the matrix but excludes it from the first two Gram determinants. The tests concern synthetic data only.

\section*{Sources}
For the spinor normalization see \href{https://msp.org/pjm/2025/335-1/pjm-v335-n1-p08-s.pdf}{Weighted low-lying zeros of $L$-functions attached to Siegel modular forms}. The shifted example above is formulated for the displayed meromorphic product. '''))
audit=r'''
\section{Why the uncentered model requires extra care}
For fixed rank $N\ge3$ let $U$ be Haar on $\mathrm{SU}(N)$ and $L_p(s)=\det(1-p^{-s}U)^{-1}$. To quadratic order the mean of the product of the ratio at $(a,a+z_1)$ and its dual at $(b,b+z_2)$ has nonconstant term
\[
 (p^{-a}-p^{-a-z_1})(p^{-b}-p^{-b-z_2}).
\]
Indeed $\mathrm{tr}\,U$ has mean zero and mean square modulus one, while neither $\mathrm{Sym}^2$ nor $\Lambda^2$ has invariants. This gives the leading four zeta factors. At rank two $\Lambda^2$ is trivial and the same-side terms survive. The local calculation by itself gives no global uniform decay exponent.

\begin{proposition}[Bias of a linear taper]
For the independent degree-three model with $Y_1=Y,Y_2=Y^2$, let $P_{\rm lin}(n)$ equal one up to $Y$, decline linearly in $\log n$ to zero at $Y^2$ and vanish thereafter. At $s=9/10+it$ there exist real $t$ for which
\[
 \E_*|L_*(s)M_{\rm lin}(s)|^2\ge 1+cY^{-17/25}/\log Y .
\]
In particular an error $O(Y^{-4/5}/\log^2Y)$ uniform in all heights is impossible for this uncentered quantity.
\end{proposition}
\begin{proof}
The exact local mean of $L_p(s)/L_p(s+z)$ is $1+p^{-3s}(p^{-2z}-p^{-3z})$, by pairing $\mathrm{Sym}^1$ with $\Lambda^2$ and $\mathrm{Sym}^0$ with $\Lambda^3$. Thus the global first moment with taper is a finite phase polynomial. Each selected prime contributes a cube in the phase and either a square or a cube to the taper argument. This expansion follows by taking the finite reciprocal series first and using mean-square convergence for the numerator.

On the torus of primes up to $Y^2$ set $p^{-3it}=1$ on $\mathcal P=[Y^{2/5},2Y^{2/5}]$ and average the other coordinates independently. Only subsets of $\mathcal P$ remain. The singleton contribution is
$\sum_{\mathcal P}p^{-27/10}(P_{\rm lin}(p^2)-P_{\rm lin}(p^3))\gg Y^{-17/25}/\log Y$
by the prime number theorem, since the difference tends uniformly to $1/5$. Larger subsets cost $O((\sum_{\mathcal P}p^{-27/10})^2)$ by absolute summation. Some assignment attains at least this average in real part. Use Kronecker approximation and then the lower bound by the squared modulus of the mean.
\end{proof}
The argument gives no polynomial bound on the witnessing height. It does not contradict a restricted-height result. The centered proof above has different cutoffs and a different observable.
'''
edit('D-Centered-density',lambda t:t.replace(r'\section*{References}',audit+r'\section*{References}'))
