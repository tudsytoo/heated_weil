# The fourth thermometer

A research note on heat kernels, finite differences and the first observable that distinguishes two systems. These are proposed uses of Jorgenson–Lang style thinking. No priority claim is made.

## A small theorem with two indistinguishable drums

Put sixteen towns on a four-by-four board. In one world a train moves like a rook. In the other it moves on a torus by one step horizontally, vertically, or along one chosen diagonal, in either direction. Every town has six neighbors. You may place a handful of thermometers at uniformly sampled distinct towns and observe the entire heat kernel between them. You never learn their names and cannot match them across samples.

One, two or three thermometers give **exactly the same probability law** in the two worlds, even if we keep every time simultaneously. Four suffice. This anonymity assumption matters. With a labeled matrix the derivative at zero already recovers adjacency.

Let $A$ be adjacency, $H_t=\exp[-t(6I-A)]$. Both graphs have $A^2=4I+2\mathbf J$, where $\mathbf J$ is the all-ones matrix. The eigenvalues of adjacency are $6,2,-2$ with multiplicities $1,6,9$ respectively. Off the diagonal,

$$
H_t(i,j)=a(t)+b(t)A_{ij},\qquad b(t)=(e^{-4t}-e^{-8t})/4.
$$

This follows by exponentiating on the orthogonal complement of the constants. The scalar terms including the common diagonal agree. The law of an ordered triple of distinct vertices depends only on the counts of the labeled induced triples. Given the first two, the numbers of choices for each adjacency pattern of the third are fixed by degree and common-neighbor counts. This proves indistinguishability through order three.

Define the unnormalized sum

$$
F_G(t)=\sum_{|S|=4}\prod_{\{i,j\}\subset S}H_t(i,j).
$$

For the rook graph $R$ and Shrikhande graph $S$,

$$
F_R(t)-F_S(t)=8 b(t)^6.
$$

The maximum occurs at $t=(\log 2)/4$ and equals $2^{-21}$. Divide by 1820 for a uniform four-set average. The raw signal is small. With exact readings one can instead classify the two off-diagonal levels and count four-cliques.

**Proof in general.** Two strongly regular graphs with common parameters have identical labeled injective counts for every proper edge subgraph of the complete graph on four vertices. Pick a vertex of degree at most two and fix the full induced type of the other three vertices. The number of choices for the last vertex is the number of vertices, degree, or appropriate common-neighbor count, minus already occupied eligible positions. This proves the claim by the triple argument. Expand the product on ordered tuples and divide by 24. Only the complete term survives, giving the difference of four-clique counts times the sixth power of the edge contrast. The rook graph has eight four-cliques, the rows and columns. Each Shrikhande neighborhood is a six-cycle and has no triangle. The [exact enumeration](../checks/heat-deck.py) checks all patterns through order three and the four-set histogram difference $(8,-48,120,-160,120,-48,8)$.

The proof permits **six different times** on the six labeled edges if one averages over orderings. It replaces the sixth power by the product of the six contrasts. More generally the argument works at order $r$ whenever the two graphs have equal induced counts through $r-1$ and common-neighbor counts for subsets of size at most $r-2$ agree as functions of their induced type. It applies to any common two-level off-diagonal kernel.

## A regularized product that needs no subtraction by hand

The difference is $O(t^6)$ at zero and exponentially small at infinity. Its Mellin integral divided by $\Gamma(s)$ has the entire continuation

$$
Z(s)=\frac8{4^6}\sum_{j=0}^6(-1)^j{6\choose j}(24+4j)^{-s}.
$$

The six vanished powers are the sixth finite difference. At zero the derivative is the convergent heat integral $\int_0^\infty(F_R-F_S)dt/t$. Exponentiating its negative gives the corresponding finite product. This is a correlation of kernels on six edges. It is not a difference of the usual one-particle determinants, which agree.

