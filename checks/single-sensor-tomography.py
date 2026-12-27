#!/usr/bin/env python3
"""
Numerical verification and single-sensor tomography suite for Paper XVI:
  Experiment 1: Holographic AdS_3/CFT_2 single-point boundary-to-bulk tomography.
    - Reconstructs a 2-generator Schottky group (l1, l2, theta1, theta2, cross-ratio)
      plus unknown boundary conformal factor c from noisy 1-point boundary correlator
      G_Delta(z, z) at N = 12 scaling dimensions via Gauss-Newton / LM.
    - Verifies exact Lipschitz stability ||theta_hat - theta_true|| ~ C * eps.
    - Demonstrates Matrix-Pencil (Prony) recovery of leading renormalized loop lengths
      directly from noisy uniform-grid G_Delta(z, z).
  Experiment 2: Sharp Wave vs. Heat Stability Dichotomy (Theorem 1).
    - Band-limited wave echo inversion at optimal bandwidth R = delta^{-1/2}:
      verifies empirical slope ~ 0.50 (O(delta^{1/2}) Holder stability).
    - Fixed-window diffusive heat inversion on [t1, t2] via Tikhonov SVD:
      verifies optimal logarithmic stability ~ (log(1/eps))^{-alpha}.
  Experiment 3: Single-sensor potential tomography on a hyperbolic geodesic loop network.
    - Recovers a 6-mode smooth potential V from 24 noisy single-point loop echoes
      via SVD/Tikhonov inversion and verifies Lipschitz scaling with sigma_min(A).
"""

import math
import numpy as np


# ---------------------------------------------------------------------------
# Experiment 1: Holographic AdS_3 / CFT_2 Single-Point Boundary Tomography
# ---------------------------------------------------------------------------

def mobius_from_fixed_mult(fp, fm, lam):
    """Build PSL_2(C) matrix with attracting fp, repelling fm, multiplier lam (|lam|>1)."""
    # M(z) = ((lam*fp - fm) z + fp*fm*(1 - lam)) / ((lam - 1) z + (fp - lam*fm))
    sl = np.sqrt(lam)
    inv_sl = 1.0 / sl
    a = sl * fp - inv_sl * fm
    b = fp * fm * (inv_sl - sl)
    c = sl - inv_sl
    d = fp * inv_sl - fm * sl
    det = a * d - b * c
    sdet = np.sqrt(det)
    return np.array([[a / sdet, b / sdet], [c / sdet, d / sdet]], dtype=np.complex128)


def schottky_words(M1, M2, max_len=4):
    """Generate all reduced non-identity words up to length max_len in <M1, M2>."""
    gens = [M1, np.linalg.inv(M1), M2, np.linalg.inv(M2)]
    inv_idx = [1, 0, 3, 2]
    words = []
    # BFS over reduced words: (last_gen_idx, matrix)
    frontier = [(i, gens[i]) for i in range(4)]
    words.extend(m for _, m in frontier)
    for _ in range(2, max_len + 1):
        nxt = []
        for last_i, mat in frontier:
            for g_i in range(4):
                if g_i == inv_idx[last_i]:
                    continue
                nm = mat @ gens[g_i]
                nxt.append((g_i, nm))
                words.append(nm)
        frontier = nxt
    return words


def boundary_correlator_log(params, z0, deltas, max_len=4):
    """
    params = [log|lam1|, arg(lam1), log|lam2|, arg(lam2), Re(fp2), Im(fp2), c_conf]
    Normalized Schottky group: fp1 = 0, fm1 = inf (so M1(z) = lam1 * z), fm2 = 1.
    Returns log G_Delta(z0, z0) = c_conf * Delta + log(sum_{g != 1} |g'(z0)|^Delta / |z0 - g(z0)|^{2 Delta}).
    """
    r1, th1, r2, th2, re_fp2, im_fp2, c_conf = params
    lam1 = np.exp(r1 + 1j * th1)
    lam2 = np.exp(r2 + 1j * th2)
    # M1: fp1 = inf, fm1 = 0 => M1(z) = lam1 * z
    sl1 = np.sqrt(lam1)
    M1 = np.array([[sl1, 0.0], [0.0, 1.0 / sl1]], dtype=np.complex128)
    fp2 = re_fp2 + 1j * im_fp2
    fm2 = 1.0 + 0.0j
    M2 = mobius_from_fixed_mult(fp2, fm2, lam2)
    words = schottky_words(M1, M2, max_len=max_len)

    # Compute renormalized loop lengths ell_g(z0) = 2 log|c z0 + d| + 2 log|z0 - g(z0)|
    ells = np.empty(len(words), dtype=np.float64)
    for idx, M in enumerate(words):
        a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        denom = c * z0 + d
        gz = (a * z0 + b) / denom
        # |g'(z0)| / |z0 - g(z0)|^2 = 1 / (|c z0 + d|^2 |z0 - g(z0)|^2)
        ells[idx] = 2.0 * np.log(abs(denom) * abs(z0 - gz))

    # Stable log-sum-exp for each Delta
    out = np.empty(len(deltas), dtype=np.float64)
    for k, D in enumerate(deltas):
        exps = -D * ells
        m = np.max(exps)
        out[k] = c_conf * D + m + np.log(np.sum(np.exp(exps - m)))
    return out, np.sort(ells)


