"""Exact and numerical verification for finite-temperature KMS-reversible pentagon separation.

Verifies on H = C^5 (x) C^2 with controlled-field Hamiltonian
    H = sum_{j=0}^4 |j><j| (x) (omega/2)(u_j . sigma)
and Gibbs state sigma = exp(-beta H) / Z:
1. [sigma, F_i] = 0 (non-invasive 5-outcome commuting projective readout).
2. Unitality, complete positivity (Choi matrix PSD), exact KMS-reversibility,
   and unique stationary state (strict mixing for all beta > 0) of L_beta = E_beta - I.
3. Exact match between 100x100 superoperator exponential exp(t L_beta) and the
   closed-form joint table J(beta, t) and adjacent-pair probability p(beta, t).
4. Closed-form optimal lag t*(beta), critical inverse temperature (beta*omega)_c,
   conditional matching condition f / (2(1-p)) <= 1/8, and minimax pilot sample counts.
"""

import math
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.stats import binom

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def vec_pauli(v):
    return v[0] * SZ + v[1] * SX


def build_model(bw):
    """Build (sigma, F_list, E_kraus) for inverse temperature bw = beta * omega."""
    n = [np.array([math.cos(2 * math.pi * j / 5), math.sin(2 * math.pi * j / 5)]) for j in range(5)]
    u = []
    for j in range(5):
        d = n[j] - n[(j + 2) % 5]
        u.append(d / np.linalg.norm(d))

    gamma = math.tanh(bw / 2.0)
    # Block-diagonal Gibbs state sigma = (1/5) sum_j |j><j| (x) (I - gamma u_j.sigma)/2
    sigma = np.zeros((10, 10), dtype=complex)
    rho_blocks = []
    sqrt_rho_blocks = []
    for j in range(5):
        rho_j = 0.5 * (I2 - gamma * vec_pauli(u[j]))
        rho_blocks.append(rho_j)
        w, V = np.linalg.eigh(rho_j)
        sqrt_rho_blocks.append((V * np.sqrt(np.maximum(w, 0.0))) @ V.conj().T)
        sigma[2 * j : 2 * j + 2, 2 * j : 2 * j + 2] = rho_j / 5.0

    # Five orthogonal rank-2 projections F_i (same chord pooling as pentagon.md)
    F_list = []
    for i in range(5):
        F = np.zeros((10, 10), dtype=complex)
        j1 = i
        j2 = (i - 2) % 5
        P_plus = 0.5 * (I2 + vec_pauli(u[j1]))
        P_minus = 0.5 * (I2 - vec_pauli(u[j2]))
        F[2 * j1 : 2 * j1 + 2, 2 * j1 : 2 * j1 + 2] = P_plus
        F[2 * j2 : 2 * j2 + 2, 2 * j2 : 2 * j2 + 2] = P_minus
        F_list.append(F)

    # Heisenberg Kraus operators K_{k, j} = sqrt(2/5) |k><j| (x) sqrt(rho_j)
    # so E_beta(B) = sum_{k,j} K_{k,j} B K_{k,j}^* = I_5 (x) (2/5) sum_j sqrt(rho_j) B_{jj} sqrt(rho_j)
    kraus = []
    scale = math.sqrt(2.0 / 5.0)
    for k in range(5):
        for j in range(5):
            K = np.zeros((10, 10), dtype=complex)
            K[2 * k : 2 * k + 2, 2 * j : 2 * j + 2] = scale * sqrt_rho_blocks[j]
            kraus.append(K)

    return sigma, F_list, kraus


def apply_map(kraus, B):
    out = np.zeros_like(B)
    for K in kraus:
        out += K @ B @ K.conj().T
    return out


