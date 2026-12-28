#!/usr/bin/env python3
"""
Numerical verification for Paper XV:
  1. Exact H^3 x R Fermi displacement formula on a non-multipliable root space
     with compact twist m_a and orthogonal flat translation v_perp, and exact
     recovery of |beta(v_a)| from L''(0) and lim_{s->inf} (d(s) - 2s).
  2. Irrational-ray ergodic averaging on a periodic maximal flat T_F in H^2 x H^2:
     - Shows O(1) ribbon drift along a rational power a^k when D = d(x, F) > 0.
     - Verifies uniform boundedness of int_0^{L_n} r_n(t)^2 dt and
       int_0^{L_n} |sigma_n'(t) - v_hat|^2 dt <= 4D.
     - Verifies convergence of (1/L_n) int_0^{L_n} f(eta_n(t)) dt to the exact
       flat-torus average (1/Vol(T_F)) int_{T_F} f dVol for an irrational ray
       (p_n, q_n) in Z^2.
  3. Verifies constructive 2^2 = 4-fold sign-flip addition on H^2 x H^2.
"""

import math
import numpy as np


def h3_fermi_displacement(s, ell_par, theta, v_perp, beta_norm=1.0):
    """Exact displacement d_X(exp_p(s w), a exp_p(s w)) in H^3(curv=-beta_norm^2) x R."""
    bs = abs(beta_norm * s)
    if bs < 20.0:
        c = (
            math.cosh(beta_norm * ell_par) * math.cosh(bs) ** 2
            - math.cos(theta) * math.sinh(bs) ** 2
        )
        d_beta = math.acosh(c) / beta_norm
    else:
        # Exact identity: c = (e^{2bs}/4)[(ch - cos) + 2(ch + cos)e^{-2bs} + (ch - cos)e^{-4bs}]
        ch = math.cosh(beta_norm * ell_par)
        ct = math.cos(theta)
        e2 = math.exp(-2.0 * bs)
        bracket = (ch - ct) + 2.0 * (ch + ct) * e2 + (ch - ct) * e2 * e2
        # acosh(c) = log(2c) - 1/(4 c^2) + ...; 2c = (e^{2bs}/2) * bracket
        d_beta = (2.0 * bs + math.log(0.5 * bracket)) / beta_norm
    return math.hypot(v_perp, d_beta)


def check_part1_fermi_recovery():
    print("=== Part 1: Exact H^3 x R Fermi displacement & |beta(v_a)| recovery ===")
    beta_norm = 1.3
    ell_par = 1.7  # |beta(v_a)| / |beta|
    beta_va = beta_norm * ell_par
    theta = 1.15   # compact twist angle arccos(<m_a w, w>)
    v_perp = 0.9

    # 4th-order central difference for 0.5 * d^2/ds^2 (d_X(s)^2) at s = 0
    h = 1e-3
    f0 = h3_fermi_displacement(0.0, ell_par, theta, v_perp, beta_norm) ** 2
    fp1 = h3_fermi_displacement(h, ell_par, theta, v_perp, beta_norm) ** 2
    fm1 = h3_fermi_displacement(-h, ell_par, theta, v_perp, beta_norm) ** 2
    fp2 = h3_fermi_displacement(2 * h, ell_par, theta, v_perp, beta_norm) ** 2
    fm2 = h3_fermi_displacement(-2 * h, ell_par, theta, v_perp, beta_norm) ** 2
    d2_num = 0.5 * (-fp2 + 16.0 * fp1 - 30.0 * f0 + 16.0 * fm1 - fm2) / (12.0 * h * h)
    d2_exact = 2.0 * beta_va * (math.cosh(beta_va) - math.cos(theta)) / math.sinh(beta_va)
    err_d2 = abs(d2_num - d2_exact)

    # Large-s asymptotics via Richardson extrapolation of d_X(s) - 2s at s1, s2
    s1, s2 = 100.0, 200.0
    a1 = h3_fermi_displacement(s1, ell_par, theta, v_perp, beta_norm) - 2.0 * s1
    a2 = h3_fermi_displacement(s2, ell_par, theta, v_perp, beta_norm) - 2.0 * s2
    # Eliminate O(1/s) term: 2*a2 - a1
    asymp_corr = 2.0 * a2 - a1
    asymp_exact = math.log((math.cosh(beta_va) - math.cos(theta)) / 2.0) / beta_norm
    err_asymp = abs(asymp_corr - asymp_exact)

    # Recover u / sinh(u) where u = |beta(v_a)|
    factor_num = 2.0 * math.exp(beta_norm * asymp_corr)
    ratio_num = d2_num / (2.0 * factor_num)
    ratio_exact = beta_va / math.sinh(beta_va)
    err_ratio = abs(ratio_num - ratio_exact)

    # Invert u / sinh(u) = ratio_num by bisection
    lo, hi = 1e-6, 50.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if mid / math.sinh(mid) > ratio_num:
            lo = mid
        else:
            hi = mid
    u_rec = 0.5 * (lo + hi)
    err_u = abs(u_rec - beta_va)

    print(f"  d2_num     = {d2_num:.12f}, exact = {d2_exact:.12f}, err = {err_d2:.2e}")
    print(f"  asymp_corr = {asymp_corr:.12f}, exact = {asymp_exact:.12f}, err = {err_asymp:.2e}")
    print(f"  u/sinh(u)  = {ratio_num:.12f}, exact = {ratio_exact:.12f}, err = {err_ratio:.2e}")
    print(f"  |beta(v)|  = {u_rec:.12f}, exact = {beta_va:.12f}, err = {err_u:.2e}")
    assert err_d2 < 1e-9
    assert err_asymp < 1e-4
    assert err_u < 1e-4


