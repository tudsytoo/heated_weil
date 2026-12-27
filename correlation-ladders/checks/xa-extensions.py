"""Verify X.A extensions (exact rational + full superoperator checks):
1. p=3 commuting signs:
   - Exact transport inequality and exact DNN frustrated-triangle bound (Tr(W A) <= 15/4).
   - Kaplan's exact inductive copositivity verifier over all 2^n - 1 faces.
   - Exact rational separation CP_8^ds < DNN_8^ds on 4 commuting signs {Z1, Z2, Z3, Z1Z2Z3}
     (T_rat scoring 40/9 vs classical ceiling 13/3 certified over all 255 faces; exact gap +1/9).
   - Exact single-qubit pentagon separation CP_8^ds < CPSD_8^ds on the full 3-bit algebra
     (all 7 Walsh signs): Tr(H5 G5) = 2 - sqrt(5) < 0 vs exact copositivity of H5 over all 31 faces.
   - Exact Schoenberg lower bound for all commuting DFT-diagonal dephasing generators on M_5.
2. p=2 two-lag gap (A = B^2, B = [[.86, .18], [.18, .38]]):
   - Exact rational half-lag PSD dual (best noise tolerance: tr(C2-A^2) >= 0.0520488, eps < 0.01041).
   - Exact rational quarter-lag Hausdorff [0,1] PSD dual (tightest point bound: tr(C2-A^2) >= 0.06287548,
     33.9x original 0.0018536 bound), with exact Fraction cancellation of C_1, C_2, C_3, C_5, C_6, C_7
     and exact I_2 coefficient of C_8, verified via exact Sylvester minors on all 4 dual blocks.
   - Explicit 16-state continuous-time reversible Markov chain upper bound (tr(C2-A^2) <= 0.10111).
3. Q1 universal Hilbert-Schmidt L^2(tau) local-rate locality bound on a 3-qubit chain:
   - |tau(Z_u e^{tL}(Z_v))| <= (e^{tA})_{uv} with A_{wx} = R_{wx} + 2||H_{wx}||_inf, A_{ww} = 0
     (universal constant c = 1 for all d >= 2), verified against NN swap, non-Clifford NN jump + heavy
     single-site noise, combined coherent Hamiltonian + dissipative NN jump, and global 1-3 swap.
"""
from fractions import Fraction
from itertools import product
import math
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

# ==============================================================================
# Helpers: exact rational determinant, linear solve, Sylvester PD, Kaplan copositivity
# ==============================================================================
def exact_det(mat):
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, n):
            factor = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= factor * A[i][c]
    return det

