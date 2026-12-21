import numpy as np, math
I=1/24+1/(32*math.pi**2); J=math.pi**2/30+3/(32*math.pi**2)
for h in range(1,8):
 x=h/I**.5
 H=[1,x]
 for i in range(1,h): H.append(x*H[-1]-i*H[-2])
 v=[H[i]**2/math.factorial(i) for i in range(h+1)]
 y=np.arange(1,20001)/20000
 U=sum(v[j]*y**(2*j) for j in range(h+1))
 V=sum(v[j]*(j*j+j*(J/I-1))*y**(2*j-2) for j in range(1,h+1))
 K=sum(v)
 print(h, 'single',1/K, 'max',((K+1)/2+np.sqrt(U*V).mean())/K**2, 'old', math.prod(range(1,2*h,2))*(1+math.sqrt(J/I))/2*(I/h**2)**h)
