"""Finite regression checks for IV.H 16-17 and VI 7, not proofs of analytic inputs."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import factorial, prod
import numpy as np

theta=F(5,14)
z=F(6,5)
assert z*2*theta<1                 # low-prime derivative loss
assert 1-1/z>F(1,7)               # power saving in a prime block
assert 1-F(2,3)-F(1,6)==F(1,6)    # log power before VK loglog loss
for mu in [F(1,3),F(3,5),F(1)]:
    b=2*mu
    print("density exponent",4*mu,"HS sufficient threshold",b)

# In units of a. V=X/(n prod q_i) must admit a dyadic prime block.
for k in [2,3,7,30,100,5001]:
    for initial,offset in product([0,1],[-1,1]):
        v=F(7,2)*k+4-initial-k*(F(7,2)+F(offset,4*k))
        assert F(11,4)<=v<=F(17,4)
# Enumeration with overlapping middle and final prime ranges.
hits=Counter()
for n in [1,2,4,5,9,10]:
    for qs in product([11,13,17,19,23],repeat=4):
        if len(set(qs))==4:
            hits[n*prod(qs)]+=1
assert max(hits.values())==factorial(4)
print("multiplicities",len(hits),max(hits.values()))

# Haar local Euler expansion via exact Schur dimensions, and a check
# of the norm for sums of normalized exponential columns.
for k in range(10):
    from math import comb
    dims=[]
    for i in range(k+1):
        for j in range(i+1):
            l=k-i-j
            if 0<=l<=j:
                dims.append((i-j+1)*(i-l+2)*(j-l+1)//2)
    assert sum(d*d for d in dims)==comb(k+8,8)
print("Cauchy dimensions through degree 9 passed")
for n in [4,8,12]:
    x=n+np.arange(24)/24
    w=x+1j*np.arange(24)*(n+1)**4
    gram=2*np.sqrt(x[:,None]*x[None,:])/(w.conj()[:,None]+w[None,:])
    e=np.linalg.eigvalsh(gram)
    assert e[0]>.9 and e[-1]<1.1
    U=np.linalg.cholesky(gram).conj().T
    d=np.exp(-.25*w)/(2*x)
    A=U@np.diag(d)@U.T
    s=np.linalg.svd(A,compute_uv=False)
    for p in (1,2,4):
        ratio=np.linalg.norm(s,ord=p)/np.linalg.norm(d,ord=p)
        assert e[0]-1e-9<=ratio<=e[-1]+1e-9
    print("separated slab",n,"Gram spectrum",round(float(e[0]),5),round(float(e[-1]),5))