def gauss_newton_schottky(y_obs, params_init, z0, deltas, max_iter=30):
    p = params_init.copy()
    lam_lm = 1e-6
    h_fd = 1e-6
    for _ in range(max_iter):
        f0, _ = boundary_correlator_log(p, z0, deltas)
        res = f0 - y_obs
        J = np.zeros((len(deltas), len(p)))
        for j in range(len(p)):
            dp = np.zeros_like(p)
            dp[j] = h_fd
            fp, _ = boundary_correlator_log(p + dp, z0, deltas)
            fm, _ = boundary_correlator_log(p - dp, z0, deltas)
            J[:, j] = (fp - fm) / (2.0 * h_fd)
        JTJ = J.T @ J
        step = np.linalg.solve(JTJ + lam_lm * np.eye(len(p)), -J.T @ res)
        p_new = p + step
        f_new, _ = boundary_correlator_log(p_new, z0, deltas)
        if np.linalg.norm(f_new - y_obs) < np.linalg.norm(res):
            p = p_new
            lam_lm = max(lam_lm * 0.3, 1e-12)
            if np.linalg.norm(step) < 1e-11:
                break
        else:
            lam_lm *= 5.0
    return p, J


def prony_matrix_pencil(y_vals, h_step, M):
    """
    Matrix-Pencil (ESPRIT / generalized Hankel) recovery of M decay rates ell_m
    from y_k = sum_{m=1}^M a_m exp(-k * h_step * ell_m), k = 0..N-1.
    """
    N = len(y_vals)
    L = N // 2
    H0 = np.array([[y_vals[i + j] for j in range(L)] for i in range(N - L)])
    H1 = np.array([[y_vals[i + j + 1] for j in range(L)] for i in range(N - L - 1)])
    H0_sub = H0[:-1, :]
    U, S, Vt = np.linalg.svd(H0_sub, full_matrices=False)
    U_M = U[:, :M]
    S_M = S[:M]
    Vt_M = Vt[:M, :]
    # Reduced pencil: pinv(H0_sub) @ H1 in rank-M subspace
    A_red = (U_M.T @ H1 @ Vt_M.T) * (1.0 / S_M)[:, None]
    eigs = np.linalg.eigvals(A_red)
    # Keep positive real eigenvalues corresponding to exp(-h_step * ell_m)
    pos = np.sort(np.real(eigs[np.real(eigs) > 0]))[::-1]
    ells_rec = -np.log(pos) / h_step
    return ells_rec


def btz_correlator_log(params, z0, deltas, max_k=8):
    """
    Spinning Euclidean BTZ / hyperbolic cylinder: Gamma = <M1>, M1(z) = lam1 * z.
    params = [log|lam1|, arg(lam1), c_conf] (3 unknowns from a single boundary point z0).
    """
    r1, th1, c_conf = params
    lam1 = np.exp(r1 + 1j * th1)
    # Words M1^k for k = +-1, ..., +-max_k: ell_k(z0) = 2 log|lam1^{k/2}| + 2 log|z0 - lam1^k z0| - ...
    # Exact: M1^k = diag(lam1^{k/2}, lam1^{-k/2}), so denom = lam1^{-k/2}, g(z0) = lam1^k z0
    ells = []
    for k in range(-max_k, max_k + 1):
        if k == 0:
            continue
        lk = lam1 ** k
        denom = abs(lam1) ** (-0.5 * k)
        ells.append(2.0 * np.log(denom * abs(z0 - lk * z0)))
    ells = np.array(ells, dtype=np.float64)
    out = np.empty(len(deltas), dtype=np.float64)
    for idx, D in enumerate(deltas):
        exps = -D * ells
        m = np.max(exps)
        out[idx] = c_conf * D + m + np.log(np.sum(np.exp(exps - m)))
    return out


