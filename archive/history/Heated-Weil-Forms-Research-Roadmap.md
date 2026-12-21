# Heated Weil Forms | Ranked research roadmap

20 December 2026 · Working document for the authors

**Start with the fixed-angular-momentum theorem on a ball. Then pursue the sharp rate for unperturbed eigenvalues.** The first is the best return per page. The second is the most interesting research problem I would take on next. A new computation through dimension 32,768 suggests a transition at fractional order $s=1/2$ that the proposed uniform $O(m^{-2})$ statement would miss.

The five suggested extensions overlap the earlier prime proposal. I separate the geometric and arithmetic branches of the translation problem because their boundary regularity, proof risks and useful first results differ. Part II preserves the full previous prime proposal, including its pilot code. Its priorities apply within the arithmetic branch. The table below ranks the whole program.

## Part I. Priorities for the paper

| Rank | Direction | Potential payoff | Effort and principal risk | Recommended placement |
|---:|---|---|---|---|
| 1 | Fractional ball in each angular sector | High, broadens the main theorem with little new machinery | Low to moderate. Check support, normalization and domain | Main paper |
| 2 | Sharp fixed-index Dirichlet eigenvalue rates | Very high, could reveal a critical exponent | Medium to high. Evidence challenges the proposed rate | Exact $s=1$ benchmark now, general theorem as next major project |
| 3 | Selberg closed-geodesic terms | Very high for the geometric claims | High. Need to distinguish preserving the shift from preserving the remainder | One-shift lemma now if proved, full result in a follow-up |
| 4 | Maass prime translations | Highest direct relevance to JJSL | High. Rough endpoints, repeated returns and signed sums | Separate paper starting with the contact experiment in Part II |
| 5 | Mixed power and logarithmic symbols | High conceptual value if predictive | Medium to high. A local exponent can miss nonlocal corrections | Short conjecture and calibration now |
| 6 | Collar shielding under degeneration | High for spectral geometry | High. The proposed lower-bound argument omits entire classes of geodesics | Independent project after a uniform counting estimate |

The ranking weighs how much a result changes the paper, the evidence for a workable proof, and how much of the current argument can be reused. If the immediate objective is arithmetic zero detection, move rank 4 to the front. A finite-radius asymptotic still needs a separate arithmetic cancellation estimate to constrain zeros.

**Evidence and scope.** The starting points are the supplied manuscript, the logarithmic-shift proof draft, and the five proposed extensions. References to a later TeX version and the $X_{0.25}$ computation are author reports. I have not checked that TeX source or reproduced that surface experiment. The new eigenvalue computations below use only the homogeneous multiplier. Conditional extensions inherit the outstanding proof checks of the underlying one-dimensional result.

### 1. Fractional balls in fixed angular momentum

**Target.** On $B_R\subset\mathbb R^d$ use the restricted fractional Laplacian defined by the full-space Fourier energy of the zero extension. Fix a normalized spherical harmonic of degree $\ell$. Write the wave as $r^{-(d-1)/2}u(r)Y_\ell(\omega)$ so the radial norm is $L^2(dr)$. The radial Fourier map after removal of its constant phase is the Hankel transform of index
$$
\nu=\ell+d/2-1,\qquad \alpha=\nu+s.
$$
The proposed energy isometry on that sector is $U=\mathcal H_{\nu+s}\,M_{\rho^s}\,\mathcal H_\nu$. The first $m$ radial oscillator states are carried to the first $m$ Laguerre modes of index $\alpha$ because their polynomial span is unchanged by the parameter shift. The neighboring oscillator energies are $(4m+2\alpha\pm2)v$. Their midpoint is **exactly**
$$
R_{\mathrm{eff}}^2=(4m+2s+2\ell+d-2)v.
$$
The $O(m^{-2})$ belongs to the comparison with a simple transverse crossing, conditional on the Green expansion and support lemma. For $d=3,\ell=0,s=1/2$ this predicts $(4m+2)v$. The one-dimensional even and odd sectors recover $\nu=\mp1/2$, respectively.

**Proof tasks.**

1. Derive the inverse Sonine integral with the stated radial measure. Prove inclusion of the inverse image of $L^2(0,R)$ in the zero-extension energy space and density in that space. A complete image basis by itself proves only one direction. Use the solid harmonic times a weighted Jacobi basis, or prove the forward support property on a smooth core.
2. Check the regular realization at zero and smooth-probe behavior $W(r)=r^{\alpha+1/2}F(r^2)$. Verify the measure factors in the boundary functional against $s=0$ and $s=1$.
3. State the result per sector, with the harmonic multiplicity restored afterwards. Keep $\ell$ fixed. Neither uniformity in growing $\ell$ nor summation over a Fermi sea follows from a fixed-sector estimate.

