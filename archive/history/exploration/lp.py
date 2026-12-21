import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.chebyshev import chebvander
def solve(N,J):
 I=[(j,k) for j in range(J+1) for k in range(N+1) if (j+k)%2==0]
 D=np.array([(j+1)*.5*(k>0) for j,k in I])
 X=np.r_[np.arange(0,2.51,.035),np.arange(2.6,6,.2),10,30,100]
 Y=np.cos(np.linspace(0,np.pi,121))
 U=[np.ones_like(X),X]
 for j in range(2,J+1):U.append(X*U[-1]-U[-2])
 V=chebvander(Y,N)
 M=np.array([np.outer(U[j],V[:,k]).ravel() for j,k in I]).T
 best=0
 for a in np.arange(1.25,1.86,.05):
  C=np.array([((1-a)*(j==k==0)+(1-1/a)*(j==k==1)) for j,k in I])
  r=linprog(-C,-M,np.zeros(len(M)),A_eq=[D],b_eq=[1],bounds=[(0,None)]*len(I))
  v=-r.fun/(1-1/np.sqrt(5))
  if v>best:best=v;out=[a,[(i,round(float(x),6)) for i,x in zip(I,r.x) if x>1e-7]]
 print(N,J,best,out,flush=True)
for N,J in [(4,4),(8,4),(6,6)]:solve(N,J)
