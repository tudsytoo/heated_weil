"""3D contact-resistance benchmark. OPENBLAS_NUM_THREADS=1 python checks/plate3d.py"""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from itertools import product,combinations
rng=np.random.default_rng(7721)
idx=np.arange(6*12*12).reshape(6,12,12)
z,y,x=np.indices(idx.shape).reshape(3,-1)+.5
i=np.concatenate([np.take(idx,range(n-1),axis=a).ravel() for a,n in enumerate(idx.shape)])
j=np.concatenate([np.take(idx,range(1,n),axis=a).ravel() for a,n in enumerate(idx.shape)])
F=np.eye(16)[((y//3)*4+x//3).astype(int)]*(z==.5)[:,None]/3
def solve(cx=0,cy=0,d=0,r=0,k=1,R=5,ratio=1):
    hit=(z[i]==d-.5)&(z[j]==d+.5)&(((x[i]-cx)/ratio)**2+((y[i]-cy)*ratio)**2<=r*r)
    w=k/(1+R*hit)
    L=coo_matrix((w,(i,j)),shape=(len(x),)*2).tocsr()
    L=L+L.T
    L=L-diags(np.asarray(L.sum(1)).ravel()+.002)
    U=expm_multiply(L,F,start=0,stop=8,num=9)
    return (F.T@U[[1,3,8]])/9
ref=solve()
der=solve(k=1.01)-solve(k=.99)
train=np.array([solve(a,b,d,2.1)-ref for a,b,d in product([3,6,9],[3,6,9],[2,3])])
cases=list(product([4,8],[4,8],[2,3],[.9,1.1],[.75,4/3]))
test=np.array([solve(a,b,d,1.9,k,4,r) for a,b,d,k,r in cases])
healthy=np.array([solve(k=k) for k in [.9,1.1]])
# Mask pairs include complementary stripe cuts and random balanced patterns.
h=np.arange(16).reshape(4,4)
cuts=[h[:2].ravel(),h[:,:2].ravel(),h[::2].ravel(),h[:,::2].ravel()]
while len(cuts)<72:
    u=np.sort(rng.choice(16,8,replace=False))
    if all(len(np.intersect1d(u,v)) not in (0,8) for v in cuts): cuts.append(u)
pairs=np.array([[np.isin(range(16),u),~np.isin(range(16),u)] for u in cuts],float)/8
def signal(K,P):
    return np.einsum('ntij,aj->nati',K,P).reshape(len(K),-1)
def basis(P):
    return np.linalg.qr(signal(np.stack([ref,der]),P).T)[0]
def project(Y,Q):return Y-Y@Q@Q.T
def design(P):
    H=project(signal(train,P),basis(P))
    return np.min(np.sum(H*H,axis=1))
choices=list(combinations(range(72),2))
def mask(t):return pairs[list(t)].reshape(4,16)
scores=np.array([design(mask(t)) for t in choices])
best=choices[scores.argmax()]
print('training choice',best,'patches',*[cuts[n] for n in best])
print('defect cases',len(cases),'patterns scored',len(scores))
# Fixed per-readout noise plus per-specimen and per-pixel gain errors.
# Each pulse starts after a full thermal reset. Location is nearest of nine templates.
def samples(K,n):
    raw=np.repeat(K,n,axis=0)
    return (raw,rng.uniform(.97,1.03,(len(raw),1,1,1))*rng.uniform(.99,1.01,(len(raw),1,1,16)),
            rng.normal(size=(len(raw),192)))
cal=samples(healthy,1500)
null=samples(healthy,1500)
alt=samples(test,100)
pos=np.array([v[:2] for v in cases]).repeat(100,axis=0)
loc=np.array(list(product([3,6,9],[3,6,9],[2,3])))[:,:2]
def run(P,sigma):
    assert np.allclose(P.sum(0),.25) and np.allclose(P.sum(1),1)
    H=project(signal(train,P),basis(P))
    H/=np.linalg.norm(H,axis=1)[:,None]
    def predict(data):
        K,g,E=data
        X=signal(K,P).reshape(-1,4,3,16)*g
        return (X.reshape(-1,192)-signal(ref[None],P)+sigma*E)@H.T
    cut=np.quantile(predict(cal).max(1),.95)
    fp=(predict(null).max(1)>cut).mean()
    A=predict(alt)
    hit=A.max(1)>cut
    correct=np.linalg.norm(pos-loc[A.argmax(1)],axis=1)<=2
    return np.array([fp,hit.mean(),(hit&correct).mean(),hit.reshape(len(cases),100).mean(1).min()])
random=[choices[a] for a in rng.choice(np.flatnonzero([min(t)>=4 for t in choices]),30,replace=False)]
for sigma in [.0001,.0003,.0006]:
    print('noise',sigma,'false alarm, detection, detected within 2 cells, worst case')
    for name,P in [('flash',np.ones((4,16))/16),('stripes',mask((0,1))),('maximin',mask(best))]:
        print(name,run(P,sigma).round(4))
    out=np.stack([run(mask(t),sigma) for t in random])
    print('random mean',out.mean(0).round(4),'90th',np.quantile(out,.9,axis=0).round(4))
# Post-hoc noise-aware design. New off-grid placements and fresh gain/noise draws.
# Estimate null covariance from a forward model, not from the defect test shots.
def whiten(P,sigma):
    D=signal(der[None],P)[0]*5
    M=signal(ref[None],P)[0]
    pixel=M[:,None]*np.tile(np.eye(16),(12,1))
    U=np.column_stack([D,.03*M/np.sqrt(3),.01*pixel/np.sqrt(3)])
    return np.linalg.cholesky(U@U.T+sigma**2*np.eye(len(D)))
from scipy.linalg import solve_triangular
def filters(P,sigma,templates):
    W=whiten(P,sigma)
    X=solve_triangular(W,signal(templates,P).T,lower=True)
    norms=np.linalg.norm(X,axis=0)
    return solve_triangular(W.T,X/norms,lower=False).T,norms
def improved(P,sigma):
    H,_=filters(P,sigma,train)
    def predict(data):
        K,g,E=data
        X=signal(K,P).reshape(-1,4,3,16)*g
        return (X.reshape(-1,192)-signal(ref[None],P)+sigma*E)@H.T
    cut=np.quantile(predict(cal).max(1),.95)
    fp=(predict(null).max(1)>cut).mean()
    A=predict(alt)
    hit=A.max(1)>cut
    correct=np.linalg.norm(pos-loc[A.argmax(1)],axis=1)<=2
    return np.array([fp,hit.mean(),(hit&correct).mean(),hit.reshape(len(pos)//100,100).mean(1).min()])
sig=.0001
# Average profile per location across depths, reward distinguishability and detectability.
def utility(P):
    F,N=filters(P,sig,train)
    T=signal(train,P)
    R=T@F.T
    wrong=R.copy()
    wrong[np.all(loc[:,None]==loc[None,:],axis=2)]=-np.inf
    return np.mean(np.log(N)+np.log(np.maximum(N-wrong.max(1),1.e-10)))
best2=choices[np.argmax([utility(mask(t)) for t in choices])]
print('noise-aware design',best2,*[cuts[n] for n in best2])
for label in ('original','fresh'):
    if label=='fresh':
        cases=[(a,b,d,k,r) for a,b in [(4,7),(5,4),(7,8),(8,5),(5,8),(7,4)] for d,k,r in product([2,3],[.92,1.08],[.85,1/.85])]
        test=np.array([solve(a,b,d,2,k,4.5,r) for a,b,d,k,r in cases])
        pos=np.array([v[:2] for v in cases]).repeat(100,axis=0)
        alt=samples(test,100)
        null=samples(np.array([solve(k=k) for k in [.92,1.08]]),1500)
    for sigma in [.0001,.0003]:
        print('follow-up',label,sigma,'unwhitened then whitened')
        for name,P in [('flash',np.ones((4,16))/16),('stripes',mask((0,1))),('maximin',mask(best)),('noise-aware',mask(best2))]:
            print(name,run(P,sigma).round(4),improved(P,sigma).round(4))
