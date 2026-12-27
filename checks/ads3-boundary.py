r"""Numerical verification for Paper XIV: Euclidean AdS_3 / CFT_2 one-point boundary rigidity.

Checks on an explicit genus-2 Schottky handlebody M = Gamma \ H^3:
1. Exact harmonic factorization:
   ell_ren(z, a(z)) = log(|z - a(z)|^2 / |a'(z)|) = 2 log|gamma| + 2 log|z - a^+| + 2 log|z - a^-|
   and harmonicity Delta_z ell_ren(z, a(z)) = 0.
2. Exponential convergence ell_ren(z, a^k(z)) - k * ell(a) -> C(z, a) (Lemma 4(1)).
3. Exact algebraic recovery of a Mobius map F(z) = (p z + q)/(r z + s) from two
   matched pairs via the rational identity (5).
4. Nonsingular 2x2 boundary Jacobian of (W_M(z; Delta_1), W_M(z; Delta_2)) on the
   truncated Schottky Poincare series.
"""

import math
import numpy as np


def schottky_gen(c1, c2, r):
    """Loxodromic Mobius map in SL_2(C) pairing circle (c1, r) to (c2, r)."""
    # Send c1 -> infinity via 1/(z - c1), scale by r^2, shift to c2:
    # a(z) = c2 + r^2 / (z - c1) = (c2 z + (r^2 - c1 c2)) / (z - c1)
    # Determinant = -c2 c1 - (r^2 - c1 c2) = -r^2, so divide by i * r -> det = 1.
    mat = np.array([[c2, r * r - c1 * c2], [1.0, -c1]], dtype=complex) / (1j * r)
    assert abs(np.linalg.det(mat) - 1.0) < 1e-13
    return mat