**Acceptance test.** Include one 3D radial example and one $\ell>0$ example, recovering the Bessel-zero benchmark below for $s=1$. The massless kinetic energy $|D|$ gives a natural 3D application. A physical box must use the same exterior condition.

### 2. The Dirichlet spectrum and a possible critical order

**Question.** For fixed mode $k$ how fast does the Hermite compression of $|D|^{2s}$ approach the restricted Dirichlet eigenvalue at the energy midpoint? Distinguish this from controlling every mode up to the truncation. The reference values $\pi^2$ and approximately $2.75475$ on $[-1,1]$ are the first **odd** levels for $s=1$ and $1/2$.

**Operator correction.** Under the energy isometry $U$, the physical mass form is represented by $J^*J$, where $J$ maps an energy coordinate back to the physical function in $L^2$. Use the inverse transform restricted to the supported subspace for $J_R$ and to the finite oscillator subspace for $J_m$. The reciprocal eigenvalues are those of $J_R^*J_R$ and $J_m^*J_m$. Writing $UU^*$ with the energy adjoint just gives the identity. The Green theorem for fixed smooth inputs needs additional estimates for these varying eigenvectors.

**A result available immediately.** At $s=1$, multiplication by $v|\xi|^2$ compresses to the Laguerre Jacobi matrix of index $\nu$. Its $k$th eigenvalue is the $k$th zero $x_{m,k}^{(\nu)}$ of $L_m^\nu$. The classical fixed-index zero expansion gives
$$
\lambda_{m,k}=x_{m,k}^{(\nu)}/v
=\frac{j_{\nu,k}^2}{R^2}+O_{\nu,k,R}(m^{-2}),
\qquad v=\frac{R^2}{4m+2\nu+2}.
$$
This is a useful control across dimensions. The Laguerre zero asymptotic is classical.

**New numerical check.** For $R=1$, $\nu=1/2$, and the first odd eigenvalue, use the reference-free statistic
$$
D_m=m^2(\lambda_{2m,1}-\lambda_{m,1}),\qquad v_m=(4m+1+2s)^{-1}.
$$
A pure $C/m^2$ error gives a constant limit for $D_m$. A $(C\log m+B)/m^2$ error gives constant increments under doubling. A power $m^{-1-2s}$ gives the ratio $2^{1-2s}$.

| $m$ | $s=1/4$ | $s=1/2$ | $s=3/4$ | $s=1$ |
|---:|---:|---:|---:|---:|
| 256 | 0.48195 | 0.25923 | −0.13467 | −1.28192 |
| 1,024 | 0.95477 | 0.33844 | −0.12820 | −1.28850 |
| 4,096 | 1.88842 | 0.41717 | −0.12481 | −1.29015 |
| 8,192 | 2.65816 | 0.45647 | −0.12380 | −1.29042 |
| 16,384 | 3.74444 | 0.49573 | −0.12309 | −1.29057 |

At $s=1/2$ the last two increments are $0.03929$ and $0.03927$. At $s=1/4$ the last doubling ratio is $1.409$, close to $\sqrt2$. These finite data motivate the following **candidate orders of the midpoint error** for fixed $k$:
$$
\begin{cases}
m^{-1-2s},&0<s<1/2,\\
m^{-2}\log m,&s=1/2,\\
m^{-2},&1/2<s\le1.
\end{cases}
$$
All three preserve the leading midpoint to $o(m^{-1})$. A bounded sequence over a finite range cannot settle the asymptotic. Test a second parity, higher modes, and $s=0.45,0.55$ before claiming a transition.

**Proof strategy.** In the normalized Laguerre basis let $D_\eta(k)=\sqrt{\Gamma(k+\eta+1)/k!}$ denote a diagonal matrix. The connection from $L^\nu$ to $L^{\nu+s}$ is lower triangular with coefficients $(-s)_j/j!$ by the generating function. Its inverse $T_s$ has coefficients $(s)_j/j!$. The inverse compressed multiplier is exactly
$$
v^s D_\nu T_s^{\mathsf T}D_{\nu+s}^{-2}T_sD_\nu .
$$
Compare this weighted discrete fractional integral with its continuous mass operator. In the second-order error, look for a sum proportional to $\sum_{j\le m} j^{2s-2}$ multiplied by $m^{-1-2s}$. This would give all three regimes. Derive its coefficient and rule out cancellation against the eigenvector correction. A spectral gap and residual estimate are needed to pass from a Rayleigh quotient to an eigenvalue.

