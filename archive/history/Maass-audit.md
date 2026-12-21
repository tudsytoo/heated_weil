# Referee report on the two heated Weil-form manuscripts

**A** denotes the frequency-restricted degree-two draft. **B** denotes the non-self-dual degree-three draft. Line numbers refer to the submitted TeX sources. These are assessments of mathematical interest conditional on completing proofs, not acceptance probabilities or priority claims.

| Result | Interest | Recommendation |
|---|---:|---|
| A, ordered signed Hermite rates and constrained edges | 8/10 | Lead paper, restore full proofs |
| A, finite tests and short prime correlations | 7/10 | Quantitative equivalences |
| A, centered density alternative | 8/10 | Separate paper after independent verification |
| A, family constants and nonvanishing as written | 4/10 | Incomplete and partly misstated |
| B, signed divisor and chiral spectrum | 7/10 | Develop the general signed theorem |
| B, local compact-group calculation | 5/10 | Keep local terms |
| B, doubled rate and CAP application | — | Withdraw as written |

Compare Suzuki and Connes [1,2] on Weil forms. The strongest distinction is the ordered rates at both signed edges with prescribed center and derivative budget. Compare nonvanishing with [3,4] using exact windows and weight conventions. Neither submission proves an individual zero-free strip. Retain the verification declaration in A only after personal verification.

## 1. Degree two

**A 39–138.** Use $\liminf DB(D)>j\pi$ and the upper growth condition in the abstract. Pointwise $DB>j\pi$ allows exponentially small slack. Poincaré controls feasibility, not the onset of unrestricted sign removal. Kronecker cannot choose prime-power phases independently. Logarithmic sampling is convincing. The interpolation measures generally depend on $D$ through phases. Restore the fixed right inverse giving bounded total variation, the high-node tail and passage to the form domain. Count eigenvalues with multiplicity. For strict $\kappa_D<1$ under GRH one needs uniqueness for an entire transform of exponential type vanishing at all distinct ordinates. Counting with multiplicities alone is insufficient. One route uses the GRH multiplicity estimate $o(\log t)$, zero counting and Jensen.

**A 140–191.** Define the gamma integrals, sine and cosine statistics and residual inversion separately. Volterra bounds a prefix. To recover the last proportional interval take an exponent between $(1-\theta)b$ and $b$ when $b>0$ and exclude the earlier prefix by its upper bound. Restore the odd-sine positive smoothing construction including real competitors. For bounded gaps give the leading trigonometric polynomial on the orbit closure, explain nonvanishing and the negative value by its mean, then separate the next pole modulus.

**A 193–305.** Restore the disk absolute square sums and negative-mass proof. Only finitely many ordinates matter for heat growth after a uniform tail bound. Specify the Fourier identification before applying $Q$ to frequency-side Hermites. Write $\beta_j(C,u)$ for the rate list to avoid overwriting $b_j$. Define $P$, fix $\eta>0$ and restore tilting and bounded interpolation from IVf. Take $R$ first. Add $0<h\le1$, definitions of $\nu_h,s_\kappa,B_{X,j}$ and the localization and density proofs from IVg. To exceed square root choose $1/2<\sigma<2b$.

**A 308–318.** Remove the exceptional-character onset claims. Fixed-character asymptotics give no uniformity in conductor. For fixed $b<1/2$, $2b^2<1/2$. The asserted equality of rates fails. The proof does not prescribe almost all signs at the proposed polylogarithmic scale. Even the formal balance with $D\sim(\log\log|d|)/b$ introduces $-3\log b$ inside the parentheses through $3\log D$. Other zeros need separate control.

**A 322–364.** There is no proof of the family suite in this file. Item 2 ends at “at most” without a bound. Distinct differences need separation relative to block width. Fixed moments alone do not justify growing moments. Specify probability qualifications for the tent bound. In item 3 the event $\sup Q\le0$ means failure everywhere. Failure somewhere is $\inf Q\le0$. Define the polynomial and derivative variances. The given constant ratio is asymptotic to $(1+\sqrt6)2^h/(2\sqrt{\pi h})$ since the denominator prefactor tends to one.

