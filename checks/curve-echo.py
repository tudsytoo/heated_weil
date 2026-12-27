"""Exact, dependency-free check of the genus-two example in XI-analogues.md."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod

p = 17
INF = p
models = [(0,1,2,5,6), (0,1,3,7,8)]

def leg(a):
    return (pow(a % p, (p-1)//2, p)+1) % p-1

def point_counts(S):
    # The unique point at infinity contributes 1. Extension character = base character of norm.
    assert leg(3) == -1
    return (p+1+sum(leg(prod(x-i for i in S)) for x in range(p)),
            p*p+1+sum(leg(prod((x-i)**2-3*y*y for i in S))
                      for x,y in product(range(p), repeat=2)))

def canonical(S):
    # Normalize each ordered triple of branch points to infinity, zero, one.
    T = S+(INF,)
    def det(a,b):
        return 1 if a == INF else (-1 if b == INF else a-b)
    def image(x,a,b,c):
        return det(x,b)*det(c,a)*pow(det(x,a)*det(c,b), -1, p) % p
    return min(tuple(sorted(image(x,a,b,c) for x in T if x not in (a,b,c)))
               for a,b,c in permutations(T,3))

def multinomial(counts):
    return factorial(sum(counts))//prod(factorial(k) for k in counts)

def energies(S):
    # D ~ E iff D + involution(E) is in |2r infinity|.
    # Each split zero divisor contributes its number of ordered lists.
    f = [prod(x-a for a in S) % p for x in range(p)]
    split = [x for x in range(p) if leg(f[x]) >= 0]+[INF]
    ans = []
    for r in [1,2,3]:
        # Sections with no y term are degree r homogeneous polynomials in the base coordinates.
        total = 0
        for roots in combinations_with_replacement(split, r):
            mult = []
            for x,k in Counter(roots).items():
                mult.extend([2*k] if x == INF or f[x] == 0 else [k,k])
            total += multinomial(mult)
        ans.append(total)
    # Remaining projective sections y - h(x), deg h <= 3.
    # Evaluate f - h^2, divide off linear factors by synthetic division in F_p[x].
    F = [1]
    for a in S:
        F = [(u-a*v) % p for u,v in zip([0]+F,F+[0])]
    for h in product(range(p), repeat=4):
        R = F+[0]
        for i,u in enumerate(h):
            for j,v in enumerate(h):
                R[i+j] = (R[i+j]-u*v) % p
        mult = []
        if R[-1] == 0:
            R.pop()
            mult.append(1)  # pole order five gives one zero in |6 infinity| at infinity
        for x in split[:-1]:
            k = 0
            while len(R)>1:
                Q = R[1:]
                for j in range(len(Q)-2,-1,-1):
                    Q[j] = (Q[j]+x*Q[j+1]) % p
                if (R[0]+x*Q[0]) % p:
                    break
                k += 1
                R = Q
            if k:
                mult.append(k)
        if len(R) == 1:
            assert sum(mult) == 6
            ans[2] += multinomial(mult)
    return ans

if __name__ == '__main__':
    assert canonical(models[0]) != canonical(models[1])
    for S,expected in zip(models, (136296,136746)):
        assert point_counts(S) == (18,318)
        counts = energies(S)
        assert counts == [18,924,expected]
        print('roots', S, 'normalized triple', canonical(S), 'points', point_counts(S),
              'E1 E2 E3', counts)
