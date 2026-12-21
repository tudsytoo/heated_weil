"""Independent synthetic tests for Papers B and C. Requires numpy and scipy."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import gammaln, logsumexp
from scipy.integrate import quad

def rate(w,C):
    return minimize_scalar(lambda a:C*a+(w.imag**2/np.tanh(a/2)-w.real**2*np.tanh(a/2))/(2*C),bounds=(.00001,5),method='bounded').fun
def row(w,R,C):
    s=R/(2*C)
    z=w*np.sqrt(s)
    v=[(s/np.pi)**.25*np.exp(-z*z/2)]
    v.append(np.sqrt(2)*z*v[0])
    for j in range(1,C*R-1):
        v.append(np.sqrt(2/(j+1))*z*v[-1]-np.sqrt(j/(j+1))*v[-2])
    return np.array(v)

def check_spectral():
    nodes=[.5-.38j,1.3-.235j,.25-.12j]
    weights=[3,-2,1]
    C=2
    print("rates", [rate(w,C) for w in nodes])
    for R in [8,16,24,32,40]:
        E=np.array([row(w,R,C) for w in nodes])
        U=np.column_stack([x for v in E for x in (v.real,v.imag)])
        b=np.linalg.qr(U,mode='r')
        J=np.diag(np.kron(weights,[1,-1]))
        vals=np.linalg.eigvalsh(4*np.pi*b@J@b.T)
        # The determinant uses the complex evaluation Gram matrix.
        products=[1.]
        for k in (1,2):
            V=np.vstack([x for v in E[:k] for x in (v,v.conj())])
            ld=np.linalg.slogdet(V@V.conj().T)[1]
            products.append(np.exp(.5*(np.log(-vals[:k]).sum()+np.log(vals[-k:]).sum()-2*k*np.log(2*np.pi)-ld)))
        estimated=np.array(products[1:])/products[:-1]
        print(R,estimated)
    assert max(abs(estimated-[3,2])) < .002

def check_inverse():
    # Toy L(s)=(1-2**(rho-s))**m. u=Im rho, x=Re rho-1/2.
    m=3
    x=.3
    d=np.log(2)
    for T in [50,200,800,3200]:
        j=np.arange(int((2*x*T+20*np.sqrt(T))/d)+1)
        real=logsumexp(gammaln(j+m)-gammaln(j+1)-gammaln(m)+x*d*j-(d*j)**2/(4*T))
        lead=.5*np.log(4*np.pi*T)+T*x*x+(m-1)*np.log(2*T*x)-gammaln(m)-m*np.log(d)
        ratio=np.exp(real-lead)
        print(T,ratio)
    assert abs(ratio-1)<.005

def check_variance():
    I=lambda f:quad(lambda x: np.exp(-x)*f(x),0,np.inf)[0]
    a=lambda x:1-x
    b=lambda x:(3*x-x*x)/2
    moments=[I(lambda x:a(x)**2),I(lambda x:a(x)*b(x)),I(lambda x:b(x)**2),I(lambda x:(2*b(x)-a(x))**2)]
    print('moments',moments)
    assert np.allclose(moments,[1,.5,1.5,5])
if __name__=='__main__':
    check_spectral()
    check_inverse()
    check_variance()
