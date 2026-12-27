"""Exact rational verifier for recursive multichannel phase-minimization in IV.H.

Verifies checks/multichannel.json in pure exact rational arithmetic (fractions.Fraction):
  1. Exponential Taylor bounds e^x in [lo, hi] via degree-25 remainder.
  2. Piecewise-linear interpolation error of w_r(v) = exp(d_r v) K_r(v).
  3. Exact rational upper bound on c(v_i) = -(1/pi) int_0^pi min_{X in R} f_i(X, theta) dtheta:
     - For L2 (even-only channels, A6=0): exact closed-form min over all X in R!
     - For L1, L3: exact outward-derivative tail check for |X| >= M + exact integer grid
       on [0, M] x [0, pi] with rigorous B_XX and B_{theta,theta} interpolation bounds.
  4. By convexity of c(v) on each affine cell [v_{i-1}, v_i], the trapezoidal sum
     upper-bounds int_0^{nh} c(v) dv with ZERO v-interpolation error.
  5. Verifies gain - pole - disk - err > 0 for every certificate in recursion order,
     confirming each round's input depths are certified by earlier rounds (or IV.H §13).
"""
import json
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path

MU_CH = {1: Q(1, 3), 2: Q(3, 5), 3: Q(1)}


def exp_bound(x):
    """Exact rational enclosure [lo, hi] for exp(x) with x >= 0."""
    assert x >= 0
    lo_tot, hi_tot = Q(1), Q(1)
    while x > 3:
        lo_3 = sum(Q(3)**i / factorial(i) for i in range(25))
        hi_3 = lo_3 + 2 * Q(3)**25 / factorial(25)
        lo_tot *= lo_3
        hi_tot *= hi_3
        x -= 3
    lo = sum(x**i / factorial(i) for i in range(25))
    hi = lo + 2 * x**25 / factorial(25)
    return lo_tot * lo, hi_tot * hi


# Exact Machin pi and degree-30 cosine table (same as checks/verify-reverse.py)
def _atan(q):
    return sum(Q((-1)**k, (2 * k + 1) * q**(2 * k + 1)) for k in range(22))


PI_MACHIN = 16 * _atan(5) - 4 * _atan(239)
PI_APPROX = Q("3.14159265358979323846")
assert abs(PI_MACHIN - Q("3.14159265358979323846264338328")) < Q(1, 10**26)
assert abs(PI_MACHIN - PI_APPROX) < Q(1, 10**19)
assert Q(22, 7)**32 / factorial(32) < Q(1, 10**18)

N_THETA = 512
D_COS = 10**10


def _build_cos_table(N):
    tbl = []
    for i in range(N + 1):
        t = PI_APPROX * i / N
        val = sum((-t * t)**j / factorial(2 * j) for j in range(16))
        tbl.append(int(D_COS * val))
    return tbl


COS_TBL = _build_cos_table(N_THETA)


def cos_int(idx):
    idx %= 2 * N_THETA
    return COS_TBL[min(idx, 2 * N_THETA - idx)]


