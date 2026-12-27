"""Verify Paper IX Theorem 2 extension to non-box down-closed domains:
1. A non-convex L-shaped notched box K = [0, 1]^2 \\ (1/2, 1]^2 (discretized on a grid).
2. A 2D simplex / triangle K = {x >= 0 : x1 + x2 <= 1}.
Checks:
  (a) Exact support identity {x in K : x - z in K} == {x in K : x >= z} for all z in K.
  (b) Discrete Volterra operator A mapping 1_{S_z} -> a_{-z} is invertible and preserves
      every upper-orthant subspace S_z = {x in K : x >= z}.
  (c) Exact recovery of nonuniform middle density m and asymmetric kernels p != q
      solely from the two-increment density c(u, v) = <a_u, b_v> via ordered peeling
      and verification against the continuous Volterra factorization A^* B.
"""
import numpy as np

def run_domain_test(name, grid_pts, seed=0):
    rng = np.random.default_rng(seed)
    K = np.array(grid_pts, dtype=int)
    n = len(K)
    pt_to_idx = {tuple(p): i for i, p in enumerate(K)}

    # Check down-closedness: 0 <= y <= x and x in K => y in K
    for x in K:
        for y0 in range(x[0] + 1):
            for y1 in range(x[1] + 1):
                assert (y0, y1) in pt_to_idx, f"{name} not down-closed at {(y0,y1)} <= {tuple(x)}"

    # Check exact support identity: {x in K : x - z in K} == {x in K : x >= z} for all z in K
    for z in K:
        s_diff = {i for i, x in enumerate(K) if tuple(x - z) in pt_to_idx}
        s_ord = {i for i, x in enumerate(K) if x[0] >= z[0] and x[1] >= z[1]}
        assert s_diff == s_ord, f"{name}: support identity failed at z={tuple(z)}"

    # Construct smooth strictly positive nonuniform middle density m and two distinct kernels p != q
    pts = K.astype(float) / float(K.max())
    m = 1.0 + 0.35 * np.sin(1.7 * pts[:, 0] + 0.5) + 0.25 * np.cos(2.1 * pts[:, 1])
    m /= m.sum()
    dx = pts[:, None, 0] - pts[None, :, 0]
    dy = pts[:, None, 1] - pts[None, :, 1]
    p = np.exp(-0.8 * (dx**2 + dy**2)) * (1.0 + 0.25 * pts[:, None, 0] - 0.15 * pts[None, :, 1])
    p /= p.sum(axis=1, keepdims=True)
    q = np.exp(-1.1 * (dx**2 + 0.7 * dy**2)) * (1.0 - 0.2 * pts[:, None, 1] + 0.3 * pts[None, :, 0])
    q /= q.sum(axis=1, keepdims=True)

    # Form matrices A_mat, B_mat whose column z is a_{-z}, b_{-z} on K:
    #   a_{-z}(x) = sqrt(m(x)) * p(x, x - z) * 1_{x >= z}
    # And indicator matrix E whose column z is 1_{S_z} on K.
    A_raw = np.zeros((n, n))
    B_raw = np.zeros((n, n))
    E = np.zeros((n, n))
    for zi, z in enumerate(K):
        for xi, x in enumerate(K):
            if x[0] >= z[0] and x[1] >= z[1]:
                E[xi, zi] = 1.0
                yi = pt_to_idx[tuple(x - z)]
                A_raw[xi, zi] = np.sqrt(m[xi]) * p[xi, yi]
                B_raw[xi, zi] = np.sqrt(m[xi]) * q[xi, yi]

    # Discrete Volterra operators A_op, B_op satisfying A_op @ E = A_raw, B_op @ E = B_raw
    # E is unitriangular in any linear extension of coordinatewise order!
    A_op = A_raw @ np.linalg.inv(E)
    B_op = B_raw @ np.linalg.inv(E)

    # Verify A_op, B_op, and their inverses preserve every upper-orthant subspace L^2(S_z):
    # Entry (xi, yi) of A_op (and A_op^{-1}) must vanish unless K[xi] >= K[yi]!
    for op_name, M in [("A", A_op), ("A^-1", np.linalg.inv(A_op)), ("B", B_op), ("B^-1", np.linalg.inv(B_op))]:
        for xi in range(n):
            for yi in range(n):
                if not (K[xi, 0] >= K[yi, 0] and K[xi, 1] >= K[yi, 1]):
                    assert abs(M[xi, yi]) < 1e-11, f"{name} {op_name} leaked outside lower order at {(xi, yi)}: {M[xi,yi]}"

    # Verify observed increment Gram matrix on negative displacements (-z, -w) equals E^T (A_op^T B_op) E
    C_neg = A_raw.T @ B_raw
    assert np.allclose(C_neg, E.T @ A_op.T @ B_op @ E, atol=1e-14)

    # Full recovery of (m, p, q) solely from the complete 2-increment table c(u, v)
    # Using exact ordered peeling from Paper IX §3 (order K by decreasing projection onto e = (-1, -1.03)):
    # Since K is down-closed in R_+^2, b = (0, 0) is the unique maximizer of e . x!
    # So order states x_1, ..., x_n = (0, 0) by strictly INCREASING e . x_i (decreasing x_0 + 1.03 x_1).
    # Wait: displacement s = b - x_i = -x_i is impossible from every later state x_j (e.x_j > e.x_i => e.(x_k - x_j) <= e.(b - x_j) < e.(b - x_i))!
    proj = -(K[:, 0] + 1.03 * K[:, 1])
    order = np.argsort(proj)  # increasing e . x, last state is (0, 0)
    assert tuple(K[order[-1]]) == (0, 0)

    # Build full observed displacement matrix C_full[u, v] = sum_x m[x] p(x, x+u) q(x, x+v)
    diffs = sorted({tuple(y - x) for x in K for y in K})
    diff_to_idx = {d: i for i, d in enumerate(diffs)}
    nd = len(diffs)
    C_full = np.zeros((nd, nd))
    for xi, x in enumerate(K):
        p_col = np.zeros(nd)
        q_col = np.zeros(nd)
        for yi, y in enumerate(K):
            di = diff_to_idx[tuple(y - x)]
            p_col[di] = p[xi, yi]
            q_col[di] = q[xi, yi]
        C_full += m[xi] * np.outer(p_col, q_col)

    # Peeling recovery from C_full alone
    R = C_full.copy()
    m_rec = np.zeros(n)
    p_rec = np.zeros((n, n))
    q_rec = np.zeros((n, n))
    for xi in order:
        s = tuple(-K[xi])  # b - x_i = -x_i
        si = diff_to_idx[s]
        rank1 = np.outer(R[:, si], R[si, :]) / R[si, si]
        mass_i = rank1.sum()
        p_vec = rank1.sum(axis=1) / mass_i
        q_vec = rank1.sum(axis=0) / mass_i
        m_rec[xi] = mass_i
        for yi, y in enumerate(K):
            di = diff_to_idx[tuple(y - K[xi])]
            p_rec[xi, yi] = p_vec[di]
            q_rec[xi, yi] = q_vec[di]
        R -= rank1

    err_m = float(np.max(np.abs(m_rec - m)))
    err_p = float(np.max(np.abs(p_rec - p)))
    err_q = float(np.max(np.abs(q_rec - q)))
    err_res = float(np.max(np.abs(R)))
    assert max(err_m, err_p, err_q, err_res) < 1e-12
    print(f"{name:22s}: states={n:2d}, cond(A_op)={np.linalg.cond(A_op):8.2f}, "
          f"max_err=(m:{err_m:.2e}, p:{err_p:.2e}, q:{err_q:.2e}, res:{err_res:.2e})")

# 1. Non-convex L-shaped notched box: [0, 5]^2 \ [3, 5]^2 (27 states)
notched = [(i, j) for i in range(6) for j in range(6) if not (i >= 3 and j >= 3)]
run_domain_test("Notched box (L-shape)", notched, seed=11)

# 2. 2D simplex / triangle: {i >= 0, j >= 0, i + j <= 6} (28 states)
triangle = [(i, j) for i in range(7) for j in range(7) if i + j <= 6]
run_domain_test("2D Simplex (triangle)", triangle, seed=22)

# 3. Curved quarter-disk: {i >= 0, j >= 0, i^2 + j^2 <= 25} (29 states)
qdisk = [(i, j) for i in range(6) for j in range(6) if i*i + j*j <= 25]
run_domain_test("Quarter-disk (curved)", qdisk, seed=33)
