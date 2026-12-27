"""Recover both conditional kernels from two increments. No stationarity."""
import numpy as np
from diffusion import A,B
rng=np.random.default_rng(42)
for x in [A,B,np.arange(18)]:
    n=len(x)
    def rows(n):
        a=rng.uniform(.1,1,(n,len(x)))
        return a/a.sum(axis=1,keepdims=True)
    m=rows(1)[0]
    P,Q=rows(n),rows(n)
    D=int(np.ptp(x))
    J=2*D+1
    C=np.zeros((J,J))
    for i in range(n):
        C[np.ix_(x-x[i],x-x[i])]+=m[i]*np.outer(P[i],Q[i])
    C=np.fft.ifft2(np.fft.fft2(C)).real
    # conditional on middle state at maximum, displacements are nonpositive
    z=np.arange(-D,1)[C[-D,np.arange(-D,1)]>1.e-12]
    assert np.array_equal(x-x.max(),z)
    out=[]
    for j in -z:
        a,b=C[:,j].copy(),C[j,:].copy()
        R=np.outer(a,b)/C[j,j]
        out.append((R.sum(),a[z+j]/a.sum(),b[z+j]/b.sum()))
        C-=R
    err=max(np.max(abs(np.array(y)-v)) for y,v in zip(zip(*out),(m,P,Q)))
    print('states',n,'Fourier samples',J*J,'max error %.3g'%err)
    assert err<1.e-10
