"""Check local factors and smoothed off-diagonal identity using toy Hecke data."""
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
for lam in [-1.97,-.6,.3,1.5,2.1]:
    t=.14+.15j
    assert abs(1/(1+lam*t+t*t)-(1-lam*t+t*t)/(1+(2-lam**2)*t*t+t**4))<1e-12
def psi(x):
    return np.exp(-1/np.maximum(1-x*x,1e-100))
norm=quad(psi,-1,1)[0]
h=.024
y=4
n=np.arange(1,165)
c=np.cos(3*n)/np.sqrt(n)
x,w=roots_legendre(2000)
p=psi((y+.5+.5*x[:,None]-np.log(n))/h)/(h*norm)
v=h*.5*np.dot(w,(p@c)**2)
K=h*.5*p.T@(w[:,None]*p)
d=np.diag(K)@(c*c)
assert np.max(abs(K[abs(np.log(n[:,None]/n))>2*h]))<1e-13
off=2*sum(np.dot(c[:-r]*c[r:],np.diag(K,r)) for r in range(1,len(n)))
print('energy, diagonal, signed off-diagonal',v,d,off)
assert abs(v-d-off)<1.e-11
