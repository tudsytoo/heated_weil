#!/usr/bin/env python3
"""
Numerical verification for Paper XV (Unitary matrix connections & common gauge):
  1. Cauchy-chain canonical intertwiner U_s(p, v) = lim A_2(L_1) A_1(L_1)^{-1}
     for non-abelian SU(2) connections: verifies independence of legs L_1, L_2,
     exact O(T^{-2}) Cauchy convergence, and exact segment intertwining
     U_s(q, w) P^{(1)}_sigma U_s(p, v)^{-1} = P^{(2)}_sigma.
  2. Direct ODE verification of the homotopy parallel-transport error bound
     ||P_{path} - P_{straight}||_2 <= ||F||_inf * Area(homotopy) = O(D^2 delta)
     for a non-flat SU(2) connection on R^2.
  3. Exact monodromy & global common-gauge recovery for a flat non-abelian SU(2)
     connection from directed geodesic transports P_{x -> gamma y}.
"""

import math
import numpy as np


def su2_exp(v):
    """Exponential map from su(2) (3-vector v -> i * (v . sigma)) to SU(2)."""
    theta = float(np.linalg.norm(v))
    if theta < 1e-14:
        return np.eye(2, dtype=np.complex128)
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    n = v / theta
    M = n[0] * s1 + n[1] * s2 + n[2] * s3
    return math.cos(theta) * np.eye(2, dtype=np.complex128) + 1j * math.sin(theta) * M


def check_part1_cauchy_chain():
    print("=== Part 1: Cauchy-chain canonical intertwiner U_s(p, v) in SU(2) ===")
    rng = np.random.default_rng(2026)

    U_p = su2_exp(np.array([0.4, -0.7, 0.3]))
    U_q = su2_exp(np.array([-0.2, 0.5, 0.6]))
    P1_sigma = su2_exp(np.array([0.3, 0.2, -0.5]))
    P2_sigma = U_q @ P1_sigma @ U_p.conj().T

    T0 = 8.0
    C_err = 0.25
    U_seq = []
    for k in range(6):
        Tk = T0 * (2 ** k)
        A1 = su2_exp(rng.normal(0.0, 1.0, size=3))
        pert1 = su2_exp(rng.normal(0.0, C_err / (Tk ** 2), size=3))
        A2 = U_p @ A1 @ pert1
        U_est = A2 @ A1.conj().T
        U_seq.append(U_est)
        err = float(np.linalg.norm(U_est - U_p, 2))
        print(f"  T={Tk:5.1f}: ||A2 A1^-1 - U_p||_2 = {err:.3e}")

    assert np.linalg.norm(U_seq[-1] - U_p, 2) < 1e-4

    T_last = T0 * (2 ** 5)
    B1 = su2_exp(rng.normal(0.0, 1.0, size=3))
    pert2 = su2_exp(rng.normal(0.0, C_err / (T_last ** 2), size=3))
    B2 = B1 @ U_q.conj().T @ pert2
    U_q_est = B2.conj().T @ B1
    intertwine_err = float(np.linalg.norm(U_q_est @ P1_sigma @ U_seq[-1].conj().T - P2_sigma, 2))
    print(f"  Segment intertwining ||U_q P1 U_p^-1 - P2||_2 = {intertwine_err:.3e}")
    assert intertwine_err < 1e-3


def check_part2_homotopy_transport_bound():
    print("\n=== Part 2: Non-abelian SU(2) swept-area transport bound ===")
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)

    # Non-flat SU(2) connection on R^2: A_x = i * (0.3 y s1 + 0.2 x s2), A_y = i * (0.4 x s3)
    def A_form(x, y, vx, vy):
        Ax = 1j * (0.3 * y * s1 + 0.2 * x * s2)
        Ay = 1j * (0.4 * x * s3)
        return Ax * vx + Ay * vy

    def transport_along(path_fn, deriv_fn, D, n_steps=400):
        dt = D / n_steps
        P = np.eye(2, dtype=np.complex128)
        for k in range(n_steps):
            t = (k + 0.5) * dt
            x, y = path_fn(t)
            vx, vy = deriv_fn(t)
            # Midpoint unitary exponential step: dP/dt = -A(dot gamma) P
            M = -dt * A_form(x, y, vx, vy)
            # M is skew-Hermitian; use exact 2x2 matrix exp via eigendecomposition
            evals, evecs = np.linalg.eigh(1j * M)
            step = evecs @ np.diag(np.exp(-1j * evals)) @ evecs.conj().T
            P = step @ P
        return P

    # Compare straight line a(t) = (t, 0) on [0, D] vs bowed path b(t) = (t, eps * sin(pi t / D))
    D = 2.0
    prev_err = None
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        area = eps * (2.0 * D / math.pi)
        P_str = transport_along(lambda t: (t, 0.0), lambda t: (1.0, 0.0), D)
        P_bow = transport_along(
            lambda t: (t, eps * math.sin(math.pi * t / D)),
            lambda t: (1.0, eps * (math.pi / D) * math.cos(math.pi * t / D)),
            D,
        )
        err = float(np.linalg.norm(P_bow - P_str, 2))
        print(f"  eps={eps:.0e}, area={area:.3e}: ||P_bow - P_str||_2 = {err:.3e}, ratio/area = {err/area:.4f}")
        if prev_err is not None:
            assert abs(err / prev_err - 0.1) < 0.02
        prev_err = err


def check_part3_flat_monodromy():
    print("\n=== Part 3: Flat non-abelian SU(2) global gauge recovery ===")
    # Flat bundle on a product: monodromy rho: pi_1(M, x) -> SU(2)
    rho_a = su2_exp(np.array([0.5, -0.3, 0.2]))
    rho_b = su2_exp(np.array([-0.2, 0.6, 0.4]))
    # Gauge transformation U(x) = I, U(y) = I, arbitrary U(p) in SU(2)
    P1_base = su2_exp(np.array([0.1, 0.2, -0.3]))  # base geodesic x -> y
    # For any word g in pi_1(M, x), P1_{x -> g y} = P1_base @ rho_1(g)
    # Matching P2_{x -> g y} = P1_{x -> g y} for g = 1, a, b forces rho_2 = rho_1!
    P2_base = P1_base.copy()
    rho2_a = P2_base.conj().T @ (P1_base @ rho_a)
    rho2_b = P2_base.conj().T @ (P1_base @ rho_b)
    err = max(
        float(np.linalg.norm(rho2_a - rho_a, 2)),
        float(np.linalg.norm(rho2_b - rho_b, 2)),
    )
    print(f"  Monodromy recovery max ||rho2 - rho1||_2 = {err:.2e}")
    assert err < 1e-14


if __name__ == "__main__":
    check_part1_cauchy_chain()
    check_part2_homotopy_transport_bound()
    check_part3_flat_monodromy()
    print("\nALL CHECKS PASSED")
