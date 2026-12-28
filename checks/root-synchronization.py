"""Finite checks of XVII. Requires mpmath."""
from itertools import combinations, product
import mpmath as mp
mp.mp.dps = 65
worst = 0
for a,u,k in product(map(mp.mpf,['0.01','0.4','3','12']),[-1,0,1],[1,2]):
    q=lambda s: 7+mp.acosh(mp.cosh(a)+(mp.cosh(a)-u)*mp.sinh(k*s)**2)**2/k**2
    t=mp.diff(q,0,2)
    ratio=(4*k*k*t-mp.diff(q,0,4))/(3*k*k*t*t)
    expected=mp.nsum(lambda n: 1/(mp.pi**2*n*n+a*a),[1,mp.inf])
    worst=max(worst,abs(expected-ratio))
assert worst < mp.mpf('1e-48')
print("24 independent fourth-jet vs Dirichlet trace comparisons below 1e-48")
def roots(x):
    return [abs(a-b) for a,b in combinations(x,2)]
def check(u,v):
    e=max(map(min,u,v))
    assert min(max(u),max(v))<=3*e
    return min(max(u),max(v))==3*e and e>0
assert check(roots((0,3,2,1)), roots((0,1,-1,2)))
rows=[roots((0,)+x) for x in product(range(-3,4),repeat=3)]
print("A3 grid:",len(rows)**2,"pairs,",sum(check(u,v) for u,v in product(rows,repeat=2)),"nonzero sharp cases")
