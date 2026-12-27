"""Exact polynomial certificates for the two rectangles of IV.H Section 34."""
from sympy import Poly, Rational as Q, symbols, I, factorial, oo
u=symbols('u',real=True)
a=Q(28,100)
def positive(p,l,h):
    assert p.eval(l)>0
    assert p.count_roots(l,h)==0,(l,h,p.intervals(eps=Q(1,1000)))
def prove(X,Y,g,W,s=8):
    w=[Q(j,10**6) for j in W]
    n=len(w)
    F=Poly(sum(b*u**j/factorial(j) for j,b in enumerate(w)),u)
    positive(F,0,oo)
    gain=sum(b*((s/(s+a))**(j+1)-Q(696222,10**6)) for j,b in enumerate(w))-s*w[0]/2
    print("X, Y, g and gain",X,Y,g,float(gain))
    assert gain>Q(16,10000)
    for x,y,l,h in [(a,u,0,g),(a,u,Y,oo),(u,g,a,X),(X,u,g,Y),(u,Y,a,X)]:
        z=Poly(s+x-I*y,u,extension=I)
        p=Poly(0,u,extension=I)
        for j,b in enumerate(w):
            p+=b*s**(j+1)*z**n*Poly(s+x+I*y,u,extension=I)**(n-1-j)
        positive(Poly(p.as_expr().as_real_imag()[0],u),l,h)
prove(Q('3.75'),6,Q('1.8'),[13601,13913,14462,18606,-8648,203391,-806193,2812106,-6368005,10000000,-8063062,-1095156,10000000,-5018733,-8015137,10000000,2839216,-10000000,5142741,-714183,31080],12)
prove(12,18,6,[15871,16147,15716,36226,-31490,366442,415714,-1749666,7617080,-10000000,-414400,10000000,-8567480,3279840],16)
