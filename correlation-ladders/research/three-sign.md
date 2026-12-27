# Three independent signs at one lag — exact symmetric slice

Assume three jointly uniform commuting binary signs. Work with the closed set of one-lag tables A and allow arbitrary hidden dimensions. Suppose A is permutation invariant, possibly after changing the signs of some probes. Write λ for the eigenvalue on the all-ones direction and μ for the repeated eigenvalue on contrasts after making those changes.

**Theorem.** The classical reversible closure, tracial quantum reversible closure and doubly nonnegative doubly stochastic relaxation coincide on this slice. The region is
$$
 0\le\mu\le1,\qquad
 \frac{(4\mu-3)_+^2}{4\mu}\le\lambda\le1
$$
with lower endpoint zero at μ = 0. In particular a one-lag separation using these three signs alone would have to break this symmetry.

## Necessity

Average the eight-state relaxation over permutations and global sign reversal. Pair each vertex with its negative, choosing positive representatives +++ and the three vertices with exactly one minus. In the normalized even and odd pair bases the transition matrix splits into blocks S and D. Both are PSD, S is stochastic and $S\ge |D|$ entrywise. By symmetry write
$$
 D=\begin{pmatrix}x&y\mathbf1^T\\y\mathbf1& (z-w)I_3+wJ_3\end{pmatrix},
 \qquad b=z+2w,\qquad t=|y|.
$$
The sign columns in the odd basis are the four representative rows divided by two. Thus $\mu=z-w$, $4\lambda=3x+6y+b$. Positivity gives $xb\ge3t^2$. A low row of S gives $1\ge t+z+2|w|$, hence $t\le1-\mu$ and $b\ge4\mu-3+3t$. Also both eigenvalues lie in [0,1] by contraction.

For $\mu>3/4$ put $a=4\mu-3>0$. Then
$$
 4\lambda\ge b-6t+9t^2/b\ge a^2/(a+3t)\ge a^2/\mu .
$$
The middle inequality uses monotonicity in b for $b\ge3t$. No assumptions on the sign of w or y are needed.

## Sufficiency

Construct classical conditional laws on the cube. Each produces the nonnegative Gram matrix of an equilibrium resampling limit as in [X.A](commuting.md). Denote the high vertex by H and the three low representatives by $L_i$.

* For $3/4\le\mu\le1$, give each law $\mu\delta_{L_i}+(1-\mu)\delta_{-H}$ and its reflection weight $1/(8\mu)$. Spend the leftover probability on the symmetric pair of high vertices, putting equal conditional mass on each. The marginal is uniform. The contrast directions receive eigenvalue μ. The normalized sum has conditional mean $(4\mu-3)/\sqrt3$ on each unreflected low law and zero on the leftover law. This yields the claimed lower curve.
* For smaller μ mix the endpoint at 3/4 with the uniform conditional law to obtain λ = 0.
* To obtain λ = 1 with μ = 0 condition on the sum of the signs. Mix with singleton conditioning to vary μ up to one. Mix vertically to fill the region.

The argument determines the closure. It does not establish finite-time attainment of every boundary point. Averaging a nonsymmetric table destroys information, so this theorem does not settle the general three-sign question.

## Noise and design

The lower curve has derivative $4-9/(4\mu^2)$ above 3/4 and zero below, hence is 7/4-Lipschitz. A downward violation exceeding $11\eta/4$ excludes every table within operator error η after averaging. Because all three model classes satisfy the same inequality, this is a consistency check, not a quantum witness. A search for a strict advantage should explicitly penalize proximity to the permutation-invariant slice.
