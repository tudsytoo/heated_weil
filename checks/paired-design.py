"""Match two readouts across candidate shapes with unknown diffusivity."""
from reflecting import run
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from itertools import combinations_with_replacement
def make(G):
    pairs=[('P',(a,b),(1,-(a-.6)/(b-.6)),G) for a,b in
           [(8,8),(12,12),(16,16),(20,20),(24,24),(28,28),(30,30),(8,48),(16,44),(24,36)]]
    return pairs+[('T',(w,)*3,(.5,-1,.5),G) for w in (8,12,16,18,20)]

def data(cfg,h,dt,n):
    D=np.linspace(.75,1.25,n)
    x=np.array([run(h,dt,d,cfg,True) for d in D])
    # Interpolate each trajectory separately before minimizing over the two speeds.
    return CubicSpline(D,x,axis=0)(np.linspace(.75,1.25,5001))
def scores(Z,ij,mirror):
    vals=Z[:,:,list(ij)]
    if mirror: V=vals.real
    else: V=np.concatenate((vals.real,vals.imag),axis=2)
    dist,id2=cKDTree(V[:,1]).query(V[:,0])
    i=dist.argmin()
    return dist[i]/np.sqrt(2),(i,id2[i])

for G in [40,80]:
    cfg=make(G)
    Z=data(cfg,.25,.1,7)
    selected=[]
    for mirror in [False,True]:
        for kind in ('PP','PT','TT'):
            opts=[ij for ij in combinations_with_replacement(range(len(cfg)),2)
                  if ''.join(cfg[i][0] for i in ij)==kind]
            win=max(opts,key=lambda ij:scores(Z,ij,mirror)[0])
            selected.append((kind,mirror,win))
    idx=sorted({i for _,_,ij in selected for i in ij})
    refined=data([cfg[i] for i in idx],.125,.05,17)
    for kind,mirror,ij in selected:
        d,ab=scores(refined,[idx.index(i) for i in ij],mirror)
        print(G,kind,mirror,*[cfg[i][1] for i in ij], 'coarse %.7f refined %.7f D1 %.5f D2 %.5f'%(
            scores(Z,ij,mirror)[0],d,.75+ab[0]/10000,.75+ab[1]/10000),flush=True)
    # Direct check at the minimizing interpolated pair for the mixed design.
    for kind,mirror,ij in selected:
        if kind!='PT' or mirror: continue
        d,ab=scores(refined,[idx.index(i) for i in ij],False)
        direct=[run(.125,.025,.75+ab[j]/10000,[cfg[i] for i in ij],True)[j] for j in (0,1)]
        check=np.linalg.norm(direct[0]-direct[1])/np.sqrt(2)
        print('mixed check at half time step %.7f'%check)
        assert abs(check-d)<.01*d
