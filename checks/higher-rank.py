"""Independent numerical checks for XII. Python 3, mpmath and numpy."""
import mpmath as mp
import numpy as np

# SL3/SO3, metric ||U||^2 = tr(U^2) on symmetric traceless U.
# Distance squared from K to gK is the sum of squared log singular values.
mp.mp.dps = 90
def transverse(t, i, j, signs):
    a = mp.diag([signs[0]*mp.exp(t), signs[1], signs[2]*mp.exp(-t)])
    h = mp.mpf('1e-12')
    def energy(s):
        x = mp.eye(3)
        x[i,i] = x[j,j] = mp.cosh(s/mp.sqrt(2))
        x[i,j] = x[j,i] = mp.sinh(s/mp.sqrt(2))
        g = x**-1*a*x
        eig = mp.eigsy(g.T*g,eigvals_only=True)
        return sum(mp.log(v)**2 for v in eig)/8
    measured = (energy(h)+energy(-h)-2*energy(0))/h**2
    b = (j-i)*t
    expected = 2*b*(mp.cosh(b)-signs[i]*signs[j])/mp.sinh(b)
    assert abs(measured-expected)<mp.mpf('1e-19')
    return float(measured/2)

for t in [1,4,10]:
    for signs in [(1,1,1),(-1,-1,1)]:
        vals = [transverse(t,i,j,signs) for i,j in [(0,1),(1,2),(0,2)]]
        print('t',t,'twist',signs,'half Hessian',*(f'{v:.8f}' for v in vals))

# Finite analogue only. Two three-sheet networks, each invariant by sheet shift.
# Assemble transfer matrices for the two gluings, at every pair of lifts.
def kernel(weights,t):
    A = np.zeros((6,6))
    for side,step,weight in weights:
        for i in range(3):
            u,v = 2*i+side,2*((i+step)%3)+1-side
            A[u,v] += weight
            A[v,u] += weight
    w,V = np.linalg.eigh(np.diag(A.sum(0))-A)
    return (V*np.exp(-t*w))@V.T
i,j,k,l = np.indices((6,)*4)
def shift(x,m):
    return (x+2*m)%6
for t in [.1,.7,2]:
    A = kernel([(0,0,1),(0,1,2),(0,2,4)],t)
    B = kernel([(0,0,1),(0,1,3),(0,2,5)],t)
    def glued(sign,i,j,k,l):
        return sum(A[i,shift(k,m)]*B[j,shift(l,sign*m)] for m in range(3))
    plus = glued(1,i,j,k,l)
    swapped = glued(-1,i,l,k,j)
    assert np.max(abs(plus-swapped)) < 1e-13
    print('cyclic model t',t,'all 1296 swapped lift pairs agree; fixed-pair max gap %.8g' %
          np.max(abs(plus-glued(-1,i,j,k,l))))

# Theorem 7 (PSL_2(C) / H^3): verify Fermi-coordinate displacement formula and
# exact eigenbasis-conjugacy ratio c0/c1 = (tbar * sqrt((t^2-4n)/(tbar^2-4nbar)) - t)/2.
ell, theta, s_dist = 1.7, 0.85, 1.2
lam = np.exp(0.5 * (ell + 1j * theta))
g_diag = np.diag([lam, 1.0 / lam])
for phi in [0.0, 0.6, 1.3, 2.4]:
    # Point at hyperbolic distance s_dist from axis in normal direction phi:
    # x = exp(s/2 * [[0, e^{i phi}], [e^{-i phi}, 0]]) in SL_2(C)/SU(2)
    u = np.exp(1j * phi)
    x = np.array([[np.cosh(s_dist / 2), u * np.sinh(s_dist / 2)],
                  [np.conj(u) * np.sinh(s_dist / 2), np.cosh(s_dist / 2)]], dtype=complex)
    m = np.linalg.inv(x) @ g_diag @ x
    # cosh(d(x, g x)) = (tr(m^* m) / 2) = ||m||_F^2 / 2 - 1? Check: at s=0, ||g||_F^2/2 = cosh(ell),
    # and cosh(d(I, m)) = (tr(m^* m))/2 for m in SL_2(C) (eigenvalues e^{d/2}, e^{-d/2} -> e^d + e^{-d} = 2 cosh d).
    cosh_d_meas = 0.5 * np.real(np.trace(m.conj().T @ m))
    cosh_d_exp = np.cosh(ell) * np.cosh(s_dist) ** 2 - np.cos(theta) * np.sinh(s_dist) ** 2
    assert abs(cosh_d_meas - cosh_d_exp) < 1e-13

# Non-diagonal matrix g in GL_2(C) with n != 1, check c0/c1 formula for g'
S = np.array([[1.0 + 0.3j, -0.7 + 0.5j], [0.4 - 0.2j, 1.2 + 0.1j]], dtype=complex)
n_b = 1.5 + 0.7j
g_mat = np.sqrt(n_b) * (S @ g_diag @ np.linalg.inv(S))
g_prime = S @ np.diag([np.conj(lam), 1.0 / np.conj(lam)]) @ np.linalg.inv(S)
t_val = np.trace(g_mat)
# Match sign of sqrt((t^2 - 4 n_b) / (tbar^2 - 4 n_b_bar)) to (lam - 1/lam)/(lam_bar - 1/lam_bar)
ratio_sq = (t_val ** 2 - 4 * n_b) / (np.conj(t_val) ** 2 - 4 * np.conj(n_b))
sqrt_r = np.sqrt(ratio_sq)
c0_over_c1_candidates = [0.5 * (np.conj(t_val) * sgn * sqrt_r - t_val) for sgn in (1.0, -1.0)]
# Exact scalar multiple g_prime = c1 * ( (c0/c1) I + g_mat )
errs = []
for r_cand in c0_over_c1_candidates:
    M_cand = r_cand * np.eye(2, dtype=complex) + g_mat
    scale = g_prime[0, 1] / M_cand[0, 1]
    errs.append(np.max(np.abs(g_prime - scale * M_cand)))
assert min(errs) < 1e-13
print('PSL_2(C) Fermi & c0/c1 ratio check passed; max error %.3e' % min(errs))

