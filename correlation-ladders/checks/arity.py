"""Exact checks of a strict hierarchy for jointly uniform commuting signs."""
from fractions import Fraction as F
from itertools import product
import numpy as np

for k in range(3,13):
    f=F(1,2**(k-1))
    b=5*f/4
    s=F(3,5)
    c1,c2=b*(1-s),b*(1-s*s)
    assert 0<c1<c2<f and k*b<1
    gap=k*(c2-c1)-k*f/4
    assert gap==k*f/20
    assert k*c2<2*k*c1-k*k*c1*c1 # strictly positive defect along the changing direction
    for j in range(1,k):
        fj=F(1,2**(j-1))
        weight=b/fj
        assert 0<weight<1
        for n in range(9):
            assert fj*(1-(1-weight+weight*s**n))==b*(1-s**n)
    print('k',k,'first coefficient',c1,'second',c2,'gap',gap)
# Check the sharp coefficient in the robust three-sign estimate.
X=list(product([-1,1],repeat=3))
for x,y in product(X,repeat=2):
    m,n=sum(x),sum(y)
    h=lambda a: a if abs(a)==1 else 0
    transverse=3*sum((u-v)**2 for u,v in zip(x,y))-(m-n)**2
    assert 2*(m-n)*(h(m)-h(n))<=transverse
assert 3*F(12,1000)<F(3,80)
print('three-sign robust test passed')
# Dense finite transition matrix check of a proper-subset realization.
for j in range(1,7):
    Z=np.array(list(product([-1,1],repeat=j)),float)
    P=np.eye(len(Z))
    P[0,0]=P[-1,-1]=.8
    P[0,-1]=P[-1,0]=.2
    for n in (1,2,5,13):
        actual=.625*Z.T@np.linalg.matrix_power(P,n)@Z/len(Z)+.375*np.eye(j)
        assert np.allclose(actual,np.eye(j)-1.25*2**(-j)*(1-.6**n)*np.ones((j,j)))
print('binary exchange models passed')
# Rank-two fiber example. The two invariants have common kernel U.
fibers={}
for x in product([-1,1],repeat=4):
    key=(x[0]-x[1],x[0]+x[2]-2*x[3])
    fibers.setdefault(key,[]).append(x)
assert max(map(len,fibers.values()))==2
moves=[]
for points in fibers.values():
    if len(points)==2:
        moves.append(tuple((np.array(points[1])-np.array(points[0]))//2))
assert moves.count((1,1,1,1))==1 and moves.count((1,1,-1,0))==2 and len(moves)==3
print('rank-two fiber multiplicities verified')
