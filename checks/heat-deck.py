"""Exact four-probe test on two 16-vertex graphs. Uses no numerical eigenvalues."""
from itertools import combinations, permutations, product
from collections import Counter

V=list(product(range(4),repeat=2))
steps={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
def rook(a,b):
    return a!=b and (a[0]==b[0] or a[1]==b[1])
def shrikhande(a,b):
    return ((a[0]-b[0])%4,(a[1]-b[1])%4) in steps
def census(adj,n):
    return Counter(tuple(int(adj(a,b)) for a,b in combinations(p,2)) for p in permutations(V,n))
for adj in (rook,shrikhande):
    assert all(sum(adj(i,k)*adj(k,j) for k in V)==(6 if i==j else 2) for i in V for j in V)
for n in range(1,4):
    assert census(rook,n)==census(shrikhande,n)
    print('identical ordered adjacency patterns through',n)
def counts(adj):
    return Counter(sum(adj(i,j) for i,j in combinations(S,2)) for S in combinations(V,4))
r,s=counts(rook),counts(shrikhande)
diff=[r[j]-s[j] for j in range(7)]
print('4-cliques',r[6],s[6])
print('edge-count histogram difference',diff)
assert diff==[8,-48,120,-160,120,-48,8]
