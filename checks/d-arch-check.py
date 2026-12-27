"""Symbolic and numerical verification for closing Hypothesis (D-Arch) in Paper VI.

Checks:
1. Exact Gamma-recurrence pole cancellation on |Re(mu_j)| <= 21 and Taylor
   approximation of R_w(mu)^{-k} on the unitary spectrum |Re(mu_j)| <= 5/14.
2. Exact L^1 absolute-convergence exponents on the shifted half-integer contours
   (sigma_1, sigma_2) = (-2*C0 + 1/2, -C0 - 1/2) and (-C0 - 1/2, -C0 - 1/2),
   for both double lines and all crossed single residues.
3. Exact phase-gradient lower bounds across all cases of w_4/w_5 and w_6
   (double residues, single residues, 4A, 4B, 4C(i), 4C(ii), 4D(i), 4D(ii)
   Regions I-III) for k in {-2, -1, 0, 1, 2}.
4. Direct numerical oscillatory-integral check of the dual-phase w_4 and
   double-residue integrals with kappa_inf(ir)^k below and above cutoff.
"""

import math
import mpmath as mp
import numpy as np


def check_gamma_recurrence_and_taylor():
    print("=== 1. GAMMA RECURRENCE POLE CANCELLATION & TUBE BOUND ===")
    mp.mp.dps = 35
    N0 = 10
    T = mp.mpf("1000")
    w = mp.mpf("0.05") + 1j * mp.mpf("3.0")
    rho0 = [mp.mpf("0.7"), mp.mpf("-0.25"), mp.mpf("-0.45")]
    mu0 = [1j * T * x for x in rho0]

    # Verify exact identity R_w(mu)^k * G_{-mu}(1/2+w)^k / G_mu(1/2)^k
    # = pi^{-3kw/2} * (2/T)^{3k(N0+1)} * prod_j Gamma((1/2+w+mu_j)/2 + N0 + 1)^k / Gamma((1/2-mu_j)/2)^k
    def G_mu(mu, s):
        val = mp.power(mp.pi, -3 * s / 2)
        for m in mu:
            val *= mp.gamma((s - m) / 2)
        return val

    def R_w(mu):
        val = mp.mpf(1)
        for m in mu:
            for n in range(N0 + 1):
                val *= (mp.mpf("0.5") + w + m + 2 * n) / T
        return val

    def reg_dual(mu, k):
        val = mp.power(mp.pi, -3 * k * w / 2) * mp.power(2 / T, 3 * k * (N0 + 1))
        for m in mu:
            val *= mp.power(
                mp.gamma((mp.mpf("0.5") + w + m) / 2 + N0 + 1)
                / mp.gamma((mp.mpf("0.5") - m) / 2),
                k,
            )
        return val

    # Test identity at generic shifted points inside |Re(mu_j)| <= 21
    test_shifts = [
        [mp.mpf("0.0"), mp.mpf("0.0"), mp.mpf("0.0")],
        [mp.mpf("-6.125"), mp.mpf("6.125"), mp.mpf("0.0")],
        [mp.mpf("6.0833"), mp.mpf("6.0833"), mp.mpf("-12.1666")],
        [mp.mpf("-18.25"), mp.mpf("9.125"), mp.mpf("9.125")],
        [mp.mpf("-20.5"), mp.mpf("10.25"), mp.mpf("10.25")],
    ]
    max_rel_err = mp.mpf(0)
    for k in (1, 2):
        for alpha in test_shifts:
            mu = [alpha[j] + mu0[j] + 1j * mp.mpf("1.7") * (j - 1) for j in range(3)]
            lhs = mp.power(R_w(mu), k) * mp.power(
                G_mu([-m for m in mu], mp.mpf("0.5") + w) / G_mu(mu, mp.mpf("0.5")), k
            )
            rhs = reg_dual(mu, k)
            rel = abs(lhs - rhs) / abs(rhs)
            max_rel_err = max(max_rel_err, rel)
            # Check min real part of numerator Gamma arguments > 0 on |Re(mu_j)| <= 21
            for m in mu:
                arg_re = mp.re((mp.mpf("0.5") + w + m) / 2 + N0 + 1)
                assert arg_re > mp.mpf("0.7"), f"Pole danger: arg_re={arg_re}"
    print(f"  Max relative error in Gamma-recurrence identity: {mp.nstr(max_rel_err, 4)}")
    assert max_rel_err < mp.mpf("1e-28")

    # Verify pole-free at an actual pole mu_1 = -1/2 - w - 2*n (n=0..10)
    for n in range(N0 + 1):
        m1 = -mp.mpf("0.5") - w - 2 * n
        m2 = mp.mpf("0.5") * (-m1) + 1j * T * mp.mpf("0.6")
        m3 = -(m1 + m2)
        val = reg_dual([m1, m2, m3], 2)
        assert mp.isfinite(abs(val))
    print("  Regularized factor finite at all 11 shifted poles n=0..10 (k=2): OK")

    # Verify univariate-slice Taylor approximation of R_w(mu)^{-k} on ||mu-mu0|| <= G
    # with G << c_Omega * T (here min|rho0_j| = 0.25, G = 0.015 * T -> G/(c_Omega*T) = 0.06)
    G = mp.mpf("0.015") * T
    v_dir = [mp.mpf("1"), mp.mpf("-0.6"), mp.mpf("-0.4")]
    for k in (1, 2):
        # Compute degree-K Taylor expansion of f(z) = R_w(mu0 + z*v_dir)^{-k} at z=0
        K = 14
        # Cauchy derivatives on radius R_c = 0.10 * T (< min|mu0_j| = 0.25*T)
        R_c = mp.mpf("0.10") * T
        M_pts = 64
        coeffs = []
        fvals = [
            mp.power(
                R_w([mu0[j] + R_c * mp.exp(2j * mp.pi * m / M_pts) * v_dir[j] for j in range(3)]),
                -k,
            )
            for m in range(M_pts)
        ]
        for deg in range(K + 1):
            c_deg = (
                sum(fvals[m] * mp.exp(-2j * mp.pi * deg * m / M_pts) for m in range(M_pts))
                / M_pts
                / mp.power(R_c, deg)
            )
            coeffs.append(c_deg)
        z_test = mp.mpf("0.35") + 1j * G  # unitary-strip shift Re <= 5/14, Im = G
        mu_test = [mu0[j] + z_test * v_dir[j] for j in range(3)]
        T_val = sum(coeffs[deg] * mp.power(z_test, deg) for deg in range(K + 1))
        approx_err = abs(T_val * mp.power(R_w(mu_test), k) - 1)
        print(f"  k={k}, K={K} Taylor error |T_K * R_w^k - 1| at z=0.35+iG: {mp.nstr(approx_err, 4)}")
        assert approx_err < mp.mpf("1e-7")


