from math import gcd
from itertools import product
from rank_one import counts
import numpy as np
for L in range(2,10):
    ref=counts(L)
    for i,m in enumerate([2,4]):
        raw=np.zeros(L**2+1,dtype=int)
        a=[n for n in range(-L,L+1) if n!=0]
        for v in product(a,repeat=m):
            n=sum(x*x for x in v)
            if n>L**2 or gcd(*v)!=1:continue
            if m==4 and v[0]*v[3]!=v[1]*v[2]:continue
            raw[n]+=1
        assert np.array_equal(ref[i],raw)
print('All primitive support counts agree with direct enumeration.')
