"""Check the entrywise correction 1-p*1_{p divides M} using upper triangular
Hecke representatives and numerical odd and even Maass forms."""
from maass import first,Form
from even import even
import numpy as np
from math import sqrt

def test(f):
    x=np.array([.113,.204,.362,.486])
    y=np.full_like(x,1.21)
    base=f.pull(x,y)
    assert max(abs(base))>.01
    for p in [2,3,5,7]:
        lp=f.c[p-1]
        seq=[2.,lp]
        for j in range(2,5):seq.append(lp*seq[-1]-seq[-2])
        for j in range(1,5):
            q=p**j
            vec=np.zeros_like(x)
            # representatives [a,b;0,d], ad=q, 0<=b<d
            for k in range(j+1):
                d=p**k
                a=q//d
                b=np.arange(d)
                weight=1-p*((a%p==0)&(b%p==0)&(d%p==0))
                xx=(a*x[:,None]+b[None,:])/d
                yy=np.broadcast_to((a/d)*y[:,None],xx.shape)
                vals=f.pull(xx.ravel(),yy.ravel()).reshape(xx.shape)
                vec+=vals@weight
            err=max(abs(vec/sqrt(q)-seq[j]*base))
            print(f.t,p,j,err)
            assert err<2e-6
if __name__=='__main__':
    test(Form(*first()))
    test(even())