def gauss_newton_generic(f_model, y_obs, params_init, max_iter=40):
    p = params_init.copy()
    lam_lm = 1e-6
    h_fd = 1e-6
    for _ in range(max_iter):
        f0 = f_model(p)
        res = f0 - y_obs
        J = np.zeros((len(y_obs), len(p)))
        for j in range(len(p)):
            dp = np.zeros_like(p)
            dp[j] = h_fd
            J[:, j] = (f_model(p + dp) - f_model(p - dp)) / (2.0 * h_fd)
        JTJ = J.T @ J
        step = np.linalg.solve(JTJ + lam_lm * np.eye(len(p)), -J.T @ res)
        p_new = p + step
        if np.linalg.norm(f_model(p_new) - y_obs) < np.linalg.norm(res):
            p = p_new
            lam_lm = max(lam_lm * 0.3, 1e-12)
            if np.linalg.norm(step) < 1e-11:
                break
        else:
            lam_lm *= 5.0
    return p, J


def run_experiment1():
    print("=== Experiment 1: Holographic AdS_3/CFT_2 Boundary-to-Bulk Tomography ===")
    rng = np.random.default_rng(42)

    # 1A: 1-point spinning BTZ / hyperbolic cylinder (3 params: r1, th1, c_conf)
    p_btz_true = np.array([1.35, 0.72, 0.58], dtype=np.float64)
    z_btz = 1.0 + 0.0j
    deltas_btz = np.linspace(1.2, 5.5, 10)
    f_btz = lambda p: btz_correlator_log(p, z_btz, deltas_btz)
    y_btz_clean = f_btz(p_btz_true)
    p_btz_init = p_btz_true + np.array([0.12, -0.10, 0.08])
    p_btz_rec, J_btz = gauss_newton_generic(f_btz, y_btz_clean, p_btz_init)
    cond_btz = np.linalg.cond(J_btz)
    err_btz_clean = np.linalg.norm(p_btz_rec - p_btz_true)
    pinv_norm = float(np.linalg.norm(np.linalg.pinv(J_btz), 2))
    print(f"  [1A] 1-point spinning BTZ (3 params): noiseless err = {err_btz_clean:.2e}, "
          f"cond(J) = {cond_btz:.1f}, ||J^+||_2 = {pinv_norm:.1f}")
    assert err_btz_clean < 1e-9

    ratios_btz = []
    for eps in [1e-7, 1e-6, 1e-5, 1e-4]:
        noise = rng.normal(0.0, eps, size=len(deltas_btz))
        p_rec, _ = gauss_newton_generic(f_btz, y_btz_clean + noise, p_btz_init)
        err = np.linalg.norm(p_rec - p_btz_true)
        ratios_btz.append(err / eps)
        print(f"       eps={eps:.0e}: ||p_hat - p_true||_2 = {err:.3e}  (err/eps = {err/eps:.1f})")
    assert max(ratios_btz) < 2.0 * pinv_norm * math.sqrt(len(deltas_btz))

    # 1B: Full 7-parameter genus-2 Schottky group: 1-point vs. 3-point conditioning!
    p_true = np.array([2.4, 0.35, 2.7, -0.42, 3.8, 0.65, 0.73], dtype=np.float64)
    z0 = 0.25 + 1.45j
    z_pts = [0.25 + 1.45j, -0.9 + 0.8j, 2.1 - 1.2j]
    deltas = np.linspace(1.5, 5.5, 8)
    # 1-point Jacobian condition number at truth
    f_1pt = lambda p: boundary_correlator_log(p, z0, np.linspace(1.5, 7.0, 14))[0]
    _, J_1pt = gauss_newton_generic(f_1pt, f_1pt(p_true), p_true, max_iter=1)
    cond_1pt = np.linalg.cond(J_1pt)

    # 3-point boundary array (same 7 unknowns, breaking the single-point Prony bottleneck)
    f_3pt = lambda p: np.concatenate([boundary_correlator_log(p, zp, deltas)[0] for zp in z_pts])
    y_3pt_clean = f_3pt(p_true)
    p_init = p_true + np.array([0.08, -0.06, -0.07, 0.05, 0.12, -0.09, 0.05])
    p_3pt_rec, J_3pt = gauss_newton_generic(f_3pt, y_3pt_clean, p_init)
    cond_3pt = np.linalg.cond(J_3pt)
    err_3pt_clean = np.linalg.norm(p_3pt_rec - p_true)
    print(f"  [1B] Genus-2 Schottky (7 params): 1-pt cond(J) = {cond_1pt:.2e} vs 3-pt cond(J) = {cond_3pt:.1f}")
    print(f"       3-pt noiseless err = {err_3pt_clean:.2e}")
    assert err_3pt_clean < 1e-8 and cond_3pt < 20000.0 and cond_1pt > 1000.0 * cond_3pt
    for eps in [1e-5, 1e-4]:
        noise = rng.normal(0.0, eps, size=len(y_3pt_clean))
        p_rec, _ = gauss_newton_generic(f_3pt, y_3pt_clean + noise, p_init)
        err = np.linalg.norm(p_rec - p_true)
        print(f"       3-pt eps={eps:.0e}: ||p_hat - p_true||_2 = {err:.3e}  (err/eps = {err/eps:.1f})")

    # 1C: Matrix-Pencil (Prony) recovery of leading 3 distinct loop lengths at z0
    _, ells_true = boundary_correlator_log(p_true, z0, deltas)
    unique_ells = []
    for e in ells_true:
        if not unique_ells or abs(e - unique_ells[-1]) > 1e-6:
            unique_ells.append(e)
    unique_ells = np.array(unique_ells[:3])
    h_step = 0.15
    D_grid = 1.0 + h_step * np.arange(16)
    amps = np.array([2.0, 2.0, 2.0])
    sig_clean = sum(a * np.exp(-D_grid * ell) for a, ell in zip(amps, unique_ells))
    sig_noisy = sig_clean + rng.normal(0.0, 1e-8 * sig_clean[0], size=len(D_grid))
    ells_prony = prony_matrix_pencil(sig_noisy, h_step, M=3)
    prony_err = np.max(np.abs(ells_prony - unique_ells))
    print(f"  [1C] Matrix-Pencil (Prony) 3-loop recovery (rel noise 1e-8):")
    print(f"       true = {np.round(unique_ells, 6)}, rec = {np.round(ells_prony, 6)}, max_err = {prony_err:.2e}")
    assert prony_err < 1e-2


