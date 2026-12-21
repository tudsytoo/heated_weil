"""Coherent depth-one coordinate model, two upper terms.
Finite-r gamma integrals use a tridiagonal Gauss-Laguerre rule.
This tests the coordinate approximation. It does not evaluate the omitted
Epstein remainder or the full automorphic series. b(q)=1 is deliberate.
"""
import math, numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import loggamma

pi=math.pi
def logG(s):
    return loggamma(s/2)-s/2*math.log(pi)
def completed(s):
    # Only evaluated for Re s > 50 here.
    return np.exp(logG(s))*sum(k**(-s) for k in range(1,9))
def amplitudes(r,h):
    p=r-h
    u=p-2
    return (np.exp(logG(p))/completed(p+1) if r<250 else
            np.exp(logG(p)-logG(p+1))), (r-1)**2*np.exp(
             logG(u)+logG(u+1)-logG(u+2)-logG(u+3)) * (
             sum(k**(-u-1) for k in range(1,9))/
             (sum(k**(-u-2) for k in range(1,9))*sum(k**(-u-3) for k in range(1,9))))
def kernel(p, rsq, order):
    a=p.real/2
    k=np.arange(order,dtype=float)
    vals,V=eigh_tridiagonal(2*k+a,np.sqrt(k[1:]*(k[1:]+a-1)))
    w=V[0]**2*vals**(1j*p.imag/2)
    w=w/w.sum()
    out=[]
    for chunk in np.array_split(rsq,1+len(rsq)//4096):
        out.append(np.exp(-pi**2*chunk[:,None]/vals)@w)
    return np.concatenate(out)
def arith(L):
    a=np.zeros(L+1)
    for p in range(2,L+1):
        if a[p]: continue
        q=p
        while q<=L:
            a[q::q]+=q*math.log(p)
            q*=p
    return a
def counts(L):
    # length^2, number of signed primitive column vectors with both entries active
    m=L*L
    c=np.zeros(m+1,dtype=np.int64)
    b=np.arange(1,L+1)
    for a in range(1,L+1):
        v=b[(b*b<=m-a*a)&(np.gcd(a,b)==1)]
        c[v*v+a*a]+=4
    d=np.zeros_like(c)
    for i in np.flatnonzero(c):
        d[i::i]+=c[i]*c[1:m//i+1]
    return c,d//2
def check(r,h=0.63+3j,order=96,cut=3):
    X=math.sqrt(r)
    L=math.ceil(cut*X)
    a=arith(L)
    c0,c1=amplitudes(r,h)
    c=c0+c1
    n=np.arange(1,L+1)
    k0=kernel(r-h,n*n,order)
    # k1 by integer squared length so all support types use the same array
    k1=kernel(r-h-2,np.arange(0,L*L+1),order)
    den=2*r**2*abs(c)**2*X**2
    axis=np.dot(a[1:],abs(c0*k0+c1*k1[n*n])**2)*2*r*r/den
    g=np.dot(a[1:],np.exp(-4*pi**2*(n/X)**2))/X**2
    off=0.
    for ix,cm in enumerate(counts(L)):
        placements=[2*r*math.comb(r,2),math.comb(r,2)**2][ix]
        factor=placements*abs(c1/(r-1)**(ix+1))**2/den
        for j in n:
            if a[j]==0:continue
            sq=j*j
            v=k1[sq::sq]
            off+=factor*a[j]*np.dot(cm[1:len(v)+1],abs(v)**2)
    calibrated=axis+off
    crude=calibrated*abs(c/(4*pi*pi))**2
    return r,g,axis,off,calibrated,crude,r*(calibrated-g),r*off
if __name__=="__main__":
    print("r,gaussian,axis,off_axis,coherent,limit_normalized,r_times_error,r_times_off_axis")
    for r in [64,128,256,512,1024,2048,4096,8192,16384,32768,65536,131072]:
        y=check(r)
        if r<=4096:
            u=check(r,order=152,cut=4)
            assert np.max(np.abs(np.array(y[1:6])-u[1:6]))<1e-10
        print(",".join(map(str,y)),flush=True)