**Reproduction.** The code below uses FFT products with triangular Toeplitz matrices. A separate dense Gauss–Laguerre quadrature of order 128 with weight $e^{-x}x^{\nu+s}$ agreed with the first eigenvalues at $m=128$ to within $3\times10^{-11}$ across the four orders. The larger runs use double precision and are diagnostic. The statistic magnifies roundoff by $m^2$.


```python
import numpy as np
from scipy.special import gammaln
from scipy.sparse.linalg import eigsh,LinearOperator
from scipy.linalg import matmul_toeplitz
for s in [.5,1,.25,.75]:
 last=None
 for m in [2**j for j in range(7,16)]:
  k=np.arange(m); nu=.5; v=1/(4*m+1+2*s)
  def E(x):return np.sqrt(np.exp(gammaln(1+x))*np.cumprod(np.r_[1.,1+x/k[1:]]))
  a=E(nu); b=1/E(nu+s); t=np.cumprod(np.r_[1.,1+(s-1)/k[1:]]); z=np.zeros(m)
  def M(x):
   y=b*matmul_toeplitz((t,z),a*x)
   return a*matmul_toeplitz((np.r_[1.,z[1:]],t),b*y)
  e=(v**(-s))/eigsh(LinearOperator((m,m),matvec=M,dtype=float),k=1,which='LA',return_eigenvectors=False,tol=1e-13,v0=np.ones(m))[0]
  if last is not None: print(s,m//2,(e-last)*m*m/4)
  last=e
```

### 3. Closed geodesics and the Selberg shift

**Question.** For the odd Selberg block, do the closed geodesics preserve $(4q+2)v=R_*^2+O(q^{-2})$ at a simple crossing? Ask first for $o(q^{-1})$, which fixes the shift 2. The full $O(q^{-2})$ estimate is a stronger statement. The eigenvalue test in §2 warns that an order-zero contribution at $s=1/2$ deserves its own remainder calculation.

**First calculation.** Insert one symmetric translation $B_a=\tau_a+\tau_{-a}$ with adjustable strength into the Plancherel operator. Use the derivative identities of Part II with the sign matched to the geometric trace formula. The shifted lengths are $a=n\ell(\gamma)$, including all iterates. Match the orientation convention and Fourier measure to a heat-trace benchmark before fitting shifts. A very small Mehler tail for omitted lengths does not estimate any retained translation.

For a square-root endpoint $u(R-d)\sim C_x d^{1/2}$ with parity $\varepsilon$, the continuous overlap satisfies
$$
2\Re\langle u,\tau_{2R-h}u\rangle
\sim (-1)^\varepsilon \frac{\pi}{4}|C_x|^2 h^2.
$$
Indeed the remaining overlap has length $h$ and $2\int_0^1\sqrt{y(1-y)}\,dy=\pi/4$. Thus a turning layer of width $\delta=(v^2/(2R))^{1/3}$ suggests a contact scale $\delta^2\asymp v^{4/3}$, between the two proposed accuracies. Derive the weighted edge profile for the energy inverse before assigning a constant. The constant-probe Airy pilot in Part II has different boundary data.

**Proof sequence.** First bound the separated first response uniformly for lengths in a compact subset of $(0,2R)$. Next analyze the translated forcing at $\pm(R-a)$ after applying the inverse of an order-one symbol. The forcing has the square-root cusp. The solution requires its own regularity analysis. Then test repeated paths, including a return and $a+b=2R$. Excluding individual contacts alone leaves those cases open. Finally sum over the finite geometric data at fixed radius and control the tail. On the reported surface $X_{0.25}$ request the length list, deflation convention and several successive values of $q$ before using it as evidence.

**Decision.** Publish the shift and the remainder as separate conclusions if only the first survives. A transition theorem for a single length would also connect the geometric and prime branches directly.

### 4. Maass prime translations

**First arithmetic priority.** Execute Part II §§2–3 with the actual logarithmic inverse. At $R=(\log2)/2$ there is exactly one first contact and the continuous overlap is zero. At $R=0.50$ only the translation by $\log 2$ is active. Comparing these two tests distinguishes a turning-layer effect from the error for separated lengths.

The main risk is a translated endpoint returning to itself at second order. First-order cancellation does not decide this. Part II gives the operator identities, contact scaling, pilot experiment, second-order tests, and conditions for continuing to the full Hecke sum. Avoid treating the pure projector pilot as evidence for the numerical constant of the logarithmic inverse.

### 5. A local homogeneity law for mixed symbols