The connective idea from the heat-kernel program is to choose a rung where lower information cancels, then apply the Mellin transform. For context see [Lang's joint-work description](https://www.math.uni-bielefeld.de/chronik/booklets/1998.pdf) and the graph-theoretic [regularity and extension literature](https://doi.org/10.5802/alco.183). The graph counting input is elementary. Novelty would require a separate literature study.

## Three experiments worth doing next

### 1. Can two isospectral surfaces be distinguished with a few thermometers?

**Update.** [Paper VII](../pdf/VII-Fifth-heat-moment.pdf) completes the two-point moment experiment for Milnor’s tori. The first separating integer moment is five at every positive time. The question now is how far this generalizes to unequal edge times and other pairs.

Use the distribution of the joint heat matrix at independent volume-random points. Start with a pair of isospectral flat tori. Replace the complete graph by a cycle and integration collapses to a heat trace by the semigroup property. So the cycle is a negative control. On a flat torus the first useful candidate is three parallel edges between two points. Its integrated product is a weighted count of dual-lattice triples summing to zero, obtained by expanding each kernel into characters. With three independent times one reads the three squared lengths, hence the Gram matrix of a pair. This links the experiment to higher-degree theta series. For a pair agreeing through genus two the test must fail. Seek the smallest connected graph whose integral differs and compare its cycle rank with the first genus of theta disagreement. Equality on all such graph specializations may be weaker than equality on the full Siegel domain.

### 2. How many ghosts are hiding in a partition function?

At a complex fugacity, take a finite transfer matrix $T$ and $Z_n=\operatorname{tr}(T^n)$. If $Z_n=0$, can the cancellation persist at every multiple? For a nonzero spectral radius choose a leading eigenvalue $\lambda$ and put $r_i=(\lambda_i/\lambda)^n$ with multiplicities, $M=\sum |r_i|$. For $N\ge2$,

$$
 \max_{2\le k\le N}\Re\frac{Z_{kn}}{\lambda^{kn}}
 \ge\frac{N-2(M-1)}{N-2N/(N+1)}.
$$

Indeed $1+2\sum_{k=1}^N(1-k/(N+1))\Re z^k$ is the harmonic extension of the nonnegative Fejér kernel. Harnack gives at least $(1-|z|)/(1+|z|)$ inside the disk, with nonnegativity on the boundary. Take the leading $r_1=1$ separately, add the others and use $Z_n=0$. The same argument works for absolutely summable spectral powers. Thus observing many small normalized traces gives a lower bound on effective spectral mass. A clock of $d$ equally spaced eigenvalues at $n=1$ kills all the first $d-1$ traces. An odd clock even defeats every power of two. A ladder needs the right rungs.

The research question is a sharp, noise-tolerant version using only trace moduli and a bound on spectral radius, applied to dynamical Lee–Yang zeros. First compare with classical Turán power sums and [Flindt–Garrahan](https://doi.org/10.1103/PhysRevLett.110.050601). The displayed inequality is a short elementary deduction.

### 3. A diffusion experiment that hears order

For a positive definite finite matrix $A$ and a self-adjoint probe $B$, measure

$$
D(s,t)=\operatorname{tr}(e^{-(s+t)A}B^2)-\operatorname{tr}(e^{-sA}Be^{-tA}B).
$$

In an eigenbasis of $A$ this equals one half of the sum of $|B_{ij}|^2(e^{-s a_i}-e^{-s a_j})(e^{-t a_i}-e^{-t a_j})$. It is nonnegative. On the diagonal its integral against $dt/t$ is

$$
\tfrac12\sum_{i,j}|B_{ij}|^2\log\frac{(a_i+a_j)^2}{4a_i a_j}.
$$

With independent times the off-diagonal exponents $(a_i,a_j)$ recover cross-eigenspace squared Hilbert–Schmidt norms by uniqueness of finite Laplace sums. Equal eigenvalues are invisible. A third insertion gives cyclic triple products, sensitive to phase. Test this first on two finite diffusion networks sharing a spectrum. An application to imaging would additionally need a physically implementable probe and a stability estimate in noise.
