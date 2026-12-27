"""Outward interval checks for the fifth-power cutoff in IV.H."""
from mpmath import iv
iv.dps=28
r=iv.mpf
c=r('.696222')
q=1-c
z=r('.28')
A=r('1.005')
U=r('.30')
def g(t,n=2):
    term=ans=r(1)
    for j in range(n):
        term*=-z*t/(q+j)
        ans+=term
    return ans
def lam(s):
    return r('.211')*iv.exp(-r('1.95')*(s-r('.5')))
def weight(d,s):
    # upper bound for integral of t^(q-1) g(t)/(s-t) up to d
    h=d/s
    term=1
    tot=r(0)
    for j in range(18):
        tot+=term*(1/(q+j)-z*d/q/(q+j+1)+z*z*d*d/(q*(q+1))/(q+j+2))
        term*=h
    return d**q/s*(tot+term/(1-h)/(q+18))
N=500
worst=r(0)
assert g(A,5)>0 and 2*z*A<q+1
assert lam(U)<c
for i in range(N):
    l=U+(A-2*U)*i/N
    h=U+(A-2*U)*(i+1)/N
    cost=lam(l)*weight(h-U,l)/(h**(-c)*g(h,5))
    worst=max(worst,cost.b)
print('maximum single-jump ratio',worst)
assert worst<1
pair=r(0)
for i in range(N):
    l=(A-2*U)*i/N
    h=(A-2*U)*(i+1)/N
    v=A-l
    density=2*iv.log(v/U-1)/v
    pair+=(h**q-l**q)/q*g(l)*density*(c-lam((A+h)/2))**2/4
triple=c**3/3*(A-3*U)**(q+2)/(U**3*q*(q+1)*(q+2))
margin=A**(-c)*g(A,5)-pair-triple
main=q*(1-2*c*U)*margin
n=7
h=(A-1)/(2*n)
T=r(10**7)
eta=r('1.5e-9')
B=2*c*iv.log(A/U)
fac=1+B+B*B/2+B**3/6
err=(1+z*A)*fac/iv.pi*(eta*iv.exp(T*eta)*h**(-1-c)*(1/(1+c)+1/(n-1-c))+
                6*h**(-n)*T**(r('2.1')-n)/(n-r('2.1')))
print('pair, triple, main, error',pair,triple,main,err)
assert main>err
