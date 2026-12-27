"""Five commuting outcomes, explicit 10D channel and exact-binomial design."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from itertools import product
I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.array([[0,1],[1,0.]])
n=np.column_stack([np.cos(2*np.pi*np.arange(5)/5),np.sin(2*np.pi*np.arange(5)/5)])
P=np.zeros((5,10,10))
for j in range(5):
    u=n[j]-n[(j+2)%5]
    a,b=u/np.linalg.norm(u)
    for s,k in [(1,j),(-1,(j+2)%5)]:
        P[k,2*j:2*j+2,2*j:2*j+2]=(I+s*(a*Z+b*X))/2
assert np.allclose(P.sum(0),np.eye(10))
assert all(np.allclose(A@B,A if i==j else 0) for (i,A),(j,B) in product(enumerate(P),repeat=2))
V=P.reshape(5,-1).T/np.sqrt(2)
def E(A):
    return np.kron(np.eye(5)/5,sum(A[i:i+2,i:i+2] for i in range(0,10,2)))
proj=np.stack([E(A.reshape(10,10)).ravel() for A in np.eye(100)],axis=1)
uniform=np.outer(np.eye(10).ravel(),np.eye(10).ravel())/10
v=(5+np.sqrt(5))/8
G=(1+v*n@n.T)/5
edge=(np.arange(5)[:,None]-np.arange(5))%5
mask=(edge==1)|(edge==4)
print('edge limit %.10f survival threshold %.10f'%(G[mask].sum()/5,1-.5/(2*G[0,1])))
def cp(far):
    assert 0<=far<=1/8+1e-14
    K=np.zeros((5,5))
    for w,q in [(8*far,[.25,.5,.25,0,0]),(1-8*far,[.5,.5,0,0,0])]:
        for i in range(5):
            K+=w*np.outer(np.roll(q,i),np.roll(q,i))
    return K
for r,s in [(.01,1),(.005,.99)]:
    L=np.log(1/r)*(proj-np.eye(100))+np.log(1/s)*(uniform-np.eye(100))
    K=V.T@expm(L)@V
    assert np.allclose(K,s*(r*np.eye(5)+(1-r)*G)+(1-s)/5)
    p=2*K[0,1]
    print('survival',r,s,'edge probability %.10f'%p)
    assert p>.5
    R=cp(K[0,2]/(1-p))
    assert np.allclose(R[~mask],K[~mask]*.5/(1-p))
    assert np.isclose(abs(K-R).sum()/10,p-.5)
    if s<1: assert np.sum(abs(np.linalg.eigvalsh(L))<1e-9)==1
# Predeclare fixed N and adjacent count, test composite null (edge <= 1/2).
for error in [0,.002,.005]:
    N=250000
    cutoff=int(binom.isf(.01,N,.5+error))+1
    alpha=binom.sf(cutoff-1,N,.5+error)
    power=binom.sf(cutoff-1,N,p-error)
    assert alpha<=.01
    print('bias %.3f N %d cutoff %d null %.7f power %.8f'%(error,N,cutoff,alpha,power))
# Exact-size randomized boundary. More observations cannot reduce optimal power.
def optimal(N):
    q0,q1=.502,p-.002
    k=int(binom.isf(.01,N,q0))
    rho=(.01-binom.sf(k,N,q0))/binom.pmf(k,N,q0)
    assert 0<=rho<=1
    return binom.sf(k,N,q1)+rho*binom.pmf(k,N,q1),k,rho
lo,hi=1,250000
while hi-lo>1:
    mid=(lo+hi)//2
    if optimal(mid)[0]>=.95: hi=mid
    else: lo=mid
for N in [lo,hi]:
    print('N %d optimal power %.10f boundary %d randomize %.9f'%((N,)+optimal(N)))
assert optimal(lo)[0]<.95<=optimal(hi)[0]
