"""Section 35. Gamma moments of the Section 34 comparison, using interval arithmetic."""
from mpmath import iv
from math import factorial
iv.dps=80
r=iv.mpf
X,a,c=r('2.7'),r('.28'),r('.696222')
e=[r(i)/100 for i in (130,135,140,145,150,170,175,275,280,345,390,395)]
w=[r(i)/10000 for i in (-445,-4207,-8990,-15000,-19335,-15541,4026,-2002,-2669,1217,546)]
def tail(k,d,v):
    return iv.exp(-d*v)*sum((d*v)**j/factorial(j) for j in range(k))/d**k
def moment(k):
    return (-c*(1-tail(k,r(1),e[0]))-tail(k,1+a,e[0])
            +sum(h*(tail(k,1+X,u)-tail(k,1+X,v)) for h,u,v in zip(w,e,e[1:])))
N=19
m=[None]+[moment(k) for k in range(1,N+1)]
m[1]-=r('.5')
A=[r(1)]
for j in range(1,N+1):
    A.append(sum(m[k]*A[j-k] for k in range(1,j+1))/j)
bound=16*iv.exp(r(N))*(2*N+4)**2/(2*N)**N
print('Newton coefficient',A[N])
print('Cauchy cap',bound)
assert abs(A[N])>bound
