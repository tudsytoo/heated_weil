"""Ridge pencil test on the flat square torus of side 2*pi. Python 3, NumPy."""
import numpy as np
from itertools import product
rng=np.random.default_rng(2718)
t=.5
m=30
x=np.array(list(product(np.arange(m)*2*np.pi/m,repeat=2)))
k=np.array(list(product(range(-16,17),repeat=2)))
lam=(k*k).sum(1)
F=np.exp(1j*x@k.T)/(2*np.pi)
def kernel(s):
    return ((F*np.exp(-s*lam))@F.conj().T).real
G=kernel(t)
L=np.sqrt((lam*np.exp(-t*lam)).sum())/(2*np.pi)
cap=2
j=sum(lam<=cap)
b=L*np.pi*np.sqrt(2)/m*2*np.pi*np.exp(t*cap/2)
print('m',m,'rank',j,'b %.6f'%b)
assert b<1
for delta in (1.e-4,.01):
    def noise():
        A=rng.normal(size=G.shape)
        A=A+A.T
        return delta*A/np.max(abs(np.linalg.eigvalsh(A)))
    w,U=np.linalg.eigh(G+noise())
    for tau in (.1,.5,1.,2.):
        mu=np.exp(-tau*cap)
        H=U.T@(kernel(t+tau)+noise())@U
        for gamma in (5*delta,delta*(1+1/mu)):
            a=gamma*(2*np.pi/m)**2*np.exp(t*cap)/(1-b)**2
            v=1/np.sqrt(w+gamma)
            est=np.linalg.eigvalsh(v[:,None]*H*v)[-j]
            # global bound plus sharpened result using exact Fourier grid alias weights
            low=max(0,mu*(1-b*b)-delta*a/gamma)/(1+a*(1+delta/gamma)) if mu*(1-b*b)>delta*a/gamma else -delta/(gamma-delta)
            p=(m/(2*np.pi))**2*np.exp(-t*cap)
            # trial subspace: first j discrete Fourier modes, alias leakage
            tail=max(np.exp(-t*lam[((k-q)%m==0).all(axis=1)&(lam>cap)]).sum()
                     for q in k[lam<=cap])*(m/(2*np.pi))**2
            tight=(mu*p-delta)/(p+tail+gamma+delta)
            upper=max(mu,delta/(gamma-delta)) # coarse only
            assert low<=est<=upper+1e-10 and est>=tight-1e-10
            print('ridge/delta %.4f delta %.5g tau %.2f true %.6f estimate %.6f net_lower %.6f grid_lower %.6f upper %.6f'%
                  (gamma/delta,delta,tau,mu,est,low,tight,upper))
