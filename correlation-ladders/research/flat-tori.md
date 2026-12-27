# One generic pair determines a flat torus

Working proof · companion to [Paper VIII](../../papers/VIII-Finite-heat-data.tex). This concerns ordinary compact flat tori with the heat kernel relative to Riemannian volume. No marked basis, prescribed volume or common lattice scale is required.

## The result

Fix dimension d, put $D=d(d+1)/2$ and $n=D+d$. Observe just
$$
 (K_{t_1}(0,x),\ldots,K_{t_m}(0,x))
$$
at **one common unknown displacement** x. By translation invariance this is a single ordered pair. The following are exact identifiability statements against *every* rival flat d-torus and every rival pair, even exceptional ones.

* For almost every schedule of $m=2D+d+1=(d+1)^2$ positive times, on **every** torus, almost every x determines the torus and ordered pair up to isometry.
* For **each fixed** source torus, almost every schedule of $m=n+1$ times works for almost every x. Equivalently a randomly chosen schedule independent of the given source works almost surely. Its exceptional set may now depend on the source.
* Fewer than n times cannot have the latter property. Thus the count for this second formulation is within one of optimal.

Times can lie in any open interval. Almost every displacement refers to volume, or any absolutely continuous sampling law. For the universal schedule even inclusion of attainable sets suffices, as does equality of joint laws under full-support sampling by compactness and continuity. No stability at finite precision follows.

For dimension d ≥ 16 this is a sharp **vertex** bound in the flat category even allowing all positive times. One vertex observes only the constant diagonal. Milnor's pair has identical diagonals for all times by equal spectra and volume. In larger dimensions append identical sufficiently long orthogonal circle factors. The original lattice is recovered inside the product as the span of sufficiently short vectors, since both original lattices have finite bases of bounded length. This also gives a lower bound for the general smooth problem of VIII.

## Step 1. What all times remember

For a lattice L and a lift x, the periodized Gaussian gives
$$
 (4\pi t)^{d/2}K_t(0,x)=\sum_{a\in L}\exp(-\|x-a\|^2/(4t)).
$$
Equality for all t is equality of the two multisets of squared distances, by peeling off the least exponent and its multiplicity as t decreases to zero, then repeating. Each bounded interval contains finitely many exponents.

Write the source lattice as $B\mathbb Z^d$, with $G=B^TB$, and use fractional coordinates x from now on. Let F be the countable field generated over the rationals by the entries of G. Outside a countable union of null hyperplanes, $1,x_1,\ldots,x_d$ are linearly independent over F. This makes all source squared distances distinct, by subtracting any two.

Suppose any target with Gram H and fractional displacement y matches the full curve. Equality of multisets gives a bijection $a:\mathbb Z^d\to\mathbb Z^d$ with
$$
 (b-y)^TH(b-y)=a(b)^T G a(b)-2x^T G a(b)+x^T G x .
$$
There is no independence assumption involving H or y. Apply any third mixed forward difference in the integer coordinates of b, allowing repeated directions. The left side vanishes, as does the last term. The remaining coefficients of 1 and the coordinates of x lie in F, so all vanish separately. As G is invertible, **both a and its squared G-norm have zero third differences**.

Each is therefore polynomial of total degree at most two on the integer grid. Indeed interpolate in the binomial basis on the nonnegative orthant by Newton differences, then extend in each negative direction by the same third-order recurrence. If a has quadratic part Q, the fourth-degree part of its squared norm is $Q^TGQ$, which must vanish identically since the grid is Zariski dense. Positive definiteness forces Q = 0. Thus $a(b)=Ub+c$ with U integral unimodular by bijectivity and c integral. Comparing quadratic and linear coefficients yields
$$
 H=U^T G U,\qquad Uy=x-c.
$$
The induced linear torus isometry sends the target pair to the source pair. This proves the all-time statement with a source-only exceptional set. In particular the matching cannot be made nonlinear by choosing a specially tuned rival lattice.

## Step 2. Replace the continuum by a universal finite schedule