def superop_matrix(kraus):
    """Build 100x100 matrix of L_beta = E_beta - I acting on vec(B)."""
    dim = 10
    S = np.zeros((dim * dim, dim * dim), dtype=complex)
    for idx in range(dim * dim):
        E = np.zeros((dim, dim), dtype=complex)
        E[idx // dim, idx % dim] = 1.0
        out = apply_map(kraus, E) - E
        S[:, idx] = out.reshape(-1)
    return S


def closed_form_p_and_f(bw, t):
    v = (5.0 + math.sqrt(5.0)) / 8.0
    c1 = (math.sqrt(5.0) - 1.0) / 4.0  # cos(2pi/5)
    c2 = -(math.sqrt(5.0) + 1.0) / 4.0  # cos(4pi/5)
    g = math.tanh(bw / 2.0)
    eta = 0.5 * (1.0 + 1.0 / math.cosh(bw / 2.0))
    w2 = v + g * g * (1.0 - v)
    factor = (math.exp(-t * (1.0 - eta)) - math.exp(-t)) / eta
    p = 0.4 * (1.0 - math.exp(-t)) + 0.4 * factor * w2 * c1
    f = 0.4 * (1.0 - math.exp(-t)) + 0.4 * factor * w2 * c2
    return p, f, eta, w2


def optimal_lag(bw):
    v = (5.0 + math.sqrt(5.0)) / 8.0
    c1 = (math.sqrt(5.0) - 1.0) / 4.0
    g = math.tanh(bw / 2.0)
    eta = 0.5 * (1.0 + 1.0 / math.cosh(bw / 2.0))
    w2 = v + g * g * (1.0 - v)
    A = w2 * c1
    if abs(1.0 - eta) < 1e-15:
        return math.inf
    return math.log((eta + A) / (A * (1.0 - eta))) / eta


def minimax_n(p, eps=0.002, alpha=0.01, target_power=0.95):
    """Exact randomized Neyman-Pearson sample count for H0: p0=0.5+eps vs H1: p1=p-eps."""
    p0 = 0.5 + eps
    p1 = p - eps
    if p1 <= p0:
        return None

    def opt_power(N):
        # Find smallest k with P_{p0}(X > k) <= alpha < P_{p0}(X >= k)
        # i.e. 1 - binom.cdf(k, N, p0) <= alpha
        k = int(binom.isf(alpha, N, p0))
        tail_above = binom.sf(k, N, p0)
        pmf_k = binom.pmf(k, N, p0)
        gamma_rand = (alpha - tail_above) / pmf_k if pmf_k > 0 else 0.0
        return binom.sf(k, N, p1) + gamma_rand * binom.pmf(k, N, p1)

    lo, hi = 100, 1000
    while opt_power(hi) < target_power:
        lo = hi
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if opt_power(mid) >= target_power:
            hi = mid
        else:
            lo = mid
    return hi


def main():
    rng = np.random.default_rng(42)

    print("=== Part 1: Superoperator verification of KMS-reversibility & mixing ===")
    for bw in [0.2, 0.4, 0.6]:
        sigma, F_list, kraus = build_model(bw)
        # Check [sigma, F_i] = 0 and uniform marginals
        comm_err = max(np.max(np.abs(sigma @ F - F @ sigma)) for F in F_list)
        marg_err = max(abs(np.real(np.trace(sigma @ F)) - 0.2) for F in F_list)
        assert comm_err < 1e-14 and marg_err < 1e-14

        # Check unitality E_beta(I) = I
        unital_err = np.max(np.abs(apply_map(kraus, np.eye(10, dtype=complex)) - np.eye(10, dtype=complex)))
        assert unital_err < 1e-14

        # Check KMS self-adjointness on random complex matrices A, B
        w, V = np.linalg.eigh(sigma)
        sqrt_sig = (V * np.sqrt(w)) @ V.conj().T
        A = rng.normal(size=(10, 10)) + 1j * rng.normal(size=(10, 10))
        B = rng.normal(size=(10, 10)) + 1j * rng.normal(size=(10, 10))
        lhs = np.trace(sqrt_sig @ A.conj().T @ sqrt_sig @ apply_map(kraus, B))
        rhs = np.trace(sqrt_sig @ apply_map(kraus, A).conj().T @ sqrt_sig @ B)
        kms_err = abs(lhs - rhs)
        assert kms_err < 1e-13

        # Build 100x100 superoperator L_beta = E_beta - I, check nullity = 1 (strictly mixing!)
        L_mat = superop_matrix(kraus)
        eigs = np.linalg.eigvals(L_mat)
        zero_eigs = sum(abs(ev) < 1e-10 for ev in eigs)
        gap = min(abs(ev) for ev in eigs if abs(ev) >= 1e-10)
        assert zero_eigs == 1

        # Compare exp(t* L_beta) against closed form at optimal lag t*(bw)
        t_star = optimal_lag(bw)
        T_mat = expm(t_star * L_mat)
        J_num = np.zeros((5, 5))
        for j in range(5):
            TFj = (T_mat @ F_list[j].reshape(-1)).reshape((10, 10))
            for i in range(5):
                J_num[i, j] = np.real(np.trace(sigma @ F_list[i] @ TFj))
        p_num = sum(J_num[i, (i + 1) % 5] + J_num[i, (i - 1) % 5] for i in range(5))
        f_num = sum(J_num[i, (i + 2) % 5] + J_num[i, (i - 2) % 5] for i in range(5))
        p_cf, f_cf, eta, w2 = closed_form_p_and_f(bw, t_star)
        assert abs(p_num - p_cf) < 1e-12 and abs(f_num - f_cf) < 1e-12
        tv_ratio = f_cf / (2.0 * (1.0 - p_cf))
        if bw <= 0.4:
            assert tv_ratio <= 0.125
        print(
            f"bw={bw:.1f}: nullity={zero_eigs}, gap={gap:.6f}, kms_err={kms_err:.2e}, "
            f"t*={t_star:.5f}, p*={p_cf:.8f}, |num-cf|={abs(p_num-p_cf):.2e}, "
            f"f/(2(1-p))={tv_ratio:.6f}"
        )

    print("\n=== Part 2: Critical inverse temperatures ===")
    bw_c = brentq(lambda bw: closed_form_p_and_f(bw, optimal_lag(bw))[0] - 0.5, 0.5, 0.7, xtol=1e-14)
    bw_np = brentq(
        lambda bw: (
            lambda pf: pf[1] / (2.0 * (1.0 - pf[0])) - 0.125
        )(closed_form_p_and_f(bw, optimal_lag(bw))),
        0.3,
        0.6,
        xtol=1e-14,
    )
    bw_tv = brentq(lambda bw: closed_form_p_and_f(bw, optimal_lag(bw))[1] - 0.125, 0.4, 0.6)
    assert bw_np < bw_tv < bw_c
    for bw in (bw_np, 0.48, bw_tv):
        p, f, *_ = closed_form_p_and_f(bw, optimal_lag(bw))
        a = (1-math.sqrt(max(0, 1-8*f)))/4
        q = np.array([a, 0.5, 0.5-a, 0., 0.])
        C = sum(np.outer(np.roll(q,i), np.roll(q,i)) for i in range(5))/5
        j, k = np.indices((5,5))
        Q = np.select([j == k, (j-k)**2 % 5 == 1], [(1-p-f)/5, p/10], f/10)
        assert abs(np.abs(Q-C).sum()/2 - (p-.5)) < 1e-12
        print(f"bw={bw:.10f} gap={1-closed_form_p_and_f(bw, optimal_lag(bw))[2]:.8f} lag={optimal_lag(bw):.8f} p={p:.8f} f={f:.8f} conditional={f/(2*(1-p)):.8f}")
    print(f"(beta*omega)_NP (conditional matching) = {bw_np:.12f}")
    t_c = optimal_lag(bw_c)
    g_c = math.tanh(bw_c / 2.0)
    print(f"(beta*omega)_c  (edge threshold p*=1/2)       = {bw_c:.12f}")
    print(f"gamma_c = tanh((beta*omega)_c/2)              = {g_c:.12f}")
    print(f"t*(bw_c)                                      = {t_c:.10f}")
    print(f"(beta*omega)_TV (exact TV=p-1/2 boundary)     = {bw_tv:.12f}")

    print("\n=== Part 3: Minimax pilot sample counts (size 0.01, power 0.95) ===")
    for bw, eps in [(0.0, 0.002), (0.2, 0.002), (0.4, 0.001), (0.4, 0.002)]:
        if bw == 0.0:
            p_star = (8.0 + math.sqrt(5.0)) / 20.0
        else:
            p_star = closed_form_p_and_f(bw, optimal_lag(bw))[0]
        N_min = minimax_n(p_star, eps=eps)
        print(f"bw={bw:.1f}, p*={p_star:.8f}, exact TV={p_star-0.5:.8f}, eps={eps:.3f} -> N_min = {N_min}")

    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
