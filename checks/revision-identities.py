"""Finite regression examples for XVII, XVI and XVI.B. No proof of asymptotic rates."""
from itertools import product
from collections import Counter
import numpy as np
from scipy.linalg import eigh, expm_frechet
from scipy.special import roots_legendre

def orbit(x):
    return tuple(min(t,(-t)%8) for t in x)

def counts(eq):
    return Counter(orbit(x) for x in product(range(8), repeat=4)
                   if len({i%2 for i in x})==1 and eq(*x)%8==0)

a=counts(lambda x,y,z,w:x+w-y-z)
b=counts(lambda x,y,z,w:3*x-y-z-w)
key=(1,1,1,1)
assert a.keys()==b.keys() and (a[key],b[key])==(6,2)
assert sum(a.values())==sum(b.values())==128
print('XVII orbit sizes',len(a),a[key],b[key])

# XVI. Scalar equality and a rectangular Vandermonde compression.
for u,w,l in [(np.array([.7]),np.array([1.]),1),
              (np.array([.2,.6,.9]),np.array([1.,2.,3.]),5)]:
    y=u[None,:]**np.arange(2*l)[:,None]@w
    idx=np.add.outer(np.arange(l),np.arange(l))
    sig=eigh(y[idx],eigvals_only=True)[-len(u)]
    eps=sig/(10*l)
    z=y-eps*(-1.)**np.arange(2*l)
    q=eigh(z[idx])[1][:,-len(u):]
    v=eigh(q.T@z[idx+1]@q,q.T@z[idx]@q,eigvals_only=True)
    ratio=max(abs(v-u))*(sig-l*eps)/(l*eps*(1+max(u)))
    assert ratio<=1+1e-10 and (l>1 or abs(ratio-1)<1e-10)
    print('XVI pencil bound fraction',round(ratio,6))

# XVI.B. Direct Frechet derivative versus a three-leg contour at complex times.
H=np.diag([2.,3.,2.,3.])-np.eye(4,k=1)-np.eye(4,k=-1)
V=np.diag([.7,-.5,.1,.2])
d,O=eigh(H)
def K(t):
    return (O*np.exp(-t*d))@O.T
nodes,weights=roots_legendre(40)
worst=0.
for T in (1.e-4,.1,1.,3.):
    for w in T*(1.5+.75*np.exp(2j*np.pi*np.arange(16)/16)):
        corners=[0,T/4,w-T/4,w]
        est=sum((b-a)*p/2*(K(t)@V@K(w-t)) for a,b in zip(corners,corners[1:])
                for x,p in zip(nodes,weights) for t in [a+(b-a)*(x+1)/2])
        ref=expm_frechet(-w*H,w*V,compute_expm=False)
        worst=max(worst,np.linalg.norm(est-ref)/np.linalg.norm(ref))
assert worst<1.e-10
print('XVI.B complex contour maximum relative error',format(worst,'.3g'))

# XV. Two closed geodesics parametrized by phase on a product.
# Mixed odd traces on their circles cancel on the four simultaneous arrivals.
# Even traces survive. Only the trace restriction along these curves is tested.
s=(nodes+1)/2
for phi,expect in [(np.sin,0.),(np.cos,.5)]:
    vals=np.array([.5*weights@(phi(i*2*np.pi*s)*phi(j*2*np.pi*s))
                   for i,j in product([-1,1],repeat=2)])
    assert max(abs(abs(vals)-.5))<1e-12
    assert abs(np.mean(vals)-expect)<1e-12
    print('XV mixed traces', phi.__name__, np.round(vals,5), 'average',round(np.mean(vals),6))

# X. Nonuniform KMS reset tested directly on the invariant block algebra.
# The off-diagonal blocks of the full reset are identically zero.
from scipy.linalg import expm
angles=np.arange(5)*2*np.pi/5
n=np.array([np.cos(angles),np.sin(angles)]).T
u=n-n[(np.arange(5)+2)%5]
u/=np.linalg.norm(u,axis=1)[:,None]
pi=.2+.001*np.arange(-2,3)
gamma=np.tanh(.1)/(5*pi)
unit=np.eye(2)
pauli=np.array([[[1.,0],[0,-1]],[[0.,1],[1,0]]])
S=u@pauli.reshape(2,4)
S=S.reshape(5,2,2)
rho=(unit-gamma[:,None,None]*S)/2
sigma=pi[:,None,None]*rho
assert min(np.diff(np.sort(np.linalg.eigvalsh(sigma).ravel())))>1e-5
roots=[]
for mat in sigma:
    d,O=eigh(mat)
    roots.append((O*np.sqrt(d))@O.T)
def E(x):
    return np.tile(2*sum(r@b@r for r,b in zip(roots,x.reshape(5,2,2))),(5,1,1)).ravel()
R=np.array([E(t) for t in np.eye(20)]).T
assert np.linalg.norm(R@np.tile(unit.ravel(),5)-np.tile(unit.ravel(),5))<1e-12
assert np.sum(abs(np.linalg.eigvals(R)-1)<1e-10)==1
F=np.zeros((5,5,2,2))
for j in range(5):
    F[j,j]=(unit+S[j])/2
    F[(j+2)%5,j]=(unit-S[j])/2
F=F.reshape(5,20)
from scipy.linalg import block_diag
G=block_diag(*(np.kron(r,r) for r in roots))
assert np.linalg.norm(G@R-R.T@G)<1e-12
J=F@G@expm(6*(R-np.eye(20)))@F.T
edge=sum(J[i,(i+k)%5] for i in range(5) for k in (1,-1))
print('X simple-spectrum edge probability',round(edge,8))
assert abs(J.sum()-1)<1e-12 and edge>.5
