# A sharp prime-correlation hierarchy with a common conductor

Working note · arithmetic control for the arity program. The ingredients are elementary linear algebra, the Chinese remainder theorem and the prime number theorem in fixed progressions. This is a benchmark, not a zero-free region.

## Two families with identical proper prime laws

For every k ≥ 3 choose a prime ℓ > k+1 and k distinct primes $q_i\equiv1\pmod\ell$. Fix a character of exact order ℓ modulo each prime and put $Q=\prod q_i$. The phase vector of these characters on units modulo Q is uniform on the finite vector space of k-tuples over the field of ℓ elements, writing phases as exponents of a primitive ℓ-th root. By the prime number theorem in fixed arithmetic progressions the same holds in the limiting empirical law over primes away from Q.

Represent a list of characters by a matrix whose rows give their exponents in those local characters. We construct two lists in which **every entry is nonzero**. Thus all their members are primitive of conductor Q, order ℓ and even parity. For the independent list take the k rows of $I+J$, where J has every entry one. Its determinant is k+1. For the dependent list keep the first k−1 rows and replace the last by their sum. That row has entries k in the first k−1 columns and k−1 in the last.

Every proper row subset of either list is independent. Consequently all proper joint phase laws agree **exactly over the units**, and asymptotically over primes. The lists even share their first k−1 characters. Yet the product of the first k−1 characters times the conjugate of the last is principal for the dependent list and nonprincipal for the independent list. The joint laws have total variation distance $1-1/\ell$: one is uniform on a hyperplane, the other uniform on the whole space. Thus for ideal limiting laws an error below half that distance still separates them.

## Analytic signature and an important caveat

For the product character ψ the prime average of $\psi(p)$ tends to one versus zero. Equivalently the corresponding Euler product has a simple pole at 1 in the dependent case, while the other is regular and nonzero there. Partial products with one exponent per selected character and arbitrary nonzero powers modulo ℓ are nonprincipal for every proper subset. The argument controls the leading prime-density signature. It does not identify the finite parts of the logarithmic derivatives or equate the individual L-functions.

To retain a standard GL(2) setting, twist a fixed representation with trivial central character by each of these characters. At good primes the normalized Satake determinants are the character squares. Since ℓ is odd the same exact hierarchy holds for those determinants. This only detects the one-dimensional central character. It does not give the same statement about normalized Hecke traces, nor about a fixed trivial-central-character Maass family. A meaningful next target is a trace statistic surviving removal of the central character channel.

## Finite check

[Script](../checks/prime-arity.py) · [Output](../results/prime-arity.txt). At k = 3 and ℓ = 5 it checks the exact unit distribution by enumerating the phase quotient, then samples actual unramified primes. Proper prime histograms at a finite cutoff need not be identical. The full relation is exact on every good prime in the dependent list. No uniformity in growing Q is invoked.

## Removing the central character channel

**Trace theorem.** For every even k ≥ 4 there are two k-tuples of holomorphic GL(2) cusp forms of weight 12, all with trivial central character, whose normalized Hecke trace vectors over good primes have identical limiting laws on every proper subset. The two full limiting laws have TV distance 1/2. Conductors here can vary. This trades the common conductor of the first construction for a common determinant and genuine real traces.

Take Δ and k independent quadratic characters $\eta_i$ from distinct primes congruent to 1 modulo 4. Twist Δ by each of them. For the second list replace only the last character by the product of all its predecessors. The first sign list is uniform on the cube in the limit and the second uniform on the even-parity subgroup. All proper projections are uniform. The trace vectors are these signs multiplied by the same scalar $T_p=\tau(p)/p^{11/2}$.

Here is the independence input to justify that last multiplication. The limiting law of $T_p$ is semicircular on [−2,2] and independent of the entire original sign vector. Test against the products
$$
 U_j(T_p/2)\chi(p)
$$
with U the second-kind Chebyshev polynomial and χ any product of the original quadratic characters. For j = 0 use primes in progressions. For j ≥ 1 this is the prime coefficient of the χ twist of the j-th symmetric power of Δ. [Newton and Thorne](https://doi.org/10.1007/s10240-021-00126-4) give cuspidality, preserved by twisting. The standard L-function is entire and [nonvanishing on the line of real part one](https://publications.ias.edu/sites/default/files/ShalikaBday2002.pdf). For clarity, apply Wiener–Ikehara to the negative logarithmic derivative plus $(j+1)(-\zeta'/\zeta)$, omitting bad factors in both. Coefficients are nonnegative by temperedness at good primes (Deligne) and reality. Subtract the ordinary prime number theorem, remove higher powers at cost $O_j(\sqrt X\log^2 X)$ and partially sum. The tested prime mean tends to zero. Polynomial approximation and finite character orthogonality give the asserted weak convergence.

The limiting scalar has no atom at zero. Its sign flips every coordinate together and preserves parity exactly when k is even. Consequently half the independent law is the dependent law and the other half lives on disjoint sign patterns. The product of trace signs is the distinguishing statistic. For odd k the same construction becomes completely invisible, since the independent fair global flip fills the missing coset. Indeed in this quadratic twist model any odd number of signs modulo common reversal is determined in law by its proper projections, because every nonconstant surviving Fourier character has even support.

The TV assertion compares **limiting measures**. It does not assert TV convergence of atomic prime samples to a continuous law. These forms are all twists of one form. This does not resolve the analogous question for twist-inequivalent forms or establish a Maass zero restriction.