def mobius_apply(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


def mobius_deriv(M, z):
    return 1.0 / ((M[1, 0] * z + M[1, 1]) ** 2)


def fixed_points(M):
    """Return (a+, a-) attracting and repelling fixed points of loxodromic M in SL_2(C)."""
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    # c z^2 + (d - a) z - b = 0
    disc = np.sqrt((d - a) ** 2 + 4.0 * b * c)
    z1 = ((a - d) + disc) / (2.0 * c)
    z2 = ((a - d) - disc) / (2.0 * c)
    # Attracting fixed point has |M'(z)| < 1
    if abs(mobius_deriv(M, z1)) < abs(mobius_deriv(M, z2)):
        return z1, z2
    return z2, z1


def translation_length(M):
    # tr(M) = 2 cosh((ell + i theta)/2) -> eigenvalues lam, 1/lam with ell = 2 log|lam|
    tr = M[0, 0] + M[1, 1]
    disc = np.sqrt(tr * tr - 4.0)
    lam = 0.5 * (tr + disc)
    return 2.0 * abs(math.log(abs(lam)))


def ell_ren(M, z):
    return math.log((abs(z - mobius_apply(M, z)) ** 2) / abs(mobius_deriv(M, z)))


def generate_schottky_words(g1, g2, max_len=5):
    gens = [(0, g1), (1, np.linalg.inv(g1)), (2, g2), (3, np.linalg.inv(g2))]
    inv_idx = {0: 1, 1: 0, 2: 3, 3: 2}
    words = []
    frontier = [(idx, mat) for idx, mat in gens]
    words.extend(mat for _, mat in frontier)
    for _ in range(1, max_len):
        nxt = []
        for last_idx, mat in frontier:
            for idx, g in gens:
                if idx == inv_idx[last_idx]:
                    continue
                nxt.append((idx, mat @ g))
        words.extend(mat for _, mat in nxt)
        frontier = nxt
    return words


def main():
    # Classical genus-2 Schottky group (4 disjoint circles of radius 0.35)
    g1 = schottky_gen(-1.5 + 0.1j, 1.5 - 0.1j, 0.35)
    g2 = schottky_gen(0.1 - 1.6j, -0.1 + 1.6j, 0.35)
    z0 = 0.37 + 0.41j  # generic point in fundamental domain Omega(Gamma)

    print("=== Part 1: Exact harmonic factorization & Laplacian check ===")
    test_words = [g1, g2, g1 @ g2, g1 @ np.linalg.inv(g2) @ g1]
    max_fact_err = 0.0
    max_lap_err = 0.0
    h = 1e-4
    for idx, M in enumerate(test_words):
        ap, am = fixed_points(M)
        val_direct = ell_ren(M, z0)
        val_factor = 2.0 * math.log(abs(M[1, 0])) + 2.0 * math.log(abs(z0 - ap)) + 2.0 * math.log(abs(z0 - am))
        err = abs(val_direct - val_factor)
        max_fact_err = max(max_fact_err, err)
        # 5-point discrete Laplacian in (x, y)
        lap = (
            ell_ren(M, z0 + h)
            + ell_ren(M, z0 - h)
            + ell_ren(M, z0 + 1j * h)
            + ell_ren(M, z0 - 1j * h)
            - 4.0 * val_direct
        ) / (h * h)
        max_lap_err = max(max_lap_err, abs(lap))
        print(f"word {idx}: ell_ren = {val_direct:10.6f}, factor_err = {err:.3e}, |Delta ell_ren| = {abs(lap):.3e}")
    assert max_fact_err < 1e-13
    assert max_lap_err < 1e-6

    print("\n=== Part 2: Exponential convergence ell_ren(z, a^k z) - k ell(a) ===")
    a = g1 @ g2
    ell_a = translation_length(a)
    Mk = np.eye(2, dtype=complex)
    offsets = []
    for k in range(1, 9):
        Mk = Mk @ a
        off = ell_ren(Mk, z0) - k * ell_a
        offsets.append(off)
        print(f"k={k}: ell_ren - k*ell(a) = {off:14.10f}")
    inc = abs(offsets[-1] - offsets[-2])
    print(f"Final increment |C_8 - C_7| = {inc:.3e}")
    assert inc < 1e-10

    print("\n=== Part 3: Algebraic Mobius recovery from 2 matched pairs ===")
    # Conjugate Gamma by a nontrivial Mobius map F in SL_2(C)
    F_true = np.array([[1.1 + 0.2j, -0.3 + 0.4j], [0.25 - 0.15j, 0.95 - 0.1j]], dtype=complex)
    F_true /= np.sqrt(np.linalg.det(F_true))
    F_inv = np.linalg.inv(F_true)

    a0, a1, a2 = g1, g2, g1 @ g2
    b0, b1, b2 = F_true @ a0 @ F_inv, F_true @ a1 @ F_inv, F_true @ a2 @ F_inv

    def quad_poly(M):
        ap, am = fixed_points(M)
        return ap + am, ap * am

    s_b0, p_b0 = quad_poly(b0)
    s_b1, p_b1 = quad_poly(b1)
    s_b2, p_b2 = quad_poly(b2)

    # At z0, read off the complex constants C_1, C_2 from (5) and solve for F(z) at a fresh z_test
    def ratio_val(M, M0, z):
        ap, am = fixed_points(M)
        ap0, am0 = fixed_points(M0)
        return ((z - ap) * (z - am)) / ((z - ap0) * (z - am0))

    w0 = mobius_apply(F_true, z0)
    C1 = ratio_val(b1, b0, w0) / ratio_val(a1, a0, z0)
    C2 = ratio_val(b2, b0, w0) / ratio_val(a2, a0, z0)

    z_test = -0.22 + 0.53j
    lam1 = C1 * ratio_val(a1, a0, z_test)
    lam2 = C2 * ratio_val(a2, a0, z_test)
    # Eliminate F^2 from (1 - lam_i) F^2 - (s_bi - lam_i s_b0) F + (p_bi - lam_i p_b0) = 0
    A1, B1, D1 = 1.0 - lam1, -(s_b1 - lam1 * s_b0), p_b1 - lam1 * p_b0
    A2, B2, D2 = 1.0 - lam2, -(s_b2 - lam2 * s_b0), p_b2 - lam2 * p_b0
    w_rec = -(A2 * D1 - A1 * D2) / (A2 * B1 - A1 * B2)
    w_true = mobius_apply(F_true, z_test)
    rec_err = abs(w_rec - w_true)
    print(f"Mobius recovery at z_test={z_test}: |F_rec - F_true| = {rec_err:.3e}")
    assert rec_err < 1e-13

    print("\n=== Part 4: Boundary Jacobian of W_M(z; Delta) at 2 scaling dimensions ===")
    words = generate_schottky_words(g1, g2, max_len=5)

    def W_trunc(z, Delta):
        return sum(math.exp(-Delta * ell_ren(M, z)) for M in words)

    D1, D2 = 1.5, 2.5
    eps = 1e-6
    J = np.zeros((2, 2))
    for i, D in enumerate((D1, D2)):
        J[i, 0] = (math.log(W_trunc(z0 + eps, D)) - math.log(W_trunc(z0 - eps, D))) / (2 * eps)
        J[i, 1] = (math.log(W_trunc(z0 + 1j * eps, D)) - math.log(W_trunc(z0 - 1j * eps, D))) / (2 * eps)
    svals = np.linalg.svd(J, compute_uv=False)
    print(f"Words summed: {len(words)}, Delta = ({D1}, {D2})")
    print(f"W(z0; D1) = {W_trunc(z0, D1):.8f}, W(z0; D2) = {W_trunc(z0, D2):.8f}")
    print(f"Log-Jacobian singular values: {svals[0]:.6e}, {svals[1]:.6e}, cond = {svals[0]/svals[1]:.3f}")
    assert svals[1] > 1e-4
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
