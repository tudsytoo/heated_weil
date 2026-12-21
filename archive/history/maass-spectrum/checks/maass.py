"""Numerical experiment with the first odd level-one Maass form.
Uses a starting bracket around 9.533695. Refines t with odd Fourier
collocation under inversion, then uses horocycle pullback and FFT.
No imported tables of Hecke eigenvalues. Non-interval floating-point test.
Run with OPENBLAS_NUM_THREADS=1 to avoid excessive thread overhead.
"""
import numpy as np
from numpy import pi
from scipy.special import digamma
from scipy.integrate import quad
from scipy.optimize import brentq
from numpy.polynomial import Chebyshev
import math,sys
from pathlib import Path
def K(t,x):
    # K_it(x) exp(pi t/2), shifted full line integral, conjugate symmetry
    v=np.arange(150)*.04
    phi=1.1
    b=np.exp(1j*t*v+(pi/2-phi)*t)*.04
    b[0]*=.5
    return np.real(np.exp(-np.asarray(x)[...,None]*np.cosh(v+1j*phi))@b)
def collocate(t,M=11,y=.45):
    # x and x'=-x/(x^2+y^2); y'>.99 for these x
    n=np.arange(1,M+1)
    x=(np.arange(3*M)+.5)/(6*M)
    z=-1/(x+1j*y)
    L=np.sqrt(y)*np.sin(2*pi*np.outer(x,n))*K(t,2*pi*y*n)
    R=np.sqrt(z.imag)[:,None]*np.sin(2*pi*np.outer(z.real,n))*K(t,2*pi*np.outer(z.imag,n))
    B=L-R
    scale=np.linalg.norm(B[:,1:],axis=0)
    a=np.linalg.lstsq(B[:,1:]/scale,-B[:,0],rcond=None)[0]/scale
    return np.r_[1.,a], (B@np.r_[1.,a])@np.sin(2*pi*x)
def first():
    t=brentq(lambda t:collocate(t)[1],9.5335,9.5339,xtol=1e-14)
    c,_=collocate(t)
    return t,c
class Form:
    def __init__(self,t,c):
        self.t=t
        self.c=c
        # piecewise Chebyshev interpolation of the scaled Bessel function
        self.parts=[(a,b,Chebyshev.interpolate(lambda x:K(t,x),42,domain=[a,b]))
                    for a,b in [(5.4,11),(11,20),(20,33),(33,56)]]
    def k(self,x):
        x=np.asarray(x)
        y=np.zeros_like(x)
        for a,b,h in self.parts:
            m=(x>=a)&(x<b)
            if m.any(): y[m]=h(x[m])
        return y
    def pull(self,x,y):
        z=x+1j*y
        z.real-=np.round(z.real)
        for _ in range(100):
            m=abs(z)<1
            if not m.any():break
            v=-1/z[m]
            v.real-=np.round(v.real)
            z[m]=v
        assert min(z.imag)>.866
        vals=np.zeros_like(x)
        for n,a in enumerate(self.c,1):
            v=2*pi*n*z.imag
            m=v<56
            if m.any():vals[m]+=a*np.sin(2*pi*n*z.real[m])*self.k(v[m])
        return np.sqrt(z.imag)*vals
    def coeff(self,level,cap=15.0):
        N=2**level
        coeff=np.zeros(N+1)
        for j in range(0,level+1):
            M=2**j
            y=cap/(2*pi*M)
            size=8*M
            vals=np.zeros(size)
            for start in range(0,size,2**17):
                end=min(start+2**17,size)
                vals[start:end]=self.pull(np.arange(start,end)/size,y)
            idx=np.arange(M//2+1,M+1)
            sine=-2*np.fft.rfft(vals).imag[idx]/size
            coeff[idx]=sine/(np.sqrt(y)*self.k(2*pi*y*idx))
        return coeff
    def logder(self,s=1):
        # A(y)=sum n lambda(n) K_it(2 pi n y) times common scaling
        # A(y)=-y^(-3) A(1/y) by differentiating f(z)=f(-1/z) in x
        n=np.arange(1,len(self.c)+1)
        def A(y):return (n*self.c)@K(self.t,2*pi*y*n)
        L=quad(lambda y:A(y)*(y**s-y**(1-s)),1,13,epsabs=1e-13)[0]
        Lp=quad(lambda y:A(y)*math.log(y)*(y**s+y**(1-s)),1,13,epsabs=1e-13)[0]
        return Lp/L+math.log(pi)-digamma((s+1+1j*self.t)/2).real
def primepowers(c):
    N=len(c)-1
    p=np.ones(N+1,bool)
    p[:2]=False
    for k in range(2,int(np.sqrt(N))+1):
        if p[k]:p[k*k::k]=False
    b=np.zeros(N+1)
    for k in np.where(p)[0]:
        q=int(k)
        while q<=N:
            b[q]=np.log(k)*(c[q]-(c[q//(k*k)] if q>k else 0))
            q*=int(k)
    return b
def check(c):
    for p in [2,3,5,7,11,13]:
        a=np.arange(1,(len(c)-1)//p+1)
        diff=c[p]*c[a]-c[p*a]
        diff[p-1::p]-=c[a[p-1::p]//p]
        print('Hecke residual p, max, rms',p,max(abs(diff)),np.mean(diff**2)**.5)
def run(level):
    from family import w
    t,c=first()
    print('spectral parameter',repr(t),'low collocation',c[:6],flush=True)
    F=Form(t,c)
    v=F.coeff(level)
    print('first 10 FFT',v[1:11],flush=True)
    check(v)
    alt=F.coeff(min(14,level),14.)
    print('different-height max mismatch',max(abs(v[:len(alt)]-alt)))
    d=F.logder()
    print('Lprime/L(1)',d,'predicted boundary',-d/(8*pi))
    b=primepowers(v)
    q=np.where(b!=0)[0]
    print('X,Gaussian,off_axis_rescaled,boundary_error')
    for j in range(5,level):
        X=2**j
        a=q[q<=2*X]
        S=w(a/X)
        z=2*np.dot(b[a]/a,S**2)
        print(X,np.dot(b[a],S)/X,z,z+d/(8*pi),flush=True)
    return v
if __name__=='__main__':
    v=run(int(sys.argv[1]) if len(sys.argv)>1 else 16)
    if len(sys.argv)>2:np.save(sys.argv[2],v)