def exact_node_c_even_quartic(w_list, channels, A2, A4):
    """Exact rational upper bound on c(v_i) when all channels have j=2 and A6=0.
    f(X, theta) = A4 X^4 + (A2 + c2(theta)) X^2 - (A2 + 2 A4 + c2(theta))
    Minimized over u = X^2 >= 0: min = -(A2 + 2 A4 + c2) - max(0, -(A2 + c2))^2 / (4 A4).
    Note: for any fixed X^2 = u >= 0, f is linear in c2(theta); minimizing over u gives
    a concave function of c2(theta), and we bound its theta-integral via trapezoidal rule
    plus exact second-derivative bound B_{theta,theta} on a compact |X| <= M where M^2 >= max(-(A2+c2)/(2 A4)).
    """
    assert A4 > 0
    W2 = sum(abs(w) for w in w_list)
    # Exact M^2 bound for the global minimizer u* = max(0, -(A2 + c2)/(2 A4)) <= max(0, (W2 - A2)/(2 A4))
    u_max = max(Q(0), (W2 - A2) / (2 * A4))
    # On |X|^2 <= u_max, |X^2 - 1| <= max(1, u_max - 1)
    x2_max = max(Q(1), abs(u_max - 1))
    B_tt = sum(abs(w) * (k * k) * x2_max for w, (j, k) in zip(w_list, channels))
    # Evaluate exact min at each theta_s = s*pi/N_THETA using integer cos table (error <= 1/D_COS per cos)
    # Since cos_int(k*s)/D_COS differs from cos(k*theta_s) by at most 2/D_COS (including pi truncation),
    # |c2_exact - c2_approx| <= 2 * W2 / D_COS, changing f by at most 2 * W2 * x2_max / D_COS.
    total = Q(0)
    for s in range(N_THETA + 1):
        c2 = sum(w * Q(cos_int(k * s), D_COS) for w, (j, k) in zip(w_list, channels))
        b = A2 + c2
        min_f = -(A2 + 2 * A4 + c2)
        if b < 0:
            min_f -= (b * b) / (4 * A4)
        total += min_f * (1 if s in (0, N_THETA) else 2)
    c_trap = -total / (2 * N_THETA)
    err_tt = B_tt * (Q(22, 7) / N_THETA)**2 / 8
    err_cos = 2 * W2 * x2_max / D_COS
    return c_trap + err_tt + err_cos


def exact_node_c_general(w_list, channels, A2, A4, A6, M, N_X=1800):
    """Exact rational upper bound on c(v_i) for general channels (j in {1,2,3}) with A6 > 0."""
    if A6 == 0 and A4 == 0 and A2 == 0 and all(w == 0 for w in w_list):
        return Q(0)
    assert A6 > 0
    W1 = sum(abs(w) for w, (j, k) in zip(w_list, channels) if j == 1)
    W2 = sum(abs(w) for w, (j, k) in zip(w_list, channels) if j == 2)
    W3 = sum(abs(w) for w, (j, k) in zip(w_list, channels) if j == 3)

    # 1. Exact tail check for |X| >= M: outward derivative >= poly(|X|) >= 0 on [M, inf)
    poly = [-(W1 + 2 * W3), 2 * A2 - 2 * W2, -3 * W3, 4 * A4, Q(0), 6 * A6]
    for deg_t in range(6):
        coeff_t = sum(comb(d, deg_t) * v * M**(d - deg_t) for d, v in enumerate(poly) if d >= deg_t)
        assert coeff_t >= 0, f"Tail check failed at deg {deg_t}: {float(coeff_t)}"

    # 2. Second derivative bounds on |X| <= M
    B_xx = 2 * abs(A2) + 12 * abs(A4) * M**2 + 30 * abs(A6) * M**4 + 2 * W2 + 6 * W3 * M
    max_Xj = {1: M, 2: max(Q(1), M**2 - 1), 3: max(M**3 - 2 * M, 2 * M)}
    B_tt = sum(abs(w) * (k * k) * max_Xj[j] for w, (j, k) in zip(w_list, channels))

    # 3. Fast exact integer evaluation on u = m * M / N_X (m = 0..N_X) and s = 0..N_THETA
    # Scale w_r and A_{2k} by S_W = 10^8 -> exact integers!
    S_W = 10**8
    w_int = [int(w * S_W) for w in w_list]
    assert all(Q(wi, S_W) == w for wi, w in zip(w_int, w_list))
    a2i, a4i, a6i = int(A2 * S_W), int(A4 * S_W), int(A6 * S_W)
    assert Q(a2i, S_W) == A2 and Q(a4i, S_W) == A4 and Q(a6i, S_W) == A6

    # M is integer (e.g. 3); grid u = m * M / N_X with denominator Q_X = N_X
    assert M.denominator == 1
    Mi = M.numerator
    # Precompute integer arrays scaled by N_X^6 for even part, and N_X^3 for X1, X2, X3
    NX = N_X
    NX2 = NX * NX
    NX3 = NX2 * NX
    NX4 = NX2 * NX2
    NX6 = NX3 * NX3
    even_arr = []
    x1_arr = []
    x2_arr = []
    x3_arr = []
    for m in range(NX + 1):
        u = m * Mi  # actual X = u / NX
        u2 = u * u
        u3 = u2 * u
        u4 = u2 * u2
        u6 = u3 * u3
        # E(u/NX) * S_W * NX^6 * D_COS
        ev = (a2i * (u2 - NX2) * NX4 + a4i * (u4 - 2 * NX4) * NX2 + a6i * (u6 - 5 * NX6)) * D_COS
        even_arr.append(ev)
        x1_arr.append(u * NX2)               # X1 * NX^3
        x2_arr.append((u2 - NX2) * NX)       # X2 * NX^3
        x3_arr.append(u3 - 2 * u * NX2)      # X3 * NX^3

    # Precompute channel groups
    ch1 = [(wi, k) for wi, (j, k) in zip(w_int, channels) if j == 1]
    ch2 = [(wi, k) for wi, (j, k) in zip(w_int, channels) if j == 2]
    ch3 = [(wi, k) for wi, (j, k) in zip(w_int, channels) if j == 3]

    total_int = 0
    for s in range(N_THETA + 1):
        c1 = sum(wi * cos_int(k * s) for wi, k in ch1) * NX3  # coeff of (X1*NX^3) -> scale S_W*D_COS*NX^6
        c2 = sum(wi * cos_int(k * s) for wi, k in ch2) * NX3
        c3 = sum(wi * cos_int(k * s) for wi, k in ch3) * NX3
        # Minimize over m = 0..NX: ev[m] + c2*x2[m] - |c1*x1[m] + c3*x3[m]|
        v_min = even_arr[0] + c2 * x2_arr[0] - abs(c1 * x1_arr[0] + c3 * x3_arr[0])
        for m in range(1, NX + 1):
            val = even_arr[m] + c2 * x2_arr[m] - abs(c1 * x1_arr[m] + c3 * x3_arr[m])
            if val < v_min:
                v_min = val
        total_int += v_min * (1 if s in (0, N_THETA) else 2)

    c_trap = -Q(total_int, 2 * N_THETA * S_W * D_COS * NX6)
    delta_X = M / NX
    err_xx = B_xx * delta_X**2 / 8
    err_tt = B_tt * (Q(22, 7) / N_THETA)**2 / 8
    err_cos = 2 * sum(abs(w) * max_Xj[j] for w, (j, k) in zip(w_list, channels)) / D_COS
    return c_trap + err_xx + err_tt + err_cos


