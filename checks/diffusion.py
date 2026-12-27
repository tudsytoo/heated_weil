"""Finite-state diffusion MR thought experiment. Not an acquisition protocol.

Units: micrometres, ms, mT/m. Effective signed gradient after RF toggling.
The exchange process is a complete graph, not a model fitted to tissue.
"""
import numpy as np
from scipy.linalg import expm
from scipy.special import ndtr
from collections import Counter
from itertools import product

A = np.array([0,1,4,10,12,17])
B = np.array([0,1,8,11,13,17])
assert Counter((A[:,None]-A).flat) == Counter((B[:,None]-B).flat)
assert not np.array_equal(A,17-B[::-1])

def recover(x, P):
    """Obtain increment law on the lattice and invert a complete Fourier grid."""
    n=len(x)
    D=int(np.ptp(x))
    J=2*D+1
    law=np.zeros((J,J,J))
    for i,j,k,l in product(range(n),repeat=4):
        law[x[j]-x[i],x[k]-x[j],x[l]-x[k]]+=P[i,j]*P[j,k]*P[k,l]/n
    signal=np.fft.fftn(law)
    section=np.fft.ifftn(signal).real[D]
    mass=section.sum()
    u=np.arange(-D,1)
    rows=section[u,:].sum(1)
    supp=u[rows>1e-10]
    C=section[supp[:,None],supp[None,:]-supp[:,None]]
    result=C/C.sum(1,keepdims=True)
    assert np.array_equal(x-x.max(),supp)
    assert np.max(abs(P-result))<1e-10
    print("DFT",J**3,"anchor mass %.7f max row entry error %.3g"%
          (mass,np.max(abs(P-result))))

def generator(tau):
    return (np.ones((6,6))/6-np.eye(6))/tau

def prop(x, M, g, w, steps, ramp):
    # A trapezoid with two ramps of duration ramp each. Midpoint stepping.
    D=1j*2.67522e-4*g*np.diag(x)
    if ramp==0:
        return expm((M+D)*w)
    U=np.eye(6,dtype=complex)
    for j in range(steps):
        U=U@expm((M+D*((j+.5)/steps))*(ramp/steps))
    return U@expm((M+D)*(w-2*ramp))@U.T

def signal(x,shape,w,G=80,tau=20,steps=8,ramp=.6,T=60):
    assert abs(sum(shape))<1e-12 and w>=2*ramp and w*len(shape)<=T
    M=generator(tau)
    F=expm(M*((T-w*len(shape))/(len(shape)-1)))
    p=np.ones(6)/6
    cache={}
    for j,a in enumerate(shape):
        if a not in cache:
            cache[a]=prop(x-x.mean(),M,G*a,w,steps,ramp)
        if j: p=p@F
        p=p@cache[a]
    return p.sum()

def gap(shape,w,**options):
    return signal(A,shape,w,**options)-signal(B,shape,w,**options)

def accuracy(d,n=16,sigma=.03):
    # Equal priors, known means, independent per-quadrature Gaussian noise.
    return ndtr(abs(d)*np.sqrt(n)/(2*sigma))

if __name__=='__main__':
    for x in [A,B]:
        recover(x,expm(20*generator(20)))
    patterns=[(1,-1),(.5,-1,.5),(1,-1,-1,1),(1,-1,1,-1)]
    print('lobes, chosen width ms, real/imag gap, aligned and mirror-mixture accuracy, best mirror gap and width')
    for p in patterns:
        vals=[(w,gap(p,w)) for w in range(2,60//len(p)+1)]
        w,d=max(vals,key=lambda item:abs(item[1]))
        w2,q=max(vals,key=lambda item:abs(item[1].real))
        assert abs(d-gap(p,w,steps=64))<2e-5
        print(p,w,'%.7f %+.7fi %.4f %.4f %.7f %d'%(
            d.real,d.imag,accuracy(d),accuracy(d.real),abs(q.real),w2))
        if len(p)<=3:
            for G,tau in [(40,20),(80,10),(80,40)]:
                z=gap(p,w,G=G,tau=tau)
                print('  G=%g tau=%g gap %.7f accuracy %.4f'%(G,tau,abs(z),accuracy(z)))

def unequal_two(x,w1,w2,G=80,tau=20,steps=8,ramp=.6,T=60):
    M=generator(tau)
    area=G*(min(w1,w2)-ramp)
    u=prop(x-x.mean(),M,area/(w1-ramp),w1,steps,ramp)
    v=prop(x-x.mean(),M,-area/(w2-ramp),w2,steps,ramp)
    return np.sum(u@expm(M*(T-w1-w2))@v)/6

if __name__=='__main__':
    for G in (40,80):
        vals=[(u,v,unequal_two(A,u,v,G)-unequal_two(B,u,v,G))
             for u in range(2,31) for v in range(u,61-u)]
        u,v,d=max(vals,key=lambda t:abs(t[-1]))
        print('asymmetric two G=%d widths %d %d gap %.7f accuracy %.4f best mirror %.7f'%(
            G,u,v,abs(d),accuracy(d),max(abs(t[-1].real) for t in vals)))
        vals=[(w,gap(patterns[1],w,G=G)) for w in range(2,21)]
        w,d=max(vals,key=lambda t:abs(t[-1]))
        print('three G=%d width %d gap %.7f accuracy %.4f'%(G,w,abs(d),accuracy(d)))