def exact_solve(mat, rhs):
    n = len(mat)
    A = [[Fraction(mat[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return None
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
        pv = A[i][i]
        for c in range(i, n + 1):
            A[i][c] /= pv
        for r in range(n):
            if r != i and A[r][i] != 0:
                factor = A[r][i]
                for c in range(i, n + 1):
                    A[r][c] -= factor * A[i][c]
    return [A[i][n] for i in range(n)]

def assert_exact_pd(mat, name):
    n = len(mat)
    for i in range(n):
        for j in range(n):
            assert mat[i][j] == mat[j][i], f"{name} not symmetric at ({i},{j})"
    minors = [exact_det([row[:k] for row in mat[:k]]) for k in range(1, n + 1)]
    assert all(m > 0 for m in minors), f"{name} not PD: minors={minors}"
    return minors

def assert_exact_psd(mat, name):
    n = len(mat)
    for i in range(n):
        for j in range(n):
            assert mat[i][j] == mat[j][i], f"{name} not symmetric at ({i},{j})"
    for mask in range(1, 1 << n):
        idx = [i for i in range(n) if (mask >> i) & 1]
        sub = [[mat[i][j] for j in idx] for i in idx]
        assert exact_det(sub) >= 0, f"{name} negative principal minor at {idx}"

def assert_exact_copositive(Q, name):
    """Exact finite copositivity test (minimality argument on faces of Delta_n):
    A symmetric n x n matrix Q is copositive iff for every nonempty S subset {0..n-1},
    Q_ii >= 0 when |S|=1, and when |S|>=2 and det(Q_SS) != 0 the unique solution
    y = Q_SS^{-1} 1_S does NOT satisfy y_i < 0 for all i in S.
    (If Q fails copositivity on a minimal-cardinality face S with Q_SS q* = lam 1, lam < 0,
    any null vector w of Q_SS satisfies 1^T w = 0 and lets us move to a smaller face.)
    """
    n = len(Q)
    for i in range(n):
        for j in range(n):
            assert Q[i][j] == Q[j][i], f"{name} not symmetric"
    for mask in range(1, 1 << n):
        S = [i for i in range(n) if (mask >> i) & 1]
        if len(S) == 1:
            assert Q[S[0]][S[0]] >= 0, f"{name} fails diagonal at {S}"
        else:
            Qss = [[Q[i][j] for j in S] for i in S]
            if exact_det(Qss) != 0:
                y = exact_solve(Qss, [Fraction(1)] * len(S))
                assert not all(v < 0 for v in y), f"{name} NOT copositive on S={S}, y={y}"

def sym2_f(M):
    return [[(M[i][j] + M[j][i]) / 2 for j in range(2)] for i in range(2)]

# ==============================================================================
# 1. p=3 commuting uniform signs: obstructions, exact CP < CPSD < DNN separations
# ==============================================================================
Z3 = [list(v) for v in product((-1, 1), repeat=3)]

# 1a. Exact transport inequality: A_22 + A_33 + 2*A_23 + |A_12 + A_13| <= 2
for x in Z3:
    ax = Fraction(1 + x[1] * x[2]) + Fraction(x[0] * (x[1] + x[2]), 2)
    assert ax >= 0
    for y in Z3:
        ay = Fraction(1 + y[1] * y[2]) + Fraction(y[0] * (y[1] + y[2]), 2)
        xWy = (Fraction((x[1] + x[2]) * (y[1] + y[2]))
               + Fraction(x[0] * (y[1] + y[2]) + (x[1] + x[2]) * y[0], 2))
        assert ax + ay >= xWy
avg_2alpha = Fraction(2 * sum(
    Fraction(1 + x[1] * x[2]) + Fraction(x[0] * (x[1] + x[2]), 2) for x in Z3
), 8)
assert avg_2alpha == Fraction(2)

A_ex = np.array([[0.2, 0.2, 0.2], [0.2, 0.5, 0.4], [0.2, 0.4, 0.5]])
ev_ex = np.linalg.eigvalsh(A_ex)
assert ev_ex[0] > 0.09 and ev_ex[-1] <= 1.0 + 1e-12
assert A_ex[1, 1] + A_ex[2, 2] + 2 * A_ex[1, 2] + abs(A_ex[0, 1] + A_ex[0, 2]) > 2.19
print(f"p=3 transport bound verified (2E[alpha]={avg_2alpha}); A_ex value = 2.2 > 2, eigs = {np.round(ev_ex, 4).tolist()}")

# 1b. Exact DNN frustrated-triangle inequality: Tr(W A) <= 15/4
u = (1, -1, -1)
W_fr = [[1, 1, 1], [1, 1, -1], [1, -1, 1]]
S3_flags = [1 if sum(x[k] * u[k] for k in range(3)) == 3
            else (-1 if sum(x[k] * u[k] for k in range(3)) == -3 else 0)
            for x in Z3]
alpha_fr = [Fraction(0) if f != 0 else Fraction(5, 8) for f in S3_flags]
assert sum(alpha_fr) == Fraction(15, 4)
for i, x in enumerate(Z3):
    for j, y in enumerate(Z3):
        xWy = sum(x[r] * W_fr[r][c] * y[c] for r in range(3) for c in range(3))
        N_ij = (alpha_fr[i] + alpha_fr[j]) / 2 - Fraction(xWy, 8) - Fraction(3 * S3_flags[i] * S3_flags[j], 8)
        assert N_ij >= 0

A_cp = np.zeros((3, 3))
for i, x in enumerate(Z3):
    if S3_flags[i] == 0:
        v = np.array(x, dtype=float)
        A_cp += (1.0 / 8.0) * np.outer(v, v)
assert np.allclose(A_cp, [[0.75, 0.25, 0.25], [0.25, 0.75, -0.25], [0.25, -0.25, 0.75]])
assert abs(np.trace(np.array(W_fr) @ A_cp) - 3.75) < 1e-12

P_star = np.eye(8)
s3_idx = [i for i, f in enumerate(S3_flags) if f != 0]
P_star[s3_idx[0], s3_idx[0]] = P_star[s3_idx[1], s3_idx[1]] = 0.0
P_star[s3_idx[0], s3_idx[1]] = P_star[s3_idx[1], s3_idx[0]] = 1.0
T_ds_frust = (1.0 / 3.0) * np.eye(8) + (2.0 / 3.0) * P_star
V3 = np.array(Z3, dtype=float) / np.sqrt(8.0)
A_frust = V3.T @ T_ds_frust @ V3
assert np.allclose(A_frust, [[2/3, 1/3, 1/3], [1/3, 2/3, -1/3], [1/3, -1/3, 2/3]])
assert np.all(T_ds_frust >= 0) and np.allclose(T_ds_frust, T_ds_frust.T) and np.allclose(T_ds_frust.sum(1), 1.0)
assert np.linalg.eigvalsh(A_frust).min() > -1e-12
assert abs(np.trace(np.array(W_fr) @ A_frust) - 4.0) < 1e-12
print(f"p=3 DNN frustrated-triangle bound verified: max_DNN = 15/4 = 3.75 (attained by CP A_cp), "
      f"while DS_sym A_frust gives 4.0 (min eig T_ds = {np.linalg.eigvalsh(T_ds_frust).min():.4f})")

# 1c. Exact rational separation CP_8^ds < DNN_8^ds on 4 commuting signs {Z1, Z2, Z3, Z1Z2Z3}
a_r, b_r, c_r = Fraction(5, 16), Fraction(1, 8), Fraction(1, 18)
S_rat = [
    [1 - 2*a_r, Fraction(0), a_r, a_r],
    [Fraction(0), 1 - 2*b_r, b_r, b_r],
    [a_r, b_r, 1 - a_r - b_r, Fraction(0)],
    [a_r, b_r, Fraction(0), 1 - a_r - b_r],
]
D_rat = [
    [1 - 2*a_r, Fraction(0), -a_r, a_r],
    [Fraction(0), c_r, -b_r, -b_r],
    [-a_r, -b_r, 1 - a_r - b_r, Fraction(0)],
    [a_r, -b_r, Fraction(0), 1 - a_r - b_r],
]
for i in range(4):
    assert sum(S_rat[i]) == Fraction(1)
    for j in range(4):
        assert S_rat[i][j] - abs(D_rat[i][j]) >= 0
assert_exact_psd(S_rat, "S_rat")
assert_exact_psd(D_rat, "D_rat")
# Check full 8x8 T_rat is symmetric doubly stochastic nonnegative PSD
T_rat_np = 0.5 * np.block([
    [np.array([[float(S_rat[i][j] + D_rat[i][j]) for j in range(4)] for i in range(4)]),
     np.array([[float(S_rat[i][j] - D_rat[i][j]) for j in range(4)] for i in range(4)])],
    [np.array([[float(S_rat[i][j] - D_rat[i][j]) for j in range(4)] for i in range(4)]),
     np.array([[float(S_rat[i][j] + D_rat[i][j]) for j in range(4)] for i in range(4)])],
])
assert T_rat_np.min() >= 0 and np.allclose(T_rat_np.sum(1), 1.0) and np.linalg.eigvalsh(T_rat_np).min() > -1e-12

B_sym1 = [
    [Fraction(1),  Fraction(0),  Fraction(-2), Fraction(2)],
    [Fraction(0),  Fraction(-1), Fraction(-1), Fraction(-1)],
    [Fraction(-2), Fraction(-1), Fraction(1),  Fraction(0)],
    [Fraction(2),  Fraction(-1), Fraction(0),  Fraction(1)],
]
alpha4_rat = [Fraction(68, 9), Fraction(0), Fraction(44, 9), Fraction(44, 9)]
Q8_cert = [[Fraction(0)] * 8 for _ in range(8)]
for i in range(4):
    for j in range(4):
        a0 = (alpha4_rat[i] + alpha4_rat[j]) / 2
        b4 = 4 * B_sym1[i][j]
        Q8_cert[i][j] = Q8_cert[i + 4][j + 4] = a0 - b4
        Q8_cert[i][j + 4] = Q8_cert[i + 4][j] = a0 + b4
assert_exact_copositive(Q8_cert, "Q8_B_sym1_alpha4")
val_rat = sum(B_sym1[i][j] * D_rat[i][j] for i in range(4) for j in range(4))
cp_ceil = sum(alpha4_rat) / 4
assert val_rat == Fraction(40, 9) and cp_ceil == Fraction(13, 3)
print(f"p=3 4-sign {chr(123)}Z1,Z2,Z3,Z1Z2Z3{chr(125)} EXACT CP_8^ds < DNN_8^ds verified (255 faces + 30 PSD minors): "
      f"Tr(B_sym1 D_rat) = {val_rat} vs CP <= {cp_ceil} (gap = +{val_rat - cp_ceil})")

# 1d. Exact single-qubit pentagon separation CP_8^ds < CPSD_8^ds on full 3-bit algebra (7 Walsh signs)
H5 = [[Fraction(1 if i == j else (-1 if (i - j) % 5 in (1, 4) else 1)) for j in range(5)] for i in range(5)]
assert_exact_copositive(H5, "Horn_5")
# Realize T_pent = G_5 (+) I_3 explicitly via single-qubit POVM M_k = (1/5)(I + cos(2pi k/5) X + sin(2pi k/5) Z)
I2_c = np.eye(2, dtype=complex)
X_c = np.array([[0, 1], [1, 0]], dtype=complex)
Z_c = np.array([[1, 0], [0, -1]], dtype=complex)
Ms_pent = [0.2 * (I2_c + np.cos(2*np.pi*k/5) * X_c + np.sin(2*np.pi*k/5) * Z_c) for k in range(5)]
assert np.allclose(sum(Ms_pent), I2_c)
assert all(np.linalg.eigvalsh(M).min() > -1e-12 for M in Ms_pent)
G5 = np.array([[5.0 * np.real(np.trace(Ms_pent[j] @ Ms_pent[k])) / 2.0 for k in range(5)] for j in range(5)])
G5_direct = np.array([[0.2 * (1.0 + np.cos(2*np.pi*(j-k)/5)) for k in range(5)] for j in range(5)])
assert np.allclose(G5, G5_direct) and np.allclose(G5.sum(1), 1.0)
H5_np = np.array([[float(H5[i][j]) for j in range(5)] for i in range(5)])
horn_val = float(np.sum(H5_np * G5))
assert abs(horn_val - (2.0 - math.sqrt(5.0))) < 1e-12
# Exact 256-bin upper bound for sum x_i - 2.618 sum y_i, on five-cycle.
# y_i >= x_i^(1+1/r) x_(i+1)^(1+r) by weighted Young. Use the smaller
# x in the first factor, r = 1,2,4,...,64. Directed rounding is downward.
def horn_bound():
    n,scale=256,2**24
    lower=np.zeros((n,n),dtype=np.int64)
    for i in range(n):
        root=i*scale//n
        for r in (1,2,4,8,16,32,64):
            for j in range(i,n):
                a=(root*i*j**(1+r))//(n**(2+r))
                if a>lower[i,j]:
                    lower[i,j]=lower[j,i]=a
            root=math.isqrt(root*scale)
    # Every entry is in units of 1/(1000*scale). Even 5 terms fit int64.
    C=(np.arange(1,n+1,dtype=np.int64)[:,None]*(scale//n)*1000-2618*lower)
    def square(M):
        Z=np.full_like(M,-10**15)
        for j in range(n):
            np.maximum(Z,M[:,j,None]+M[j,:],out=Z)
        return Z
    upper=Fraction(int((square(square(C))+C.T).max()),1000*scale)
    assert upper<=Fraction(515,256)
    assert 22361**2>5*10000**2 and 2236**2<5*1000**2
    assert 1-Fraction(2*12361,50000)*upper > Fraction(1,200)
    return upper
print('DFT dephasing cycle maximum upper bound',horn_bound(),'Horn trace > 1/200')
print(f'Pentagon Horn trace {horn_val:.6f}')

# ==============================================================================
# 2. p=2 two-lag gap: exact half-lag AND quarter-lag Hausdorff duals + 16-state CTMC
# ==============================================================================
B_f = [[Fraction(86, 100), Fraction(18, 100)],
       [Fraction(18, 100), Fraction(38, 100)]]
A_f = [[sum(B_f[i][k] * B_f[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
A2_f = [[sum(A_f[i][k] * A_f[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
E1_f = [[Fraction(1), Fraction(1, 2)], [Fraction(1, 2), Fraction(0)]]
I2_f = [[Fraction(1 if i == j else 0) for j in range(2)] for i in range(2)]
B_np = np.array([[0.86, 0.18], [0.18, 0.38]])
A_np = B_np @ B_np
E1_np = np.array([[1.0, 0.5], [0.5, 0.0]])

# 2a. Half-lag PSD dual (best certified operator-norm noise allowance eps < 0.01041)
def unpack_half_np(x):
    Y00 = np.array([[x[0], x[1]], [x[1], x[2]]])
    Y01 = np.array([[x[3], x[4]], [x[4], x[5]]])
    Y02 = x[6:10].reshape(2, 2)
    Y11 = np.array([[x[10], x[11]], [x[11], x[12]]])
    Y12 = np.array([[x[13], x[14]], [x[14], x[15]]])
    Z01 = x[16:20].reshape(2, 2)
    lam = x[20]
    Z11 = -2.0 * Y12
    Z00 = lam * E1_np - 2.0 * Y01
    Y0 = np.block([[Y00, Y01, Y02], [Y01.T, Y11, Y12], [Y02.T, Y12.T, np.eye(2)]])
    Y1 = np.block([[Z00, Z01], [Z01.T, Z11]])
    return Y0, Y1, lam

xh = np.zeros(21)
xh[0] = xh[2] = xh[10] = xh[12] = 2.0; xh[13] = xh[15] = -1.0; xh[20] = 2.0
for mu in [1e2, 1e4, 1e6, 1e8]:
    def objh(x):
        Y0, Y1, lam = unpack_half_np(x)
        Y00 = Y0[:2, :2]; Y02 = Y0[:2, 4:]; Y11 = Y0[2:4, 2:4]; Z01 = Y1[:2, 2:]
        Lc = -(Y11 + Y02 + Y02.T + Z01 + Z01.T)
        cc = -(np.trace(Y00) + lam)
        gap = cc + np.trace(Lc @ A_np) - np.trace(A_np @ A_np)
        pen = (np.sum(np.minimum(np.linalg.eigvalsh(Y0) - 2e-4, 0.0)**2)
               + np.sum(np.minimum(np.linalg.eigvalsh(Y1) - 2e-4, 0.0)**2)
               + min(lam, 0.0)**2)
        return -gap + mu * pen
    xh = minimize(objh, xh, method='BFGS', options={'maxiter': 2000}).x

xr = [Fraction(int(round(v * 10000)), 10000) for v in xh]
Y00_f = [[xr[0], xr[1]], [xr[1], xr[2]]]
Y01_f = [[xr[3], xr[4]], [xr[4], xr[5]]]
Y02_f = [[xr[6], xr[7]], [xr[8], xr[9]]]
Y11_f = [[xr[10], xr[11]], [xr[11], xr[12]]]
Y12_f = [[xr[13], xr[14]], [xr[14], xr[15]]]
Z01_f = [[xr[16], xr[17]], [xr[18], xr[19]]]
lam_f = xr[20]
Z11_f = [[-2 * Y12_f[i][j] for j in range(2)] for i in range(2)]
Z00_f = [[lam_f * E1_f[i][j] - 2 * Y01_f[i][j] for j in range(2)] for i in range(2)]
Y0_f = [[Fraction(0)] * 6 for _ in range(6)]
Y1_f = [[Fraction(0)] * 4 for _ in range(4)]
for i in range(2):
    for j in range(2):
        Y0_f[i][j] = Y00_f[i][j]
        Y0_f[i][2 + j] = Y0_f[2 + j][i] = Y01_f[i][j]
        Y0_f[i][4 + j] = Y0_f[4 + j][i] = Y02_f[i][j]
        Y0_f[2 + i][2 + j] = Y11_f[i][j]
        Y0_f[2 + i][4 + j] = Y0_f[4 + j][2 + i] = Y12_f[i][j]
        Y0_f[4 + i][4 + j] = I2_f[i][j]
        Y1_f[i][j] = Z00_f[i][j]
        Y1_f[i][2 + j] = Y1_f[2 + j][i] = Z01_f[i][j]
        Y1_f[2 + i][2 + j] = Z11_f[i][j]
assert lam_f > 0
assert_exact_pd(Y0_f, "Y0_half_exact")
assert_exact_pd(Y1_f, "Y1_half_exact")
Lh_f = [[-(Y11_f[i][j] + Y02_f[i][j] + Y02_f[j][i] + Z01_f[i][j] + Z01_f[j][i]) for j in range(2)] for i in range(2)]
ch_f = -(Y00_f[0][0] + Y00_f[1][1] + lam_f)
gaph_f = ch_f + sum(Lh_f[i][j] * A_f[i][j] for i in range(2) for j in range(2)) - (A2_f[0][0] + A2_f[1][1])
trLh = Lh_f[0][0] + Lh_f[1][1]
detLh = Lh_f[0][0] * Lh_f[1][1] - Lh_f[0][1] * Lh_f[1][0]
assert detLh < 0 and (trLh * trLh - 4 * detLh) < Fraction(9)
eps_half = gaph_f / Fraction(5)
assert gaph_f > Fraction(52, 1000) and eps_half > Fraction(1, 100)
print(f"p=2 EXACT half-lag dual (all Sylvester minors > 0):")
print(f"  tr(C2 - A^2) >= {float(gaph_f):.8f} (exact {gaph_f}, {float(gaph_f)/0.001853638:.1f}x old), ||L||_1 < 3 => eps < {float(eps_half):.6f}")

# 2b. Quarter-lag (m_sub=4) Hausdorff [0,1] PSD dual (tightest point bound at C1=A)
# Exact rational parameters (den = 20000), lam3 > 0 at t = 3/4, lam2 = 0.
Q_DEN = 20000
Q_INTS = [
    1002, -895, -1630, 1609, 1558, 1060, -1157, -1214, 950, 650, -2186, -289,
    -144, 757, 861, 17114, 5532, -8912, -4175, -6080, -4891, 10461, -1924, -3999,
    -4751, -6726, 13087, 4952, -5991, -1967, 9488, -2356, -3814, 13716, 6435, 15763,
    219, -239, -649, 661, -501, -610, 1000, 63, 266, 720, -753, 496,
    671, -1061, -9, 3351, -3814, -210, 5086, -3303, 141, 4978, 2179, -5713,
    2235, -2072, 8082, -2621, -6464, -3198, 10827, -2880, -3137, 9143, 1275, 10648,
    1743, -1651, -3144, 1491, 2140, 2924, -1686, -64, 1884, 1009, -2906, -277,
    -1749, 1898, 122, 21439, 6875, -13861, -8231, -3336, -4170, 11066, -4435, -2920,
    -3830, -6551, 16928, 7149, -5906, -128, 13605, -3079, -5372, 12870, 476, 24192,
    192, -207, 233, -57, 110, 227, -295, -276, 678, 8, -528, 291,
    -173, -1006, 355, 785, -186, -8737, -5524, 63, -7433, -4308, 10013, -2534,
    4547, 17058, 3852, 12545, -1033, -11301, -4082, -4699, -11756, -6945, 59663,
]
qp = [Fraction(v, Q_DEN) for v in Q_INTS]
tri8 = list(zip(*np.triu_indices(8)))
Yq = []
idx_q = 0
for _ in range(3):
    M = [[Fraction(0)] * 8 for _ in range(8)]
    for r_i, c_i in tri8:
        M[r_i][c_i] = M[c_i][r_i] = qp[idx_q]
        idx_q += 1
    Yq.append(M)
Y1q, Y2q, Y3q = Yq

def get_sym2_f(i): return [[qp[i], qp[i+1]], [qp[i+1], qp[i+2]]], i + 3
def get_gen2_f(i): return [[qp[i], qp[i+1]], [qp[i+2], qp[i+3]]], i + 4
def get_skew2_f(i): return [[Fraction(0), qp[i]], [-qp[i], Fraction(0)]], i + 1

Q00, idx_q = get_sym2_f(idx_q)
sk01, idx_q = get_skew2_f(idx_q)
Q02, idx_q = get_gen2_f(idx_q)
Q03, idx_q = get_gen2_f(idx_q)
Q04, idx_q = get_gen2_f(idx_q)
sk12, idx_q = get_skew2_f(idx_q)
Q13, idx_q = get_gen2_f(idx_q)
Q14, idx_q = get_gen2_f(idx_q)
Q22, idx_q = get_sym2_f(idx_q)
sk23, idx_q = get_skew2_f(idx_q)
Q24, idx_q = get_gen2_f(idx_q)
sk34, idx_q = get_skew2_f(idx_q)
lam3_f = qp[idx_q]; idx_q += 1
assert idx_q == len(qp) and lam3_f > 0

def rest_f(k):
    M = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    for i in range(4):
        for j in range(4):
            for a in range(2):
                for b in range(2):
                    if i + j + 1 == k:
                        M[a][b] += Y1q[2*i+a][2*j+b] - Y2q[2*i+a][2*j+b] + Y3q[2*i+a][2*j+b]
                    if i + j == k:
                        M[a][b] += Y2q[2*i+a][2*j+b]
                    if i + j + 2 == k:
                        M[a][b] -= Y3q[2*i+a][2*j+b]
    if k == 3:
        for a in range(2):
            for b in range(2):
                M[a][b] -= lam3_f * E1_f[a][b]
    return sym2_f(M)

def add2(A, B, sA=1, sB=1): return [[sA*A[a][b] + sB*B[a][b] for b in range(2)] for a in range(2)]
def T2(A): return [[A[b][a] for b in range(2)] for a in range(2)]

Q44 = add2(I2_f, rest_f(8), 1, -1)
Q34 = add2(rest_f(7), sk34, Fraction(-1, 2), 1)
Q33 = add2(sym2_f(Q24), rest_f(6), -2, -1)
Q23 = add2(add2(sym2_f(Q14), rest_f(5), -1, Fraction(-1, 2)), sk23, 1, 1)
Q12 = add2(add2(sym2_f(Q03), rest_f(3), -1, Fraction(-1, 2)), sk12, 1, 1)
Q11 = add2(sym2_f(Q02), rest_f(2), -2, -1)
Q01 = add2(rest_f(1), sk01, Fraction(-1, 2), 1)

blk = [
    [Q00, Q01, Q02, Q03, Q04],
    [T2(Q01), Q11, Q12, Q13, Q14],
    [T2(Q02), T2(Q12), Q22, Q23, Q24],
    [T2(Q03), T2(Q13), T2(Q23), Q33, Q34],
    [T2(Q04), T2(Q14), T2(Q24), T2(Q34), Q44],
]
Y0q = [[blk[i][j][a][b] for j in range(5) for b in range(2)] for i in range(5) for a in range(2)]

# Exact rational PD check on all four dual matrices
assert_exact_pd(Y0q, "Y0_quarter_exact")
assert_exact_pd(Y1q, "Y1_quarter_exact")
assert_exact_pd(Y2q, "Y2_quarter_exact")
assert_exact_pd(Y3q, "Y3_quarter_exact")

# Exact rational verification of coefficient cancellation for C_1, C_2, C_3, C_5, C_6, C_7 and C_8 = I_2
S_q = [[[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]] for _ in range(9)]
for i in range(5):
    for j in range(5):
        for a in range(2):
            for b in range(2):
                S_q[i + j][a][b] += Y0q[2*i+a][2*j+b]
for i in range(4):
    for j in range(4):
        for a in range(2):
            for b in range(2):
                S_q[i + j + 1][a][b] += Y1q[2*i+a][2*j+b] - Y2q[2*i+a][2*j+b] + Y3q[2*i+a][2*j+b]
                S_q[i + j][a][b] += Y2q[2*i+a][2*j+b]
                S_q[i + j + 2][a][b] -= Y3q[2*i+a][2*j+b]
for a in range(2):
    for b in range(2):
        S_q[3][a][b] -= lam3_f * E1_f[a][b]
S_q = [sym2_f(M) for M in S_q]
for k in (1, 2, 3, 5, 6, 7):
    assert S_q[k] == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]], f"C_{k} not eliminated!"
assert S_q[8] == I2_f, "C_8 coeff not I_2!"

Lq_f = [[-S_q[4][a][b] for b in range(2)] for a in range(2)]
cq_f = -(S_q[0][0][0] + S_q[0][1][1] + lam3_f)
gapq_f = cq_f + sum(Lq_f[a][b] * A_f[a][b] for a in range(2) for b in range(2)) - (A2_f[0][0] + A2_f[1][1])
trLq = Lq_f[0][0] + Lq_f[1][1]
detLq = Lq_f[0][0] * Lq_f[1][1] - Lq_f[0][1] * Lq_f[1][0]
discLq = trLq * trLq - 4 * detLq
assert detLq < 0 and discLq < Fraction(521, 100) ** 2
eps_quarter = gapq_f / Fraction(721, 100)
assert gapq_f > Fraction(62, 1000)
print(f"p=2 EXACT quarter-lag Hausdorff dual (all Sylvester minors > 0):")
print(f"  tr(C2 - A^2) >= {float(gapq_f):.8f} (exact {gapq_f}, {float(gapq_f)/0.001853638:.1f}x old)")
print(f"  L_cert = {[[float(Lq_f[a][b]) for b in range(2)] for a in range(2)]}, c_cert = {float(cq_f):.6f}")
print(f"  ||L_cert||_1 = {math.sqrt(float(discLq)):.6f} < 5.21 => eps < {float(eps_quarter):.6f}")

# 2c. Explicit 16-state continuous-time reversible Markov chain upper bound
CTMC16_EDGES = [
    (0, 1, 0.0582634), (0, 2, 0.91395086), (0, 3, 2.17011909), (0, 5, 0.87042069),
    (0, 6, 3.94e-06), (1, 2, 0.27856425), (1, 3, 0.03401016), (1, 5, 0.86688264),
    (2, 3, 0.16380036), (2, 5, 0.86516883), (3, 5, 0.86401781), (4, 7, 0.65469824),
    (4, 11, 1.40670756), (5, 6, 17.80233547), (7, 11, 1.40732136), (8, 9, 0.38625997),
    (8, 11, 3.46242441), (9, 10, 3.04381675), (10, 12, 0.97295136), (10, 13, 0.97320864),
    (10, 14, 0.97295497), (10, 15, 0.97282409), (12, 13, 9.372e-05), (12, 14, 0.09572314),
    (12, 15, 0.0151965), (13, 14, 8.81e-06), (13, 15, 2.33861433), (14, 15, 0.01050003),
]
Q16 = np.zeros((16, 16))
for i, j, w in CTMC16_EDGES:
    assert w > 0
    Q16[i, j] = Q16[j, i] = w
np.fill_diagonal(Q16, -Q16.sum(axis=1))
assert np.allclose(Q16, Q16.T) and np.allclose(Q16.sum(1), 0.0)
V16 = np.column_stack([
    np.repeat([1.0, 1.0, -1.0, -1.0], 4) / 4.0,
    np.repeat([1.0, -1.0, 1.0, -1.0], 4) / 4.0,
])
C1_16 = V16.T @ expm(Q16) @ V16
C2_16 = V16.T @ expm(2.0 * Q16) @ V16
err_16 = float(np.linalg.norm(C1_16 - A_np, 'fro'))
gap_16 = float(np.trace(C2_16 - A_np @ A_np))
assert err_16 < 1e-6 and gap_16 < 0.1012
# Finite decimals as rationals. Horner evaluation of the degree-400 Taylor
# polynomial applied to the two sign columns, with a spectral remainder.
def exact_chain(t):
    scale=10**8
    Q=np.zeros((16,16),dtype=object)
    for i,j,w in CTMC16_EDGES:
        a=Fraction(str(w))*scale
        assert a.denominator==1
        Q[i,j]=Q[j,i]=int(a)
        Q[i,i]-=int(a)
        Q[j,j]-=int(a)
    assert int(max(abs(Q).sum(1)))*t<=100*scale
    rem=Fraction(100**401,math.factorial(401))
    assert rem<Fraction(1,10**30)
    Z=np.array([[1 if i<8 else -1,1 if (i//4)%2==0 else -1] for i in range(16)],dtype=object)
    Y,den=Z,1
    for j in range(400,0,-1):
        den*=j*scale
        Y=Z*den+t*(Q@Y)
    return (Z.T@Y)*Fraction(1,16*den)
target=np.array([[7720,2232],[2232,1768]],dtype=object)*Fraction(1,10000)
assert ((exact_chain(1)-target)**2).sum()<Fraction(59,10**9)**2
assert np.trace(exact_chain(2)-target@target)<Fraction(10110699,10**8)
print('Rational Taylor enclosures: first error < 6e-8, second gap < .101107')
print(f"p=2 16-state reversible CTMC candidate (28 edges): "
      f"tr(C2 - A^2) = {gap_16:.8f} (||C1 - A||_F = {err_16:.2e}, ratio UB/LB = {gap_16/float(gapq_f):.2f}x)")

# ==============================================================================
# 3. Q1: Universal Hilbert-Schmidt L^2(tau) local-rate locality bound on 3-qubit chain
# ==============================================================================
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

def kron3(A, B, C):
    return np.kron(np.kron(A, B), C)

Z1 = kron3(Z, I2, I2)
Z3 = kron3(I2, I2, Z)

SWAP2 = np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]], dtype=complex)
SWAP12 = np.kron(SWAP2, I2)
SWAP23 = np.kron(I2, SWAP2)
SWAP13 = np.zeros((8, 8), dtype=complex)
for a, b, c in product((0, 1), repeat=3):
    SWAP13[4*c + 2*b + a, 4*a + 2*b + c] = 1.0

def jump_super(U):
    return np.kron(U.conj(), U) - np.eye(64, dtype=complex)

def ham_super(H):
    # Heisenberg: i[H, B] -> i(I kron H - H^T kron I) vec(B) (col-major)
    I8 = np.eye(8, dtype=complex)
    return 1j * (np.kron(I8, H) - np.kron(H.T, I8))

L_single = (
    5.0 * jump_super(kron3(X, I2, I2))
    + 3.0 * jump_super(kron3(I2, Y, I2))
    + 4.0 * jump_super(kron3(I2, I2, X))
)
R = 1.0
L_nn_swap = R * (jump_super(SWAP12) + jump_super(SWAP23))
H_2q = 0.9 * np.kron(X, X) + 0.7 * np.kron(Y, Y) + 0.5 * np.kron(Z, X) + 0.4 * np.kron(X, Z)
U_ent = expm(1j * H_2q)
L_nn_ent = 0.5 * R * (
    jump_super(np.kron(U_ent, I2)) + jump_super(np.kron(U_ent.conj().T, I2))
    + jump_super(np.kron(I2, U_ent)) + jump_super(np.kron(I2, U_ent.conj().T))
) + L_single

# Combined coherent Hamiltonian + dissipative NN jump (each edge has ||H_e||_inf = h_rate = 0.5, R_e = 0.5)
H_e = 0.25 * (np.kron(X, X) + np.kron(Z, X)) # Hermitian, compute exact ||H_e||_inf
h_norm = float(np.linalg.norm(H_e, 2))
R_d = 0.5
L_nn_coh = (
    ham_super(np.kron(H_e, I2)) + ham_super(np.kron(I2, H_e))
    + 0.5 * R_d * (
        jump_super(np.kron(U_ent, I2)) + jump_super(np.kron(U_ent.conj().T, I2))
        + jump_super(np.kron(I2, U_ent)) + jump_super(np.kron(I2, U_ent.conj().T))
    )
    + L_single
)
w_coh = R_d + 2.0 * h_norm
L_global13 = R * jump_super(SWAP13)

A_jump = R * np.array([[0.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 1.0, 0.0]])
A_coh = w_coh * np.array([[0.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 1.0, 0.0]])
K_old_cl = R * np.array([[1.0, 1.0, 0.0], [1.0, 2.0, 1.0], [0.0, 1.0, 1.0]])
K_old_qu = R * np.array([[1.0, 1.5, 0.0], [1.5, 2.0, 1.5], [0.0, 1.5, 1.0]])

def corr13(L_sup, t):
    v = expm(t * L_sup) @ Z3.reshape(-1, order='F')
    B_t = v.reshape((8, 8), order='F')
    return float(np.real(np.trace(Z1 @ B_t) / 8.0))

print(f"Q1 universal L^2(tau) local-rate bound vs full 64x64 superoperator evolution (w_coh={w_coh:.3f}):")
for t in (0.05, 0.10, 0.15):
    c_nn = abs(corr13(L_nn_swap, t))
    c_ent = abs(corr13(L_nn_ent, t))
    c_coh = abs(corr13(L_nn_coh, t))
    c_glob = abs(corr13(L_global13, t))
    b_l2 = float(expm(t * A_jump)[0, 2])
    b_coh = float(expm(t * A_coh)[0, 2])
    b_old_cl = float(expm(t * K_old_cl)[0, 2])
    b_old_qu = float(expm(t * K_old_qu)[0, 2])
    assert c_nn <= b_l2 + 1e-12
    assert c_ent <= b_l2 + 1e-12
    assert c_coh <= b_coh + 1e-12
    assert b_l2 < b_old_cl < b_old_qu
    assert c_glob > 10.0 * b_l2
    print(f"  Rt={t:.2f}: NN_swap={c_nn:.6f}, NN_ent+single={c_ent:.6f} <= L2_bnd={b_l2:.6f} "
          f"(vs old_cl={b_old_cl:.6f}, old_qu={b_old_qu:.6f}) << global_13={c_glob:.6f} ({c_glob/b_l2:.2f}x); "
          f"NN_coh+diss={c_coh:.6f} <= coh_bnd={b_coh:.6f}")
