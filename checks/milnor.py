"""Exact heat moments through Sturm bounds. Integer arithmetic, no dependencies."""
from itertools import product
from math import isqrt, comb
from collections import defaultdict

def mul(p,q,N):
    r=defaultdict(int)
    for i,a in p.items():
        for j,b in q.items():
            if i+j<=N:
                r[i+j]+=a*b
    return {k:v for k,v in r.items() if v}

def column(bits,sign,N):
    # State is doubled coordinate sum, eight times q-degree.
    P={(0,0):1}
    for e,h in zip(bits,sign):
        R=defaultdict(int)
        for (s,j),v in P.items():
            H=isqrt(N-j)
            for u in range(-H+(H+e)%2,H+1,2):
                R[s+u,j+u*u]+=(-v if h and ((u-e)//2)%2 else v)
        P=R
    return {j:v for (s,j),v in P.items() if s==0 and v}

def moments(m,n):
    N=8*n
    ans={d:defaultdict(int) for d in (8,16)}
    for r in range(0,m+1,2):
        bits=[1]*r+[0]*(m-r)
        for a,b in product(range(r+1),range(m-r+1)):
            signs=[1]*a+[0]*(r-a)+[1]*b+[0]*(m-r-b)
            factor=comb(m,r)*comb(r,a)*comb(m-r,b)
            p=column(bits,signs,N)
            for d in (2,4,8,16):
                p=mul(p,p,N)
                if d in ans:
                    for j,v in p.items():
                        ans[d][j]+=factor*v
    for d in ans:
        assert all((j%8==0 or not v) and v%2**m==0 for j,v in ans[d].items())
        ans[d]={j//8:v//2**m for j,v in ans[d].items() if v}
    return mul(ans[8],ans[8],n),ans[16]

def eta(r,s,N):
    assert (r+5*s)%24==0
    p={(r+5*s)//24:1}
    for step,exponent in [(1,r),(5,s)]:
        for i in range(step,N+1,step):
            p=mul(p,{i*j:(-1)**j*comb(exponent,j) for j in range(min(exponent,N//i)+1)},N)
    return p

for m,N in [(2,2),(3,5),(4,12),(5,16)]:
    E,D=moments(m,N)
    dif=[D.get(j,0)-E.get(j,0) for j in range(N+1)]
    if m<5:
        assert not any(dif)
    else:
        f,g=eta(50,14,N),eta(44,20,N)
        assert dif==[10321920*f.get(j,0)+129024000*g.get(j,0) for j in range(N+1)]
    print(m,N,dif)
