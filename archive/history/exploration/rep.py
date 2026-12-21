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
from scipy.optimize import brentq
for y in [.11,.15,.2,.3]:
 def mx(z):
  def cost(p):
   a,b,c,d,R,e=p
   A=a*a+b*b/2+c*c+.5;B=2*a+b+2*c;D=B+2*2*c+.5*(2*a*b+.5)+1.5*(2*c*b+.5)+b+.25*b*b
   g=lambda z:(1-z*z)*(1-d*z*z+e*z**4)
   f=(w@(g(x)*g(x+t)))*(2-t)/2
   return -R*(w@(f*(B*(np.exp(-y*R*t)+np.exp(-z*R*t)*(1-(R*t*.1)**2/2))-A)))/(w@g(v)**2*D*(1-1/np.sqrt(5)))
  r=minimize(cost,[.65,.3,.3,.4,4.,.05],bounds=[(0,2)]*3+[(0,.99),(.1,7.8),(0,1)],tol=1e-10)
  mx.opt=r.x
  return -r.fun-1
 print(y,brentq(mx,.6,500),mx.opt)
