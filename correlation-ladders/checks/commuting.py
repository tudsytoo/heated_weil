"""Verify a one-lag classical construction, two-lag gap and signed-swap dynamics."""
import numpy as np
from scipy.linalg import expm,logm
from itertools import product
B=np.array([[.86,.18],[.18,.38]])
A=B@B
alpha=.01
M=(A-alpha*np.eye(2))/(1-alpha)
F=np.array([[1,1],[1,-1]])/2
p,r,_,q=(F@M@F.T).ravel()
# Split rank-one terms in the two signed axis coordinates.
terms=np.linalg.cholesky([[p,r],[r,q]]).T
assert r>0
weights=np.abs(terms).sum(1)**2
u=terms/np.sqrt(weights[:,None])
points=np.vstack([u,-u,[0,0]])
mass=np.r_[weights/2,weights/2,1-weights.sum()]
assert min(mass)>=0
budgets=mass@abs(points)
slack=(.5-budgets[0])/(1-budgets.sum())
x,y=points.T
a=abs(x)+slack*(1-abs(x)-abs(y))
prob=np.stack([a+x,a-x,1-a+y,1-a-y],1)/2
assert prob.min()>-1e-12 and np.allclose(mass@prob,.25)
Z=np.array([[1,1],[-1,-1],[1,-1],[-1,1]])
m=prob@Z
for n in (1,2):
    C=alpha**n*np.eye(2)+(1-alpha**n)*(m.T*mass)@m
    print('resampling lag',n,C)
    if n==1: assert np.allclose(C,A)
    else: assert np.trace(C-A@A)>.002
print('closed target lag 2',A@A)
print('half row',B[0].sum(),'log row',logm(A)[0].sum())
gap=.04*2*.32**3/np.sqrt(2)
print('defect trace lower bound',gap)
eps=.0004
upper=eps*(2+2*np.trace(A)+np.sqrt(2)*.32**2)
assert upper<gap
print('error certificate RHS at .0004',upper)
# Exact closure converse for a nontrivial three-sign graph.
L=np.array([[.9,-.3,.2],[-.3,.5,0],[.2,0,.4]])
X=np.array(list(product([-1,1],repeat=len(L))))
Q=np.zeros((len(X),len(X)))
def add(Y,rate):
    global Q
    P=(Y@X.T==len(L)).astype(float)
    Q+=rate*(P-np.eye(len(X)))
for i in range(len(L)):
    Y=X.copy()
    Y[:,i]*=-1
    add(Y,(2*L[i,i]-abs(L[i]).sum())/2)
    for j in range(i):
        if L[i,j]:
            Y=X.copy()
            Y[:,[i,j]]=int(-np.sign(L[i,j]))*X[:,[j,i]]
            add(Y,abs(L[i,j]))
assert np.allclose(Q,Q.T) and np.allclose(Q@X,-X@L)
for t in (.1,1,2):
    assert np.allclose(X.T@expm(t*Q)@X/len(X),expm(-t*L))
print('three-sign signed swaps verified')