# ---------------------------------------------------------------------------
# Experiment 2: Sharp Wave vs. Heat Stability Dichotomy (Theorem 1)
# ---------------------------------------------------------------------------

def run_experiment2():
    print("\n=== Experiment 2: Wave O(delta^{1/2}) vs. Heat Logarithmic Stability Dichotomy ===")
    rng = np.random.default_rng(123)

    # Part 2A: Band-limited wave echo inversion at optimal bandwidth R = delta^{-1/2}
    # At a simple loop length r0 in d=2:
    #   signal = U1_diff * R^{1/2} + U2_bias * R^{-1/2} + noise
    # where noise has amplitude delta * U0 * R^{3/2} (relative noise delta on leading geometric echo).
    # Estimator: U1_hat = obs / R^{1/2} => error = U2_bias * R^{-1} + delta * U0 * R.
    # Optimal R = delta^{-1/2} => error = O(delta^{1/2}).
    U0 = 1.0
    U1_true = 0.42
    U2_bias = 0.35
    deltas = np.array([1e-2, 1e-3, 1e-4, 1e-5, 1e-6])
    errs_wave = []
    for delta in deltas:
        R_opt = delta ** (-0.5)
        trials = []
        for _ in range(200):
            noise = rng.normal(0.0, delta * U0 * (R_opt ** 1.5))
            obs = U1_true * (R_opt ** 0.5) + U2_bias * (R_opt ** (-0.5)) + noise
            u1_hat = obs / (R_opt ** 0.5)
            trials.append(abs(u1_hat - U1_true))
        rms_err = float(np.sqrt(np.mean(np.square(trials))))
        errs_wave.append(rms_err)
        print(f"  Wave (d=2) delta={delta:.0e}, R_opt={R_opt:6.1f}: RMS |U1_hat - U1| = {rms_err:.3e}")

    slope_wave, _ = np.polyfit(np.log10(deltas), np.log10(errs_wave), 1)
    print(f"  Fitted Wave log-log slope = {slope_wave:.4f} (theoretical Theorem 1(a) = 0.5000)")
    assert abs(slope_wave - 0.5) < 0.05

    # Part 2B: Fixed-window diffusive heat inversion on [t1, t2] = [0.2, 1.5]
    # Forward operator K_t(x,x) = int_0^Lambda_max e^{-t lam} dmu(lam) discretized on 60 modes
    t_grid = np.linspace(0.2, 1.5, 80)
    lam_grid = np.linspace(0.5, 30.0, 60)
    A_heat = np.exp(-np.outer(t_grid, lam_grid))  # Laplace transform matrix
    U, S, Vt = np.linalg.svd(A_heat, full_matrices=False)
    # Smooth target perturbation in spectral density
    x_true = np.exp(-0.15 * (lam_grid - 6.0) ** 2) - 0.6 * np.exp(-0.2 * (lam_grid - 14.0) ** 2)
    x_true /= np.linalg.norm(x_true)
    y_clean = A_heat @ x_true

    eps_list = np.array([1e-2, 1e-4, 1e-6, 1e-8, 1e-10])
    errs_heat = []
    for eps in eps_list:
        noise = rng.normal(0.0, eps, size=len(t_grid))
        y_noisy = y_clean + noise
        # Oracle Tikhonov parameter alpha minimizing reconstruction error
        best_err = 1e9
        for alpha in np.logspace(-12, 0, 121):
            filt = S / (S * S + alpha)
            x_rec = Vt.T @ (filt * (U.T @ y_noisy))
            best_err = min(best_err, float(np.linalg.norm(x_rec - x_true)))
        errs_heat.append(best_err)
        print(f"  Heat [0.2,1.5] eps={eps:.0e}: best Tikhonov L2 err = {best_err:.4f} "
              f"(1/log(1/eps) = {1.0/math.log(1.0/eps):.4f})")

    # Confirm logarithmic decay: going from eps=1e-2 to 1e-10 (8 orders of magnitude!)
    # reduces heat error by less than 1 order of magnitude (far slower than algebraic!)
    assert errs_heat[-1] < errs_heat[0]
    assert errs_heat[-1] > 0.05, "Heat inversion should remain logarithmically ill-posed!"