def verify_certificate(cert, proven_depths):
    name = cert["name"]
    target_j = cert["target"]
    channels = [tuple(c) for c in cert["channels"]]
    assert channels[0] == (target_j, 1)
    d_map = {int(k): Q(v) for k, v in cert["d"].items()}
    # Check recursion validity: every auxiliary channel j != target_j must already be proven!
    for j, k in channels:
        if j != target_j:
            assert d_map[j] <= proven_depths[j], f"{name}: unproven auxiliary depth d_{j}={d_map[j]} > {proven_depths[j]}"

    h = Q(cert["h"])
    M = Q(cert["M"])
    factors = cert["factors"]
    A_rows = cert["A"]
    m = len(channels)
    n = len(factors[0])
    assert len(factors) == m and len(A_rows) == n

    # Exact autocorrelations K_r[0..n]
    K_all = []
    for r in range(m):
        g = [Q(v, 10**8) for v in factors[r]]
        K = [sum((g[t] * g[t + i] for t in range(n - i)), Q(0)) for i in range(n + 1)]
        K_all.append(K)

    # Exact gain at Z = d_map[target_j]
    gain = sum(h * K_all[0][i] / (1 if i else 2) for i in range(n))
    disk = sum(MU_CH[j] * K_all[r][0] for r, (j, k) in enumerate(channels))

    # Choose exact nodal weights w_r[i] as 10^-8-rounded midpoints of K_r[i]*exp(d_r*i*h)
    err = Q(0)
    w_nodes = [[Q(0)] * m for _ in range(n)]
    for r, (j, k) in enumerate(channels):
        dr = d_map[j]
        K = K_all[r]
        for i in range(n + 1):
            lo, hi = exp_bound(dr * h * i)
            if i < n:
                mid = K[i] * (lo + hi) / 2
                wi = Q(round(mid * 10**8), 10**8)
                w_nodes[i][r] = wi
            else:
                wi = Q(0)
            err += h * max(abs(K[i] * lo - wi), abs(K[i] * hi - wi)) / (1 if i else 2)
            if i > 0:
                err += h**3 / 12 * hi * (dr**2 * max(abs(K[i]), abs(K[i - 1])) + 2 * dr * abs(K[i] - K[i - 1]) / h)

    # Evaluate exact rational upper bound on pole = int_0^{nh} c(v) dv using convexity on each cell
    is_even_quartic = all(j == 2 for j, k in channels) and all(row[2] == 0 for row in A_rows)
    pole = Q(0)
    for i in range(n):
        A2, A4, A6 = [Q(v, 10**8) for v in A_rows[i]]
        if is_even_quartic:
            ci = exact_node_c_even_quartic(w_nodes[i], channels, A2, A4)
        else:
            ci = exact_node_c_general(w_nodes[i], channels, A2, A4, A6, M)
        pole += h * ci / (1 if i else 2)

    margin = gain - pole - disk - err
    print(f"{name:10s} L_{target_j} > {float(d_map[target_j]):.4f}: "
          f"gain={float(gain):.6f} pole={float(pole):.6f} disk={float(disk):.6f} "
          f"err={float(err):.6f} margin={float(margin):+.6f}")
    assert margin > 0, f"{name} FAILED with margin {float(margin)}"
    proven_depths[target_j] = max(proven_depths[target_j], d_map[target_j])
    return margin


