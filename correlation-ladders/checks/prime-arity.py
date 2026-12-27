"""Three actual order-five characters of a common conductor, in exponent notation."""
from itertools import combinations, product
import numpy as np
q=[11,31,41]
def phases(p):
    g=next(a for a in range(2,p) if len({pow(a,i,p) for i in range(p-1)})==p-1)
    v=np.full(p,-1)
    for i in range(p-1):v[pow(g,i,p)]=i%5
    return v
A=np.eye(3,dtype=int)+1
B=A.copy()
B[2]=A[0]+A[1]
def compare(X):
    a,b=X@A.T%5,X@B.T%5
    def tv(s):
        def hist(Y):return np.bincount(Y[:,s]@5**np.arange(len(s)),minlength=5**len(s))
        return np.abs(hist(a)-hist(b)).sum()/(2*len(X))
    assert np.all((b[:,0]+b[:,1]-b[:,2])%5==0)
    return [max(tv(s) for s in combinations(range(3),j)) for j in (1,2,3)]
unit=compare(np.array(list(product(range(5),repeat=3))))
assert unit==[0,0,.8]
print('conductor',np.prod(q),'unit TV by order',unit)
sieve=np.ones(1000001,bool)
sieve[:2]=False
for i in range(2,1001):
    if sieve[i]: sieve[i*i::i]=False
sieve[q]=False
pr=np.flatnonzero(sieve)
X=np.array([phases(p)[pr%p] for p in q]).T
for limit in [10000,100000,1000000]:
    print(limit,'primes',sum(pr<=limit),'TV',np.round(compare(X[pr<=limit]),6))
# Exact parity check after multiplying by an independent common fair sign.
from itertools import product
from collections import Counter
for k in (3,4,5,6):
    cube=list(product((-1,1),repeat=k))
    signs=[tuple(s*x for x in a) for a in cube if np.prod(a)==1 for s in (-1,1)]
    def hist(rows,omit):
        return Counter(tuple(x for i,x in enumerate(row) if i!=omit) for row in rows)
    assert all(hist(cube,i)==hist(signs,i) for i in range(k))
    tv=sum(abs(1-Counter(signs)[a]) for a in cube)/(2*len(cube))
    assert tv==(0 if k%2 else .5)
    print('common sign k',k,'full TV',tv)
