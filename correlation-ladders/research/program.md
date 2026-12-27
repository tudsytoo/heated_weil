# What can a few correlations reveal about hidden dynamics?

**Research program X · Heated Weil forms · 27 December 2026**  
Working proposal with two mathematical starting results and a reproducible quantum example. No priority claim. The estimates below are derived here. The proposed experiments have not been conducted on hardware.

## The question to organize the program around

Suppose a laboratory can reliably measure one more quantity. Should it wait longer, add a sensor, or measure a higher correlation? Answer that question by constructing two systems consistent with everything observed so far that disagree as much as possible about the quantity of interest. Choose the measurement that most reduces the remaining uncertainty per unit cost.

The first objective is to **certify which predictions survive incomplete observation**. The second is to recover a generator when the probes actually determine it. The third, hardest objective is to recover the physical system behind that generator.

**Principal proposal.** Develop a calculus for deciding what additional information each rung of a correlation ladder supplies. Begin with reversible evolution, where positivity gives rigorous answers. Use the failure of those answers under coherent dynamics, unknown illumination and missing phase to design the next experiments.

### Read this first

| Question | First project | What would count as success |
|---|---|---|
| Can a few readings certify a future response? | §§2–3, positive semigroups | A tight interval, plus explicit systems achieving its ends or approaching them |
| Can quantum mechanics narrow that interval? | §§3–4, qubit realizations | Identify exactly which experimental restrictions narrow it |
| Can a few locations identify geometry? | §5, heat and diffusion | Fewer vertices, a stability estimate, or a matched counterexample |
| Which physics problems justify collaboration? | §6 | A common benchmark with an existing solver and a measurable advantage |
| Where should we build first? | §§7–8 | A blind, budget-matched test on machined samples |

## 1. What the existing ladder actually gives us

