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
 return -l*(w@(f*(B*np.exp(-l*t)-A)))/(w@g(v)**2*D*(1-1/np.sqrt(5)))
r=minimize(fun,[.577,.344,.375,.3,.842,.04],tol=1e-13)
print(r.x,r.fun,fun(np.round(r.x,3)))
from scipy.optimize import minimize_scalar
a,b,c,d,l,e=np.round(r.x,3)
A=a*a+b*b/2+c*c+.5;B=2*a+b+2*c;D=B+2*2*c+.5*(2*a*b+.5)+1.5*(2*c*b+.5)+b+.25*b*b
g=lambda z:(1-z*z)*(1-d*z*z+e*z**4)
f=(w@(g(x)*g(x+t)))*(2-t)/2
for m in [1,2,3]:
 for q in [0,.1]:
  def val(R):return (R*w@(f*(m*B*np.exp(-R*t*q*0-R*t*loss)*(1-(R*t*q)**2/2)-A)))/(w@g(v)**2)-(1-1/np.sqrt(5))*D
  from scipy.optimize import brentq
  def f0(y):
   global loss
   loss=y
   return -minimize_scalar(lambda z:-val(z),bounds=(0,14),method='bounded').fun
  y=brentq(f0,0,3);print(m,q,y,minimize_scalar(lambda z:-val(z),bounds=(0,14),method='bounded').x)
print(A,B,D)
