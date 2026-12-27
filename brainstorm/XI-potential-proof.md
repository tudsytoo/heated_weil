# Can one hear a smooth scalar potential?

Working argument following [the new XI directions](XI-one-point-directions.md), Section 2.1. This note keeps the arrival labels needed in the proof explicit. [XI](../papers/XI-One-point.tex) and [XII](../papers/XII-Higher-rank.tex) discuss recovery of geometry.

## Statements

Let a known connected closed smooth negatively curved manifold have dimension at least two. Use the scalar heat kernel of the nonnegative Laplacian plus a smooth real potential V.

1. For almost every fixed pair x,y the single transfer curve $K^V_t(x,y)$ determines V among **all** smooth real potentials on this known manifold.
2. If the metric is real analytic, for almost every x the return curve $K^V_t(x,x)$ suffices. V need only be smooth. More generally it suffices that no two based length functions except inverse pairs have a coincidence set of positive measure.
3. On the closed negatively curved analytic classes of XI the full return curve can first recover the pointed metric, then the potential up to the same isometry, with the same restrictions on competitor families as XI. This uses only the principal wave term for the geometric step.
4. If the competitor potentials on the known metric range over a countable union of smooth families of dimension at most q, then for a fixed true potential, almost every schedule of $q+1$ times works for almost every eligible configuration against all these rivals at the **same known sites**. For a universal schedule over p-dimensional source families use $p+q+1$ times. The full-curve result alone imposes no finite-dimensional restriction on the potentials.

## Proof

**Separating arrivals.** Fix lifted points. For two different labels a and b the equation $d(x,ay)=d(x,by)$ at positive length has nonzero x-gradient on the equality set. The two initial directions would otherwise coincide, forcing $ay=by$ by uniqueness for the geodesic equation. The deck action is free. Countably many smooth hypersurfaces and the diagonals cost zero volume. This proves generic separation for the transfer channel without any analyticity.

On the diagonal every label a has the same length as its inverse, even at a generic point. For analytic metrics, an equality on a positive measure set gives identical squared displacement functions. Their minimum sets and minima coincide, so the elements have the same axis and translation length. Their actions on the axis coincide after possible inversion. Their quotient then fixes a point and must be the identity. Thus these unavoidable inverse pairs are the only coincidences off a null set.

**The first perturbed coefficient.** To compare V and W add a common constant to both operators if necessary for positivity. It only multiplies the heat curves by a known factor. Their equality gives equality of wave kernels as in XI. At a positive arrival of length r the leading amplitude is independent of the scalar potential. In heat transport normalization the first correction difference on the unique lifted segment $\eta$ is
$$
 \frac{u_1^V-u_1^W}{u_0}(x,z)
 =-\frac1r\int_0^r (V-W)(\eta(s))\,ds .
$$
Indeed after removing the common leading density $u_0$, subtraction of the first transport equations gives $(r\partial_r+1)w=-(V-W)(\eta(r))$ with w the ratio on the left. Regularity at the initial point gives the formula by integration. In the wave construction this coefficient multiplies the next normalized one-sided power up to a nonzero dimensional normalization. Equivalently, applying $\partial_t^2+\Delta+V$ to the Hadamard expansion and subtracting the two recursions gives the same transport equation after a constant rescaling. The principal terms cancel exactly in the difference. No higher term can cancel a nonzero first correction at that arrival. For inverse loops the integrals agree by reversal and the positive densities add. Hence every lifted segment from x to $a y$ has zero integral of $V-W$ (use y=x for loops and omit any zero segment).

**Passing to periodic geodesics.** Fix a nonidentity a and a point p on its axis. Compare the segments from x to $a^k y$ and from p to $a^k p$, with proportional parametrization on [0,1]. Their endpoint distances are bounded independently of k. Convexity of distance bounds the first segment in a fixed tube around the axis and its length differs from $k\ell(a)$ by a bounded amount.

For completeness, the distance to the axis tends uniformly to zero on portions whose distances from both ends tend to infinity. Otherwise translate a sequence of counterexample points back by powers of a into a compact portion of the tube and take a pointed subsequential limit of unit speed segments. The complete limiting line lies in a bounded tube about the axis. It has the same two ideal endpoints (apply the tube bound to both rays) and must be that axis by strict negative curvature. This contradicts the positive distance. The same argument gives convergence of tangent lines to the axial direction away from the ends. Nearest point projection to the axis is smooth and its signed speed therefore has absolute value tending uniformly to one there. On the connected middle portion the sign must be positive in the forward orientation for sufficiently long segments, by the net endpoint advance $k\ell(a)+O(1)$. More explicitly one may discard end pieces of length $\sqrt k$ each, whose total contribution divided by k vanishes. Uniform continuity, projection and change of variables now give
$$
 \lim_{k\to\infty}\frac1k\int_{[x,a^k y]}(V-W)\,ds
 =\int_{[p,ap]}(V-W)\,ds .
$$
All closed geodesic integrals vanish. Injectivity on functions gives equality of the potentials. See [Guillarmou, discussion of the degree-zero result of Dairbekov and Sharafutdinov](https://arxiv.org/pdf/1408.4732), and N. Dairbekov and V. Sharafutdinov, *Some problems of integral geometry on Anosov manifolds*, 2003. No unknown identification of closed geodesics enters once the metric and probe have been aligned.

**Finite families.** In the finite incidence proof of XII, the sites are shared by the two potentials. For r site variables the graphs of collisions between distinct time curves have dimension at most $r+q$ for a fixed true V. Slicing by $q+1$ times leaves dimension below r. Project to sites, then apply the full-curve result. Add p variables for the uniform version. Smooth dependence follows from Duhamel with bounded multiplication perturbations on a compact manifold.

## Boundaries and corrections to the brainstorm

* Generic diagonal separation for arbitrary smooth negative curvature still needs proof. On a known manifold two sites bypass it.
* A magnetic return experiment cannot distinguish a connection A from its complex conjugate, represented by −A on the trivial line bundle. Complex conjugation intertwines the operators and a diagonal heat value is real. Inverse loops supply cosines of phases. Taking $dA\ne0$ shows that the two curvatures can differ even up to gauge. An oriented complex transfer experiment with endpoint frames fixed is a different problem.
* In higher rank a bounded tube can contain many complete parallel lines. The periodic averaging argument above does not extend directly. The transverse displacement Hessian in XII recovers geometry, not the integrals of an arbitrary potential on those parallel lines.
* The power argument for a moving competitor in XI compares two configurations of the **same target marking**. By itself it does not identify the marked length spectra of two unrelated smooth surfaces. Otal rigidity needs that extra identification.