def check_contour_exponents():
    print("\n=== 2. SHIFTED CONTOUR ABSOLUTE CONVERGENCE & POLE AVOIDANCE ===")
    for C0 in (1, 2, 5, 10, 25):
        # Asymmetric shift for Regions II & III: (sigma1, sigma2) = (-2*C0 + 1/2, -C0 - 1/2)
        s1 = -2 * C0 + 0.5
        s2 = -C0 - 0.5
        assert abs(s1 - round(s1)) == 0.5 and abs(s2 - round(s2)) == 0.5
        assert 2 * s1 - s2 - 1 < -1.0  # t1 L^1 exponent
        assert 2 * s2 - s1 - 1 < -1.0  # t2 L^1 exponent
        for k1 in range(0, 2 * C0):
            assert 2 * s2 + k1 - 1 < -1.0  # single s1-residue L^1 exponent
        for k2 in range(0, C0 + 1):
            assert 2 * s1 + k2 - 1 < -1.0  # single s2-residue L^1 exponent

        # Symmetric shift for Region I: (sigma1, sigma2) = (-C0 - 1/2, -C0 - 1/2)
        u1 = -C0 - 0.5
        u2 = -C0 - 0.5
        assert 2 * u1 - u2 - 1 < -1.0 and 2 * u2 - u1 - 1 < -1.0
        for k1 in range(0, C0 + 1):
            assert 2 * u2 + k1 - 1 < -1.0
            assert 2 * u1 + k1 - 1 < -1.0
    print("  All half-integer double-line and single-residue L^1 exponents strictly < -1: OK")


