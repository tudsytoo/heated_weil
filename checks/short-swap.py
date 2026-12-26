"""Check VI's short-cell swap independently by counting phases modulo lcm."""
from collections import Counter
from math import gcd,lcm
from fractions import Fraction as F

def phases(a,b,c,D,E):
    # E=D2/D1. The C2 sum is taken modulo D*E as in BC.
    modulus=lcm(D,E)
    return Counter(((a*u+b*pow(u,-1,D)*v)*(modulus//D)
                    +c*pow(v,-1,E)*(modulus//E))%modulus
                   for u in range(D) if gcd(u,D)==1
                   for v in range(D*E) if gcd(v,E)==1)

count=0
for p,D,E in [(3,3,3),(3,6,3),(3,3,6),(3,6,12),(3,9,9),(3,18,9),
              (5,5,5),(5,10,5),(5,5,10),(5,25,25),(7,7,7)]:
    g=gcd(D,E)
    for k in (1,2):
        b=k*D//g
        r2=k*E//g
        assert b*E==r2*D and gcd(b*r2,p)==1
        for a,c in [(1,1),(2,4),(4,2),(8,11)]:
            for s in (-1,1):
                assert phases(s*a,b,p*c,D,E)==phases(s*p*a,b,c,D,E)
                count+=1
print(count,"short-cell phase histograms matched")
# log_T exponents before internal losses. All piecewise affine,
# so also check slopes on the unbounded interval using two points.
for g in map(F,["0","1/2","1","3/2","2","3","100"]):
    y=min(g,(g+1)/2)
    x=2*g-2*y
    assert x+2*y-2*g==0
    assert 4*y-g-x<=3
    assert (g+3-x)/2+2*y-g<=3
    print(g,"two-piece proportion",2*y/(g+3+2*y))
