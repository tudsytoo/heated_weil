"""Check an explicit tracial qubit realization of real matrix moments."""
import numpy as np
from scipy.linalg import expm
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
k=np.kron
g=[k(X,I),k(Y,I),k(Z,X),k(Z,Y)]
d=len(g)
eye=np.eye(d)
jumps=[]
for i in range(d):
    J=eye
    for j in range(d):
        if i!=j:
            J=J@g[j]
    J=1j*J
    assert np.allclose(J,J.conj().T) and np.allclose(J@J,eye)
    jumps.append(J)
s=np.array([.1,.35,.65,.9])
L=sum(-np.log(x)/2*(k(u.conj(),u)-np.eye(d*d)) for x,u in zip(s,jumps))
assert np.count_nonzero(abs(np.linalg.eigvalsh(L))<1.e-10)==1
V=np.linalg.qr(np.array([[1.,2],[2,1],[1,1],[1,-2]]))[0]
ops=np.einsum('ia,ijk->ajk',V,g)
assert np.allclose(ops@ops,eye)
B=ops.reshape(2,-1).T/np.sqrt(d)
C=[]
for n in range(7):
    measured=B.conj().T@expm(n*L)@B
    exact=V.T@np.diag(s**n)@V
    err=np.max(abs(measured-exact))
    assert err<1.e-12
    C.append(measured.real)
    print('lag',n,'max error %.3g'%err)
A=C[1]
D=C[2]-A@A
lam=np.linalg.eigvalsh(D)
print('defect eigenvalues',lam)
assert min(lam)>0
R=(eye-V@V.T)@np.diag(s)@V
assert np.allclose(D,R.T@R)
for n in range(2,7):
    gap=np.linalg.norm(C[n]-np.linalg.matrix_power(A,n),2)
    assert gap<=n*(n-1)/2*max(lam)+1.e-12
    print('lag',n,'closure error %.6f bound %.6f'%(gap,n*(n-1)/2*max(lam)))
Q=np.linalg.qr(np.c_[V,R])[0]
T=Q.T@np.diag(s)@Q
assert np.allclose(np.linalg.matrix_power(T,6)[:2,:2],C[6])
print('two additional probes close the four-mode subspace')

# One-lag table feasible for anticommuting probes but excluded for independent Zs.
A=np.array([[.8,.35],[.35,.3]])
s,V=np.linalg.eigh(A)
assert min(s)>0 and max(s)<1
# Rows of V.T give coefficients of X and Z across the two probes.
ops=np.einsum('ia,ijk->ajk',V.T,[X,Z])
L=sum(-np.log(x)/2*(k(u,u)-np.eye(4)) for x,u in zip(s,[Z,X]))
B=ops.reshape(2,-1).T/np.sqrt(2)
assert np.allclose(B.T@expm(L)@B,A)
# For ZI, IZ test the maximum over all permutations of the joint basis.
from itertools import permutations
bits=np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
bound=max(np.max(np.abs(bits.T@bits[list(perm)]/4).sum(axis=1)) for perm in permutations(range(4)))
assert bound==1 and A[0].sum()>bound
print('commuting Z row bound',bound,'anticommuting example',A[0].sum())