**Calibration.** For $a(t)=t^{2s}(\log t)^\beta$ at $t>1$,
$$
 \frac{ta'(t)}{a(t)}=2s+\frac{\beta}{\log t}.
$$
At $t=4m/R$ the local-slope conjecture therefore gives the shift $2\varepsilon-1+2s+\beta/\log m+O((\log m)^{-2})$. The proposed $\beta/(2\log m)$ loses a factor of two. The half-factor occurs in the exponent $s_{\rm eff}$ before multiplying by two. Use a positive smooth low-frequency extension for arbitrary real $\beta$.

**An immediate test of scope.** For $a(t)=\log t^2+c$, sampling its slope at $4m/R$ gives second numerator $\log(R/4)-c/2$. The logarithmic proof draft predicts $\log(R/2)-1-c/2$. The difference, draft minus slope, is $\log 2-1$. If the draft holds, a single cutoff slope already misses the second coefficient. Changing the cutoff constant to fit it would need an independent derivation.

**Best route.** Differentiate at $\beta=0$ in a fixed sector. The perturbation at high frequency is $|t|^{2s}\log\log|t|$. For normalized simple eigenvectors compare the finite and continuous expectations of that multiplier by the eigenvalue derivative formula. Vary the low-frequency extension twice and check the stability of the inferred coefficient. Use $s=1$ first for the exact unperturbed control. Compare $s=1/2$ only after subtracting its own baseline. A theorem at linear order in $\beta$ would be a useful unification even before estimates uniform in $\beta$.

### 6. Collar shielding on a degenerating surface

**Problem.** On a family with one separating geodesic of length $\ell\to0$, write $R_1^{\rm exc}$ for the first odd crossing after the constant eigenfunction is removed. Fix the genus, keep the complementary pieces in a controlled family, and specify the exceptional eigenvalues retained. A two-sided theorem requires both a coercivity estimate and a negative trial vector. The proposed lower bound alone does not give the second.

**Two obstacles.** The collar half-width is $w=\operatorname{arsinh}(1/\sinh(\ell/2))\sim\log(4/\ell)$. A closed geodesic traversing a separating collar has to return, giving the familiar $4w$ bound for crossing curves. Curves contained in either complementary piece can stay short. Also, positive geometric weights multiply correlations of either sign. An odd test function with two opposite lobes can have a negative correlation at their separation.

**First lemma worth attempting.** In a fixed orientation convention isolate the short-iterate multiplier
$$
 S_\ell(t)=\sum_{k\ge1}\frac{\ell}{\sinh(k\ell/2)}\cos(k\ell t).
$$
Using all iterates is allowed in the pairing since correlations outside the diameter vanish. Uniformly in $t$, replacing the weights by $2e^{-k\ell}/k$ costs $O(1)$ in absolute sum. For $k\ell\le1$ the difference is $O(\ell)$ per term, and both tails are summable with bounded totals. Thus
$$
 S_\ell(t)=-2\log|1-e^{-\ell+i\ell t}|+O(1)
 \ \ge\ 2\log(1/\ell)-2\log(1+|t|)-O(1).
$$
This elementary estimate explains how the order-one Plancherel term can absorb the loss at large $|t|$. Overall constants depend on how orientations and symmetric translations are counted. It controls just the pinched orbit and its iterates.

**Remaining proof obligations.**

1. Bound the total contribution of all complementary geodesics up to $2R$ uniformly as $\ell$ shrinks. A bound $Ce^{aR}$ with fixed constants, together with explicit control of deflation, would already give a route to a lower bound of order $\log\log(1/\ell)$. Track the exponent before claiming a leading constant.
2. For the other direction construct an odd trial pair supported near $\pm R$. Estimate the negative exceptional contribution and the competing real spectral mass uniformly in the family. A small Laplace eigenvalue alone supplies no upper bound on the positive mass.
3. Check whether the constants match and whether multiple pinches require new hypotheses. If the complement estimate fails, retain the isolated multiplier lemma as the near-term result.

### Suggested order of work and references

1. Add the sector reduction and the exact Laguerre benchmark after auditing the one-dimensional proof.
2. Try to establish or disprove the critical logarithm in §2. Run the two single-translation controls before attempting coupled sums.
3. Reserve claims for the full geometry or arithmetic until the return paths and physical coupling are controlled. Keep the mixed-symbol calculation as a conjecture and the collar estimate as a separate lemma.

Selected checks for the background mathematics:

- [NIST DLMF §18.16, zeros of classical orthogonal polynomials](https://dlmf.nist.gov/18.16#iv) and [§18.15, asymptotic approximations](https://dlmf.nist.gov/18.15#iv) for the Laguerre benchmark.
- [Dyda, Kuznetsov and Kwaśnicki, Eigenvalues of the fractional Laplace operator in the unit ball](https://arxiv.org/abs/1509.08533) for the ball problem and independent bounds.
- [Kwaśnicki, Eigenvalues of the fractional Laplace operator in the interval](https://doi.org/10.1016/j.jfa.2011.12.004) for interval comparisons. The large-eigenvalue-index problem differs from fixed-index convergence in the truncation dimension.
- [Parlier and Petri, collar lemma, Lemma 2.2](https://homeweb.unifr.ch/parlierh/pub/Papers/Chromatic2014-11-13.pdf) for the geometric width and disjoint collars.

---

## Part II. Full prime-translation proposal

The following text preserves the earlier proposal and its original section numbering. References to sections within this part are local to it. The code and working references are included so this document can be used on its own.


## Prime translations in heated Weil forms

**Research proposal · 20 December 2026**

**First decision.** Does a single translated endpoint change the inverse-logarithmic Hermite shift? Start with the derivative in the translation strength. At zero coupling this can be decided using only the smooth-background problem. Test a translation strictly inside the support diameter and one exactly equal to it before attempting the full Hecke sum.

**Deliverable.** A quantitative comparison theorem for a signed finite sum of translations at fixed radius, or a counterexample identifying the first additional term. Either outcome should specify where the logarithmic law in the companion draft can safely be used.

### 1. Operator and target

Use zero extension from $[-R,R]$, parity $\varepsilon$, $T=R^2$, and $T=(4m+2\varepsilon-1)v$ for the first $m$ Hermites of that parity. Let $P_R$ denote interval restriction with zero extension, $P_{m,v}$ the Hermite projection, and
$$
 (\tau_a u)(x)=u(x+a),\quad B_a=\tau_a+\tau_{-a},\qquad
 V_f=\sum_{p,j\ge1} b_{p,j}B_{j\log p},\quad
 b_{p,j}=\frac{(\alpha_p^j+\beta_p^j)\log p}{p^{j/2}}.
$$
Here $p$ runs over primes, with Satake parameters in the unitary normalization. The Weil operator is $a_f(D)-V_f$. This convention gives the prime term $-2b_{p,j}\Re\int u(x+a)\overline{u(x)}\,dx$ exactly once. Higher powers use the logarithmic-derivative coefficients, which generally differ from $\lambda_f(p^j)$.

Let $A_0=a_f(D)-\lambda+K$ with a smooth finite-rank stabilizer $K$ if needed. The level $\lambda$ lets us test unconditional eigenvalues. For a real probe $w$ of the chosen parity define
$$
 G(T,g)=\langle w,(P_R(A_0-gV)P_R)^{-1}w\rangle,\qquad G_m(T,g)\text{ analogously with }P_{m,v}.
$$
Inverses and probes are on the projected ranges. First take $V=B_a$, then a finite weighted sum. Work in a neighborhood with a uniform inverse bound. A simple eigenvalue crossing can be handled by adding $K=\kappa w\otimes w$ pairing with its eigenvector and solving $\kappa G=1$. One can instead tune a rank-one subtraction to force a known crossing. No off-line zero is required.

**Candidate theorem, still conjectural.** Set $L=\log(1/(4v))$ and $c=-2\log(2\pi)-\lambda$. Away from endpoint collisions, test successively whether
$$
 G_m(T,g)-G(T,g)=d_v(T)\,G_T(T,g)+o(v/L^2),\qquad
 d_v(T)=\frac{v}{L}\left(1+\frac{-1-c/2-\log(2R)}{L}\right). \tag{1}
$$
First seek the leading version with $d_v=v/L$ and error $o(v/L)$. The second coefficient is a separate target. At a simple transverse crossing (1) would give
$$
 \left[4m+2\varepsilon-1+\frac1{\log m}
 +\frac{\log(\pi R_*)-1+\lambda/2}{(\log m)^2}
 +o((\log m)^{-2})\right]v_{\rm cross}=R_*^2 .
$$
The smooth-background derivation in *JJSL-logarithmic-shift.md* is a proof draft. Its transfer estimates and uniformity in $T$ require independent checking. The experiments below subtract the measured background error so a failure there can be distinguished from a translation effect.

### 2. The smallest decisive calculation

Let $u$ and $u_m$ solve the respective problems at $g=0$. The following identities are exact wherever the inverses exist. Differentiating the inverse gives
$$
 G_g(T,0)=\langle u,B_a u\rangle=2\Re C(a),\qquad
 C(a)=\int u(x+a)\overline{u(x)}\,dx.
$$
The same holds for $C_m$ from $u_m$. For the second derivative,
$$
 \tfrac12G_{gg}(T,0)=\langle P_R B_a u,A_{0,R}^{-1}P_R B_a u\rangle. \tag{2}
$$
Here $A_{0,R}$ is the interval compression. Thus the first test needs one solve for all translation lengths. The second needs one additional solve per length. Neither requires a small numerical difference in $g$.

**First lemma to prove.** For fixed $0<\eta<R$ and $\eta\le a\le2R-\eta$, estimate
$$
 E_1(a)=2\Re\{C_m(T,a)-C(T+d_v,a)\}.
$$
Aim first for $\sup |E_1|=o(v/L)$, then $o(v/L^2)$. Using the shifted continuous radius avoids assuming a second shape derivative. This tests the linear response of (1). Differentiating a conjectural little-oh error requires separate uniform control in coupling. Failure of the derivative test refutes a correspondingly uniform analytic version, and alone need not refute a pointwise statement at $g=1$.

**Proof route.** Write $C_m$ as the Fourier transform of $|\widehat u_m|^2$ with measure $dt/(2\pi)$. Split the two endpoint waves. Products from the same end have translation phase $at$. Opposite ends have phases $(a\pm2R)t$ at low frequency. Localize the input near each endpoint and use the cell comparison in the smooth draft with a smooth translated probe at the other location. For the remaining high-frequency product, derive the oscillator phase and estimate it by frequency bands. Keep stationary points at frequencies comparable to $1/v$ separate. The inequality $a<2R$ does not exclude these stationary points. A global Cauchy–Schwarz estimate loses the cancellation being tested.

A useful intermediate result is obtained by polarizing the background Green comparison against two fixed smooth probes. It transfers the endpoint correction to cross pairings. To apply it here, prove bounds in terms of finitely many probe derivatives and explicitly track the cost of shrinking cutoffs. The unsmoothed overlap of two endpoint pieces remains a separate estimate.

### 3. The collision experiment

At $a=2R$, $C(a)=0$ exactly. A Hermite function has tails across the turning point. The relevant candidate length is
$$
 \delta=(v^2/(2R))^{1/3},
$$
from balancing $-v^2\partial_x^2$ with $2R(x-R)$. It is much larger than $v$. The smooth draft predicts $u(R-d)\sim C_x/\sqrt{2\log(1/d)}$. Combining these two scales suggests an overlap of order $\delta/\log(1/\delta)$, which could dominate (1). This is a scaling hypothesis. Cancellation could remove the term.

**A continuous benchmark.** Assume the endpoint expansion with $C_x\ne0$. For $s\downarrow0$, parity and the substitution $x=-R+sy$ give
$$
 2\Re C(2R-s)\sim (-1)^\varepsilon |C_x|^2\,s/\log(1/s).
$$
Indeed the normalized integrand tends to one on $0<y<1$ and is bounded by the endpoint estimate. For $s\le0$ the overlap vanishes. This establishes a one-sided reference curve conditional only on the background endpoint expansion.

**Test the finite profile.** Sweep $a=2R+\xi\delta$ for $\xi=-8,-4,-2,-1,0,1,2,4,8$ and plot
$$
 F_m(\xi)=\frac{(-1)^\varepsilon\log(1/\delta)}
 {|C_x|^2\delta}\,2\Re C_m(2R+\xi\delta).
$$
The continuous reference tends to $(-\xi)_+$. A nonzero limit at zero would force a new term in the linear response. Check both parities. For a fixed prime vary $R$ through $\tfrac12\log p$ instead of moving $a$. If $G_T=C_x^2/R$ from the background draft is used for normalization, verify it independently by interval differences.

A sharper model predicts the integrated Airy profile $U(y)=\int_y^\infty\mathrm{Ai}(s)\,ds$ for the normalized finite solution near the right endpoint. If that profile and integrable overlap bounds hold, then
$$
 F(\xi)=\int_{\mathbb R}U(y)U(\xi-y)\,dy
 =\int_\xi^\infty(s-\xi)2^{-1/3}\mathrm{Ai}(2^{-1/3}s)\,ds .
$$
The second identity follows by differentiating twice, convolving the Airy factors using their cubic Fourier phase, and imposing decay at positive infinity. In particular $F(0)=-2^{1/3}\mathrm{Ai}'(0)\approx0.3261$. This is a falsifiable prediction for the model, not an established limit for the Galerkin inverse. Prove or disprove the profile by summing the outer Hermite coefficients over the turning region. A projector kernel asymptotic alone does not determine those coefficients.

#### Pilot calculation completed for the projector

Set $R=1$, $v=1/(4m-1)$ and project the constant function onto the first $m$ even Hermites by integrating each basis function against 1. The constant is a distributional input. Equivalently take a smooth cutoff equal to 1 well past both endpoints with exponentially small changes. Compute $C_m(2)/\delta$ without a logarithm or factor of two because the input has unit endpoint amplitude. The compact indicator has exactly zero overlap.

| Even dimension | Normalized contact overlap |
|---:|---:|
| 32 | 0.318445 |
| 128 | 0.322994 |
| 512 | 0.324852 |
| 2048 | 0.325598 |
| Airy prediction | 0.326092 |

The result supports the turning scale in this control problem. The code truncates the rescaled integral to $[-12,12]$. Doubling the quadrature order changed the displayed values by less than $2\times10^{-14}$ before rounding. This checks quadrature stability only. Use a platform with extended-range long double, or rescale the recurrence to avoid underflow.

```python
import numpy as np
from scipy.special import roots_legendre,airy
def contact(m,n):
 v=1/(4*m-1); d=(v*v/2)**(1/3)
 y,w=roots_legendre(n); x=1+12*d*y
 t=x.astype(np.longdouble)/np.sqrt(v)
 a=np.exp(-t*t/2); b=np.sqrt(2)*t*a
 c=np.sqrt(2.); f=c*a
 for j in range(1,m):
  k=2*j
  a=np.sqrt(2/k)*t*b-np.sqrt((k-1)/k)*a
  c*=np.sqrt((k-1)/k)
  f+=c*a
  b=np.sqrt(2/(k+1))*t*a-np.sqrt(k/(k+1))*b
 return float(12*np.dot(w,f*f[::-1]))
for m in [32,64,128,256,512,1024,2048]:
 print(m,contact(m,128),contact(m,256))
print(-2**(1/3)*airy(0.)[1])
```

### 4. The second encounter with a translation

Even well away from $a=2R$, the second derivative (2) contains the square of a translated endpoint inside the interval. This is the first place where the varying force in the original integral equation cannot be treated as a fixed smooth probe.

1. **Separate the two locations.** In physical coordinates the translated endpoints are $R-a$ and $-R+a$ for $0<a<2R$. At $a=R$ they coincide at the origin. Work in $x$ near zero, where the squared-coordinate grid is singular. Compare with a control using two distinct interior points.
2. **Compute the interior singularity.** Localize the shifted background solution near one point. Apply a high-frequency inverse with symbol asymptotic to $1/(2\log|t|)$ and compute both one-sided expansions. A candidate singular part is of order $\log^{-3/2}(1/|x-x_0|)$ after subtracting a regular term. Verify the amplitude, the leakage to the opposite side, and the commutator remainder before using it.
3. **Test the quadratic pairing directly.** In (2), compare the finite result with its continuous value at $T+d_v$. Track the high-frequency mass and the response of the inverse together. Since the interior inverse and translations commute on the whole line, try subtracting the whole-line pairing before estimating the compressed remainder. Use a smooth positive modification at low frequencies if necessary and restore its smooth kernel explicitly. In a round trip the translation phases can cancel. This is why the first derivative alone cannot certify universality.
4. **Identify the earliest failure.** If a new term appears in (2), compute its dependence on $a$ and its coefficient before estimating higher derivatives. In particular test for $v/L^2$ contributions from the frequency cutoff of the translated singularity. Report the actual scale even if it invalidates the second coefficient in (1).

For two lengths $a,b$ use the mixed derivative, the sum of the two ordered pairings with one $B_a$ and one $B_b$. Isolate $a=b$ (return), $a+b=2R$ (endpoint contact with admissible intermediate point), and a separated pair. A signed path matters only if its intermediate positions stay in the interval, or enter a finite turning layer. The condition on the final displacement alone overcounts paths.

### 5. From a perturbation calculation to the Maass sum

**Finite reduction.** Fix $R$ in a compact neighborhood below $S$. Keep all prime powers through $e^{2S}$, including the ones just outside the active diameter. For larger lengths the diagonal Mehler bound on the whole Hermite space gives $|\langle \tau_a u,u\rangle|\le 2\|1_{|x|\ge a/2}u\|_2$ for unit vectors. Summing the Gaussian tails against at most exponentially growing weights gives an exponentially small form error, hence an exponentially small Green error under uniform inverse bounds. No such uniform claim is made as $R\to\infty$.

**Coupling.** For the finite sum use a common Neumann disk where $|g|\,\|A_0^{-1}\|\,2\sum |b_{p,j}|<1$ and likewise for the compressions. A fixed number of Taylor coefficients does not control an error tending to zero with $v$. Seek a uniform estimate on the rescaled remainder, or split into high and low frequencies. Above a large fixed frequency the log symbol dominates the bounded sum. Control the high-frequency inverse by a convergent expansion, retaining the low-frequency interactions by a Schur complement. The frequency split must be justified for the restricted problem because a frequency cutoff need not preserve support. A possible substitute is the spectral split of the restricted background operator itself.

**At physical coupling.** Continue to $g=1$ only with uniform control of the augmented inverses and of the estimates along the path. Change the auxiliary finite-rank term locally if a pole intervenes, using the finite-dimensional resolvent identity to match overlaps. Repeated steps generate signed sums of logarithms, including arbitrarily close returns. Do not assume all path lengths are uniformly separated. Either prove summability of near-contact errors by path length or state a theorem at finite perturbation order. Coefficients of the first two derivatives suffice for the first paper if this obstacle persists.

### 6. Reproducible test plan

| Test | Parameters | What it decides |
|---|---|---|
| Background | Both parities, $g=0$, $w=e^{-x^2}$ or $xe^{-x^2}$ | Whether the proposed smooth error is resolved |
| One prime | $a=\log 2$, $R=0.50$ | First active arithmetic shift, with $2R<\log 3$ |
| Contact | $R=(\log 2)/2$ and the scaled sweep in §3 | Presence and sign of a larger turning term |
| Interior collision | $R=\log 2$, isolated $B_{\log 2}$ | Tests the origin separately from the simultaneous $\log 4$ contact |
| Two lengths | $a=\log 2,b=\log 3$, $R=(\log 6)/2$ | Mixed paths without a direct prime power at diameter |
| Physical sum | First even level-one form from the manuscript, verified Hecke data, several fixed radii | Recovery of the full finite sum after individual effects are isolated |

For an invertible control choose a sufficiently negative level $\lambda$ below the background lower bound, allowing also $2\sum |b_{p,j}|$ margin for the chosen finite translations. Record that level in the predicted second coefficient. Start with $m=32,64,\ldots,2048$. Retain all raw quantities and error estimates. At contact the continuous overlap is exactly zero, making it the cleanest first experiment.

* **Finite solver.** Use the normalized physical Hermite basis. For $n\ge k$ the magnitude and sign for $\langle\phi_n,\tau_a\phi_k\rangle$ follow from $e^{-z^2/2}\sqrt{k!/n!}(-z)^{n-k}L_k^{n-k}(z^2)$ with $z=a/\sqrt{2v}$. Add the transpose for $B_a$. Use scaled recurrences and check the norm bound 2, parity, and direct quadrature. At $a=0$ the answer must be $2I$. Use the exact log matrix plus the gamma correction. Integrate the artificial logarithmic singularity of the correction separately.
* **Continuous solver.** Use a graded physical mesh, exact cell integrals for the singular kernel and shifted overlaps, and independent refinement at each imported endpoint. Check against an unrelated basis or quadrature. When the reference uncertainty exceeds a tenth of the effect under test, report the result as unresolved. Avoid inferring the radius solely by fitting the same Hermite sequence.
* **Decision statistics.** For each response order compute the finite value minus the continuous value at the candidate shifted radius. Scale the discrepancy by $L/v$ and $L^2/v$ separately. Also compare the raw background-subtracted error $[G_m(g)-G_m(0)]-[G(T,g)-G(T,0)]$ against the corresponding change in the shape term. Record subsequences and oscillations. A small fitted coefficient on one dyadic sequence cannot establish a limit.

### 7. Research decisions and relationship to zero restriction

**First milestone:** establish the contact profile or find its correct replacement for the logarithmic inverse. In parallel test the separated first derivative. A nonzero contact signal with a vanishing separated residual would justify formulating two separate asymptotic regimes.

**Second milestone:** resolve (2), including a returning path. If the leading shift survives but the second coefficient changes, target a theorem with an explicit quadratic translation correction. If both survive, proceed to a uniform coupling estimate. If the leading term fails, identify the simplest signed translation giving a counterexample and stop using (1) for the full form.

**Third milestone:** apply the resulting theorem at an actual Maass spectral level and give an error budget for converting heated inertia to a compact-support test. Record dependence on the radius, inverse gap, separation, probe norms and total absolute translation weight.

The companion *JJSL-sampled-prime-bound.md* asks for subexponential control of signed prime excursions in growing logarithmic windows. Fixed-radius quantization can improve the reliability of a finite positivity computation. It supplies no cancellation among the Hecke coefficients by itself. A connection to zero restriction requires an additional estimate uniform in growing radius. The relevant diagnostic is whether the signed sum can be kept intact through the comparison instead of accumulating the absolute weights at every step.

**Recommended first publication target:** the one-translation response and its turning-point transition. It is independently testable, requires no assumption of a Maass zero off the line, and determines which version of the full arithmetic conjecture is worth pursuing.

#### Working sources

- *Heated Weil Forms – Final Draft*, §§3 and 5, for the normalization, confinement argument and midpoint question.
- JJSL-logarithmic-shift.md, §§2–7, for the proposed smooth comparison and endpoint law.
- JJSL-sampled-prime-bound.md, §4, for the distinct arithmetic estimate still needed.
