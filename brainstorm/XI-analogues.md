# Beyond one point — graphs, curves and the next heat ladders

Research notebook and roadmap • 27 December 2026  
[Paper XI](../pdf/XI-One-point.pdf) · [Proof source](../papers/XI-One-point.tex) · [Arity](../correlation-ladders/research/arity-theme.md) · [Exact curve check](../checks/curve-echo.py) · [Output](../results/curve-echo.txt)

**Question.** When two spaces have the same global spectrum, what is the smallest piece of information we can keep during averaging that still tells them apart?

Three priorities stand out. First, try to recognize a curve from relations among a bounded number of points. Section 2 gives a sharp geometric bound and an explicit finite-field example. Second, measure the cost of breaking symmetry in graphs. Section 3 gives an exact reduction for vertex potentials. Third, carry the local pretrace formula to quotients of trees and buildings, where one can test failures of higher-rank rigidity by finite computation. Section 6 returns to all five open directions in XI.

**Status.** “Deduction” marks an argument given here, subject to checking and priority review. “Experiment” means a computation or a proposed test as specified. “Target” is open in this notebook. Literature baselines have links. No theorem here gives a new zero-free region.

## 1. A dictionary with limits

| Space | Global average | What we keep | First obstruction |
|---|---|---|---|
| Closed negatively curved manifold | Heat trace | Return heat at the same point across times | Exceptional points and conditioning |
| Flat torus | Ordinary theta series | One common displacement | Every diagonal reading is spatially constant |
| Finite graph | Adjacency spectrum | Rooted closed walk counts or a marked submatrix | Walk-regularity and rooted cospectrality |
| Metric graph | Periodic orbit trace | Echoes at an interior point as it moves | Branch scattering can cancel arrivals |
| Quotient of a tree | Ihara product | Based nonbacktracking walks | Tree automorphisms can fix whole subtrees |
| Affine building | Global chamber or vertex spectrum | Based gallery types, with order retained | Many galleries share one radial displacement |
| Curve over a finite field | Zeta function | Relations among points or class-character sums | A place is discrete and no infinitesimal motion is available |
| Tropical curve | Polarized Jacobian | A marked Abel–Jacobi image plus distances | Bridges are contracted |
| Arithmetic quotient | Integrated trace formula | Local spectral projector and Hecke correspondences | Continuous spectrum, truncation and Hecke symmetries |

Always specify the object to recover, the competitors, the allowed labels, the number of sites, times, interventions and repetitions, and the equivalence relation. A single real number measured with infinite precision can label a finite catalogue. This says very little about the cost of an experiment.

A useful discipline is to write down two explanations of the data. Can one fixed competitor fit **all** blocks, or does each block require a different one? In XI the blocks share a base point. On a curve they share a consistent identification of points. On a graph they may share the same physical control ports. These distinctions survive even when the scalar spectra agree.

## 2. Function fields — how many points make a curve visible?