The diagonal truncated at $\log p\le\sigma L/2$ has main term $\tau(1-e^{-\sigma^2 L^2/(8\tau)})$ by integrating $v e^{-v^2/(2\tau)}$ for growing $\tau$. To obtain $\tau+o(\tau)$ with negligible off-diagonal one needs $\tau=o(L^2)$, whereas $\tau\ll L^2$ includes fixed multiples. Full-spectrum orthogonality leaves a continuous term of uncontrolled sign for the distinct-prime sum. Bound it before asserting the cuspidal asymptotic. Move the GUE prediction out of the unconditional theorem.

**A 366–394.** The short-piece collapse is genuine. Take $V=1$ up to one and zero from two onward. Only the surviving convolution lies in the transition range. For $Y<m<2Y$ the only omitted divisor is $m$. For each squarefree $r$ the sum of $1/q$ over $Y<rq^2<2Y$ is bounded. Squaring $O(Y^{-u}/\sqrt r)$ and summing gives $O(Y^{-2u}\log T)$ by short orthogonality. Restore both choices of $X,Y$ from IVd for fixed displacement.

The other logarithm savings are not proved by crossing the weight pole in one sentence. Near $v=\pm t_f$ control the effective length uniformly. Avoiding the pole of $\zeta(1+2it)$ does not give a uniform constant for $1\le |t|\le T$. The coprime squarefree partial sums and shifted Mellin integral need estimates. Combining only the collapse with IVe gives the conservative fallback

$$
(H+1)\left[(\log T)^3(1+\log\log T)^2Y^{-\delta}
+(\log T)^2Y^{-2\delta}\right].
$$

This already yields threshold $3/(1+\vartheta)$ with strict slack. An away-from-zero claim requires the enlarged detector interval to avoid zero.

**A 395–462.** The eight factors capture the quadratic terms. The approximate functional equation introduces a third variable $w$ shifting the numerator, absent from line 429. The dual changes the shifts. Its residues and error do not follow from the unshifted expression. In particular $T^{-4u}\log T$ is not $O(Y_1^{-u})$ at $u=1/\log Y_1$. Initial uniform bounds overlook $\zeta(1+2u)$. The square poles $z_1=-u-it$, $z_2=-u+it$ also lie on $z_1+z_2=-2u$. Compute the joint contribution. Leading constant one needs probability normalization before passage to a hard interval. At fixed $\delta\log T$, $1/\delta$ still costs order $\log T$. No vanishing proportion follows there.

The separate proof proposal Centered-density estimates $LM-1$ with smooth logarithmic weights and applies Jensen to $1-(1-LM)^2$, preserving zeros and bounding log modulus by $|1-LM|^2$. It does not certify the uncentered asymptotic.

**A 464–504.** The general opposite-sign cutoff is false. The oscillatory phase $x\sinh v-2Tv$ is stationary at zero for $x=2T$, inside the claimed range. At Gaussian width $M\gg T^{1/3+\epsilon}$ even the cubic variation on $|v|\ll1/M$ is small. The narrower first-moment indices may avoid this region since $\sqrt{na}\ll T^{(1+\theta_0)/2+o(1)}=o(T)$. The central second moment can use both parities but parity-dependent gamma weights need treatment. The first moment is signed and needs an Eisenstein estimate. A smoothed calculation does not automatically imply the hard-window proportion. Passing to $u=0$ is outside the preceding uniform range. Distinguish parity and root sign. The conditioning bound needs the vector and range of $h$. CRT for a sufficient progression does not apply to every sign-matching character.

## 2. Degree three

**B 77–159.** Match $A_F(1,p)$ versus $A_F(p,1)$ with the gamma parameters and Euler product. Phase removal works. A second moment and positivity do not give the dyadic lower bound $\sum |A_F(p,1)|\log p\gg_F X$. A fraction $X^{-2\theta}$ of values of size $X^\theta$ has order-one mean square and vanishing first absolute moment. This tests the inference, not an actual automorphic form. The general LRS exponent is $2/5$, not $5/14$.

Repair higher powers using unitarity. Degree-three local moduli are all one or $R,1,R^{-1}$ with $R>1$, hence $R\le |A_F(p,1)|+2$. For $R\le p^\theta$, $\theta<1/2$ and $a\ge3$,

$$
 |c_F(p^a)|p^{-a/2}\ll(1+|A_F(p,1)|^2)p^{-1-(a-2)(1/2-\theta)}.
