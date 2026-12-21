import numpy as np
from scipy.optimize import minimize
from scipy.special import roots_legendre
v,w=roots_legendre(55)
t=v+1
x=(v[:,None]+1)*(2-t)/2-1
def fun(p):
 a,b,c,d,l,e=p
 A=a*a+b*b/2+c*c+.5;B=2*a+b+2*c;D=B+2*2*c+.5*(2*a*b+.5)+1.5*(2*c*b+.5)+b+.25*b*b
 g=lambda z:(1-z*z)*(1-d*z*z+e*z**4)
 f=(w@(g(x)*g(x+t)))*(2-t)/2
 return -l*(w@(f*(3*B*np.exp(-l*t)-A)))/(w@g(v)**2*D*(1-1/np.sqrt(5)))
r=minimize(fun,[.577,.344,.375,.3,.842,.04],tol=1e-13)
print(r.x,r.fun,fun(np.round(r.x,3)))
