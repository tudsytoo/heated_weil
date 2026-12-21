"""Deterministic Hecke coefficient moments. No spectral eigenform sampling."""
import numpy as np
from math import pi, log, sqrt, gamma
from scipy.special import zeta
from scipy.integrate import quad
def w(x):
    v=np.asarray(x,float)
    a=v.ravel()
    y=np.zeros_like(a)
    lo=a<0.12
    u=a[lo]
    y[lo]=1/(4*sqrt(pi))-u/2
    for k in range(1,4):
        y[lo]+=np.exp(-(k/(2*u))**2)/(2*sqrt(pi))
    u=a[~lo]
    for k in range(1,10):
        y[~lo]+=u*np.exp(-(2*pi*k*u)**2)
    return y.reshape(v.shape)
def stats():
    g=gamma(.75)*zeta(1.5)/(4*(4*pi*pi)**.75)
    B=(zeta(1.5,.25)-zeta(1.5,.75))/8
    c=(zeta(1.5)*B-zeta(3))/(32*pi**2.5)
    d=quad(lambda x: log(x)*float(w(x))**2,0,2,epsabs=1e-13)[0]
    assert abs(quad(lambda x: float(w(x*x)),0,2,epsabs=1e-12)[0]-g)<1e-11
    assert abs(quad(lambda x: float(w(x))**2,0,2,epsabs=1e-12)[0]-c)<1e-11
    print('mean_bias,variance_leading,variance_second',-g,c,d)
    for ratio in [1,2,4,8,16,32,64]:
        cov=quad(lambda x: float(w(x))*float(w(x/ratio)),0,2,epsabs=1e-12)[0]/sqrt(ratio)
        print("scale ratio, correlation",ratio,cov/c)
    return g,c,d
def prime_list(n):
    tab=np.ones(n+1,dtype=bool)
    tab[0:2]=False
    for k in range(2,int(sqrt(n))+1):
        if tab[k]:tab[k*k::k]=False
    return np.flatnonzero(tab)
def sums(X,primes):
    p=primes[primes<=X*2]
    bias=-np.sum(np.log(p)*w(p.astype(float)**2/X))/sqrt(X)
    val=0.
    q=p.copy()
    while len(q):
        # Hecke coefficient on lambda(q): combine q with q*p^2
        val+=np.sum((np.log(p)*(w(q/X)-w(q/X*p*p)))**2)
        good=q<=2*X//p
        q=q[good]*p[good]
        p=p[good]
    return bias,val/X
if __name__=='__main__':
    import sys
    g,c,d=stats()
    lim=int(sys.argv[1]) if len(sys.argv)>1 else 7
    primes=prime_list(2*10**lim)
    print('X,normalized bias,variance/log X,variance minus leading,discrepancy from 2 terms')
    for k in range(3,lim+1):
        x=10**k
        b,v=sums(x,primes)
        print(x,b,v/log(x),v-c*log(x),v-c*log(x)-d,flush=True)