$$

Sum geometrically and use the prime second-moment upper bound. Squares cost $O_F(D)$. On the stated prime second-moment asymptotic a weaker lower bound $X^{1/2-\theta}$ for the unrestricted norm follows by bounding one factor pointwise. The signed edge proof is independent of the sharp unrestricted estimate.

**B 161–252.** The Hermite proof uses only reflection $w\leftrightarrow\bar w$. Extend it directly to signed weights $d_w=m_F(w)-m_{\widetilde F}(w)$, dropping nodes of weight zero. Each pair contributes $4\pi d_w\Re(F(w)\overline{F(\bar w)})$. Multiply the sign of the interpolating combination by $\operatorname{sgn}(d_w)$. The IVf min–max proof then gives every ordered signed rate with no unique maximizer. A common node with unequal multiplicities contributes at the same location in both forms. The opposite height can be suppressed, but the common part cancels algebraically. At center zero parity conjugates the difference to its negative, giving exact spectral symmetry for every finite Hermite compression.

Use $g(v)=\Re\psi(1/4+iv/2)=\log(|v|/2)-1/(24v^2)+O(v^{-4})$ with differentiable expansion. The draft omits $-\Re(1/(12z^2))$. Summing $g(r+\nu_j)-g(r-\nu_j)$ cancels the linear term and gives $2\nu_1\nu_2\nu_3/r^3+O_F(r^{-5})$ as claimed. The half-line identity needs a continuous branch of $\log\Gamma$. Matrix domination follows from positivity of both summands.

## 3. Counterexample to the uniform uncentered diagonal

**B 254–321.** The local degree-two four-zeta calculation is sound near the reference lines for $\mathrm{SU}(N)$, $N\ge3$. Its global consequence is false for the stated Haar expectation uniform in all real heights. If a different truncated diagonal is intended it must be defined and evaluated separately.

Set $Y_1=Y$, $Y_2=Y^2$, $u=2/5$, $\sigma=1/2+u=9/10$. Use B’s linear transition $P$ and independent Haar matrices at the primes. Write $F_*=L_*M_*$. The random $L$ series converges in mean square at $\sigma>1/2$ by character orthogonality. At a prime the exact first moment of the ratio with reciprocal shift $z$ is

$$
 \mathbb E_*[L_p(s)/L_p(s+z)]
 =1+p^{-3s}(p^{-2z}-p^{-3z}),\qquad s=\sigma+it .
$$

Indeed $\mathrm{Sym}^1\otimes\Lambda^2$ and $\mathrm{Sym}^0\otimes\Lambda^3$ supply the two extra trivial characters. In $\mathbb E_* F_*$ each selected prime therefore occurs to exponent three in the phase and exponent two or three in the cutoff argument, with opposite signs.

Put $\mathcal P=\{p:Y^{2/5}\le p\le2Y^{2/5}\}$. On the finite torus of primes up to $Y^2$, fix $p^{-3it}=1$ on $\mathcal P$ and average every other phase independently. The mean is a finite polynomial since unselected numerator factors have Haar mean one. All terms involving a prime outside $\mathcal P$ vanish on phase averaging. The surviving single-prime contribution is

$$
 \sum_{p\in\mathcal P}p^{-27/10}(P(p^2)-P(p^3))
 \gg Y^{-17/25}/\log Y ,
$$

as $P(p^2)=1$ and $P(p^3)=4/5+O(1/\log Y)$. Higher subsets cost $O((\sum_{p\in\mathcal P}p^{-27/10})^2)$ by the product bound with two choices per prime. Some assignment has real mean at least $1+cY^{-17/25}/\log Y$. Kronecker approximation by a real $t$ preserves half this gain. Therefore

$$
 \mathbb E_*|F_*|^2\ge|\mathbb E_*F_*|^2
 \ge 1+c'Y^{-17/25}/\log Y ,
$$

contradicting the asserted $1+O(Y^{-4/5}/\log^2Y)$. The construction gives no polynomial height bound and does not disprove a separately proved restricted-height density theorem. It shows why the omitted single residues matter. The residual factor at $(0,z)$ is not identically one.