def h2_geodesic_fermi(t_vals, L_tot, ell_shift, D):
    """
    Exact overflow-free geodesic in H^2 in Fermi coordinates (u, r) around axis r=0:
      ds^2 = cosh^2(r) du^2 + dr^2.
    Endpoints: (0, D) and (ell_shift, D) (works for positive or negative ell_shift).
    Using the hyperboloid model centered at u_mid = ell_shift / 2:
      sinh(r(s)) = sinh(D) * cosh(s) / cosh(L/2),  s = t - L/2 in [-L/2, L/2]
      sinh(u(s) - u_mid) = sign(ell_shift) * sinh(s) / cosh(r(s)).
    """
    sgn = 1.0 if ell_shift >= 0.0 else -1.0
    s = t_vals - 0.5 * L_tot
    half_L = 0.5 * L_tot
    # Exact overflow-free cosh(s) / cosh(half_L):
    abs_s = np.abs(s)
    ratio = (np.exp(abs_s - half_L) + np.exp(-abs_s - half_L)) / (1.0 + np.exp(-L_tot))
    sinh_r = math.sinh(D) * ratio
    r = np.arcsinh(sinh_r)
    cosh_r = np.sqrt(1.0 + sinh_r * sinh_r)

    # Exact overflow-free u_rel = asinh(sinh(s) / cosh_r):
    # For |s| < 20 use arcsinh directly; for |s| >= 20 use exact log formula
    u_rel = np.empty_like(s)
    small = abs_s < 20.0
    u_rel[small] = np.arcsinh(np.sinh(s[small]) / cosh_r[small])
    big = ~small
    if np.any(big):
        sb = abs_s[big]
        cr = cosh_r[big]
        # sinh(sb)/cr = (e^sb / (2 cr)) * (1 - e^{-2 sb})
        # asinh(y) = log(2 y) + O(1/(4 y^2)) = sb - log(cr) + log(1 - e^{-2 sb})
        u_rel[big] = np.sign(s[big]) * (sb - np.log(cr) + np.log1p(-np.exp(-2.0 * sb)))

    u = 0.5 * ell_shift + sgn * u_rel
    return u, r


def h2_dist_fermi(ell_shift, D):
    # cosh(d) = cosh(ell_shift) cosh^2(D) - sinh^2(D)
    c = math.cosh(ell_shift) * math.cosh(D) ** 2 - math.sinh(D) ** 2
    return math.acosh(c)


