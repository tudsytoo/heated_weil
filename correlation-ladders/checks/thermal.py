"""Synthetic 2D insulated plate. Run with OPENBLAS_NUM_THREADS=1."""
import numpy as np
from scipy.linalg import eigh, qr
from itertools import combinations
rng=np.random.default_rng(39451)
p=8
masks=np.array([np.isin(range(p),z)*.25 for z in combinations(range(p),4)])
# Complementary pairs spend the same total energy in every surface patch.
pairs=np.stack([masks[:35],.25-masks[:35]],1)
choices=np.array(list(combinations(range(35),2)))
patterns=pairs[choices].reshape(-1,4,p)
assert np.allclose(patterns.sum(1),.5) and np.allclose(patterns.sum(2),1)
sensors=np.array(list(combinations(range(p),3)))
grid=np.array([1,4,6])
times=np.array([2.,5.,11.])
def responses(h,depth,half,resistance,diffusivity,loss):
    # Width 16, thickness 6. Local reduction of through-thickness conductance.
    nx,nz=round(16/h),round(6/h)
    ids=np.arange(nx*nz).reshape(nz,nx)
    i=np.r_[ids[:,:-1].ravel(),ids[:-1].ravel()]
    j=np.r_[ids[:,1:].ravel(),ids[1:].ravel()]
    x=(i%nx+.5)*h
    interface=(j-i==nx)&np.isclose((i//nx+1)*h,depth)
    U=np.zeros((nx*nz,p))
    U[ids[0],np.floor((np.arange(nx)+.5)*h/2).astype(int)]=1/np.sqrt(2/h)
    out=[]
    for c in [-100,4,8,12]:
        w=diffusivity/(h*h+resistance*h*(interface&(abs(x-c)<half)))
        L=np.zeros((len(U),len(U)))
        L[i,j]=L[j,i]=-w
        np.fill_diagonal(L,-L.sum(0)+loss)
        lam,Q=eigh(L)
        F=Q.T@U
        out.append(np.einsum('ki,tk,kj->tij',F,np.exp(-np.outer(times,lam)),F)/h)
    return np.array(out)
train=np.stack([responses(1,d,2,5,1,0) for d in (1,2,3)])
test=np.stack([responses(.5,d,w,4.,k,.002) for d in (1.5,2.5) for w in (1.5,2.5) for k in (.87,1.13)])
# Known healthy reference subtracted for the same material, gain and excitation.
def diff(r): return r[:,1:]-r[:,:1]
def signatures(r,P,S):
    return np.einsum('nctij,aj->ncati',diff(r)[:,:,:,S,:],P).reshape(len(r),3,-1)
def evaluate_all():
    H=np.einsum('nctij,baj->bncati',diff(train),patterns)
    energy=(H**2).sum(axis=(3,4))
    return np.stack([energy[...,s].sum(-1).min(axis=(1,2)) for s in sensors],axis=1)
score=evaluate_all()
i,j=np.unravel_index(score.argmax(),score.shape)
g=np.where((sensors==grid).all(1))[0][0]
flash=np.ones((4,p))/p
# QR on healthy-subtracted training responses across all elementary heaters.
_,_,piv=qr(diff(train).transpose(0,1,2,4,3).reshape(-1,p),pivoting=True,mode='economic')
q=np.where((sensors==sorted(piv[:3])).all(1))[0][0]
# Defect selection using surface-to-surface lag 2 and lag 4 on healthy training plate.
def defect_sensor():
    L=responses(1,2,2,0,1,0)[0,0]
    # Compute at 4 separately via double diffusivity at lag 2.
    M=responses(1,2,2,0,2,0)[0,0]
    D=M-L@L
    assert np.linalg.eigvalsh(D).min()>-1e-10
    # Each added surface output captures a row of the propagation from fixed input probes.
    # Use the worst missing output among all eight inputs, including unobserved bulk.
    return np.argmin([np.linalg.eigvalsh(M-L[s].T@L[s])[-1] for s in sensors])
d=defect_sensor()
print('chosen masks (indices start at zero)',[np.flatnonzero(z).tolist() for z in patterns[i]])
print('grid masks (indices start at zero)',[np.flatnonzero(z).tolist() for z in patterns[score[:,g].argmax()]])
print('joint sensors',sensors[j],'QR',sensors[q],'leakage',sensors[d])
sigma=.0006
# Normed matched filter bank. Calibrate one threshold per design on independent noise.
z=rng.standard_normal((12000,36))
u=rng.standard_normal((4000,36))
noise=rng.standard_normal((24,600,36))
def evaluate(P,S):
    F=signatures(train,P,S).reshape(9,-1)
    F=F/np.maximum(np.linalg.norm(F,axis=1,keepdims=True),1e-15)
    cut=np.quantile((z@F.T).max(1),.95)
    fpr=((u@F.T).max(1)>cut).mean()
    X=signatures(test,P,S).reshape(24,-1)/sigma
    a=((X[:,None]+noise)@F.T).reshape(24,-1,3,3).max(2)
    hit=a.max(2)>cut
    correct=(a.argmax(2)==(np.arange(24)%3)[:,None])&hit
    return np.array([fpr,hit.mean(),correct.mean(),hit.mean(1).min(),np.linalg.norm(X,axis=1).min()])
def report(name,arr):
    print('%-23s'%name,' '.join('%.4f'%x for x in arr))
random=rng.choice(len(patterns),80,replace=False)
random_sensors=rng.integers(len(sensors),size=80)
for sigma in (.0006,.002,.004,.006):
    print('sigma',sigma,'columns FPR, detection, detected and localized, worst detection, minimum SNR')
    for name,P,s in [('flash/grid',flash,g),('flash/QR',flash,q),('optimized/grid',patterns[score[:,g].argmax()],g),('optimized/QR',patterns[score[:,q].argmax()],q),('optimized/leakage',patterns[score[:,d].argmax()],d),('joint maximin',patterns[i],j)]:
        report(name,evaluate(P,sensors[s]))
    for name,idx in [('random/grid',np.full(80,g)),('random/QR',np.full(80,q)),('random/random',random_sensors),('random/best sensor',score[random].argmax(1))]:
        R=np.array([evaluate(patterns[a],sensors[b]) for a,b in zip(random,idx)])
        report(name+' mean',R.mean(0))
        report(name+' 90pct',np.quantile(R,.9,axis=0))
# Fixed physical calibration instead of an oracle, with residual gain drift.
# Project out the healthy signal and its diffusivity derivative from each observation.
sigma=.004
ref=np.stack([responses(.5,2,2,0,k,.002)[0] for k in (.99,1,1.01)])
gains=rng.uniform(.97,1.03,(24,600,1))
null_gain=rng.uniform(.97,1.03,(4000,1))
def stress(P,S,project):
    def read(x):
        return np.einsum('ntij,aj->nati',x[:,: ,S,:],P).reshape(len(x),-1)
    h=read(ref)
    H=read(test[:,0])
    G=read(test[:,1:].reshape(-1,3,p,p))
    Q=np.linalg.qr(np.stack([h[1],h[2]-h[0]]).T)[0]
    W=np.eye(36)-Q@Q.T if project else np.eye(36)
    F=signatures(train,P,S).reshape(9,-1)@W
    F/=np.linalg.norm(F,axis=1,keepdims=True)
    # Calibrate on nominal healthy responses plus Gaussian noise only.
    cut=np.quantile((z@F.T).max(1),.95)
    fpr=((u+(null_gain*H[np.arange(len(u))%len(H)]-h[1])/sigma)@F.T).max(1)>cut
    a=((noise+(gains*G[:,None]-h[1])/sigma)@F.T).reshape(24,-1,3,3).max(2)
    hit=a.max(2)>cut
    return [fpr.mean(),hit.mean(),(hit&(a.argmax(2)==(np.arange(24)%3)[:,None])).mean(),hit.mean(1).min()]
print('fixed calibration with drift: FPR, detection, detected and localized, worst detection')
for name,P,s in [('flash/grid',flash,g),('optimized/grid',patterns[score[:,g].argmax()],g),('joint maximin',patterns[i],j)]:
    for proj in (False,True): report(name+(' corrected' if proj else ' raw'),stress(P,sensors[s],proj))
# Post-hoc redesign. Train on coarse-grid templates after calibration projection.
def corrected_scores():
    X=np.einsum('nctij,baj->bncati',diff(train),patterns)
    H=np.einsum('ntij,baj->bnati',ref,patterns)
    for s in sensors:
        F=X[...,s].reshape(len(patterns),9,-1)
        U=H[...,s].reshape(len(patterns),3,-1)
        Q=np.linalg.qr(np.stack([U[:,1],U[:,2]-U[:,0]],2))[0]
        yield ((F*F).sum(2)-((F@Q)**2).sum(2)).min(1)
scores=np.column_stack(list(corrected_scores()))
a,b=np.unravel_index(scores.argmax(),scores.shape)
print('projected design',sensors[b],[np.flatnonzero(z).tolist() for z in patterns[a]])
report('projected design',stress(patterns[a],sensors[b],True))
report('random/QR mean',np.mean([stress(patterns[x],sensors[q],True) for x in random],0))
