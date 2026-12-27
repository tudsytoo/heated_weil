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
