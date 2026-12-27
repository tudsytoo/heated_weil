"""Robust linear readout design on the reflecting phantoms of IX. Run with OPENBLAS_NUM_THREADS=1."""
from reflecting import run
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import CubicSpline

def library(G):
    def add(tag,widths,amps):
        w=np.array(widths)
        a=np.array(amps,float)
        a/=max(abs(a))
        energy=(w-.8)@(a*a)
        g=G*min(1.,np.sqrt(40/energy))
        assert abs(a@(w-.6))<1e-8
        assert max(abs(a))*g<=G+.00001 and energy*g*g<=40*G*G+.01
        return (tag,widths,tuple(a),g)
    P=[('ref',(30,30),(0.,0.),0.)]
    for a in (6,10,14,18,20,22,26,30):
        for b in sorted({a,60-a,(60-a+a)//2}):
            P.append(add('P',(a,b),(1,-(a-.6)/(b-.6))))
    for w in (10,14,18,20):
        for u in (.25,.5,1.25):
            P.append(add('T',(w,)*3,(u,-1,1-u)))
    for w in (8,12,15):
        for v in (-1.,-.5,.5,1.):
            P.append(add('F',(w,)*4,(1,v,-1,-v)))
    return P

def signals(cfg,h,dt,n):
    x=[]
    for D in np.linspace(.75,1.25,n):
        x.append(np.hstack([np.array(run(h,dt,D,cfg[i:i+12],True)) for i in range(0,len(cfg),12)]))
    return CubicSpline(np.linspace(.75,1.25,n),np.array(x).real,axis=0)(np.linspace(.75,1.25,501))

def design(S):
    # For every speed and both endpoint gains, A.c >= l and B.c <= u.
    n=S.shape[-1]
    A,B=np.concatenate([S*.98,S*1.02],axis=0).transpose(1,0,2)
    o=np.ones(len(A))
    z=o*0
    mat=np.vstack((np.c_[-A,A,o,z],np.c_[B,-B,z,-o],np.r_[np.ones(2*n),0,0]))
    sol=linprog(np.r_[np.zeros(2*n),-1,1],A_ub=mat,b_ub=np.r_[np.zeros(2*len(A)),1],
                bounds=[(0,None)]*(2*n)+[(None,None)]*2,options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    assert sol.success
    return sol.x[:n]-sol.x[n:2*n]

def gap(S,c):
    s=S@c
    return np.min(s[:,0]-.02*abs(s[:,0]))-np.max(s[:,1]+.02*abs(s[:,1]))

for G in (40,80):
    cfg=library(G)
    S=signals(cfg,.25,.1,7)
    choices=[]
    for allowed in ('P','PT','PTF'):
        ids=[i for i,v in enumerate(cfg) if not i or v[0] in allowed]
        c=np.zeros(len(cfg))
        c[ids]=design(S[:,:,ids])
        choices.append(c)
    active=np.where(np.max(np.abs(choices),axis=0)>1e-7)[0]
    cfg2=[cfg[i] for i in active]
    test=signals(cfg2,.125,.05,13)
    for a,c in zip(('P','PT','PTF'),choices):
        d=gap(test,c[active])
        print(G,a,'train %.8f refined %.8f'%(gap(S,c),d),flush=True)
        for i in active:
            if abs(c[i])>1e-7:
                t,w,amps,g=cfg[i]
                print('  %+.7f'%(c[i]),t,w,' '.join('%.3f'%(x*g) for x in amps),flush=True)
