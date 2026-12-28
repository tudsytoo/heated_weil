"""Numerical verification for Paper XIII: One-point Schrodinger & magnetic rigidity.

Checks:
1. Exact Hadamard transport equations for U_0 and U_1 of H_{A,V} on H^2 in
   geodesic polar coordinates (r, theta), plus exact cancellation of the
   geometric/magnetic term in U_1^{A,V1} - U_1^{A,V2}.
2. Hyperbolic shadowing and a^k-averaging (Lemma 8) on the upper half-plane H^2:
   - O(1) error for potential integrals int_{eta_k} V ds - k int_{bar a} V ds,
   - exponential O(e^{-c k}) convergence of magnetic integrals
     int_{eta_k} A - k int_{bar a} A -> beta_A(x, a),
   - exponential convergence of consecutive holonomy ratios to exp(-i alpha)
     and of the one-point cosine recurrence c_{k+1} + c_{k-1} - 2 cos(alpha) c_k -> 0.
"""

import math
import numpy as np
from scipy import integrate


# ---------------------------------------------------------------------------
# Part 1: Hadamard transport equations on H^2 in geodesic polar coordinates
# Metric: ds^2 = dr^2 + sinh^2(r) dtheta^2, volume density Theta(r) = sinh(r)/r.
# ---------------------------------------------------------------------------

def theta_density(r):
    return np.sinh(r) / r if abs(r) > 1e-12 else 1.0


def A_r(r, th):
    # Smooth 1-form in normal coords (X, Y) = (r cos th, r sin th):
    # A = (0.3 + 0.4 Y) dX + (-0.2 + 0.5 X) dY, with dA = 0.1 dX ^ dY != 0.
    return (0.3 * np.cos(th) - 0.2 * np.sin(th)) + 0.9 * r * np.sin(th) * np.cos(th)


def A_th(r, th):
    x, y = r * np.cos(th), r * np.sin(th)
    p = 0.3 + 0.4 * y
    q = -0.2 + 0.5 * x
    return r * (-p * np.sin(th) + q * np.cos(th))


def V1(r, th):
    x, y = r * np.cos(th), r * np.sin(th)
    return 0.7 * np.cos(x) + 0.35 * np.sin(y) + 0.2 * x * y


def V2(r, th):
    x, y = r * np.cos(th), r * np.sin(th)
    return -0.2 + 0.5 * np.exp(-0.4 * (x * x + y * y)) + 0.3 * (x * x - y * y)


def U0(r, th):
    # Exact antiderivative of A_r(t, th) on [0, r]
    val = r * (0.3 * np.cos(th) - 0.2 * np.sin(th)) + 0.45 * r * r * np.sin(th) * np.cos(th)
    return (theta_density(r) ** -0.5) * np.exp(-1j * val)


