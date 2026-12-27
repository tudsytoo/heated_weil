"""Interval bounds for IV.H Section 20. Requires mpmath."""
from mpmath import iv
from bisect import bisect_right
from fractions import Fraction as Q
iv.dps=30
r=iv.mpf
c=r('.696222')

def kum(a,m,z):
    # M(-a;m-a;z). Tail from n=19 bounded by twice term 18.
    t=total=r(1)
    assert 0<=z and z<1 and m>a and 0<a<2
    for n in range(1,19):
        t*=z*(n-1-a)/(n*(m-a+n-1))
        total+=t
    return total+iv.mpf([-2,2])*abs(t)

def K(y):
    z=r('.464')*y
    return y**(1-2*c)*iv.exp(-z)*kum(2*c,2,z)

# K is decreasing where positive. On the short final piece
# bound M by its endpoint and the positive prefactors separately.
assert K(r('.999'))>0
assert kum(2*c,2,r('.464'))<0
assert r('.999')**(1-2*c)*iv.exp(-r('.464')*r('.999'))*kum(2*c,2,r('.464'))>r('-.000578')
# Piecewise lower bounds for K(1-u/2)/u on [.003,1.77].
u=[3000]
while u[-1]<1770000:
    u.append(min(1770000,101*u[-1]//100))
P=[r(0)]
S=[r(0)]
for i,j in zip(u,u[1:]):
    l,h=r(i)/10**6,r(j)/10**6
    W=K(1-l/2)/h
    assert W>r('.09')
    P.append(P[-1]+(h-l)/W)
    S.append(S[-1]+(h-l)*4/(l*l*W))
def D(t):
    k=bisect_right(u,int(Q(2000000)/t),hi=len(u)-1)
    T=r(t.numerator)/t.denominator
    return c*r('.003')*T+iv.sqrt(2*c*r('.000289')*(T*T*P[k]+(S[-1]-S[k])))

def bound(case):
    if case==1:
        A,z,n,prob=r('1.77'),r('.232'),4,r('.99')
        assert 1-2*c*r('.003')-r('.000289')/r('.09')>prob
    else:
        A,z,n,prob=r('1.46'),r('.28'),5,r('.58')
        assert A**(-2*c)>prob
    v=(1+A)/2
    edge=kum(c,1,A*z)
    assert edge>0 and edge<1
    main=prob*(1-c)*v**(-c)*iv.exp(-v*z)*(1+(edge-1)*v/A)
    h=(A-1)/(2*n)
    grid=[i*50 for i in range(2401)]
    while grid[-1]<10000000:
        grid.append(min(10000000,grid[-1]*101//100))
    err=r(0)
    for i,j in zip(grid,grid[1:]):
        lo,hi=r(i)/1000,r(j)/1000
        d=D(Q(j,1000)) if case==1 else hi*(r(".006") if case==2 else r(".0008"))
        # sinh(d/2)^2 * 2
        C=(iv.exp(d/2)-iv.exp(-d/2))**2/2
        if case==3:
            C+=r('.49')*(iv.exp(d)-iv.exp(-d))/2
        if hi>1:
            assert lo>=1
            C=min(C.b,(8*hi**r('1.4')).b)
        else:
            C=C.b
        if i:
            sinc=min(r(1),(abs(iv.sin(h*iv.mpf([lo.a,hi.b])))/(h*lo)).b)
            vol=(hi-lo)*lo**(c-1)*sinc**n
        else:
            vol=hi**c/c
        err+=vol*C
    tail=8*h**(-n)*r(10000)**(r('2.1')-n)/(n-r('2.1'))
    err=(err+tail)/iv.pi
    print('case',case,'lower',main,'upper',err,flush=True)
    assert main>r(['.0391','.0183','.0183'][case-1])
    assert err<r(['.0350','.0129','.0147'][case-1])
    assert main>err
bound(1)
bound(2)
bound(3)
