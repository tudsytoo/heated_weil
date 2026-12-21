"""One-matrix inversion. Requires checks.py, numpy and scipy."""
import numpy as np
from scipy.linalg import eig
from checks import row
def invert(H,R,C,k):
    n=len(H)
    A=H[:-1,:-1]
    a=np.sqrt(np.arange(1,n)*C/R)
    D=H[1:,:-1]*a[:,None]
    D[1:]+=a[:-1,None]*H[:-2,:-1]
    D=(D+D.T)/2
    val,U=np.linalg.eigh(A)
    U=U[:,np.argsort(abs(val))[-2*k:]]
    A=U.T@A@U
    D=U.T@D@U
    z,V=eig(D,A)
    out=[]
    for w,v in zip(z,V.T):
        if w.imag>=0: continue
        t=A@v
        residue=np.outer(t,t)/(v@t)
        r=U.T@row(w,R,C)[:-1]
        template=2*np.pi*np.outer(r,r)
        out.append((w,np.vdot(template,residue)/np.vdot(template,template).real))
    return sorted(out,key=lambda p:p[0].real)
def test(R,noise=0,sep=None):
    C=2
    z=[.5-.38j,1.3-.235j,.25-.12j] if sep is None else [.5-.32j,.5+sep-.32j]
    weights=[3,-2,1][:len(z)]
    X=np.array([row(w,R,C) for w in z])
    H=4*np.pi*(X.T@np.diag(weights)@X).real
    G=np.random.default_rng(43).normal(size=H.shape)
    G=G+G.T
    H+=noise*np.linalg.norm(H,2)*G/np.linalg.norm(G,2)
    data=invert(H,R,C,2)
    if len(data)!=2:
        print(R,noise,sep,'unresolved',data)
        return
    dz=max(abs(w-a) for (w,_),a in zip(data,z))
    dm=max(abs(m-b) for (_,m),b in zip(data,weights))
    print(R,noise,sep,'%.3g %.3g'%(dz,dm),[round(m.real,6) for _,m in data])
    return dz,dm
if __name__=='__main__':
    print('R relative-noise separation max-node-error max-weight-error real-weights')
    for R in (12,20,28,36,44,52):
        result=test(R,1e-12)
        if R==36: assert result[1]<.05
    for sep in (.1,.01,.001,.0001,.00001):
        test(24,1e-9,sep)