| Starting point | What varies | What is held fixed | Lesson |
|---|---|---|---|
| [Fourth thermometer](https://github.com/tudsytoo/heated_weil/blob/25115c053b2b0e1590490f0829db167c79533283/brainstorm/heat-ladders.md) | Number of anonymous vertices | All times available | For the rook and Shrikhande graphs, three vertices fail and four suffice |
| [VII](https://github.com/tudsytoo/heated_weil/blob/25115c053b2b0e1590490f0829db167c79533283/papers/VII-Fifth-heat-moment.tex) | Degree of a spatial moment | Two locations and one time | On Milnor's pair the first four agree and the fifth separates, according to the draft |
| [VIII](https://github.com/tudsytoo/heated_weil/blob/25115c053b2b0e1590490f0829db167c79533283/papers/VIII-Finite-heat-data.tex) | Locations and synchronized times | Full attainable set or full probability law | Two times recover smooth geometry under the draft hypotheses. Local diagonal rank reduces the number of vertices |
| [IX](https://github.com/tudsytoo/heated_weil/blob/25115c053b2b0e1590490f0829db167c79533283/papers/IX-Diffusion-increments.tex) | Number of consecutive positions | Full joint displacement law | Ordering the extreme displacements permits triangular inversion on finite sets and boxes |

These are distinct information budgets. Two vertices can require moments of unbounded degree. Three positions can require an entire continuum of frequencies. Two times can require every entry at both times on the same configurations. Report separately the number of probes, time lags, observations per correlation, moment degree, bandwidth, independent repeats, calibration inputs and computation.

The Jorgenson–Lang inspiration is to pass between heat evolution, spectral functions and other representations while tracking what each passage preserves. For example, for a nonnegative self-adjoint generator L and a probe map V,

$$
V^*(L+zI)^{-1}V=\int_0^\infty e^{-zt}V^*e^{-tL}V\,dt,\qquad z>0.
$$

The integral needs more than two snapshots. A regularized determinant or a heat trace can lose eigenvector information. A scalar difference of traces need not be positive. Check these losses before transferring an argument. Nothing in this program implies a restriction on individual automorphic zeros.

### Three observation models to keep separate

1. **Calibrated probes.** One sensor or observable has a persistent identity. This gives matrix moments and is the quickest route to experiments.
2. **Anonymous configurations.** Identities persist within a configuration across times, but disappear between draws. Recovering a common coordinate system is an additional mathematical problem.
3. **Relative motion.** Only increments or their Fourier transforms survive. Translation, orientation, phase and gain may each be invisible. Prove which of them are actually quotiented out before comparing models.

A general theorem should identify the smallest observable realization up to its natural equivalence. An invisible orthogonal summand can be changed freely. Geometry requires extra structure such as spatial evaluation, multiplication of functions or localization. Quantum hardware needs a specified tensor decomposition and calibrated controls to give a physical meaning to a recovered basis.

## 2. The first experiment in mathematics

Let T be a positive self-adjoint contraction on a real Hilbert space, typically the propagator at lag τ. Let V embed p orthonormal probes isometrically, P = VV*, and define

$$
C_j=V^*T^jV,\qquad C_0=I,\qquad A=C_1,\qquad D=C_2-A^2.
$$

For nonorthogonal probes, first whiten by their measured positive definite zero-lag Gram matrix. If small eigenvalues make inversion unstable, report the retained subspace and include the effect of calibration error.

### Starting result A. What the second lag measures

Write R = (I−P)TV. Direct multiplication gives

$$
D=R^*R,\qquad 0\preceq D\preceq A-A^2.
$$

* Zero defect is equivalent to invariance of the probe space. Then every integer lag is predicted by powers of A. For injective T the restricted generator is recovered by the spectral logarithm.
* The rank of D is exactly the number of new orthogonal directions required to contain the first propagated probes. It need not close the next step.
* The Schatten ladder has a direct measurement meaning. For q ≥ 1, $\operatorname{tr}(D^q)=\|R\|_{2q}^{2q}$. The trace measures total missing squared amplitude. The largest eigenvalue identifies the worst measured linear combination.
* With k freely selectable additional directions, the minimum possible **remaining one-step leakage from the original probes**, in squared operator norm, is $\lambda_{k+1}(D)$ in descending order, with absent eigenvalues zero. This is singular-value truncation applied to R. D determines the optimal input combinations but does not locate the missing output vectors in the laboratory.

For any integer n ≥ 2,

$$
\|C_n-A^n\|\le {n\choose2}\|D\|.
$$

Indeed $Y_j=(I-P)T^jV$ satisfies $Y_{j+1}=RC_j+(I-P)TY_j$, hence $\|Y_j\|\le j\|R\|$. Iterate $C_{j+1}=AC_j+R^*Y_j$. The coefficient is sharp at fixed n in the small-defect limit. Take a scalar probe with equal weights at 1 and 1−h and expand in h. The ratio tends to the binomial coefficient. For large n intersect this bound with the trivial bound 1.

If the measured first two matrices have operator errors at most ε after whitening, then the defect error is at most $3\epsilon+\epsilon^2$ by expansion. An eigenvalue exceeding that allowance certifies a missing direction under the model. A significantly negative eigenvalue rejects at least one assumption. Neither test labels the physical cause.

**How to choose the next sensor.** For a unit candidate w orthogonal to the existing probes, measure the cross row $b=w^*TV$. The residual defect for the old inputs is exactly $D-b^*b$. For a batch, orthonormalize first and subtract the corresponding Gram matrix. Choose by remaining largest eigenvalue, trace or a task-specific quadratic form. Include the cost of screening candidates. Compare with random selection, a spatial coverage rule and standard optimal design. Recompute the enlarged defect before claiming closure.

### A scalar calibration target

For one probe let a and b be its first two moments with $0<a<1$, $a^2\le b\le a$. Every possible third moment c satisfies

$$
b^2/a\le c\le b-(a-b)^2/(1-a).
$$

Apply Cauchy–Schwarz with weights x and 1−x to the spectral measure on [0,1]. The extremal supports are respectively {0,b/a} and {(a−b)/(1−a),1}. For a = 0.5 and b = 0.34 the range is [0.2312,0.2888]. The one-mode forecast 0.125 is already ruled out. A zero eigenvalue is a limiting infinite decay rate. For strictly interior first two moments the lower endpoint is approachable with positive nodes by moving the zero node and adjusting the other node and weights.

## 3. The first paper to write — how much does quantum realizability buy?

There is a surprising obstruction. If observables and interactions are freely designed, even very structured quantum dynamics can reproduce a wide class of ordinary matrix moments. Here is a precise finite version to test against prior work on matrix moments, Gaussian quadrature and Clifford semigroups.

### Starting result B. A finite realization by qubits

Suppose real symmetric p-by-p matrices $C_0=I,C_1,\ldots,C_{2m+1}$ are given. Form the block matrices

$$
H=(C_{i+j})_{0\le i,j\le m},\qquad K=(C_{i+j+1})_{0\le i,j\le m}.
$$

The following conditions are equivalent.

1. $0\preceq K\preceq H$ and $\ker K=\ker H$.
2. The data are normalized two-time correlations at integer lags of a finite-dimensional, tracially symmetric, continuous-time quantum Markov semigroup with traceless dichotomic observables that pairwise anticommute. The observables are freely chosen.

In 2 we mean Heisenberg observables with inner product $\operatorname{tr}(A^*B)/\operatorname{tr}(I)$, and a unital completely positive evolution self-adjoint for this inner product. The construction uses at most $\lceil\operatorname{rank}(H)/2\rceil$ qubits. This is an upper bound on qubits. The rank is the minimum dimension of the linear moment realization, a different resource.

**Necessity.** The lag-one evolution is a strictly positive contraction as a Hilbert-space operator by finite-dimensional self-adjointness and the semigroup property. H is the Gram matrix of the evolved probes through step m and K inserts this contraction in the inner product. This proves the inequalities and equality of kernels.

**Sufficiency, linear step.** Give formal vectors $e_{i,a}$ the Gram matrix H and quotient by the nullspace. The form K defines a strictly positive contraction S there. For i < m, $S e_{i,a}=e_{i+1,a}$ by testing against every vector. Let V consist of the initial columns. Splitting powers between the two sides of the inner product gives all moments through 2m. Inserting S between the two degree-m vectors gives the last moment. Any realization must accommodate the Gram rank.

**Sufficiency, quantum step.** Diagonalize S with eigenvalues $s_i\in(0,1]$. Express V in that basis, padding by one zero row and one arbitrary positive contraction eigenvalue if the dimension is odd. On q qubits choose 2q anticommuting Hermitian Pauli strings $\Gamma_i$, for example the Jordan–Wigner strings with Z on preceding sites and X or Y on the current site. For each i take the product of all strings except i and choose a phase making it a Hermitian unitary $J_i$. Conjugation by $J_i$ flips only $\Gamma_i$. Thus the generator

$$
\mathcal L(B)=\sum_i\frac{-\log s_i}{2\tau}(J_i B J_i-B)
$$

is a nonnegative-rate sum of unitary jump generators. It is self-adjoint in the tracial inner product and its lag-τ channel sends $\Gamma_i$ to $s_i\Gamma_i$. Choose $O_a=\sum_i V_{ia}\Gamma_i$. The Clifford relations give $\{O_a,O_b\}=2\delta_{ab}I$. Their correlations are exactly the prescribed matrices. If H−K also has the same kernel as H, all rates can be positive. Products of distinct strings then decay unless the product is empty, giving a unique maximally mixed stationary state.

**Boundary check.** If K has a larger kernel, the same quotient construction allows a zero mode for a discrete-time positive contraction. A bounded finite-dimensional continuous-time generator cannot have that lag eigenvalue. Do not fit it as a finite rate. A known rate cap Λ replaces strict positivity by $K\succeq e^{-\tau\Lambda}H$.

**Implication.** For these real data, merely asking for quantum complete positivity and dichotomic probes cannot improve the corresponding moment bounds within the stated class. Locality, fixed probe algebra, known symmetries, independently measured products and nontracial equilibrium are where new restrictions may enter. The construction may require long Pauli strings. It is neither a resource-efficient tomography method nor evidence of quantum advantage.

**Reproducible check.** [Two-qubit script](../checks/quantum-ladder.py) and [output](../results/quantum-ladder.txt). Four decay factors 0.10, 0.35, 0.65 and 0.90 are observed through two mixtures. Direct exponentiation of the full superoperator agrees with the matrix model through lag six to within $4\times10^{-16}$ in the recorded run. The defect eigenvalues are 0.017615 and 0.088612. Two more directions close the four-mode subspace. The code uses the known simulator to locate those directions.

### A separating experiment at a single lag

Fix instead two commuting observables $Z_1,Z_2$ with independent uniform signs in the normalized trace, such as Z on two different qubits. For any unital positive Heisenberg map E let $A_{ij}=\langle Z_i,E(Z_j)\rangle$. For a trace-preserving map as well, each row obeys

$$
 |A_{i1}|+|A_{i2}|\le 1.
$$

Indeed choose signs maximizing the sum and set $B=\pm Z_1\pm Z_2$. Positivity gives $-E(|B|)\le E(B)\le E(|B|)$. Test against the two spectral projections of $Z_i$ and subtract to bound the signed correlation by the normalized trace of $E(|B|)$, which equals that of $|B|$, namely 1.

Now take

$$
 A=\begin{pmatrix}0.80&0.35\\0.35&0.30\end{pmatrix}.
$$

Both A and I−A are positive definite. Section 3 realizes A on one qubit with anticommuting probes and two Pauli jumps. Its first row sums to 1.15. The two-site commuting model above is excluded even with simultaneous entry errors strictly below 0.075 around this table. The script checks the qubit channel directly and enumerates the commuting basis permutations. The inequality itself covers all maps just specified.

This witnesses incompatibility with a specified probe model. It cannot by itself certify quantumness, entanglement or nonlocality. Unknown gain, nonuniform signs or different state weights could change the conclusion. The research opportunity is to characterize the exact feasible region at several lags when the probe algebra is fixed.

## 4. Quantum agenda

### Q1. Find the first constraint imposed by locality

Fix single-site Z probes on a chain at infinite temperature. Restrict to a sum of unital Heisenberg generators on sites and nearest-neighbor edges. A term disjoint from the current support annihilates the observable. Two probes at graph distance r therefore have zero cross derivatives at zero through order r−1. For a bounded full generator of induced Hilbert-space norm M, the absolute cross correlation is at most

$$
\sum_{j\ge r}(Mt)^j/j!.
$$

This already separates some feasible tables in §3 from local hardware. For example, use two orthonormal probes mixed at 45 degrees between decay rates 1 and 2. The cross response has magnitude $|e^{-t}-e^{-2t}|/2$, with nonzero initial slope. It cannot be the full short-time response of separated single-site probes at distance ≥ 2 in this model. A single positive-time observation without a rate bound need not resolve the difference.

**Research target.** Replace the extensive M by local rates and path counts, benchmark against open-system Lieb–Robinson bounds, then solve the inverse problem. What is the minimum interaction range compatible with a finite noisy record? Compare nested constraints from unrestricted moments, commuting probes, bounded rates and a specified graph. Start with chains of three to six qubits. Require indistinguishable alternative models or independently checkable separating inequalities.

### Q2. Distinguish missing probes from environmental memory

At infinite temperature choose an observable B with eigenvalues ±1. Randomly prepare the normalized ± eigenspace states with equal probabilities and multiply a subsequent measurement of A by the initial sign. For traceless B the mean is the normalized trace correlation by linearity. Use independent preparations at each lag. This protocol requires the ability to prepare those mixtures. It does not identify an arbitrary multitime intervention process.

Start with a single qubit whose X and Z components decay by 0.2 and 0.8 per lag under independent Pauli jumps. Measure $(X+Z)/\sqrt2$. Its correlations begin 1, 0.5, 0.34, 0.26. Add $(X-Z)/\sqrt2$ and the defect vanishes on the enlarged plane. The underlying dynamics were Markovian throughout.

Then introduce a controlled ancillary memory and a matched memoryless null model. Test prediction on held-out preparations, delays and interventions including a causal break. Compare with gate set tomography, local Lindbladian learning and the process-tensor criterion. A positive defect alone cannot diagnose environmental memory. A vanishing defect for selected probes cannot certify global Markovianity either.

**Deliverable.** A shot-budgeted decision procedure with three possible outcomes — inconsistent with the assumed reversible model, consistent but underobserved, or indeterminate at available precision. Report state-preparation and readout errors separately. For independent ±1 observations a conservative simultaneous entry error is $\sqrt{2\log(2N/\alpha)/s}$ at failure probability α for N entries and s shots per entry. Multiply by p for a crude matrix bound. Test whether direct estimation in selected directions materially saves shots.

### Q3. Coherent dynamics and hidden phase

For unitary evolution U and calibrated complex amplitudes $A=V^*UV$, the correct one-step leakage is $I-A^*A$. The expression $C_2-A^2$ need not be positive. A closed subspace identifies the restricted unitary, but energies from one delay are determined only modulo $2\pi/\tau$. Two irrationally related delays resolve exact scalar aliases on common modes. Without a bandwidth prior, near-aliases still defeat uniform stability.

**Experiment.** Use a four-site ring with a tunable magnetic flux. Compare site-to-site probabilities, interferometric complex amplitudes and gauge-invariant cycle products. Under local rephasing a product around a closed loop cancels the vertex phases. On a connected nonzero overlap graph, fixing phases on a spanning tree leaves one independent cycle phase per extra edge. Test which phases survive the actual readout, especially the ambiguity under complex conjugation. Measure the shot cost near a vanishing overlap. A simulator that supplies complex amplitudes for free is an oracle baseline.

### Q4. Quantum sensing and thermometry

Use a controlled qubit as a probe of a finite fluctuator bath. Construct two baths with nearly identical power spectra but different higher cumulants, then search for the shortest pulse sequence distinguishing them at fixed duration and control power. Benchmark against conventional filter-function noise spectroscopy. For a genuinely Gaussian classical bath higher cumulants vanish, providing a negative control. Quantum operator ordering and back-action need an explicit forward model. Only claim advantage over a named classical sensor after matching total interrogation time, energy, preparation and readout.

## 5. Geometry, semigroups and arithmetic

**G1 — One heat time for smooth metrics.** Ask whether the full finite-vertex law at one time fixes a smooth closed manifold. VIII uses a second multiplier to synchronize eigenspaces. At one time equality of diagonal jets gives an orthogonal map at each point. Differentiating a varying infinite-dimensional map on a dense family is the gap. Seek a uniform estimate on its variation on spectrally truncated subspaces, with a tail bound good enough to pass to the limit. In parallel try to construct locally agreeing heat images with incompatible continuation. Do not assume smooth spatial jets are analytic.

**G2 — Stable recovery with anonymous samples.** Begin on compact families of rectangular and sheared flat tori with bounded aspect ratio and fixed scale. Compute attainable-set separation using Fourier-tail enclosures. Compare the full matrix law with selected monomials and characteristic functions. Target a lower bound in terms of distance between reduced Gram forms modulo changes of lattice basis. Include nearly symmetric tori, where first-order sensitivity can disappear. In a second phase test geometry with genuinely isospectral alternatives from VII. Spectral accuracy alone cannot certify this task.

**G3 — Irregular pores.** Extend IX first to a box with one rectangular notch. The box proof integrates over nested rectangles. A notch can destroy nesting and introduce new boundary terms. Try ordering by exposed faces and using block elimination on overlaps. Before claiming continuum recovery, measure pivot decay in refined voxel grids and construct distinct models agreeing within the experimental noise. Exact finite-state elimination can be exponentially ill-conditioned.

**G4 — The JJSL return path.** On a compact hyperbolic surface or a finite graph cover, compare the heat trace with mixed insertions $\operatorname{Tr}(M_f e^{-tL}M_g e^{-sL})$. In an eigenbasis these sample products of matrix elements. Examine whether the first distinguishing insertion has a geometric expansion in terms of marked or intersecting paths. Use isospectral controls and account for symmetries of the markings. Only then move to a cusp, separating continuous spectrum and regularization terms before invoking positivity. A commuting Hecke family can resolve degeneracies yet still leave unobserved data. Require a specific new arithmetic estimate before proposing a zero application.

## 6. Where theoretical physics can contribute

| Area | Precisely what to try | What could invalidate the transfer |
|---|---|---|
| **Lattice gauge theory and Euclidean field theory** | Whiten a correlator matrix at a positive reference time. Use the defect to select interpolating operators for excited states. Compare energy intervals with generalized eigenvalue and positive spectral reconstruction methods on a small transfer matrix | Backward propagation at finite temporal extent, disconnected pieces, reflection positivity violations or correlated Monte Carlo noise |
| **Quantum statistical mechanics** | For a finite-temperature detailed-balance generator specify the inner product in which it is self-adjoint. Whiten there and quantify the additional measurements needed to recover that metric | A Hamiltonian component, unknown stationary state or using the wrong thermal inner product can destroy positivity |
| **Nonequilibrium physics and hydrodynamics** | Relate the first leakage matrix to projected force correlations in a Mori–Zwanzig description. Test a harmonic chain, then a weakly anharmonic chain. Ask which extra current closes the low-frequency response | Reversible microscopic Hamiltonian evolution is unitary in an equilibrium observable space. Use the unitary defect or an explicit dissipative reduction |
| **Conformal field theory** | On the cylinder, use positive radial evolution in a reflection-positive channel. Optimize bounds on an omitted positive spectral tail at a held-out radius, then impose crossing. Compare to established numerical bootstrap bounds | Spin, descendants, tensor structures and crossing are extra information. Two-point scalar spectra do not determine OPE coefficients |
| **Quantum chaos and many-body transport** | Compare growth of block Krylov rank for local observables in integrable and chaotic chains with matched conservation laws. Test transport predictions before interpreting rank as a chaos statistic | Degeneracies, symmetry sectors and operator choice can all mimic a difference |
| **Gauge fields and quantum geometry** | Replace scalar heat kernels by parallel-transport kernels. Test whether traces of short closed products distinguish connections with the same scalar spectrum, first on a graph with two independent loops | Non-Abelian holonomies require relative conjugacy information. Traces of the individual loops can miss it |
| **Holography, exploratory** | In a solvable free bulk model restrict boundary probes and explicitly construct modes invisible in the measured frequency band. Compare the visible subspace with a boundary control calculation | A boundary correlator can admit many bulk descriptions. No claim of metric reconstruction without a model class and a uniqueness theorem |

**Priority for physics collaborators.** Lattice spectroscopy is first because it already produces the matrices required in §2. The question to put to a lattice group is whether an inexpensive cross row can rule out building an expensive new operator. Open quantum systems come next because a few-qubit experiment can test an exact obstruction. Holography should stay a small exploratory effort until the free example works.

## 7. Applied research portfolio

### First build — active thermal and acoustic inspection

Machine coupons with internal channels or pockets having similar total volume and similar leading decay rates but different connectivity. Include identical repeats, known defects and an unfamiliar material batch. Establish ground truth from fabrication drawings and an independent inspection. Begin with one modality at a time.

1. **Thermal.** Apply calibrated heat patterns and record infrared movies. Match source and receiver spatial weightings where possible. A finite-element model should include heat capacity, boundary losses, emissivity and camera blur. For a symmetric heat operator in the energy inner product and collocated reciprocal maps, positive-time responses can represent Gram matrices after normalization. Unknown surface transfer can invalidate this model.
2. **Acoustic.** Send calibrated chirps with a movable transducer and record phase-resolved responses. Compare impulse responses, mode shapes and frequency-domain transfer matrices. Include damping and coupling variation. VIII's heat-smoothed wave argument assumes interior kernel access. A boundary apparatus must earn its own identifiability result.
3. **Selection.** Fit a baseline using the earliest two usable lags, reserve later measurements and additional sites, then select an extra site by predicted reduction in missing response. Charge all scouting shots and movement time to the method.
4. **Decision.** Compare against conventional modal fitting, full-waveform template matching and a simple supervised classifier on exactly the same data. Split by physical specimen and batch. Report false rejects at a fixed defect miss rate, calibration drift, per-part time and confidence intervals resampled by specimen.

Proceed if the method either separates a blind matched pair missed by the baselines reproducibly or reduces total acquisition cost by at least 25% at the same predeclared error target. The 25% is a proposed engineering hurdle, not an observed effect. If material drift dominates the geometry, narrow the product to a standardized part family or stop.

### Parallel applications

| Application | First test and comparator | Decision criterion |
|---|---|---|
| **Diffusion MR and porous materials** | Measure machined capillaries or a polymer phantom with paired, three-lobe and four-lobe protocols under matched time, slew, heating and repeat budgets. Compare to propagator and pore-imaging methods | Preserve a robust separation after relaxation, gain drift and orientation dispersion with a feasible acquisition time |
| **Battery and composite inspection** | Begin with inert laminate coupons and controlled delamination. Compare pulsed thermography with ordinary logarithmic cooling features | Localize defects on an unseen batch with fewer excitations. Establish a separate safety and materials protocol before live cells |
| **Molecular kinetics** | On simulated reversible trajectories compare defect-guided coordinates against time-lagged independent components, variational Koopman models and Markov state models | Improve held-out implied times and rare transition predictions using the same trajectory length |
| **Seismology and structural monitoring** | Compare passive cross correlations with an active reference under deliberately nonuniform illumination. Estimate source covariance as a nuisance | Retain discrimination when source direction changes. A cross correlation is not automatically a Green function |
| **Photon transport and optical scattering** | Probe a scattering slab with translated illumination patterns. Compare intensities, speckle correlations and interferometric phase on a known inclusion | Demonstrate which additional measurement removes a real ambiguity at fixed photon budget |
| **Quantum device diagnostics** | Use the small-qubit tests of §4 to decide whether adding local probes suffices to predict a held-out sequence | Match or improve predictive calibration per shot against local learning and gate set tomography on the same task |

**MRI economics.** In [IX's restricted simulation](https://github.com/tudsytoo/heated_weil/blob/25115c053b2b0e1590490f0829db167c79533283/results/robust-mix.txt), at 80 mT/m the best mixed score reduced the estimated repeat requirement from about 21,000 to 10,100 under its noise assumptions. A factor of two still leaves a difficult acquisition. The first value proposition is a high-signal phantom or materials assay. The unresolved issue for an inexpensive knee scanner is how much anatomical information survives lower field, coil uncertainty, motion and sparse sampling. An increment theorem does not answer that question. Evaluate a downstream anatomical task separately, with a calibrated scanner model and prospective validation before any medical claim.

## 8. A twelve-week launch

| Window | Mathematics | Experiment and decision |
|---|---|---|
| Weeks 1–2 | Independent review of VIII, IX and the two starting results. Audit priority against the sources below. Check singular H, zero rates, repeated spectra and noisy whitening | Reproduce the qubit example and one-lag separation. Publish fixed seeds, model files and a held-out evaluation protocol |
| Weeks 3–4 | Compute extremal continuations of a scalar task $u^*C_nu$ by extending the moment sequence with positive block constraints and a rate floor on propagator eigenvalues | Simulate coherent, reversible and drift-contaminated controls. Compare uncertainty intervals to known truth |
| Weeks 5–6 | Characterize the two-probe commuting region at one and two lags. Seek an exact separator beyond entrywise bounds | Run the single-qubit closure test and the two-site control on a noisy simulator. Move to hardware only after propagating shot and calibration errors |
| Weeks 7–8 | Attack the notched box and one-time smooth problem independently. Preserve failed examples as benchmarks | Build a heat or acoustic digital model of the inspection coupons. Blind the labels and hold out material batches |
| Weeks 9–10 | Prove a noise-aware sensor selection result under an explicit candidate dictionary, or exhibit a failure of greedy selection | Run one modality on coupons if a bench is available. Otherwise report synthetic results separately and cost the bench |
| Weeks 11–12 | Issue an independent proof and novelty report. Split the manuscripts by evidence | Replicate with new random seeds or specimens. Decide whether to advance, narrow or stop each application |

### Shared evaluation rules

* Fix a prediction before the experiment. For example use the lag-six response in a chosen direction, a spectral band weight or a binary defect decision. Do not choose the task after seeing the winners.
* For a candidate measurement compare the worst remaining interval width over its possible noisy outcomes. Use a prior average only if the prior is independently justified. Compare to waiting one more lag under the same total budget.
* Require a counterexample alongside every positive recovery assertion. Include an invisible summand, a rank-deficient probe set, a phase ambiguity, a repeated spectrum and a broken detailed-balance control.
* For strict finite-rate feasibility use a stated rate cap or distinguish a limiting bound from an attained optimum. Report certified numerical residuals and independent replications. Do not silently clip negative evidence.
* A useful first paper must improve on existing moment or quadrature theory in a specific way. If the realization argument is known, shift the paper to sharp constraints from fixed probe algebras and the experimentally measurable separation.

### Publication plan

**X.A — Finite correlation tables and observable algebras.** Matrix realizations, quantum completions, commuting constraints and a resource comparison. First priority.

**X.B — How to choose the next probe.** Noisy task intervals, accessible sensor dictionaries, a worst-case lower bound and a reproducible benchmark. Merge with X.A if the theory is short.

**X.C — Recovery without labels.** Advance VIII and IX where their existing methods genuinely extend. Treat the one-time manifold and irregular pore problems as separate conjectures.

**Applications note.** Publish a separate experimental report only after physical validation. A convincing negative result on hardware economics is useful even if the mathematical papers succeed.

## 9. Literature map and novelty audit

The starting arguments combine established tools. These readings identify the closest comparisons, not an exhaustive clearance of originality.

| Existing work | What to check before claiming a contribution |
|---|---|
| [Matrix Hausdorff moment sequences](https://arxiv.org/abs/1701.04246) and [block Gaussian quadrature](https://arxiv.org/abs/2407.21505) | Matrix extension intervals, quotient realizations, rank and bounds on projected functions |
| [Variational Koopman models](https://arxiv.org/abs/1610.06773) and [data-driven Mori–Zwanzig](https://arxiv.org/abs/2101.05873) | Which closure tests and memory terms are already known, and what extra information an actionable sensor choice needs |
| [Quantum system identification](https://arxiv.org/abs/1104.0583) and [gate set tomography](https://arxiv.org/abs/2009.07301) | Gauge equivalences and the cost of calibration |
| [Fermionic Fokker–Planck evolution](https://arxiv.org/abs/1203.5377) and [quasi-free Lindblad equations](https://arxiv.org/abs/2112.08344) | Clifford semigroups and existing realizations of contracted modes. Seek the exact finite-table statement with the same observable constraints |
| [Learning quantum Hamiltonians](https://www.nature.com/articles/s41567-023-02376-x) and [locality bounds for Markovian dynamics](https://arxiv.org/abs/1003.3675) | Distinguish identifying a prescribed local model from testing whether any local completion exists |
| [Operational Markov condition](https://arxiv.org/abs/1801.09811), [relational quantum measurements](https://arxiv.org/abs/2109.10006) and [non-Gaussian qubit noise spectroscopy](https://arxiv.org/abs/1512.01575) | Intervention, phase and pulse-sequence baselines respectively |
| [Generalized eigenvalues in lattice field theory](https://arxiv.org/abs/0902.1265) and [model-free spectral reconstruction](https://arxiv.org/abs/2408.11766) | Compare against established spectroscopy and rigorous positivity-based intervals, including covariance and finite-time effects |
| [Conformal bootstrap review](https://arxiv.org/abs/1805.04405) | Work out which reflection-positive channel has the required moment representation |
| [Closed manifold inverse spectral problems](https://arxiv.org/abs/0709.2171) and [local spectral counting data](https://doi.org/10.1112/blms.70255) | Separate labelled local recovery from anonymous finite-vertex data |
| [MR propagator measurements](https://arxiv.org/abs/2106.16181) and [diffusion within pores](https://arxiv.org/abs/2301.00116) | Distinguish idealized conditional-law inversion from laboratory access and earlier pulse methods |

**The question for the first seminar.** Given two observed decay modes, when is an extra sensor worth more than another thousand repetitions? The answer should include a proof, a pair of systems that force the decision, and the price of measuring the proposed sensor.
