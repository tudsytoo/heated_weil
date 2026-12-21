from pathlib import Path
p=Path('Paper-IVc.tex')
s=p.read_text()
s=s.replace(r'B_n(\eta)=[w^n]\frac{2}{(1+w)s(w)^2}',r'B_n(\eta)=[w^n]\,2(1+w)')
s=s.replace(r'B_n(\eta)\ge -O_{f,\eta}((n+1)^3)',r'B_n(\eta)\ge -O_{f,\eta}(1)').replace('the polynomial lower bound with a common constant','the constant lower bound with a common constant')
s=s.replace(r'On $|w|=1/8$ we have',r'''Set $p_\eta(w)=(1-(1-2\eta)w)^2$. The coefficients of
\[
 p_\eta(w)\frac{\mathcal H(s(w))}{1+w}
 =2(1+w)(2U(2s(w))-U(s(w)))
\]
are a three-term finite difference of the $c_n$. Under $b\le\eta$ they remain bounded. Otherwise the nearest poles persist, since $p_\eta$ is zero-free inside the disk. The constant frequency, if present, retains its negative sign since $p_\eta$ is strictly positive on $[0,1)$. Thus the proof of (3) applies to the new coefficients as well, possibly with a different block length.

On $|w|=1/8$ we have''')
a=s.index('On $|w|=1-1/')
b=s.index(r'\end{proof}',a)
s=s[:a]+r'''Stirling bounds the gamma contribution after multiplication by $2(1+w)$ by
$O_f(|1+w|\log(2+|1+w|^{-1}))$. It is bounded in the disk and extends continuously even at $w=-1$ with value zero. Its Taylor coefficients tend to zero by the Riemann--Lebesgue lemma. Thus $B_n$ differs from the new coefficients by $o_f(1)$. This proves (5) and the negative exponential excursions in the alternative case.
'''+s[b:]
s=s.replace(r'\paragraph{What the product',r'''\paragraph{Only first powers are needed for a weaker threshold.}
Replace the sum in (4) by primes only and denote the result by $B_n^{(1)}$. For $\Re s(w)>0$ each individual factor $(1+w)(m^{-s(w)}-2m^{-2s(w)})$ is bounded by six, so its coefficients are uniformly bounded. Powers at least three cost $O(1)$ by Kim--Sarnak. Squares cost $O_f(n+1)$ by $|\alpha_p^2+\beta_p^2|\le\lambda_f(p)^2+2$ and the fixed-form Rankin--Selberg second prime moment by partial summation. Hence $b\le\eta$ is also equivalent to $B_n^{(1)}(\eta)\ge-O_f(n+1)$, with the same long-block option.

\paragraph{A finer diagnostic on GRH.}
At $\eta=0$ the undifferenced coefficients in (2) form an absolutely convergent sum of unit-modulus exponentials in $n$ under GRH, by the coefficient formula in Theorem 2. The same holds after multiplication by $p_0$. Thus $B_n(0)$ is such a sequence plus $o(1)$. For $\gamma>0$, put $z=i\gamma$ and $\zeta=(1-z)/(1+z)$. Directly from the expansion of $H$,
\[
 \lim_{N\to\infty}\frac1N\sum_{n=1}^N B_n(0)\zeta^n
 =\frac{(1-\zeta)^2}{1-z}\,\frac{2(m_{2z}-m_z)}{z^2}.
\]
Indeed the terms with exponent $z$ in $H$ come from the nodes $\pm z$ and $\pm2z$, and averaging kills every other frequency. The displayed identity detects differences of multiplicities. They determine $m_z$ by summing down the chain $z,z/2,z/4,\ldots$ since there are no noncentral zeros sufficiently near the origin. This is an infinite-data statement and the central multiplicity is deliberately discarded.

\paragraph{What the product''')
s=s.replace(r'{N\choose h}^{-1}',r'\binom{N}{h}^{-1}').replace(r'\binom Nh^2',r'\binom{N}{h}^{2}').replace(r'\binom Nh^{1/(2h)}',r'\binom{N}{h}^{1/(2h)}')
p.write_text(s)
