"""Connected 2D reflecting combs, synthetic diffusion and finite balanced gradients."""
from diffusion import A,B
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import splu
from scipy.special import ndtr
import numpy as np
from time import time

# Geometry is aligned with meshes h=1/4,1/8,1/16 (micrometres).
def domain(x,h):
    p=(np.arange(round(18/h))+.5)*h-.5
    q=(np.arange(round(4/h))+.5)*h-2
    i,j=np.where((abs(q[None,:])<.25) | (np.min(abs(p[:,None]-x),axis=1)[:,None]<.25))
    pairs=list(zip(i,j))
    pos={z:k for k,z in enumerate(pairs)}
    edges=[(k,pos[z]) for k,(u,v) in enumerate(pairs)
           for z in ((u-1,v),(u+1,v),(u,v-1),(u,v+1)) if z in pos]
    L=coo_matrix((np.ones(len(edges)),tuple(zip(*edges))),shape=(len(i),)*2)
    from scipy.sparse import diags
    return (L-diags(np.asarray(L.sum(1)).ravel())).tocsc()/h**2,p[i]-p[i].mean()

def waveform(ws,amp,dt):
    t=(np.arange(round(60/dt))+.5)*dt
    gap=(60-sum(ws))/(len(ws)-1)
    g=np.zeros_like(t)
    start=0
    for w,a in zip(ws,amp):
        g+=a*np.maximum(0,np.minimum(1,np.minimum(t-start,start+w-t)/.6))
        start+=w+gap
    assert abs(g.sum())<1e-9
    return g

def run(h,dt,D,configs,both=False):
    g=np.column_stack([G*waveform(w,a,dt) for _,w,a,G in configs])
    def calc(C):
        L,X=domain(C,h)
        assert abs(h*h*len(X)-19.5)<1e-9
        lu=splu((eye(len(X),format='csc')-L*(D*dt/2)).astype(complex))
        p=np.ones((len(X),g.shape[1]),dtype=complex)
        for row in g:
            phase=np.exp((.5j*2.67522e-4*dt)*np.outer(X,row))
            p*=phase
            p=2*lu.solve(p)-p
            p*=phase
        return p.mean(0)
    u,v=calc(A),calc(B)
    return (u,v) if both else u-v

def library(G):
    for a in range(4,31,2):
        for b in range(a,61-a,2):
            yield ('pair' if a==b else 'unequal',(a,b),(1,-(a-.6)/(b-.6)),G)
    for a in range(4,21):
        yield ('three',(a,)*3,(.5,-1,.5),G)

if __name__=='__main__':
    configs=list(library(40))+list(library(80))
    best=[]
    for i in range(0,len(configs),24):
        batch=configs[i:i+24]
        best.extend(run(.25,.1,1.,batch))
    rows=[]
    for G in [40,80]:
        for typ in ['pair','unequal','three']:
            for mirror in [False,True]:
                candidates=[i for i,c in enumerate(configs) if c[0]==typ and c[3]==G]
                idx=max(candidates,key=lambda i:abs(best[i].real if mirror else best[i]))
                rows.append((idx,mirror))
    idxs=sorted(set(i for i,m in rows))
    use=[configs[i] for i in idxs]
    print('G pattern widths mirror coarse-gap fine-gap fine-real fine-imag')
    for h,dt in [(.125,.05),(.0625,.05)]:
        print('h',h,'dt',dt,flush=True)
        out=run(h,dt,1.,use)
        for i,mirror in rows:
            d=out[idxs.index(i)]
            f=lambda v:abs(v.real if mirror else v)
            print(configs[i][3],configs[i][0],configs[i][1],mirror,*['%.7f'%v for v in (f(best[i]),f(d),d.real,d.imag)],flush=True)