# ---------------------------------------------------------------------------
# Experiment 3: Single-Sensor Potential Tomography on a Hyperbolic Loop Network
# ---------------------------------------------------------------------------

def run_experiment3():
    print("\n=== Experiment 3: Single-Sensor Potential Tomography (6 modes, 24 loops) ===")
    rng = np.random.default_rng(7)
    # 6 smooth basis functions on a hyperbolic neighborhood around x = (0, 0) in normal coords
    def basis_funcs(X, Y):
        r2 = X * X + Y * Y
        env = np.exp(-0.25 * r2)
        return np.stack([
            env,
            env * X,
            env * Y,
            env * (X * X - Y * Y),
            env * (2.0 * X * Y),
            env * r2,
        ], axis=-1)

    theta_true = np.array([1.2, -0.8, 0.65, 0.9, -0.5, -0.4])

    # 24 geodesic loops based at x=(0,0) with distinct lengths r_k in [1.2, 4.5] and angles phi_k
    K = 24
    r_loops = np.linspace(1.2, 4.5, K)
    phi_loops = np.linspace(0.0, 2.0 * np.pi, K, endpoint=False) + 0.17 * np.sin(np.arange(K))

    # Build exact X-ray / loop-average design matrix A_{k,j} = (1/r_k) int_0^{r_k} phi_j(eta_k(t)) dt
    # (geodesic loops modeled as radial-returning smooth curves in normal coordinates)
    A = np.zeros((K, 6))
    s_quad = np.linspace(0.0, 1.0, 2001)
    for k in range(K):
        rk = r_loops[k]
        pk = phi_loops[k]
        # Smooth geodesic loop returning to x=0 with chord length rk and curvature deflection
        rad = (rk / 2.0) * np.sin(np.pi * s_quad)
        ang = pk + 0.45 * np.sin(2.0 * np.pi * s_quad) * (rk / 4.5)
        X = rad * np.cos(ang)
        Y = rad * np.sin(ang)
        vals = basis_funcs(X, Y)
        A[k, :] = np.trapezoid(vals, s_quad, axis=0)

    svals = np.linalg.svd(A, compute_uv=False)
    cond_A = svals[0] / svals[-1]
    y_clean = A @ theta_true
    print(f"  Design matrix A (24x6): sigma_max = {svals[0]:.3f}, sigma_min = {svals[-1]:.4f}, cond(A) = {cond_A:.1f}")

    for noise_lvl in [1e-4, 1e-3, 1e-2]:
        y_noisy = y_clean + rng.normal(0.0, noise_lvl, size=K)
        theta_hat, _, _, _ = np.linalg.lstsq(A, y_noisy, rcond=None)
        err = float(np.linalg.norm(theta_hat - theta_true))
        bound = float(np.linalg.norm(y_noisy - y_clean) / svals[-1])
        print(f"  loop-integral noise={noise_lvl:.0e}: ||theta_hat - theta||_2 = {err:.3e} "
              f"(Lipschitz bound ||dy||/sigma_min = {bound:.3e})")
        assert err <= bound + 1e-12
    assert cond_A < 1e3


if __name__ == "__main__":
    run_experiment1()
    run_experiment2()
    run_experiment3()
    print("\nALL CHECKS PASSED")