Parametrize both marked lattices by positive definite Gram matrices G,H and the fractional displacements by x,y in real d-space. The difference F of the two heat kernels at time t is jointly real analytic on this domain by locally uniform Gaussian convergence in a complex neighborhood, or directly by periodization. On the locus where the two curves are not identical each equality $F(t_i)=0$ has finite multiplicity. At a given incidence point differentiate each equation in its own time variable one order less than that multiplicity. The resulting m equations vanish there and have an invertible diagonal Jacobian in the times.

The exceptional incidence set is covered by countably many smooth graphs over the $2D+2d$ variables G,H,x,y, using countably many derivative choices and coordinate neighborhoods. More precisely each multiplicity stratum lies locally on the corresponding graph. For almost every schedule, Sard's theorem applied to projection of all those graphs onto the m time variables gives fibers of dimension at most $2D+2d-m=d-1$, or empty. Projecting those fibers onto x gives a null set, **even after allowing both Gram matrices and y to vary**. Countability avoids a separate null set for each pair of manifolds.

Outside that null set a finite match is a full match. Intersect with the full-measure set of Step 1 for each G. For a fixed G remove D variables from the graph domains, so $m=D+d+1$ again leaves fibers of dimension at most d−1. This proves both quantifier orders.

## Lower bound on synchronized times

In a local marked chart the unknown pair has n real parameters (G,x), with countable isometry orbits in fractional coordinates. At any schedule with fewer than n entries the analytic data map has maximal rank below n. On an open set where this rank is attained the constant rank theorem gives positive-dimensional fibers, necessarily containing inequivalent pairs. This open set includes a product neighborhood, contradicting recovery for almost every displacement on each source. This counts recovery of the pair as well as the torus. The borderline m = n remains open here.

## Why synchronization matters

For a single fixed time, the attainable pair values (allowing coincident points) on a connected torus form a closed interval. Its maximum is the diagonal by the Fourier expansion. The entire two-vertex matrix set is therefore determined by two numbers, the minimum and maximum. At m **separately sampled** times this costs at most 2m real parameters. A local open family of inequivalent flat metrics has dimension D, by the properly discontinuous integral change-of-basis action on positive definite forms (choose a generic center with stabilizer ±I). The extrema vary continuously. If $2m<D$, invariance of domain forbids injectivity into this smaller Euclidean space. With fixed volume use D−1 instead. This lower bound concerns separate attainable sets. Separate probability laws contain additional information.

In particular there is a genuine tradeoff with VIII. Two vertices fail at one fixed time in dimension at least two with scale free, yet suffice with a finite generic schedule for flat tori. The proof is nonconstructive and supplies no lower bound on the size of a discrepancy. A first numerical target is the conditioning of the schedule on a compact reduced family.

Related comparison: [Mohades, Fixed-Time Heat Kernel Integrals on Flat Tori](https://arxiv.org/abs/2611.29403) uses closed geodesic integrals. Here the observable is the joint curve of an unmarked displacement.

## Local stability at n times

Fix G and take x as in Step 1. Write $q_a=(a-x)^TG(a-x)$. If a tangent vector $(S,h)$ annihilates the curve at all times, differentiation of the periodized sum gives
$$
 \sum_a e^{-q_a/(4t)}[(a-x)^TS(a-x)-2h^TG(a-x)]=0.
$$
The weights grow at most quadratically and the exponents are distinct. Peeling off successive least exponents as before forces each bracket to vanish. The quadratic and linear coefficients then give S = 0 and h = 0. Thus the time evaluation differentials span the entire n-dimensional cotangent space, even restricting to any open time interval by analyticity. Some n evaluations have nonsingular Jacobian. Its determinant is analytic in the schedule, hence nonzero almost everywhere. Fubini gives the fixed-source quantifiers from the theorem. This is local recovery at the parameter count.

In a sufficiently small convex chart around that point the Jacobian differs from its value at the center by at most half the smallest singular value σ of the center matrix. Integration along segments bounds the data distance below by σ/2 times chart distance. With n+1 generic times the global uniqueness proved above also excludes distant competitors in any fixed compact marked search family for sufficiently small error, by compactness outside neighborhoods of the equivalent representatives. There is no uniform σ here. At x = 0 all displacement derivatives vanish.

[Example Jacobian check](../checks/flat-tori.py) · [Output](../results/flat-tori.txt). The code compares analytic derivatives with centered differences of truncated sums and illustrates sensitivity to time choice in dimension two.
