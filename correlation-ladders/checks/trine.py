"""Exact six-outcome certificate and direct quantum evolution on eight outcomes."""
import numpy as np
from fractions import Fraction as F
from itertools import product, permutations, combinations
from scipy.linalg import expm
eye=lambda n:np.eye(n,dtype=int).astype(object)
a=np.repeat(eye(3),2,axis=1)
d=a*np.array([1,-1]*3)
J=np.ones((3,3),dtype=object)
W=a.T@(3*eye(3)-F(5,7)*J)@a+d.T@(J-eye(3))@d
G=(a.T@J@a+d.T@(3*eye(3)-J)@d*F(1,2))*F(1,6)
assert (G.sum(1)==1).all()
for s in product((-1,1),repeat=3):
    M=14*eye(3)+7*np.outer(s,s)-5*J
    for n in (1,2,3):
        for ids in combinations(range(3),n):
            det=0
            for perm in permutations(ids):
                sign=(-1)**sum(u>v for i,u in enumerate(perm) for v in perm[i+1:])
                det+=sign*np.prod([M[u,v] for u,v in zip(ids,perm)])
            assert det>=0
C=0
for i in range(3):
    for sign in (-1,1):
        q=np.zeros(6,dtype=object)
        for j in range(3):
            q[2*j+int(sign*(-1 if i==j else 1)<0)]=F(3 if i==j else 2,7)
        assert q@W@q==0
        C=C+np.outer(q,q)
assert (49*C==eye(6)+48*G).all()
assert np.trace(W@G)==F(-2,7) and np.trace(W)==F(96,7)
print('56 principal minors checked; exact threshold 1/49; six boundary atoms verified')
# Matrix algebra M8. Decay toward I3 tensor M2 on the six-block, freeze two singleton blocks.
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
P=[]
for x,z in [(0,1),(np.sqrt(3)/2,-.5),(-np.sqrt(3)/2,-.5)]:
    for sign in (1,-1):
        A=np.zeros((8,8))
        j=len(P)//2
        A[2*j:2*j+2,2*j:2*j+2]=(I+sign*(x*X+z*Z))/2
        P.append(A)
P.extend(np.diag(v) for v in np.eye(8)[6:])
assert np.allclose(sum(P),np.eye(8))
assert all(np.allclose(b@c,b if i==j else 0) for i,b in enumerate(P) for j,c in enumerate(P))
def expect(A):
    B=np.zeros_like(A)
    B[:6,:6]=np.kron(np.eye(3)/3,sum(A[j:j+2,j:j+2] for j in (0,2,4)))
    B[6,6]=A[6,6]
    B[7,7]=A[7,7]
    return B
E=np.stack([expect(b.reshape(8,8)).ravel() for b in np.eye(64)],axis=1)
assert np.allclose(E,E.T) and np.allclose(E@E,E)
R=np.outer(np.eye(8).ravel(),np.eye(8).ravel())/8
V=np.array(P).reshape(8,64).T
for survive in [1.,.99]:
    L=np.log(100)*(E-np.eye(64))-np.log(survive)*(R-np.eye(64))
    T=V.T@expm(L)@V
    H=np.trace(np.array(W,float)@T[:6,:6])
    value=survive*(-2+98*.01)/7+(1-survive)*9/7
    print('survival %.2f, Horn-type witness %.9f'%(survive,H))
    assert abs(H-value)<1.e-10 and H<0
    if survive<1: assert np.sum(abs(np.linalg.eigvalsh(L))<1.e-10)==1
# At t = log 2, 2 log 2, each one-lag realization is a different resampling speed.
for r in (F(1,2),F(1,4)):
    z=(49*r-1)/48
    assert 0<z<1 and (z*eye(6)+(1-z)*C==r*eye(6)+(1-r)*G).all()
ind=np.array([1,1,-1,-1,0,0],dtype=object)
sign=np.array([1,-1]*3,dtype=object)
assert not (G@ind).any() and not (G@sign).any()
assert (G[::2,1::2].diagonal()==0).all()
assert F(152,7)*F(6,1000)<F(1314,10000)
print('separate resampling identities, two-lag null modes and noise margin verified')
assert min(abs(4*i+j+k-3*b) for i,j,k,b in product([-1,1],repeat=4))==1
assert F(1415,1000)**2>2 and F(245,100)**2>6
assert (2+F(1415,1000)+F(245,100))**2*F(8,10000)<F(1,36)
print('two-lag error allowance .0008 verified by rational bounds')