Let C be a smooth projective geometrically connected curve of genus $g\ge2$ over $\mathbb F_q$. The zeta function
$$
 Z_C(T)=\exp\left(\sum_{n\ge1}\#C(\mathbb F_{q^n})T^n/n\right)
$$
remembers the orbit counts of Frobenius. The challenge is to retain some geometry of the points within those orbits. Even the number of effective divisors of every degree is already in the zeta function. The missing information is **which divisors move together**.

### 2.1 A sharp bound over the algebraic closure — deduction

Give the abstract geometric point set and the following Boolean relation, allowing repetitions and ignoring order within each side:
$$
 R_r(P_1,\ldots,P_r;Q_1,\ldots,Q_r)
 \quad\Longleftrightarrow\quad \sum_i P_i\sim\sum_i Q_i,
$$
where the equivalence is linear equivalence of divisors. The degree is r, and the relation has 2r point slots. No coordinates or Jacobian labels are supplied. Padding both sides with a common point recovers all lower relations.

**Claim.** A bijection of geometric point sets preserving and reflecting $R_{g+1}$ determines the curve up to the field and Frobenius ambiguity in the abstract Jacobian theorem. For this unlabelled geometric relation model, $g+1$ is best possible uniformly in genus g.

**Proof of sufficiency.** Pick any geometric point O and its matched point. Form the free abelian group on symbols $[P]$ with $[O]=0$ and impose precisely the equalities of sums supplied by $R_{g+1}$. There is a natural map to the geometric degree-zero Picard group sending $[P]$ to the class of $P-O$. Every class has a representative of the form $D-gO$ for D effective of degree g, by Riemann–Roch. If A is effective of degree $g+1$, then $A-O$ is equivalent to an effective divisor B of degree g. Thus one of the supplied relations reduces the sum for A to the sum for B. Repeat until at most g symbols remain. A negative symbol $-[P]$ is also a positive sum of g symbols, by applying Riemann–Roch to $(g+1)O-P$. Finally two padded degree-g representatives with equal image are already equated by the supplied relation after adding O on each side. This proves injectivity as well as surjectivity.

We have reconstructed the abstract group with the embedded point set. Apply Zilber's theorem in the formulation of [Booher–Voloch, Theorem 2.4](https://arxiv.org/pdf/2003.10597). The recognition step is theirs. The reduction above explains why one bounded degree of incidence data suffices. It does not produce a canonical coordinate system or a specified $\mathbb F_q$-linear isomorphism.

**Proof of the lower bound.** Work in odd characteristic with hyperelliptic curves. Any nonconstant function of degree $d\le g$ factors through the hyperelliptic double cover $x:C\to\mathbb P^1$. Otherwise the pair of maps is birational onto a curve of bidegrees 2 and d in $\mathbb P^1\times\mathbb P^1$, since the extension over x has degree two. The normalization has genus at most $(2-1)(d-1)<g$, a contradiction. Cancel the common part of two equivalent effective divisors of equal degree at most g. The remainder on each side is therefore a union of whole hyperelliptic fibers. Conversely any such replacement preserves equivalence. At a branch point a whole fiber means twice that point.

Consequently the involution alone determines all these relations. Over the algebraic closure every such genus-g curve has $2g+2$ fixed points and countably infinitely many two-element orbits. Choose two branch configurations inequivalent even up to field automorphism (there are infinitely many moduli and each finite-field configuration has finite Frobenius orbit). A bijection of involution sets preserves all relations through g. This proves sharpness without a Frobenius marking. Section 2.2 keeps that extra marking in genus two.

**What is finite here?** The number of arguments is bounded. The geometric point set is infinite. For a fixed q and genus there is also a non-effective finite cutoff for recognition up to the preceding ambiguity. Take the finite list of curve classes over that field and use levels $\mathbb F_{q^{m!}}$ with their Frobenius action. If two inequivalent classes admitted Frobenius-equivariant relation isomorphisms for arbitrarily large m, restriction would give a finitely branching tree of compatible partial choices, since each lower level is a Frobenius fixed set. An infinite branch would contradict sufficiency. Maximize the separating level over the finite list. Getting an explicit useful level is a much harder target.

### 2.2 An exact genus-two counterexample that survives Frobenius

Take the smooth completions over $\mathbb F_{17}$ of
$$
 C_A:y^2=x(x-1)(x-2)(x-5)(x-6),\qquad
 C_B:y^2=x(x-1)(x-3)(x-7)(x-8).
$$
Both coverings branch also at infinity. The [short Python check](../checks/curve-echo.py) uses only integer arithmetic and the standard library. Run from the repository root with `python3 checks/curve-echo.py`.

* Both curves have 18 points over the base and 318 over its quadratic extension. By the genus-two functional equation the common numerator is $1+14T^2+289T^4$.
* They are geometrically nonisomorphic. Normalize every ordered triple of branch points to infinity, zero and one. The lexicographically least sorted remaining triples are $(2,5,6)$ and $(3,7,8)$. Every geometric projectivity between the branch sets would already be rational by the three-point rule. The genus-two double cover is intrinsic.
* Even the geometric point sets with Frobenius **and** $R_2$ agree up to bijection. To see this, over each extension partition the rational base points of the double cover into branch, split and inert. The six branch points are rational, and point counts give the split and inert totals. Induct on the degree n of closed base points. Subtract contributions of smaller degrees dividing n, remembering that an inert fiber splits over even relative degree. This gives equal numbers of closed base points of each degree and type. Match them type by type. Above a split orbit there are two n-cycles exchanged by the involution. Above an inert orbit there is one 2n-cycle with involution the n-th Frobenius power. Thus the bijection respects both actions and hence $R_2$.

Now count ordered tuples of rational points satisfying $R_r$, with repetitions, and call the result $E_r$. The base field alone already gives:

| Curve | $E_1$ | $E_2$ | $E_3$ |
|---|---:|---:|---:|
| A | 18 | 924 | 136,296 |
| B | 18 | 924 | 136,746 |
| B minus A | 0 | 0 | **450** |

**Verification.** With involution $\iota$, $D\sim E$ is equivalent to $D+\iota E\in|2r\infty|$. For each completely split divisor of this linear system count its ordered lists by the multinomial coefficient. For $r\le 3$ the sections are polynomials of degree at most r, plus a possible y term precisely at r = 3. The polynomial part contributes the same on both curves. Normalize each remaining section to $y-h(x)$, with h of degree at most three. Divide $f-h^2$ by rational linear factors, retaining multiplicities and adding one zero at infinity for degree below three of h. This enumerates the full system projectively once. A separate calculation grouping rational triples by their reduced divisor classes gave the same two sixth moments. The committed script uses the linear-system enumeration.

**Fourier interpretation.** For $G=J_C(\mathbb F_q)$ and $S(\chi)=\sum_{P\in C(\mathbb F_q)}\chi([P-\infty])$, character orthogonality gives
$$
 E_r=|G|^{-1}\sum_{\chi\in\widehat G}|S(\chi)|^{2r}.
$$
This scalar survives forgetting character names and translating the Abel–Jacobi image. The sixth moment separates the pair even after the second and fourth moments agree. Full relations are much richer than a moment. No universal scalar sixth-moment theorem follows.

### 2.3 What to attack next

1. **Effective extension depth.** For fixed g, bound the smallest n for which the Frobenius-marked relation on $C(\mathbb F_{q^n})$ recognizes the geometric curve. Start with all split genus-two branch configurations for small odd q. Test whether the histogram of sizes of the degree-three equivalence classes beats $E_3$. Retain collisions as negative controls.
2. **Higher-genus controls.** Find nonisomorphic odd-characteristic hyperelliptic pairs with equal zeta functions and equal branch orbit data. The orbit argument then matches all $R_r$ through g over the tower. Test the first possible moment $E_{g+1}$. The section y first appears at pole order $2g+1$ for an odd-degree model. This explains the threshold and does not guarantee a nonzero difference.
3. **Recover phase information.** Compare the anonymous distribution of $|S|$ with labelled products $S(\chi)S(\psi)\overline{S(\chi\psi)}$. Where the Fourier coefficients never vanish and magnitudes agree, equality of these products forces their ratios to form a character, giving translation by duality. For zeros, test whether relations on the surviving support extend to characters. Keep separate the possibility of an unknown group identification.
4. **A genuinely local arithmetic probe.** Fix one place O. Measure the dimensions of spaces of functions with prescribed poles at O and a second moving place. One-point gap sequences have only finitely many possibilities in fixed genus and cannot classify curves over varying fields. Ask whether a small collection of two-point incidence tables recognizes the degree-$g+1$ pencils. Explicitly charge for moving the second place.
5. **Ramification and boundaries.** Compare generalized Jacobians with modulus, ray-class character sums and generalized divisor relations. The recent [Castle–Dan-Cohen–Hasson preprint](https://arxiv.org/abs/2605.09155) is a baseline for the group-plus-curve step. Attempt a bounded-degree replacement using Riemann–Roch with imposed jets. Check for loss of information at the punctures before claiming recovery.
6. **Function-field Langlands.** Replace a character by a trace of Frobenius on a fixed lisse sheaf and use products over the same place. Compare signed tensor correlations, invariant dimensions and conductor-dependent error terms. Distinguish reconstruction of a sheaf on a known curve from recovery of the curve. For shtukas, vary the number of legs and keep their collision maps. First test whether two legs distinguish examples invisible to the one-leg trace. Do not identify a leg with a time sample.
7. **Tropical degeneration.** Track which degree-r relations survive specialization to a skeleton. Compute the first degree where a relation exists on the graph but fails to lift to the curve. This would measure exactly what information the degeneration loses.

The benchmark for character-labelled data is [Booher–Voloch, Theorem 2.5 and its proof](https://arxiv.org/abs/2003.10597). Their Fourier inversion already uses degree-one information with compatible group identifications across extensions. Our question changes the input by discarding those identifications and keeping incidence among points.

## 3. Finite graphs — one microphone and movable controls

### 3.1 What one passive sensor knows

Take a connected simple graph with adjacency A, root o and $z>\rho(A)$. Then
$$
 G_{oo}(z)=[(zI-A)^{-1}]_{oo}
 =\sum_{k\ge0}(A^k)_{oo}z^{-k-1}
 =\frac{\det(zI-A_{G-o})}{\det(zI-A)}.
$$
The rooted observation retains the weights of the visible eigenspaces. Common factors can cancel. For regular graphs this carries the same information as the full return heat curve of the combinatorial Laplacian when the degree is given. Use adjacency throughout this section, since deleting a vertex also changes degrees for the intrinsic Laplacian on the remaining graph.

Walk-regular cospectral graphs agree at every root. The [rook and Shrikhande example](heat-ladders.md) is stronger. All joint anonymous heat tables through three vertices agree, even across all times. Four vertices first detect the different clique counts. This rules out importing XI by replacing almost every point with a uniformly sampled vertex. A full-measure subset of a finite set with positive masses includes every vertex.

### 3.2 A control identity — deduction

Let $B$ contain the root o and a set of labelled control vertices. Add an independently variable diagonal potential $v_i$ to A at each control vertex. Observe only
$$
 F(v,z)=[(zI-A-\operatorname{diag}v)^{-1}]_{oo}
$$
near zero, with v vanishing elsewhere. With $G=(zI-A)^{-1}$, differentiation gives
$$
 \partial_i F(0,z)=G_{oi}^2,\qquad
 \partial_i\partial_j F(0,z)=2G_{oi}G_{ij}G_{jo}.
$$
The second formula includes $i=j$. All entries of G are positive by connectivity and the walk expansion. Thus the value, gradient and Hessian recover the full labelled matrix $G_{BB}(z)$. Conversely the resolvent identity expresses every small controlled reading through this matrix:
$$
 F(v,z)=\big[(I-G_{BB}V_B)^{-1}G_{BB}\big]_{oo}.
$$
Arbitrarily high derivatives at these same ports provide no extra exact information. Independent controls and access to mixed derivatives are essential. The positive branch can fail for signed or magnetic edges.

**Consequence A.** If every nonroot vertex is addressable, one spectral parameter suffices since $A=zI-G^{-1}$. For a fixed finite catalogue of connected labelled simple graphs, even one generic choice of the full potential vector at a common z above all spectral radii separates them. Each pair of response functions differs by the derivative test, and finitely many proper analytic equality sets have measure zero. This conclusion spends a control at every vertex and assumes arbitrary precision. The derivative scheme is the informative experiment.

**Consequence B.** For the 4 by 4 rook and Shrikhande graphs fix a sensor and compare the multisets of response functions over all ordered distinct placements of k other ports. The sharp threshold is **three additional ports**. Both graphs are vertex transitive. Their common strongly regular parameters make $G$ a common combination of $I,A,J$, with distinct edge and nonedge entries since the coefficient of A is $1/(z^2-4)$ for $z>6$. Through k = 2 the anonymous triple data agree, also after fixing the root by transitivity. For k = 3, differentiation reads the complete induced pattern on four vertices. Only the rook graph permits a four-clique. The argument uses all placements or their exact law, not success on an arbitrary placement. At a uniform placement the chance of a clique in the rook graph is $2/\binom{15}{3}=2/455$. With independent trials, the miss probability after N placements is $(453/455)^N$ in the ideal classifier.

**Consequence C.** The derivative test degrades when a port is far away. For bounded degree $\Delta<z$ the walk expansion gives
$$
 z^{-d(o,i)-1}\le G_{oi}\le
 \frac{(\Delta/z)^{d(o,i)}}{z-\Delta}.
$$
The lower bound uses unweighted edges and one shortest walk. The reconstruction divides by $2G_{oi}G_{oj}$. Compare proximity to the spectrum, response conditioning and finite-difference bias before optimizing port count.

### 3.3 Graph targets and falsifiers

| Target | First test | What would defeat it? |
|---|---|---|
| Recover a typical unweighted graph from one root | Enumerate rooted resolvent coincidences by reduced rational functions, then separate random, regular and tree ensembles | A positive-density collision family within the specified ensemble |
| Minimum control sets | Compare identical $G_{BB}(z)$ across all z with zero forcing and boundary reconstruction criteria | A pair with identical boundary transfer despite the proposed weaker condition |
| Anonymous data hierarchy | Construct graph pairs matching all k-site resolvent laws but differing at k+1 | A lower-order weighted pattern that already distinguishes the pair |
| Finite precision | Replace derivatives by central differences and record the minimum distinguishable edge contrast | A sampling cost growing faster than a direct multiport measurement |
| Magnetic graphs | Use the real parts of triangle products in the Hessian, then vary a calibrated phase | Complex conjugation leaves all real diagonal interventions invariant |
| Local surgery | Attach subgraphs with the same rooted Schur complement to a hidden cut vertex | A port outside the graft can never separate them, at any lag |

For the last row, eliminating a graft joined by a single unit edge adds its root resolvent to the attachment vertex's self-energy. Equal rational functions give equal responses on the rest of the graph, even under arbitrary diagonal controls there. This gives an explicit way to generate hard negative controls. For the boundary baseline see [Blåsten and collaborators on the graph Gelfand problem](https://ems.press/journals/jst/articles/11709722). Their boundary spectral data and geometric assumptions should be compared with the exact input recovered here.

## 4. Continuous edges, tropical curves and networks

### Metric and quantum graphs

A point in the interior of an edge really can move. This is the closest discrete model of the differentiation in XI. Start with a compact metric graph, standard Kirchhoff conditions and an interior coordinate x.

* **Target.** For rationally independent edge lengths and no degree-two subdivisions, determine whether the diagonal heat curve identifies both the graph and a generic interior point. Specify simple versus multiple edges. [Gutkin–Smilansky](https://arxiv.org/abs/nlin/0105020) give a global spectral baseline under hypotheses on lengths, connectivity and scattering. First ask whether the probe sees every eigenvalue. A simple eigenfunction nonzero on the sensor edge only vanishes at a discrete set in that edge. An eigenfunction supported entirely elsewhere can remain invisible.
* **First experiment.** Enumerate walks returning to the probe. The immediate bounces have lengths $2x$ and $2(L-x)$ and reflection coefficients $2/d_v-1$ for degree $d_v$. More general lengths have slopes 0 or $\pm2$ while the point stays in one edge. Separate the three slope families with a second nearby reading. Test the first twelve arrivals on a star, a lollipop, a theta graph and two cycles sharing a vertex. Include equal-length and degree-two negative controls.
* **The obstacle.** Kirchhoff amplitudes have signs. Paths with the same travel time can cancel. A transparent degree-two vertex cannot be located by this experiment. Compare Kirchhoff, tunable delta conditions and absorbing endpoints rather than pooling them.
* **Magnetic refinement.** Cycle fluxes distinguish homology classes of paths. Compare the minimum number of flux directions with the full [Bloch spectrum of a quantum graph](https://arxiv.org/abs/1101.6002). Separate time-reversal ambiguity from a genuine graph ambiguity.
* **Practical interpretation.** In a cable or acoustic network compare a collocated transmitter/receiver with one movable impedance change. Charge separately for travel-time resolution, attenuation, control placement and an unknown wave speed. Report the largest topology change hidden by calibration uncertainty.

### Tropical Jacobians and non-Archimedean skeletons

The [graph and tropical Torelli theorem of Caporaso–Viviani](https://arxiv.org/abs/0901.1389) describes losses under passage to a polarized Jacobian, including separating edges and cycle equivalences. Keep three inputs separate: the torus with its metric, the Abel–Jacobi image, and distances measured on the original graph.

1. Start with a bridge joining two cycles. Vary the bridge length while keeping the tropical Jacobian fixed. A probe beyond the bridge can hear a round trip invisible to the torus. Determine when a local reflection amplitude vanishes.
2. Apply Whitney flips to two pieces joined at a pair of vertices. Compare the two-by-two boundary transfer matrices before and after swapping the terminals. The first nonsymmetric boundary term is a candidate obstruction to the flip.
3. For a semistable curve retain the skeleton, component genera and reduction data at marked tangent directions. Ask which strata can be distinguished by specialization of degree-r divisor relations. A tree skeleton can have trivial graph Jacobian even when the residue curves carry substantial geometry.
4. For Mumford curves compare the metric quotient of the Bruhat–Tits tree with the Schottky data. Vary unit parts while preserving valuations. Seek a second observable sensitive to the residue information. Skeleton recovery alone is too weak to identify the analytic curve.

## 5. Trees, buildings and the JJSL route

### 5.1 The rank-one calculation to do first

For a finite simple $(q+1)$-regular graph let $B_n$ count nonbacktracking walks with specified initial and terminal vertices. Set $B_0=I$, $B_1=A$, $B_2=A^2-(q+1)I$. Removing immediate reversals gives $B_n=AB_{n-1}-qB_{n-2}$ for $n\ge3$, hence
$$
 \sum_{n\ge0}B_nu^n=(1-u^2)(I-uA+qu^2 I)^{-1}.
$$
Thus the entire rooted nonbacktracking series contains exactly the same walk information as the rooted adjacency series for known q. In the tree cover its diagonal counts deck displacements by length. These based walks may have a tail at the base. The primitive cyclically reduced walks used in the Ihara product impose another condition. Confusing these two counts would give a false reconstruction claim.

**A useful failure.** In a regular tree the distance to a translate is integer-valued on vertices. The first-variation step of XI is unavailable. Isometries fixing an axis can act independently on branching subtrees. One cannot infer a deck transformation just by specifying an axis and shift. This is why merely replacing geodesics by reduced words does not prove rigidity.

**First escalation.** Retain an oriented edge, then a pair of incident edges, then marked turns. Randomize a phase on one turn and differentiate the local generating function. Compare the smallest distinguishing turn patterns with the minimum port budget of Section 3. Edge zeta functions with all transitions labelled are a high-information baseline. Price the labels explicitly.

### 5.2 Higher rank in a finite laboratory

Take a torsion-free type-preserving cocompact lattice quotient of the affine building of $\mathrm{PGL}_3$ over a local field, initially in positive characteristic. Fix a chamber c. Let $T_i$ sum over neighbors across a panel of type i. Compare
$$
 \langle\delta_c,T_{i_1}\cdots T_{i_k}\delta_c\rangle
 \quad\text{with}\quad
 \operatorname{tr}(T_{i_1}\cdots T_{i_k}).
$$

* **Baseline.** [Kang–Li on zeta functions of PGL(3) complexes](https://www.sciencedirect.com/science/article/pii/S0001870814000024) gives the determinant and zeta framework. Match the conventions for galleries, edge types and chamber stabilizers before comparing coefficients.
* **What to vary.** Replace scalar length by dominant vector distance, vertex by chamber, spherical operators by Iwahori operators, then add a second marked chamber. A reduced word in the same Weyl group element does not give a new channel when braid relations identify the operators. Reduce in the Hecke algebra before paying for a new observation.
* **A built-in stopping rule.** For two finite chamber models of sizes a and b, grow the span of the direct-sum vectors $T_w\delta_c\oplus T'_w\delta_{c'}$ by left multiplication, beginning at the empty word. If growth stops, the span is invariant. The functional given by the difference of the two root coordinates detects every word discrepancy by length at most $a+b-1$. Equality thereafter identifies the rooted cyclic representation for self-adjoint generators via word Gram matrices. It need not identify the chamber complex. Search for an intertwining unitary that fails to preserve the chamber basis.
* **Target.** Find an explicit pair agreeing on all global spherical data but separated by one local chamber word. Then find the smallest number of independently marked chambers that resolves a pair agreeing on every single-chamber word. First use exact integer sparse matrices, then normalize.
* **Noncompact warning.** Function-field modular quotients may have cusps and stabilizers. The finite span cutoff no longer follows. Start with a compact core plus an exact tail transfer operator. Validate it on a ray with known recurrence before treating scattering or regularized products.

### 5.3 Returning to the original heat program

For a compact quotient compare the local pretrace sum
$$
 K_t(x,x)=\sum_\gamma k_t(\tilde x,\gamma\tilde x)
 =\sum_\lambda e^{-t\lambda}E_\lambda(x,x)
$$
with its integral. On a compact locally symmetric quotient, test a Hecke correspondence T by $(T e^{-t\Delta})(x,x)$ with normalization and adjoints fixed. Keep x through the entire experiment. A different x for each T changes the question.

1. **Local before global.** Compare the first separating local Hecke moment with the first separating integrated moment. For a noncompact finite-volume quotient include the continuous spectral term, not just cusp forms. Record dependence on truncation height.
2. **A regularized product one can check.** For two locally homogeneous compact quotients of the same universal cover, remove the constant modes and subtract the local heat curves. The identity heat terms cancel, but subtracting unequal zero-mode densities leaves a constant at small time. Keep that term explicit or work at equal volume. At equal volume and with a positive mass shift, the difference is exponentially small at zero and decays at infinity. Its Mellin transform divided by $\Gamma(s)$ is regular at zero. Its derivative there is the integral of the shifted heat difference against $dt/t$. The negative derivative is the relative log-determinant convention for the local zeta density. Local spectral weights need not be integers, so an exponentiated local object need not extend to a single-valued meromorphic determinant.
3. **An exact cancellation experiment.** Reuse the [four-thermometer calculation](heat-ladders.md). A difference of six kernel factors survives when all lower graph patterns cancel. Compare its Mellin transform with the sixth character moment in Section 2. The first counts four vertices and six edge factors. The second uses six point slots. Equal polynomial order alone does not identify a shared theorem.
4. **A Maass test.** Choose a compact arithmetic surface first and then a cusped one. Compare local Hecke-weighted heat sums across a fixed point and a fixed prime. Identify an inequality that would use the arithmetic coupling, then test it against a formal spectral perturbation and the existing fake-factor controls. Stop if the argument uses only positivity and an averaged Weyl law. No transfer to an individual L-zero follows merely from geometric reconstruction.

## 6. The five continuations of Paper XI

### 6.0 What must survive from the proof

The [current working paper](../papers/XI-One-point.tex) takes one generic base point on a fixed closed real analytic negatively curved manifold. The rivals are all points in a prescribed countable union of finite-dimensional analytic metric families of the same dimension. An analogous statement holds for pairs up to interchange. Its argument has five steps:

1. Pass from heat to signed projector weights to the wave kernel. Without conjugate points all leading contributions at a common positive arrival add with the same sign. The resulting **set** of based lengths suffices even after removing a bounded initial interval.
2. Use countable analytic reduction to keep an infinite set of unlabelled matches valid on one local family. The rival need not be generic.
3. Follow repetitions of a target element. Moving the two source endpoints changes any matching distance by a bounded amount. Division by the repetition count gives a constant target marked length spectrum along the family. [Guillarmou–Lefeuvre](https://annals.math.princeton.edu/2019/190-1/p06) then supplies local metric rigidity.
4. Use simultaneous endpoint directions to recover the tangent norm from first variations. The supremum is $2|u|$ for a moving base point and $|u|+|v|$ for a moving pair. Extend the resulting local isometry on the simply connected analytic covers.
5. Match the axes and translation lengths. Control normal rotations by passing to the discrete group preserving the labelled axes and using axes through a region with trivial stabilizers. This last argument and the analytic matching argument merit independent adversarial review.

For r configuration variables and q target metric parameters the draft gives $q+r+1$ generic times per fixed source. Add p source parameters for a universal schedule. Here q is a dimension, unrelated to the field size in Section 2. For closed real hyperbolic manifolds of curvature −1 in dimension $d\ge3$, the proposed sharp counts are $d+1$ and $2d+1$ for one point and one unordered pair. At fixed oriented surface genus g the fixed-source counts are $6g-3$ and $6g-1$. Lower bounds for normalized higher-dimensional hyperbolic examples use mod-two degree on a manifold with trivial isometry group. The argument is about recovery of the configuration as well as the manifold.

One unmatched wave arrival also gives the draft's lower bounds on $\int_R^{2R}|D(s)|ds$ and $|\nu|([R,2R])$ of order $R^{(d+1)/2}$ for every sufficiently large R. Here $\nu$ is the difference of the two local spectral measures in square-root frequency and D its cumulative function. The constants and threshold depend on the competing observations. These estimates do not control heat inversion under noise.

### 6.1 Remove real analyticity

**Two independent obstacles.** A smooth function can vanish to infinite order, so countable analytic descent may fail. A local smooth isometry need not extend globally by continuation.

* First retain analytic dependence in the observation charts and allow smooth dependence elsewhere. Check exactly which distance functions remain analytic. Endpoints in an analytic patch need not make a segment through a smooth region analytic in its initial data.
* Try a measure argument on coincidences. At density points of matched sets use approximate derivatives, then require the same set to control a countable list of branches. A separate positive-measure set for each word is insufficient.
* Investigate quasianalytic classes with closure under composition, inversion and the geodesic ODE. Verify the identity principle for the lifted metric in exponential coordinates. This intermediate result could preserve both uses of analyticity.
* Seek a global replacement using boundary cross-ratios or lens data. The requirement is to extend a correspondence without assuming the marked identification one wants to prove.
* Negative control: insert a smooth metric bump far from a probe. Short echoes persist exactly until a path can visit it. Determine the first returning direction that sees the bump.

### 6.2 Remove the finite-dimensional rival restriction

The desired quantifier is one full-measure set of source points that works against **all** rivals in the class. Intersecting uncountably many full-measure sets is invalid.

* Start with bounded geometry, diameter and derivative bounds. Study compact sets of metric representatives modulo diffeomorphisms and compare covering numbers with the number of independently constrained long branches.
* Seek a countable reduction intrinsic to the source data. One possibility is to recover a marked length spectrum by recognizing powers inside the unordered tail. Near-arithmetic progressions of scalar distances alone are suspect because the number of long geodesics grows rapidly. Test with the leading wave amplitudes as additional labels.
* A stronger input is a short moving arc of probe points with one common parametrization. Match jets of the same long branches before shrinking the arc. Prove a theorem for an arc first and explicitly account for the additional data.
* A serious falsification attempt is to build inequivalent smooth perturbations preserving successively more arrivals, with summable changes and a fixed positive distance in moduli. Preserving finitely many measurements separately does not provide a limiting counterexample.

### 6.3 Make stability effective

* Define a compact source family with lower injectivity radius, curvature pinching, volume or diameter bounds and a controlled distance from symmetric configurations. Pick a metric on pointed isometry classes and specify absolute or relative measurement error.
* Separate local Jacobian conditioning from global separation. For the second, minimize the maximum heat discrepancy over competitors at pointed distance at least $\delta$. Prove positivity on a compact search set only after establishing separation for the selected schedules and points.
* Quantify the cost of the first unmatched arrival. Track its length, gap to neighboring arrivals, volume-density factor and derivatives of the cutoff in the octave argument. Heat smoothing suppresses frequency R by $e^{-tR^2}$. The lower bound for signed spectral discrepancy need not survive this smoothing.
* Compare the [flat-torus Jacobian check](../correlation-ladders/checks/flat-tori.py) with a compact hyperbolic surface computed by controlled orbit truncation. Optimize the worst singular value over a time window and validate on held-out geometries. Report omitted orbit mass and uncertainty in timing.
* For active networks vary the cost of a second sensor, an extra lag, a control and an independent repeat. Compare finite-shot error budgets with the [pentagon pilot](../correlation-ladders/research/pentagon.md). Its binomial assumptions require their own justification in a new device.

### 6.4 Arithmetic locally symmetric spaces

Use Section 5.3 as the first JJSL calculation. Prioritize a compact isospectral pair with known common cover. At matched lifts, decompose displacements by subgroup cosets and find a first differing local term. Separately choose a symmetric point where local data agree as a negative control. Extend first to Hecke correspondences at a single unramified place, then to a family. For a cusp, verify the scattering and residual terms against the integrated trace formula before drawing conclusions.

A particularly concrete experiment is a Sunada pair from almost conjugate subgroups H and K of a finite deck group. On a common normal cover the two diagonal heat values over the same lift differ by the sum of $K_t(\tilde x,h\tilde x)$ over H minus the corresponding sum over K. A class function of h cancels by almost conjugacy. At a single lift the summand need not be a class function. Check whether the least distance in the symmetric difference has a nonzero signed leading coefficient. This is a direct finite-group test of the information lost by integration.

### 6.5 Higher rank and flats

* On a higher-rank symmetric cover the minimum locus of a regular semisimple element can be a flat. Scalar length loses the Jordan projection, and repeated powers alone need not recover the Weyl-chamber coordinates.
* Retain joint kernels of commuting invariant operators, starting with the independent quadratic and cubic invariants on $\mathrm{SL}_3/\mathrm{SO}_3$. A cubic multiplier need not generate a positive heat semigroup. Use a heat cutoff and a bounded oscillatory factor. Track duality and Weyl ambiguity explicitly.
* Replace isolated axes by maximal flats together with opposite boundary chambers and their incidence. Test whether an isometry preserving this decorated family must preserve a common discrete group. The density of all pairs of unit directions used in XI is unavailable in that form.
* Work first on products of two hyperbolic surfaces. For the product metric the diagonal heat kernel factors. Independent times give $K_s^1(x,x)K_t^2(y,y)$. Ratios isolate each factor up to a constant, fixed by the known local short-time normalization in each dimension. This gives factorwise recovery from full two-time data under XI's hypotheses. On the single line $s=t$, factorization of the observed product is an additional inverse problem. This is a clean test of whether a second time direction is essential.
* Compare real, complex and non-Archimedean rank two. Use the explicit spherical heat kernel where available to identify weights, then test the same loss of radial information with finite chamber matrices. Transfer only identities whose assumptions survive the change of field.

## 7. Further analogues worth a controlled test

| Setting | Proposed experiment | What to keep fixed or try to disprove |
|---|---|---|
| Flat lattices | Close the gap between $n=d(d+3)/2$ and $n+1$ synchronized times in the [one-pair theorem](../correlation-ladders/research/flat-tori.md) | One unknown displacement, volume convention and dimension. Test global collisions at full local rank |
| Orbifolds and branched covers | Compare return heat at a regular point and near cone strata | Separate stabilizer weights from actual orbit multiplicities. The free-action argument in XI needs revision |
| Billiards and doubled domains | Combine Dirichlet and Neumann returns to separate reflected parities | Glancing rays, corners, caustics and cancellation invalidate an automatic use of the positive-arrival lemma |
| Simplicial and cellular complexes | Observe vertex, edge and face Hodge heat kernels with incidence maps | A coexact mode can be invisible on vertices. Test orientations and signed changes of basis |
| Fractals with spectral decimation | Compare nested cell returns on a gasket with localized eigenfunctions | Track one address across scales. Determine whether a finite address prefix is identifiable |
| Directed and nonreversible dynamics | Compare forward/backward transfer and oriented three-time currents | Transposition preserves diagonal powers. A diagonal experiment alone cannot distinguish reversal |
| Vector bundles and gauge fields | Measure traces of holonomy on returning paths, then traces of products sharing a base point | Global gauge conjugacy, invisible central elements and cancellation of matrix traces |
| Quantum walks and spin networks | Compare one-site imaginary-time return, real-time amplitude and transition probability | Squaring loses phase. Keep the measurement instrument and the accessible operator algebra fixed |
| Open resonators and scattering | Compare one-port impedance with a moved reflector, poles with residues, and a two-port response | Isoscattering systems can have different interiors. Specify radiation conditions and bandwidth |
| Diffusion imaging and thermal inspection | Compare repeated local excitation with a second source under matched calibration and energy | Distinguish medium coefficients from unknown geometry. Hold out nuisance drift and validate on phantoms before any practical interpretation |
| Random coverings | Compare rooted return laws below and above the first cycle radius | Local weak limits can agree while global topology differs. Estimate probability of detection as size grows |
| Number fields as a contrast | Compare common Dedekind zeta with splitting and character data at consistently identified primes | State exactly how primes are paired. Avoid treating an unlabelled Euler product as a marked Frobenius table |

## 8. Execution order and standards of evidence

| Priority | Deliverable | Success or useful negative result |
|---|---|---|
| 1 | Independent review of XI and the bounded-degree curve argument | Check quantifiers, the passage to axes, the field ambiguity and the exact genus-two counts |
| 2 | Curve collision catalogue | Smallest examples surviving $E_{g+1}$, the full histogram or the finite relation. An effective level bound would be substantially stronger |
| 3 | Controlled graph benchmark | Recover the rook/Shrikhande threshold from derivatives, then find a pair needing more controls or prove a class bound |
| 4 | Tree and chamber search | Exact separating word with a minimality certificate, or all-word agreement by invariant-span closure |
| 5 | Compact Sunada pretrace calculation | A first separating arrival, an explicit Mellin contribution and an error bound under truncation |
| 6 | Metric graph and product-space pilots | Quantify cancellations and identify the first setting where extra time directions buy recovery |
| 7 | Long-horizon geometry | Quasianalytic extension, effective sensitivity estimates, then the unrestricted competitor and higher-rank questions |

For every experiment store the input class, allowed measurements, ground-truth symmetry group, exact collision witnesses, numerical tolerances and code. Keep empirical absence of collisions separate from a uniqueness theorem. Before naming a breakthrough, check prior work on the precise observation model and obtain a proof review independent of the generating argument.

**The unifying question about arity.** Which identification has to persist through the ladder? On a manifold it can be a point, on a graph a set of ports, on a curve a relation between several points, and on a building a chamber with an ordered sequence of moves. The research payoff comes from exhibiting both a lower-information ambiguity and a higher-information measurement that resolves it at a stated cost.
