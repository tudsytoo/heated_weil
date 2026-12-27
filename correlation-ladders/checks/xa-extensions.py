"""Verify X.A extensions:
1. p=3 commuting signs: exact transport inequality, exact DNN frustrated-triangle
   bound (Tr(W A) <= 15/4) with rational dual certificate, classical CP attainment,
   and DS-vs-DNN counterexample A_frust.
2. p=2 two-lag gap: exact rational PSD dual certificate (Y0 > 0, Y1 > 0, lam > 0)
   for the half-lag Hankel relaxation, verified via exact Fraction Sylvester minors,
   boosting tr(C2 - A^2) from 0.00185 to > 0.052 and noise tolerance from 0.0004 to > 0.010.
3. Q1 local-rate locality bound on a 3-qubit chain vs. exact nearest-neighbor and
   global commuting swap dynamics (verified by full 8x8 / 64x64 superoperator evolution).
"""
from fractions import Fraction
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

# ==============================================================================
# Helper: exact rational Sylvester leading principal minors for positive definiteness
# ==============================================================================
def exact_det(mat):
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if A[r][i] != 0:
                piv = r
                break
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

def assert_exact_pd(mat, name):
    n = len(mat)
    for i in range(n):
        for j in range(n):
            assert mat[i][j] == mat[j][i], f"{name} not symmetric"
    minors = [exact_det([row[:k] for row in mat[:k]]) for k in range(1, n + 1)]
    assert all(m > 0 for m in minors), f"{name} not PD: minors={minors}"
    return minors

# ==============================================================================
# 1. p=3 commuting uniform signs: exact inequalities and counterexamples
# ==============================================================================
Z3 = [list(v) for v in product((-1, 1), repeat=3)]

# 1a. Exact transport inequality: A_22 + A_33 + 2*A_23 + |A_12 + A_13| <= 2
# Verify alpha(x) + alpha(y) >= x^T W_tr y on all 64 pairs (x, y) in {-1,1}^3 x {-1,1}^3
# for W_tr = [[0, 1/2, 1/2], [1/2, 1, 1], [1/2, 1, 1]] (epsilon = +1, sign = +1)
# and alpha(x) = (1 + x2*x3) + (1/2)*x1*(x2 + x3).
# Wait: check sign! For W_tr with +A_12 + A_13:
#   x^T W_tr y = (x2 + x3)(y2 + y3) + (1/2)(x1(y2 + y3) + (x2 + x3)y1)
#   Take alpha(x) = (1 + x2*x3) + (1/2)*x1*(x2 + x3).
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

# Explicit example A_ex obeying 0 < A_ex <= I, pairwise <= 1, triple <= 3/2, failing transport bound
A_ex = np.array([[0.2, 0.2, 0.2], [0.2, 0.5, 0.4], [0.2, 0.4, 0.5]])
ev_ex = np.linalg.eigvalsh(A_ex)
assert ev_ex[0] > 0.09 and ev_ex[-1] <= 1.0 + 1e-12
assert A_ex[1, 1] + A_ex[2, 2] + 2 * A_ex[1, 2] + abs(A_ex[0, 1] + A_ex[0, 2]) > 2.19
print(f"p=3 transport bound verified (2E[alpha]={avg_2alpha}); A_ex value = 2.2 > 2, eigs = {np.round(ev_ex, 4).tolist()}")

# 1b. Exact DNN frustrated-triangle inequality: Tr(W A) <= 15/4 for W = [[1,1,1],[1,1,-1],[1,-1,1]]
# Dual: alpha(x) = 5/8 on S1, 0 on S3 = {+-(1,-1,-1)}; P = (3/8) e_S3 e_S3^T.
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

# Explicit classical CP realization attaining Tr(W A) = 15/4
# 6 point masses on S1 (weight 1/8 each) + 1 uniform pair on S3 (weight 2/8)
A_cp = np.zeros((3, 3))
for i, x in enumerate(Z3):
    if S3_flags[i] == 0:
        v = np.array(x, dtype=float)
        A_cp += (1.0 / 8.0) * np.outer(v, v)
