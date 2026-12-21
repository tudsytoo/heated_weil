import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
C=2
x=.25
y=.8
w=y-1j*x
a=minimize_scalar(lambda a:C*a+(x*x/np.tanh(a/2)-y*y*np.tanh(a/2))/(2*C),bounds=(.001,3),method='bounded',options={'xatol':1e-13})
print(a.fun)
for R in [20,50,100,200,400]:
 n=C*R;s=R/(2*C)
 z=w*np.sqrt(s)
 h=[(s/np.pi)**.25*np.exp(-z*z/2)]
 h.append(np.sqrt(2)*z*h[0])
 for j in range(1,n-1):h.append(np.sqrt(2/(j+1))*z*h[-1]-np.sqrt(j/(j+1))*h[-2])
 h=np.array(h)
 A=np.column_stack((h.real,h.imag))
 r=np.linalg.qr(A,mode="r")
 e=np.linalg.eigvalsh(4*np.pi*r@np.diag([1,-1])@r.T)
 print(R,np.log1p(abs(e))/R)
t=7
print(quad(lambda s:4*np.pi*(2*s**1.5/np.sqrt(np.pi)*w*w*np.exp(-s*w*w)).real*np.sqrt(t)/(2*s**1.5),t/4,t)[0],4*np.sqrt(np.pi*t)*(np.exp(-t*w*w/4)-np.exp(-t*w*w)).real)
