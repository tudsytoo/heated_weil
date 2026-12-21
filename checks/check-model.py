"""Independent numerical checks for the entire model in IV.G. Needs NumPy and SciPy."""
import numpy as np
from scipy.special import lambertw
from scipy.integrate import quad
from scipy.stats import irwinhall
q,b=.2,.5
def H(s):
    return 1+q*np.expm1(-b*s)/(b*s)
def Hprime(s):
    return q*(1-(1+b*s)*np.exp(-b*s))/(b*s*s)
def zeros(k):
    return (q+lambertw(-q*np.exp(-q),k))/b
s0=zeros(-1).real
print('M_0',-s0)
assert abs(H(s0))<1e-12
for n in (100,1000,10000,100000):
    k=np.arange(1,n+1)
    z=zeros(k)
    assert np.all(z.real<s0)
    val=(1/(1-s0)+2*np.sum((1/(1-z)).real)-b/2)
    U=n*5
    density=np.sum((z.imag>U)&(z.imag<=2*U)&(-z.real<.1*U))/U
    print('pairs',n,'Poisson error',abs(val-Hprime(1)/H(1)),'vertical density',density)
assert abs(val-Hprime(1)/H(1))<1.e-5
assert abs(density-b/(2*np.pi))<2.e-5
# The real prime analogue integrates -A against descending tents.
for k in (1,2,3):
    def block(n):
        dist=irwinhall(n)
        return q**n*quad(lambda v:(k+1-v)*v/n*dist.pdf(v/b)/b,k,k+1,points=[k+.5],epsabs=1e-17)[0]
    coeff=-sum(block(n) for n in range(1,24))
    zz=np.r_[s0,z[:5000],np.conj(z[:5000])]
    val=-np.real(np.sum(np.exp(k*zz)*(np.expm1(zz)-zz)/zz**2))
    print('block',k,'convolution',coeff,'zeros',val,'error',abs(val-coeff))
    assert abs(val-coeff)<1e-10 and coeff<0