def check_part2_and_3_ergodic_averaging():
    print("\n=== Part 2: Irrational-ray ergodic averaging on T_F in H^2 x H^2 ===")
    ell1, ell2 = 1.3, 1.7
    D1, D2 = 0.85, 0.45
    D = math.hypot(D1, D2)

    # Smooth periodic potential on T_F = (R / ell1 Z) x (R / ell2 Z)
    # Exact torus average = 2.5
    def f_torus(u1, u2):
        return (
            2.5
            + 1.2 * np.cos(2.0 * np.pi * u1 / ell1)
            - 0.7 * np.sin(2.0 * np.pi * u2 / ell2)
            + 0.9 * np.cos(2.0 * np.pi * (u1 / ell1 - u2 / ell2))
            + 0.5 * np.sin(2.0 * np.pi * (2.0 * u1 / ell1 + u2 / ell2))
        )

    # First show rational power a^k = (a1^k, a2^k) does NOT converge to the single
    # closed geodesic u1/ell1 = u2/ell2 (ribbon drift effect!)
    avg_single_geodesic = 2.5 + 0.9  # cos(0) = 1 on u1/ell1 == u2/ell2!
    k_rat = 30
    L1 = h2_dist_fermi(k_rat * ell1, D1)
    L2 = h2_dist_fermi(k_rat * ell2, D2)
    L_tot = math.hypot(L1, L2)
    s_grid = np.linspace(0.0, 1.0, 40001)
    u1, r1 = h2_geodesic_fermi(s_grid * L1, L1, k_rat * ell1, D1)
    u2, r2 = h2_geodesic_fermi(s_grid * L2, L2, k_rat * ell2, D2)
    avg_rat = float(np.trapezoid(f_torus(u1, u2), s_grid))
    print(f"  Rational ray (k={k_rat}): geodesic avg = {avg_rat:.6f} "
          f"(single-axis avg = {avg_single_geodesic:.6f}, torus avg = 2.500000)")
    assert abs(avg_rat - avg_single_geodesic) > 0.05, "Expected nontrivial ribbon drift!"

    # Now take Fibonacci / golden-ratio approximants (p_n, q_n) -> irrational ray
    fib = [(1, 1), (2, 1), (3, 2), (5, 3), (8, 5), (13, 8), (21, 13), (34, 21), (55, 34)]
    prev_err = 10.0
    max_r2_int = 0.0
    for p, q in fib[3:]:
        L1 = h2_dist_fermi(p * ell1, D1)
        L2 = h2_dist_fermi(q * ell2, D2)
        L_tot = math.hypot(L1, L2)
        v_norm = math.hypot(p * ell1, q * ell2)
        n_pts = 40001
        t_grid = np.linspace(0.0, L_tot, n_pts)
        u1, r1 = h2_geodesic_fermi(t_grid * (L1 / L_tot), L1, p * ell1, D1)
        u2, r2 = h2_geodesic_fermi(t_grid * (L2 / L_tot), L2, q * ell2, D2)

        # Check int r_n(t)^2 dt is uniformly bounded!
        r2_int = float(np.trapezoid(r1 ** 2 + r2 ** 2, t_grid))
        max_r2_int = max(max_r2_int, r2_int)

        # Check int |sigma_n'(t) - v_hat|^2 dt <= 4 D
        du1 = np.gradient(u1, t_grid)
        du2 = np.gradient(u2, t_grid)
        vhat1 = (p * ell1) / v_norm
        vhat2 = (q * ell2) / v_norm
        vel_int = float(np.trapezoid((du1 - vhat1) ** 2 + (du2 - vhat2) ** 2, t_grid))
        assert vel_int <= 4.0 * D + 1e-2, f"vel_int {vel_int} > 4D={4*D}"

        # Ergodic average (including smooth r-dependence e^{-r^2})
        vals = f_torus(u1, u2) * np.exp(-0.3 * (r1 ** 2 + r2 ** 2))
        avg = float(np.trapezoid(vals, t_grid) / L_tot)
        coarse = float(np.trapezoid(vals[::2], t_grid[::2]) / L_tot)
        print(f"  quadrature 20001 vs 40001: |difference|={abs(coarse-avg):.3e}")
        err = abs(avg - 2.5)
        print(f"  (p,q)=({p:2d},{q:2d}), L={L_tot:6.2f}: avg={avg:.6f}, "
              f"|err|={err:.2e}, int r^2={r2_int:.4f}, int|dv|^2={vel_int:.4f} (<= 4D={4*D:.4f})")
        prev_err = err

    assert prev_err < 5e-3, f"Expected convergence to torus average 2.5, got err={prev_err}"
    assert max_r2_int < 5.0, f"Expected uniform bound on int r^2 dt, got {max_r2_int}"

    print("\n=== Part 3: Constructive 2^2 = 4-fold sign-flip addition on H^2 x H^2 ===")
    p, q = 233, 144
    avgs = []
    for s1 in (+1, -1):
        for s2 in (+1, -1):
            L1 = h2_dist_fermi(s1 * p * ell1, D1)
            L2 = h2_dist_fermi(s2 * q * ell2, D2)
            L_tot = math.hypot(L1, L2)
            t_grid = np.linspace(0.0, L_tot, 40001)
            u1, r1 = h2_geodesic_fermi(t_grid * (L1 / L_tot), L1, s1 * p * ell1, D1)
            u2, r2 = h2_geodesic_fermi(t_grid * (L2 / L_tot), L2, s2 * q * ell2, D2)
            avg = float(np.trapezoid(f_torus(u1, u2), t_grid) / L_tot)
            avgs.append(avg)
            print(f"  sign=({s1:+d},{s2:+d}): L={L_tot:.6f}, avg={avg:.6f}")

    # Weight symmetry is analytic. Check reversal and a nonzero mixed effect.
    assert np.allclose(avgs[:2],avgs[::-1][:2],rtol=0,atol=1e-10)
    assert abs(avgs[0]-avgs[1])>1e-4
    combined = sum(avgs) / 4.0
    print(f"  4-fold sign-flip weighted average = {combined:.6f} (exact torus avg = 2.500000)")
    assert abs(combined - 2.5) < 5e-3


if __name__ == "__main__":
    check_part1_fermi_recovery()
    check_part2_and_3_ergodic_averaging()
    print("\nALL CHECKS PASSED")