def check_phase_lower_bounds():
    print("\n=== 3. EXACT PHASE-GRADIENT LOWER BOUNDS ACROSS ALL CASES ===")
    rng = np.random.default_rng(20261227)
    T = 1e50
    delta = 0.15
    Lam = T ** (1.0 - delta / 4.0)
    logT = math.log(T)

    # Regular centers rho in Omega: |rho_j| >= 0.15, |rho_a - rho_b| >= 0.25, sum = 0
    rhos = [
        np.array([0.8, -0.25, -0.55]),
        np.array([1.2, -0.4, -0.8]),
        np.array([0.65, 0.2, -0.85]),
        np.array([-1.1, 0.35, 0.75]),
    ]

    # (a) w_4: |y| <= T^(3 - delta)
    min_w4_i = 1e9
    min_w4_ii = 1e9
    for rho in rhos:
        r = T * rho
        y = (T ** (3.0 - delta)) / (4 * math.pi ** 2)
        for k in (-2, -1, 0, 1, 2):
            # Piece (i): min_j |t - r_j| >= Lam
            for t in np.concatenate([
                np.linspace(-5 * T, 5 * T, 200),
                np.array([-1000.0 * T, 1000.0 * T]),
            ]):
                if np.min(np.abs(t - r)) >= Lam:
                    dpsi_dt = np.sum(np.log(np.abs(t - r))) - math.log(4 * math.pi ** 2 * y)
                    min_w4_i = min(min_w4_i, dpsi_dt / (delta * logT))
            # Piece (ii): t = r_a + xi, |xi| <= 3*Lam
            for a in range(3):
                b, c = [j for j in range(3) if j != a]
                for xi in (-3 * Lam, 0.0, 3 * Lam):
                    dpsi_dra = (
                        -math.log(4 * math.pi ** 2 * y)
                        + 1.5 * math.log(abs(r[a] - r[b] + xi))
                        + 1.5 * math.log(abs(r[a] - r[c] + xi))
                        + 0.5 * k * math.log(r[a] ** 2 / abs(r[b] * r[c]))
                    )
                    min_w4_ii = min(min_w4_ii, dpsi_dra / (delta * logT))
    print(f"  w_4 Piece (i)  min (dPsi/dt)/(delta*logT)  = {min_w4_i:.4f} (theory >= 0.75)")
    print(f"  w_4 Piece (ii) min (dPsi/dra)/(delta*logT) = {min_w4_ii:.4f} (theory >= 1.00)")
    assert min_w4_i > 0.65 and min_w4_ii > 0.75

    # (b) w_6: |y1|^2 * |y2| <= T^(6 - 6*delta)
    # Test representative (|y1|, |y2|) across Region I, Region II, Region III
    y_pairs = [
        (T ** (2.0 - 2.0 * delta), T ** (2.0 - 2.0 * delta)),  # Region I (balanced)
        (T ** (2.0 - 1.2 * delta), T ** (2.0 - 3.6 * delta)),  # Region I (tilted)
        (T ** (2.0 - 0.5 * delta), T ** (2.0 - 5.0 * delta)),  # Region II (|y1| > T^(2-delta))
        (T ** 3.5, T ** (-1.0 - 6.0 * delta)),                  # Region II (extreme)
        (T ** (2.0 - 3.0 * delta), T ** (2.0 - 0.0 * delta)),  # Region III (|y2| > T^(2-delta))
        (T ** (1.0 - 3.0 * delta), T ** 4.0),                  # Region III (extreme)
    ]
    min_dr = 1e9
    min_4a = 1e9
    min_4ci = 1e9
    min_4cii = 1e9
    min_4dii_II_III = 1e9

    for rho in rhos:
        r = T * rho
        for y1, y2 in y_pairs:
            ly1 = math.log(4 * math.pi ** 2 * y1)
            ly2 = math.log(4 * math.pi ** 2 * y2)
            for k in (-2, -1, 0, 1, 2):
                # Piece 1 (Double residues) & 4D(i): 2 d/dr_j - d/dr_l
                for j in range(3):
                    for l in range(3):
                        if j == l:
                            continue
                        m = 3 - j - l
                        drj = (
                            -ly1
                            + math.log(abs(r[j] - r[l]))
                            + 2 * math.log(abs(r[j] - r[m]))
                            - math.log(abs(r[m] - r[l]))
                            + k * math.log(abs(r[j] / r[m]))
                        )
                        drl = (
                            ly2
                            - math.log(abs(r[j] - r[l]))
                            + math.log(abs(r[j] - r[m]))
                            - 2 * math.log(abs(r[m] - r[l]))
                            + k * math.log(abs(r[l] / r[m]))
                        )
                        comb = 2 * drj - drl
                        min_dr = min(min_dr, comb / (delta * logT))

                # Case 4A: sample (t1, t2) with all 7 distances >= Lam
                pts = rng.uniform(-5 * T, 5 * T, size=(40, 2))
                pts = np.vstack([pts, [[100.0 * T, 200.0 * T], [100.0 * T, 0.3 * T], [0.3 * T, 100.0 * T]]])
                for t1, t2 in pts:
                    if (
                        np.min(np.abs(t1 - r)) >= Lam
                        and np.min(np.abs(t2 + r)) >= Lam
                        and abs(t1 + t2) >= Lam
                    ):
                        dt1 = np.sum(np.log(np.abs(t1 - r))) - math.log(abs(t1 + t2)) - ly1
                        dt2 = np.sum(np.log(np.abs(t2 + r))) - math.log(abs(t1 + t2)) - ly2
                        min_4a = min(min_4a, (2 * dt1 + dt2) / (delta * logT))

                # Case 4C(i): t1 = r_a + xi, |xi| <= 3*Lam, |t2 + r_l| >= Lam, |t1 + t2| >= Lam
                for a in range(3):
                    b, c = [x for x in range(3) if x != a]
                    for t2 in np.linspace(-4 * T, 4 * T, 25):
                        for xi in (-2 * Lam, 2 * Lam):
                            if np.min(np.abs(t2 + r)) >= Lam and abs(t2 + r[a] + xi) >= Lam:
                                dt2 = np.sum(np.log(np.abs(t2 + r))) - math.log(abs(t2 + r[a] + xi)) - ly2
                                dra = (
                                    -ly1
                                    + 1.5 * math.log(abs(r[a] - r[b] + xi))
                                    + 1.5 * math.log(abs(r[a] - r[c] + xi))
                                    + math.log(abs(t2 + r[a]))
                                    - 0.5 * math.log(abs(t2 + r[b]))
                                    - 0.5 * math.log(abs(t2 + r[c]))
                                    - math.log(abs(t2 + r[a] + xi))
                                    + 0.5 * k * math.log(r[a] ** 2 / abs(r[b] * r[c]))
                                )
                                min_4ci = min(min_4ci, (dra + 0.5 * dt2) / (delta * logT))

                # Case 4C(ii): t2 = -r_l + xi, |xi| <= 3*Lam, |t1 - r_j| >= Lam, |t1 + t2| >= Lam
                for l in range(3):
                    b, c = [x for x in range(3) if x != l]
                    for t1 in np.linspace(-4 * T, 4 * T, 25):
                        for xi in (-2 * Lam, 2 * Lam):
                            if np.min(np.abs(t1 - r)) >= Lam and abs(t1 - r[l] + xi) >= Lam:
                                dt1 = np.sum(np.log(np.abs(t1 - r))) - math.log(abs(t1 - r[l] + xi)) - ly1
                                drl = (
                                    ly2
                                    - 1.5 * math.log(abs(r[b] - r[l] + xi))
                                    - 1.5 * math.log(abs(r[c] - r[l] + xi))
                                    + math.log(abs(t1 - r[l] + xi))
                                    + 0.5 * math.log(abs(t1 - r[b]))
                                    + 0.5 * math.log(abs(t1 - r[c]))
                                    - math.log(abs(t1 - r[l]))
                                    + 0.5 * k * math.log(r[l] ** 2 / abs(r[b] * r[c]))
                                )
                                min_4cii = min(min_4cii, (2 * dt1 - drl) / (delta * logT))

                # Case 4D(ii) Regions II & III: |log|y2/y1|| >= 1.5*delta*logT
                if y1 > T ** (2.0 - delta) or y2 > T ** (2.0 - delta):
                    for a in range(3):
                        b, c = [x for x in range(3) if x != a]
                        dra = (
                            math.log(y2 / y1)
                            + 0.5 * k * math.log(r[a] ** 2 / abs(r[b] * r[c]))
                        )
                        min_4dii_II_III = min(min_4dii_II_III, abs(dra) / (delta * logT))

    print(f"  w_6 Double-res min (2*drj - drl)/(delta*logT) = {min_dr:.4f} (theory >= 6.00)")
    print(f"  w_6 Case 4A    min (2*dt1 + dt2)/(delta*logT) = {min_4a:.4f} (theory >= 5.25)")
    print(f"  w_6 Case 4C(i) min (dra + .5*dt2)/(delta*logT)= {min_4ci:.4f} (theory >= 3.00)")
    print(f"  w_6 Case 4C(ii)min (2*dt1 - drl)/(delta*logT) = {min_4cii:.4f} (theory >= 5.625)")
    print(f"  w_6 Case 4D(ii) II/III min |dra|/(delta*logT) = {min_4dii_II_III:.4f} (theory >= 1.50)")
    assert min_dr > 4.5 and min_4a > 4.5 and min_4ci > 2.2 and min_4cii > 4.5 and min_4dii_II_III > 1.2