assert np.allclose(A_cp, [[0.75, 0.25, 0.25], [0.25, 0.75, -0.25], [0.25, -0.25, 0.75]])
assert abs(np.trace(np.array(W_fr) @ A_cp) - 3.75) < 1e-12

# Explicit symmetric doubly stochastic matrix T_ds realizing A_frust with Tr(W A_frust) = 4 > 15/4
# Construct T_ds directly: on S1, pair each x in S1 with the unique y in S1 differing in 1 bit with u.y = -u.x?
# Better: check T_ds = (1/3) * sum of 3 exact involutions? Let's construct an exact symmetric DS_8 matrix for A_frust!
# On {-1,1}^3, define 3 maps on coordinates:
# Actually: for A_frust = [[2/3, 1/3, 1/3], [1/3, 2/3, -1/3], [1/3, -1/3, 2/3]]:
# Take uniform mixture of 3 involutions (each is a symmetric permutation matrix!):
#   P1: identity on Z1, swap (Z2, Z3) with flip: (z1, z2, z3) -> (z1, -z3, -z2) -> corr [[1,0,0],[0,0,-1],[0,-1,0]]
#   P2: (z1, z2, z3) -> (z2, z1, z3) -> corr [[0,1,0],[1,0,0],[0,0,1]]
#   P3: (z1, z2, z3) -> (z3, z2, z1) -> corr [[0,0,1],[0,1,0],[1,0,0]]
# Average (P1 + P2 + P3)/3 -> corr = [[1/3, 1/3, 1/3], [1/3, 2/3, -1/3], ...]? Wait:
# Check P1 corr: Z1->Z1 (1), Z2->-Z3 (-1), Z3->-Z2 (-1) => diag(1,0,0) + off(2,3)=-1
# P2 corr: Z1<->Z2, Z3->Z3 => [[0,1,0],[1,0,0],[0,0,1]]
# P3 corr: Z1<->Z3, Z2->Z2 => [[0,0,1],[0,1,0],[1,0,0]]
# Sum = [[1, 1, 1], [1, 1, -1], [1, -1, 1]]! Wait: add I -> [[2,1,1],[1,2,-1],[1,-1,2]] / 3? No, sum of 4 is /4 = [[1/2, 1/4, 1/4], ...]
# Wait: what symmetric permutation has corr [[1, 1, 0], ...] no, permutation corr has +-1 per row/col!
# For P1 = (z2, z1, -z2? no): the 3 permutations (z2, z1, z3), (z3, z2, z1), (z1, -z3, -z2) give sum = W_fr,
# so (P1 + P2 + P3)/3 has A = W_fr / 3 -> Tr(W A) = 3.
# Wait: to get A_frust = (2I + M_fr)/3 = [[2/3, 1/3, 1/3], [1/3, 2/3, -1/3], [1/3, -1/3, 2/3]]:
# Use (1/3) I + (1/3) P_12 + (1/3) P_13 + ... no, we know from LP that A_frust IS in DS_sym(8)!
# Let's construct T_ds explicitly in exact rationals:
# Look at the 3 involutions? On 2-cycle S3 -> flip ALL bits: (z1,z2,z3) -> (-z1,-z2,-z3) has corr -I!
# On S1 (6 vertices): identity has corr [[3/4, 1/4, 1/4], [1/4, 3/4, -1/4], [1/4, -1/4, 3/4]]!
# On S3 (2 vertices): swap x* <-> -x* (instead of uniform!) contributes -(1/4) u u^T = [[-1/4, 1/4, 1/4], [1/4, -1/4, -1/4], [1/4, -1/4, -1/4]]!!
# WAIT A SECOND!! ADD THEM TOGETHER!!
#   S1 identity (weight 6/8) + S3 antipodal flip (weight 2/8) IS A SYMMETRIC PERMUTATION MATRIX P_star!!
#   Its correlation matrix is:
#     [[3/4 - 1/4, 1/4 + 1/4, 1/4 + 1/4], ...] = [[1/2, 1/2, 1/2], [1/2, 1/2, -1/2], [1/2, -1/2, 1/2]] = W_fr / 2!!
#   NOW TAKE T_ds = (1/3) I + (2/3) P_star!!
#   Its correlation matrix is:
#     (1/3) I + (2/3)(W_fr / 2) = (1/3) I + (1/3) W_fr = [[2/3, 1/3, 1/3], [1/3, 2/3, -1/3], [1/3, -1/3, 2/3]] = A_frust!!
P_star = np.eye(8)
s3_idx = [i for i, f in enumerate(S3_flags) if f != 0]
P_star[s3_idx[0], s3_idx[0]] = 0.0
P_star[s3_idx[1], s3_idx[1]] = 0.0
P_star[s3_idx[0], s3_idx[1]] = 1.0
P_star[s3_idx[1], s3_idx[0]] = 1.0
T_ds_frust = (1.0 / 3.0) * np.eye(8) + (2.0 / 3.0) * P_star
V3 = np.array(Z3, dtype=float) / np.sqrt(8.0)
A_frust = V3.T @ T_ds_frust @ V3
assert np.allclose(A_frust, [[2/3, 1/3, 1/3], [1/3, 2/3, -1/3], [1/3, -1/3, 2/3]])
assert np.all(T_ds_frust >= 0) and np.allclose(T_ds_frust, T_ds_frust.T) and np.allclose(T_ds_frust.sum(1), 1.0)
assert np.linalg.eigvalsh(A_frust).min() > -1e-12
assert abs(np.trace(np.array(W_fr) @ A_frust) - 4.0) < 1e-12
print(f"p=3 DNN frustrated-triangle bound verified: max_DNN = 15/4 = 3.75 (attained by CP A_cp), "
      f"while DS_sym A_frust gives 4.0 (min eig T_ds = {np.linalg.eigvalsh(T_ds_frust).min():.4f})")