def H_AV_apply(f, r, th, V_func):
    """Apply H_{A,V} = (d+iA)^*(d+iA) + V in geodesic polar coordinates on H^2."""
    hr = min(1e-3, 0.1 * r)
    ht = 1e-2
    sh = np.sinh(r)
    coth = np.cosh(r) / sh

    # 4th-order central differences (avoids cancellation in f_thth / sinh^2(r) near r=0)
    f0 = f(r, th)
    fr = (-f(r + 2 * hr, th) + 8 * f(r + hr, th) - 8 * f(r - hr, th) + f(r - 2 * hr, th)) / (12.0 * hr)
    frr = (-f(r + 2 * hr, th) + 16 * f(r + hr, th) - 30 * f0 + 16 * f(r - hr, th) - f(r - 2 * hr, th)) / (
        12.0 * hr * hr
    )
    fth = (-f(r, th + 2 * ht) + 8 * f(r, th + ht) - 8 * f(r, th - ht) + f(r, th - 2 * ht)) / (12.0 * ht)
    fthth = (-f(r, th + 2 * ht) + 16 * f(r, th + ht) - 30 * f0 + 16 * f(r, th - ht) - f(r, th - 2 * ht)) / (
        12.0 * ht * ht
    )

    # Delta_g f = -f_rr - coth(r) f_r - (1/sinh^2 r) f_thth
    lap = -frr - coth * fr - fthth / (sh * sh)

    ar = A_r(r, th)
    ath = A_th(r, th)
    # <A, df> = A_r f_r + (A_th / sinh^2 r) f_th
    a_dot_df = ar * fr + (ath / (sh * sh)) * fth
    # |A|^2 = A_r^2 + A_th^2 / sinh^2 r
    a_sq = ar * ar + (ath * ath) / (sh * sh)
    # delta_g A = -div A = -(1/sinh r) d_r(sinh(r) A_r) - (1/sinh^2 r) d_th(A_th)
    def sh_ar(rr):
        return np.sinh(rr) * A_r(rr, th)

    d_sh_ar = (-sh_ar(r + 2 * hr) + 8 * sh_ar(r + hr) - 8 * sh_ar(r - hr) + sh_ar(r - 2 * hr)) / (12.0 * hr)
    d_ath = (-A_th(r, th + 2 * ht) + 8 * A_th(r, th + ht) - 8 * A_th(r, th - ht) + A_th(r, th - 2 * ht)) / (12.0 * ht)
    delta_a = -d_sh_ar / sh - d_ath / (sh * sh)

    return lap - 2j * a_dot_df + (a_sq + 1j * delta_a + V_func(r, th)) * f0


_GL_NODES, _GL_WEIGHTS = np.polynomial.legendre.leggauss(32)


def U1(r, th, V_func):
    # 32-point Gauss-Legendre on [0, r] avoids t=0 while keeping full smoothness
    ts = 0.5 * r * (_GL_NODES + 1.0)
    ws = 0.5 * r * _GL_WEIGHTS
    total = 0.0 + 0.0j
    for t, w in zip(ts, ws):
        total += w * (H_AV_apply(U0, t, th, V_func) / U0(t, th))
    return U0(r, th) * (-0.25 / r) * total


def check_hadamard_transport():
    r0, th0 = 1.4, 0.73
    h = 1e-5

    # Check j=0 transport equation:
    # d_r U_0 + (0.5 * Theta'/Theta + i A_r) U_0 = 0
    u0_c = U0(r0, th0)
    du0_dr = (U0(r0 + h, th0) - U0(r0 - h, th0)) / (2.0 * h)
    th_log_deriv = (np.cosh(r0) / np.sinh(r0)) - 1.0 / r0
    res0 = du0_dr + (0.5 * th_log_deriv + 1j * A_r(r0, th0)) * u0_c

    # Check j=1 transport equation for V1:
    # 4r (d_r U_1 + (1/r + 0.5 Theta'/Theta + i A_r) U_1) + H_{A,V1} U_0 = 0
    h1 = 1e-4
    u1_c = U1(r0, th0, V1)
    du1_dr = (U1(r0 + h1, th0, V1) - U1(r0 - h1, th0, V1)) / (2.0 * h1)
    lhs1 = 4.0 * r0 * (du1_dr + (1.0 / r0 + 0.5 * th_log_deriv + 1j * A_r(r0, th0)) * u1_c)
    rhs1 = -H_AV_apply(U0, r0, th0, V1)
    res1 = lhs1 - rhs1

    # Check exact cancellation in U_1^{A,V1} - U_1^{A,V2}
    u1_v2 = U1(r0, th0, V2)
    vdiff_int, _ = integrate.quad(lambda t: V1(t, th0) - V2(t, th0), 0.0, r0, epsabs=1e-13, epsrel=1e-13)
    expected_diff = -u0_c * vdiff_int / (4.0 * r0)
    diff_err = abs((u1_c - u1_v2) - expected_diff)

    print("=== Part 1: Hadamard transport equations on H^2 ===")
    print(f"Test point: (r, theta) = ({r0}, {th0})")
    print(f"|j=0 transport residual|        = {abs(res0):.3e}")
    print(f"|j=1 transport residual|        = {abs(res1):.3e}")
    print(f"|U1(V1)-U1(V2) formula error|   = {diff_err:.3e}")
    assert abs(res0) < 1e-8, f"j=0 residual too large: {abs(res0)}"
    assert abs(res1) < 1e-5, f"j=1 residual too large: {abs(res1)}"
    assert diff_err < 1e-8, f"U1 diff formula error too large: {diff_err}"