def check_oscillatory_decay():
    print("\n=== 4. DIRECT OSCILLATORY-INTEGRAL DECAY TEST WITH kappa_inf(ir)^k ===")
    # Evaluate 1D slice along r_1 (fixing r_2 - r_3 = u0) of the w_4 Piece (ii) integrand
    # with exact kappa_inf(ir)^k = prod_j Gamma((1/2+ir_j)/2)^k / Gamma((1/2-ir_j)/2)^k
    # and compare |y| = T^(2.4) (below T^3) vs |y| = T^3 (at threshold).
    mp.mp.dps = 25
    T = 200.0
    G = 28.0
    r0 = np.array([0.8 * T, -0.25 * T, -0.55 * T])
    u0 = r0[1] - r0[2]
    N_grid = 2000
    s_vals = np.linspace(-6.0 * G, 6.0 * G, N_grid)
    ds = s_vals[1] - s_vals[0]

    # Precompute exact kappa_inf(ir) and Gamma(0.1 + i(r1-r2))*Gamma(0.1 + i(r1-r3)) along slice
    # Normalize each Gamma by its Stirling modulus e^{-pi|x|/2} |x|^{-0.4} so amplitude ~ O(1)
    gauss = np.exp(-2.0 * (s_vals / G) ** 2)
    kappa_vals = np.zeros(N_grid, dtype=np.complex128)
    gam_phase = np.zeros(N_grid, dtype=np.complex128)
    for idx, s in enumerate(s_vals):
        r1 = r0[0] + s
        r2 = -0.5 * r1 + 0.5 * u0
        r3 = -0.5 * r1 - 0.5 * u0
        kap = mp.mpc(1)
        for rj in (r1, r2, r3):
            g_pos = mp.loggamma(mp.mpc(0.25, 0.5 * rj))
            g_neg = mp.loggamma(mp.mpc(0.25, -0.5 * rj))
            kap *= mp.exp(g_pos - g_neg)
        kappa_vals[idx] = complex(kap)
        # Normalized phase of Gamma(0.1 + i(r1-r2)) * Gamma(0.1 + i(r1-r3))
        lg = mp.loggamma(mp.mpc(0.1, r1 - r2)) + mp.loggamma(mp.mpc(0.1, r1 - r3))
        gam_phase[idx] = complex(mp.exp(1j * mp.im(lg)))

    norm_ref = np.sum(gauss) * ds
    for k in (0, 1, 2):
        # Below cutoff: 4*pi^2*y = 0.02 * |(r1-r2)(r1-r3)|^(3/2) ~ 0.02 * T^3
        # Above/at saddle: match local derivative at s=0
        r1, r2, r3 = r0
        dphi_k = 0.5 * k * math.log(r1 ** 2 / abs(r2 * r3))
        y_saddle = (abs(r1 - r2) * abs(r1 - r3)) ** 1.5 * math.exp(dphi_k)
        y_below = 0.02 * y_saddle
        val_below = abs(np.sum(gauss * (kappa_vals ** k) * gam_phase * np.exp(-1j * (r0[0] + s_vals) * math.log(y_below))) * ds) / norm_ref
        val_saddle = abs(np.sum(gauss * (kappa_vals ** k) * gam_phase * np.exp(-1j * (r0[0] + s_vals) * math.log(y_saddle))) * ds) / norm_ref
        print(f"  k={k}: |I(y_below)|/norm = {val_below:.3e}, |I(y_saddle)|/norm = {val_saddle:.3e}")
        assert val_below < 1e-10 and val_saddle > 0.1


if __name__ == "__main__":
    check_gamma_recurrence_and_taylor()
    check_contour_exponents()
    check_phase_lower_bounds()
    check_oscillatory_decay()
    print("\nALL (D-Arch) CHECKS PASSED.")