# ==============================================================================
# 2. p=2 sharp two-lag gap: exact rational PSD dual certificate (Y0 > 0, Y1 > 0, lam > 0)
# ==============================================================================
B_f = [[Fraction(86, 100), Fraction(18, 100)],
       [Fraction(18, 100), Fraction(38, 100)]]
A_f = [[sum(B_f[i][k] * B_f[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
A2_f = [[sum(A_f[i][k] * A_f[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
E1_f = [[Fraction(1), Fraction(1, 2)], [Fraction(1, 2), Fraction(0)]]

# First obtain numerical optimum, then round to exact fractions with strict PD margin
B_np = np.array([[0.86, 0.18], [0.18, 0.38]])
A_np = B_np @ B_np
E1_np = np.array([[1.0, 0.5], [0.5, 0.0]])

def unpack_np(x):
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
    return Y0, Y1, lam, Y00, Y01, Y02, Y11, Y12, Z00, Z01, Z11

x = np.zeros(21)
x[0]=x[2]=x[10]=x[12]=2.0; x[13]=x[15]=-1.0; x[20]=2.0
for mu in [1e2, 1e4, 1e6, 1e8]:
    def obj(x):
        Y0, Y1, lam, Y00, Y01, Y02, Y11, Y12, Z00, Z01, Z11 = unpack_np(x)
        Lc = -(Y11 + Y02 + Y02.T + Z01 + Z01.T)
        cc = -(np.trace(Y00) + lam)
        gap = cc + np.trace(Lc @ A_np) - np.trace(A_np @ A_np)
        pen = (np.sum(np.minimum(np.linalg.eigvalsh(Y0) - 2e-4, 0.0)**2)
               + np.sum(np.minimum(np.linalg.eigvalsh(Y1) - 2e-4, 0.0)**2)
               + min(lam, 0.0)**2)
        return -gap + mu * pen
    x = minimize(obj, x, method='BFGS', options={'maxiter': 2000}).x

# Round x to exact rationals with denominator 10000 and add small diagonal cushion to Y00, Y11 if needed
def rfrac(v, den=10000):
    return Fraction(int(round(v * den)), den)

xr = [rfrac(v) for v in x]
Y00_f = [[xr[0], xr[1]], [xr[1], xr[2]]]
Y01_f = [[xr[3], xr[4]], [xr[4], xr[5]]]
Y02_f = [[xr[6], xr[7]], [xr[8], xr[9]]]
Y11_f = [[xr[10], xr[11]], [xr[11], xr[12]]]
Y12_f = [[xr[13], xr[14]], [xr[14], xr[15]]]
Z01_f = [[xr[16], xr[17]], [xr[18], xr[19]]]
lam_f = xr[20]
Z11_f = [[-2 * Y12_f[i][j] for j in range(2)] for i in range(2)]
Z00_f = [[lam_f * E1_f[i][j] - 2 * Y01_f[i][j] for j in range(2)] for i in range(2)]

# Assemble exact rational 6x6 Y0 and 4x4 Y1
I2_f = [[Fraction(1 if i == j else 0) for j in range(2)] for i in range(2)]
Y0_f = [[Fraction(0)] * 6 for _ in range(6)]
for i in range(2):
    for j in range(2):
        Y0_f[i][j] = Y00_f[i][j]
        Y0_f[i][2 + j] = Y01_f[i][j]
        Y0_f[2 + j][i] = Y01_f[i][j]
        Y0_f[i][4 + j] = Y02_f[i][j]
        Y0_f[4 + j][i] = Y02_f[i][j]
        Y0_f[2 + i][2 + j] = Y11_f[i][j]
        Y0_f[2 + i][4 + j] = Y12_f[i][j]
        Y0_f[4 + j][2 + i] = Y12_f[i][j]
        Y0_f[4 + i][4 + j] = I2_f[i][j]

Y1_f = [[Fraction(0)] * 4 for _ in range(4)]
for i in range(2):
    for j in range(2):
        Y1_f[i][j] = Z00_f[i][j]
        Y1_f[i][2 + j] = Z01_f[i][j]
        Y1_f[2 + j][i] = Z01_f[i][j]
        Y1_f[2 + i][2 + j] = Z11_f[i][j]

assert lam_f > 0
assert_exact_pd(Y0_f, "Y0_exact")
assert_exact_pd(Y1_f, "Y1_exact")

# Exact rational global linear certificate: Tr(C2) - Tr(L_cert C1) >= c_cert
L_f = [[-(Y11_f[i][j] + Y02_f[i][j] + Y02_f[j][i] + Z01_f[i][j] + Z01_f[j][i]) for j in range(2)] for i in range(2)]
c_f = -(Y00_f[0][0] + Y00_f[1][1] + lam_f)
tr_LA = sum(L_f[i][j] * A_f[i][j] for i in range(2) for j in range(2))
tr_A2 = A2_f[0][0] + A2_f[1][1]
gap_f = c_f + tr_LA - tr_A2
assert gap_f > Fraction(52, 1000)

# Certified operator-norm noise allowance: |Tr(C2 - A^2)| <= 2*eps, |Tr(L (C1 - A))| <= ||L||_1 * eps
# Upper bound ||L||_1 <= sqrt(2) * ||L||_F (or exact eigenvalues of 2x2 symmetric L_f)
L_np = np.array([[float(L_f[i][j]) for j in range(2)] for i in range(2)])
nuc_L = float(np.sum(np.abs(np.linalg.eigvalsh(L_np))))
# Rational upper bound via exact 2x2 trace/det: tr(L) = L00+L11, det(L) = L00*L11 - L01^2
trL = L_f[0][0] + L_f[1][1]
detL = L_f[0][0] * L_f[1][1] - L_f[0][1] * L_f[1][0]
discL = trL * trL - 4 * detL
# If detL < 0, ||L||_1 = sqrt(discL); if detL >= 0, ||L||_1 = |trL|
assert detL < 0
# Rational upper bound on sqrt(discL): check (3)^2 = 9 > discL
assert discL < Fraction(9)
eps_exact_cert = gap_f / Fraction(5)  # since 2 + ||L||_1 < 2 + 3 = 5!
assert eps_exact_cert > Fraction(1, 100)
print(f"p=2 EXACT rational PSD dual verified (all Sylvester minors > 0):")
print(f"  tr(C2 - A^2) >= {float(gap_f):.8f} (exact {gap_f}, {float(gap_f)/0.001853638:.1f}x old bound)")
print(f"  L_cert = {[[float(L_f[i][j]) for j in range(2)] for i in range(2)]}, c_cert = {float(c_f):.6f}")
print(f"  ||L_cert||_1 = {nuc_L:.6f} < 3 => EXACT certified noise allowance eps < {float(eps_exact_cert):.6f} (> 0.010, vs old 0.0004)")

# ==============================================================================
# 3. Q1: Local-rate locality bound on a 3-qubit chain (full 8x8 quantum check)
# ==============================================================================
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

def kron3(A, B, C):
    return np.kron(np.kron(A, B), C)

Z1 = kron3(Z, I2, I2)
Z2 = kron3(I2, Z, I2)
Z3 = kron3(I2, I2, Z)

# Build 2-qubit SWAP unitary on (1,2), (2,3), and global (1,3)
SWAP2 = np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]], dtype=complex)
SWAP12 = np.kron(SWAP2, I2)
SWAP23 = np.kron(I2, SWAP2)
# SWAP13 on 3 qubits:
SWAP13 = np.zeros((8, 8), dtype=complex)
for a, b, c in product((0, 1), repeat=3):
    SWAP13[4*c + 2*b + a, 4*a + 2*b + c] = 1.0

# Superoperator for L(B) = sum_k r_k (U_k B U_k^* - B) + strong single-site dephasing/depolarizing
# Vectorize column-major: vec(U B U^*) = (U^* kron U) vec(B)
def jump_super(U):
    return np.kron(U.conj(), U) - np.eye(64, dtype=complex)

# Strong single-site dissipation (rate 5.0 on every site!) to verify single-site rates do NOT inflate K
L_single = (
    5.0 * jump_super(kron3(X, I2, I2))
    + 3.0 * jump_super(kron3(I2, Y, I2))
    + 4.0 * jump_super(kron3(I2, I2, X))
)
R = 1.0
# Nearest-neighbor 3-qubit generator (with strong single-site noise AND arbitrary 2-qubit jumps at rate R):
L_nn_swap = R * (jump_super(SWAP12) + jump_super(SWAP23))
# Also test a non-Clifford entangling 2-qubit unitary jump on {1,2} and {2,3} with strong single-site noise
H_2q = 0.9 * np.kron(X, X) + 0.7 * np.kron(Y, Y) + 0.5 * np.kron(Z, X) + 0.4 * np.kron(X, Z)
U_ent = expm(1j * H_2q)
# Symmetrize channel (U B U^* + U^* B U)/2 so it is self-adjoint in tracial inner product, total rate R per edge!
L_nn_ent = 0.5 * R * (
    jump_super(np.kron(U_ent, I2)) + jump_super(np.kron(U_ent.conj().T, I2))
    + jump_super(np.kron(I2, U_ent)) + jump_super(np.kron(I2, U_ent.conj().T))
) + L_single
L_global13 = R * jump_super(SWAP13)

K_cl = R * np.array([[1.0, 1.0, 0.0], [1.0, 2.0, 1.0], [0.0, 1.0, 1.0]])
K_qu = R * np.array([[1.0, 1.5, 0.0], [1.5, 2.0, 1.5], [0.0, 1.5, 1.0]])

def corr13(L_sup, t):
    v = expm(t * L_sup) @ Z3.reshape(-1, order='F')
    B_t = v.reshape((8, 8), order='F')
    return float(np.real(np.trace(Z1 @ B_t) / 8.0))

print("Q1 3-qubit chain local-rate bound vs full 64x64 superoperator evolution:")
for t in (0.05, 0.10, 0.15):
    c_nn = abs(corr13(L_nn_swap, t))
    c_ent = abs(corr13(L_nn_ent, t))
    c_glob = abs(corr13(L_global13, t))
    b_cl = float(expm(t * K_cl)[0, 2])
    b_qu = float(expm(t * K_qu)[0, 2])
    assert c_nn <= b_cl + 1e-12
    assert c_ent <= b_qu + 1e-12
    assert c_glob > 4.0 * b_qu
    print(f"  Rt={t:.2f}: NN_swap={c_nn:.6f} <= cl_bnd={b_cl:.6f}, "
          f"NN_ent+single={c_ent:.6f} <= qu_bnd={b_qu:.6f} << global_13={c_glob:.6f} ({c_glob/b_qu:.2f}x)")