The centered model estimate in the companion note avoids this bias. Its local proof extends to fixed $\mathrm{SU}(N)$ because the trace has mean zero and eigenvalues have modulus one. A higher-rank family transfer needs a norm inequality for multi-index Hecke polynomials, the dual transforms, conductor variation, and treatment of continuous and residual spectra. A scalar cutoff on $m_1m_2$ is insufficient as stated. Four versus eight leading factors do not prove an optimal decay barrier. Separate the local compact group from Katz–Sarnak low-zero symmetry. For self-dual standard representations the $(1,1)$ block also has an invariant with negative sign in the ratio.

## 4. Other corrections and a variance reduction

**B 323–381.** For the real odd sine, $\overline{F_d(\bar z)}=F_d(z)$ whether or not $\bar z$ is a zero. Thus the product is exactly $-F_d(z)^2$ and $F_d(0)=0$. The quotient can still have complex coefficients. The diagonal of a Hermitian form is real, so $\Im Q_F=0$. The difference of the two forms is the correct object. The even tent energy is invariant under conjugating all coefficients and cannot distinguish orientations alone. Vanishing of the cubic coefficient tests only the tempered archimedean parameter. A global classification needs another argument. The adjoint quotient requires separate treatment of poles and cancellations.

In the stated Saito–Kurokawa factorization $s=1/2+z$ gives $\zeta(z)\zeta(1+z)L(1/2+z,f)$. The finite factors have candidate poles at $z=1,0$. With completed zetas one has candidates at $-1,0,1$ and the central order depends on the other factor. The outer pair is at $\pm1$, not $\pm1/2$ [5]. Shifted nontrivial zeta zeros also occur. Withdraw the proposed exponent $1/2$, the unconditional/conditional wording and the Arthur-block inference. First combine all zero and pole orders at each location.

**A direct variance reduction.** In IVg replace the sinc-squared measure by a centered Gaussian probability with density $h e^{-h^2u^2}/\sqrt\pi$, $h=e^{-\sqrt T}$. The exponential rate $2b^2$ for the log of one plus squared cosine energy follows from the same local lower and integrated upper bounds. Powers cost polynomial size. With all powers the complex exponential sum is

$$
 A(u)=\sum_{d,m}\frac{\mu_f(d)\lambda_f(m)\log m}{\sqrt{dm}}
 e^{-(\log(dm))^2/(4T)}(dm)^{-iu}.
$$

Its real part is the required statistic since $-L'/L=(1/L)(-L')$. For fixed $\epsilon>0$ insert a smooth cutoff $\phi(\log m/T)$ zero below $\epsilon$ and one above $2\epsilon$. This long-$m$ part has Gaussian $L^2$ norm $O_B(e^{-BT})$ for every fixed $B$. Truncate $d\le e^{AT}$ by Gaussian decay and crude polynomial bounds with $A$ chosen for $B$. For each $d$ take the Mellin transform in $m$ of the cutoff times the Gaussian. On $\Re w=-K$ it is $O_{K,N}(T^{O_N(1)}e^{-K\epsilon T}(1+|\Im w|)^{-N})$ by integration by parts. Shift there against $-L'(1/2+iu+w,f)$, entire with polynomial vertical growth. For $|u|\le e^{2\sqrt T}$ this costs $e^{o(T)}$ at fixed $K$, absorbed by choosing $K$ after $A$. Outside, Gaussian probability beats the absolute sum. The remaining range $m\le e^{2\epsilon T}$ leaves a long reciprocal polynomial. This bypasses individual shift estimates but locates the hard cancellation in the inverse coefficients. It is not a zero restriction.

## Selected comparisons

1. [Suzuki, Weil’s quadratic form via the screw function](https://arxiv.org/abs/2606.09096)
2. [Connes, On Eigenvalues of the Weil Quadratic Form](https://arxiv.org/abs/2612.11934)
3. [Balkanova, Huang and Södergren, Non-vanishing of Maass form L-functions at the critical point](https://arxiv.org/abs/1810.07991)
4. [Liu, Nonvanishing of central L-values of Maass forms](https://arxiv.org/abs/1702.07084)
5. [Weighted low-lying zeros of L-functions attached to Siegel modular forms](https://msp.org/pjm/2025/335-1/pjm-v335-n1-p08-s.pdf)