# ---------------------------------------------------------------------------
# Part 2: Hyperbolic shadowing & a^k-averaging on upper half-plane H^2
# Isometry a(z) = exp(ell) * z, axis L_a = i R_+.
# In polar coordinates (rho, phi) on H^2 with z = rho * exp(i phi), phi in (0, pi):
#   a(rho, phi) = (exp(ell) * rho, phi)
#   axis is phi = pi/2, arc-length parameter along axis is t = log(rho)
#   hyperbolic distance to axis is d(z, L_a) = arsinh(|cot(phi)|).
# Any smooth function of (log(rho) mod ell, phi) is a-invariant!
# ---------------------------------------------------------------------------

ELL = 1.3


def V_hyp(x, y):
    rho = np.hypot(x, y)
    s = np.log(rho)
    u = x / y  # cot(phi), vanishes on axis x=0
    return (
        0.8
        + 0.6 * np.cos(2.0 * math.pi * s / ELL)
        + 0.35 * np.sin(2.0 * math.pi * s / ELL) * np.tanh(u)
        + 0.25 * (u / (1.0 + u * u))
    )


def A_hyp(x, y):
    """Smooth a-invariant 1-form A = A_x dx + A_y dy on H^2 with dA != 0.

    Scale invariance under z -> lambda z requires A_x(lambda z) = A_x(z)/lambda
    and A_y(lambda z) = A_y(z)/lambda.
    """
    rho = np.hypot(x, y)
    s = np.log(rho)
    u = x / y
    # Choose A = f(s, u) d(log rho) + g(s, u) d(phi)
    # where d(log rho) = (x dx + y dy)/rho^2, d(phi) = (-y dx + x dy)/rho^2.
    f = 0.55 + 0.3 * np.cos(2.0 * math.pi * s / ELL) + 0.4 * np.tanh(u)
    g = 0.25 * np.sin(2.0 * math.pi * s / ELL) + 0.3 / (1.0 + u * u)
    inv_rho2 = 1.0 / (rho * rho)
    ax = (f * x - g * y) * inv_rho2
    ay = (f * y + g * x) * inv_rho2
    return ax, ay


def geodesic_integrals(z1, z2):
    """Compute (length, int V ds, int A) along exact H^2 geodesic from z1 to z2."""
    x1, y1 = z1.real, z1.imag
    x2, y2 = z2.real, z2.imag
    # Semicircle center c on real axis: (x1 - c)^2 + y1^2 = (x2 - c)^2 + y2^2
    c = ((x2 * x2 + y2 * y2) - (x1 * x1 + y1 * y1)) / (2.0 * (x2 - x1))
    R = math.hypot(x1 - c, y1)
    th1 = math.atan2(y1, x1 - c)
    th2 = math.atan2(y2, x2 - c)

    # Exact hyperbolic arc length along semicircle z(th) = c + R e^{i th}:
    # ds = |dz|/y = dth / sin(th), so length = |log(tan(th2/2) / tan(th1/2))|
    length = abs(math.log(math.tan(th2 / 2.0) / math.tan(th1 / 2.0)))

    # Integrate in th from th1 to th2 (orienting sign of ds = |dth|/sin(th))
    sgn = 1.0 if th2 > th1 else -1.0

    def v_integrand(th):
        x = c + R * math.cos(th)
        y = R * math.sin(th)
        return V_hyp(x, y) / math.sin(th)

    def a_integrand(th):
        x = c + R * math.cos(th)
        y = R * math.sin(th)
        ax, ay = A_hyp(x, y)
        dx_dth = -R * math.sin(th)
        dy_dth = R * math.cos(th)
        return ax * dx_dth + ay * dy_dth

    v_val, _ = integrate.quad(v_integrand, th1, th2, epsabs=1e-12, epsrel=1e-12, limit=200)
    v_val *= sgn
    a_val, _ = integrate.quad(a_integrand, th1, th2, epsabs=1e-10, epsrel=1e-10, limit=200)
    return length, v_val, a_val


