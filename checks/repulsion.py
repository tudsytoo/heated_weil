"""Use the strict budget inequality checked by verify-multichannel.py."""
from fractions import Fraction as F
from pathlib import Path
import json
from functools import lru_cache

data=json.loads(Path(__file__).with_name("multichannel.json").read_text())
S=10**15
@lru_cache(None)
def decay(x):
    # Bound exp(-x) by scaling to [0,1] and directed squaring.
    assert x>=0
    n=0
    while x>1:
        x/=2
        n+=1
    term=total=F(1)
    for i in range(1,18):
        term*=-x/i
        total+=term
    lo=int(S*total)
    hi=int(S*(total-term))+1
    for i in range(n):
        lo=lo*lo//S
        hi=(hi*hi+S-1)//S
    return lo,hi

def check(idx,r,Z,X,Y):
    c=data[idx]
    h=F(c['h'])
    d=lambda i:F(c['d'][str(c['channels'][i][0])])
    def kernel(i):
        g=c['factors'][i]
        return [F(sum(x*y for x,y in zip(g,g[j:])),10**16) for j in range(len(g)+1)]
    K=kernel(0)
    deficit=(F(Z)-d(0))*h*h*(K[0]/6+sum(max(x,0)*k for k,x in enumerate(K)))
    assert deficit>=0
    H=kernel(r)
    H=[((8-j)*x+j*y)/8 for x,y in zip(H,H[1:]) for j in range(8)]+[F(0)]
    h/=8
    hats=[]
    for k in range(1,len(H)):
        q=max(-1,1-(F(Y)*h*k)**2/2)
        for j,v in enumerate(H[k-1:k+1]):
            w=v*(q if v>=0 else 1)
            hats.append((w*h/2,h*(k-1+F(j+1,3)),h*(k-1)))
    a=F(0)
    bmax=F(X)-d(r)
    low=F(10)
    while a<bmax:
        b=min(bmax,a*F(3,2)+F(1,16))
        val=sum(w*(decay(b*u)[0] if w>=0 else decay(a*l)[1]) for w,u,l in hats)/S
        low=min(low,val)
        a=b
    print(c["name"],c["channels"][r],Z,X,Y,round(float(low-deficit),7),flush=True)
    return low>deficit

rows=[(2,1,'.19545',60,'.85'),(2,2,'.199',18,'.85'),(2,2,'.19545',100,'.85'),
(2,1,'.205',3,'.65'),(2,2,'.205',7,'.75'),
(2,1,'.20',6,'.75'),(2,2,'.20',13,'.8'),
(2,1,'.198',10,'.8'),(2,2,'.198',19,'.8'),
(2,0,'.205',32,'.95'),
(1,1,'.090',10,'.4'),(1,2,'.090',3,'.35'),(1,0,'.090',24,'.45'),
(3,1,'.05',1,'.25'),(3,3,'.05','.8','.25'),(3,0,'.05',15,'.25')]
assert all([check(*r) for r in rows])