if __name__ == "__main__":
    # Starting proven depths from IV.H Section 13 (verify-tilted.py & verify-reverse.py)
    proven = {1: Q(".193"), 2: Q(".083"), 3: Q(".0438")}
    certs = json.loads(Path(__file__).with_name("multichannel.json").read_text())
    for cert in certs:
        verify_certificate(cert, proven)
    print("FINAL CERTIFIED DEPTHS:", {k: str(v) for k, v in proven.items()})
    # Upgraded L2 reverse companion rectangles using certified d_2 = .087 and caps from verify-reverse.py
    def moment(i):
        return sum(b * Q(2**(i + k + 1), i + k + 1) for k, b in [(0, 1), (2, Q(-5, 4)), (3, Q(5, 8)), (5, Q(-1, 32))])
    def integral(r):
        return sum(r**i * moment(i) / factorial(i) for i in range(25)) + 2 * abs(r)**25 * moment(25) / factorial(25)
    def box(mu, B, X, Y, a, m, b):
        R = max(Q(a, X + a)**(m - 2) * Q(a * a, X * (X + a)), Q(a * a, Y * Y + a * a)**((m - 2) // 2) * Q(a, Y))
        J = max(Q(1, X) + Q(b, X * X), Q(1, b) + Q(1, Y) + Q(b, Y * Y))
        c = Q(".708")
        return m * c / a + (mu + c / a) * R + B * (mu + c / b) * J
    for z, R, cap, coeff, bdata in [
        (".090", "4.4", ".644", ".410368", (25, 33, 18, 4, 28)),
        (".10", "4.2", ".644", ".410368", (66, 86, 48, 6, 78)),
        (".13", "3.85", ".595", ".844335", (135, 176, 105, 8, 160)),
    ]:
        d, zq, Rq, capq, cq = proven[2], Q(z), Q(R), Q(cap), Q(coeff)
        t = (zq - d) * Rq
        gain = sum((-t)**i * moment(i) / factorial(i) for i in range(26))
        sig = (Rq * (gain - capq * integral(d * Rq)) - Q(".6")) / cq
        u = 2 * d * Rq
        assert u <= 13
        up = sum(u**i / factorial(i) for i in range(25)) + 2 * u**25 / factorial(25)
        B = d + up * (2 / Rq + 2 * d + 2 * Rq * d * d)
        bnd = box(Q(".6"), B, *bdata)
        print(f"reverse L2 z={z} box={bdata[:2]} sig={float(sig):.5f} bnd={float(bnd):.5f} slack={float(sig-bnd):+.5f}")
        assert sig > bnd
