import numpy as np
from scipy.optimize import minimize
def mat(n,d):
 I=[(j,k) for j in range(d+1) for k in range(n+1) if (j+k)%2==0]
 M=np.zeros((2*d+1,2*n+1,len(I),len(I)))
 for i,(j,k) in enumerate(I):
  for l,(a,b) in enumerate(I):
   for h in [k+b,abs(k-b)]:
    M[abs(j-a):j+a+1:2,h,i,l]+=.5
 D=np.einsum('j,jkrs->rs',np.arange(1,2*d+2)*.5,M[:,1:])
 return I,M,D
for d in [1,2,3,4]:
 I,M,D=mat(6,d)
 def fun(x):
  a,b=x@M[0,0]@x,x@M[1,1]@x
  return -(np.sqrt(max(b,a))-np.sqrt(a))**2/(x@D@x)/(1-1/np.sqrt(5))
 x=np.array([1. if k+j==1 else .05 for j,k in I])
 # odd parity instead
 x=np.array([1 if k+j==2 else .05 for j,k in I])
 r=minimize(fun,x,bounds=[(0,10)]*len(x),tol=1.e-13)
 print(I,-r.fun,np.round(r.x/max(r.x),5))