def check_shadowing_averaging():
    # Exact axis integrals over one period s in [0, ELL], x=0, y=exp(s), ds = dy/y = ds
    v_axis, _ = integrate.quad(lambda s: V_hyp(0.0, math.exp(s)), 0.0, ELL, epsabs=1e-13, epsrel=1e-13)
    a_axis, _ = integrate.quad(
        lambda s: A_hyp(0.0, math.exp(s))[1] * math.exp(s), 0.0, ELL, epsabs=1e-13, epsrel=1e-13
    )

    # Off-axis basepoint x0 = exp(i * phi0)
    phi0 = 0.85
    x0 = complex(math.cos(phi0), math.sin(phi0))
    D = math.asinh(abs(1.0 / math.tan(phi0)))

    print("\n=== Part 2: Hyperbolic shadowing & a^k-averaging on H^2 ===")
    print(f"ell = {ELL:.3f}, D = d(x0, L_a) = {D:.6f}")
    print(f"Exact axis integrals: int_a V ds = {v_axis:.10f}, alpha = int_a A = {a_axis:.10f}")
    print(
        f"{'k':>2} {'r_k - k*ell':>12} {'(int V)/k - V_a':>16} "
        f"{'int V - k*V_a':>14} {'int A - k*alpha':>16} {'|ratio - e^-ia|':>16}"
    )

    a_offsets = []
    v_offsets = []
    holonomies = []
    cosines = []

    for k in range(1, 15):
        xk = math.exp(k * ELL) * x0
        rk, vk, ak = geodesic_integrals(x0, xk)
        v_off = vk - k * v_axis
        a_off = ak - k * a_axis
        v_offsets.append(v_off)
        a_offsets.append(a_off)
        hol = np.exp(-1j * ak)
        holonomies.append(hol)
        cosines.append(math.cos(ak))

        if k == 1:
            ratio_err_str = "       ---      "
        else:
            ratio_err = abs(holonomies[-1] / holonomies[-2] - np.exp(-1j * a_axis))
            ratio_err_str = f"{ratio_err:16.3e}"

        print(
            f"{k:2d} {rk - k * ELL:12.8f} {vk / k - v_axis:16.10f} "
            f"{v_off:14.8f} {a_off:16.10f} {ratio_err_str}"
        )

    # Check bounded O(1) potential offset and exponential magnetic convergence
    assert max(abs(v) for v in v_offsets) < 5.0, "Potential offset not O(1)"
    assert abs(v_offsets[-1] - v_offsets[-2]) < 1e-7, "Potential offset did not stabilize"
    mag_conv = abs(a_offsets[-1] - a_offsets[-2])
    hol_err = abs(holonomies[-1] / holonomies[-2] - np.exp(-1j * a_axis))
    # One-point cosine 3-term recurrence c_{k+1} + c_{k-1} - 2 cos(alpha) c_k -> 0
    cos_rec = abs(cosines[-1] + cosines[-3] - 2.0 * math.cos(a_axis) * cosines[-2])

    print(f"\nFinal magnetic offset increment |beta_14 - beta_13| = {mag_conv:.3e}")
    print(f"Final holonomy ratio error      |H_14/H_13 - e^-ia| = {hol_err:.3e}")
    print(f"One-point cosine recurrence     |c_14+c_12-2cos c_13| = {cos_rec:.3e}")

    assert mag_conv < 1e-7, f"Magnetic offset convergence too slow: {mag_conv}"
    assert hol_err < 1e-7, f"Holonomy ratio error too large: {hol_err}"
    assert cos_rec < 1e-6, f"Cosine recurrence error too large: {cos_rec}"
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    check_hadamard_transport()
    check_shadowing_averaging()
