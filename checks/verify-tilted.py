"""Exact certificates for the six tilted tests of IV.G and IV.H. Python 3."""
import json
from fractions import Fraction as Q
from pathlib import Path
from math import factorial

def exponential(x):
    assert 0 <= x <= 3
    lo=sum(x**i/factorial(i) for i in range(25))
    return lo,lo+2*x**25/factorial(25)

def check(case):
    Z,h=Q(case['Z']),Q(case['h'])
    omit=case['omit']
    d=[Q('.191'),Q('.191'),Q('.065'),Q('.039')]
    costs=[Q(1,3),Q(1,3),Q('.6'),Q(1)]
    pair=case['pair']
    if pair:
        d.append(d[2])
        costs.append(costs[2])
    assert len(case['factors'])==len(d)
    n=len(case['factors'][0])
    P=[[Q(0)]*(n+1) for _ in d]
    pole=Q(0)
    z1,z2=[Q(0)]*(n+1),[Q(0)]*(n+1)
    for i,*row in case['rows']:
        assert 0<=i<n
        a,b,x,c=[Q(v,10**8) for v in row]
        if pair:
            pole+=h*(a*a+b*b+x*x+c*c)/(1 if i else 2)
            z1[i]+=x*x
            z2[i]+=b*b
            for col,value in zip(P,[2*(2*a+b+2*c)*x,6*b*x,x*x+4*b*c,4*c*x,(3-pair)*x*x]):
                col[i]+=value
            continue
        pole+=h*(a*a+b*b/2+x*x/2+c*c)/(1 if i else 2)
        for col,value in zip(P,[(2*a+b+2*c)*x,b*x,x*x/2+2*b*c,2*c*x]):
            col[i]+=value
    cost=err=gain=Q(0)
    for j,ints in enumerate(case['factors']):
        if omit and j==omit:
            p=P[j]; slopes=[(y-x)/h for x,y in zip(p,p[1:])]
            A=h*sum(map(abs,p)); B=abs(slopes[0])+abs(slopes[-1])+sum(abs(y-x) for x,y in zip(slopes,slopes[1:]))
            print("radius constants",float(A),float(B),float(A*n*h))
            assert A<=Q("1.01") and B<=Q(".30") and A*n*h<=8
            assert not ints
            continue
        assert len(ints)==n
        g=[Q(v,10**8) for v in ints]
        K=[sum((g[k]*g[k+i] for k in range(n-i)),Q(0)) for i in range(n+1)]
        cost+=costs[j]*K[0]
        for i,k in enumerate(K):
            lo,hi=exponential(d[j]*h*i)
            err+=h*max(abs(k*lo-P[j][i]),abs(k*hi-P[j][i]))/(1 if i else 2)
            if i==0:continue
            # Integrated absolute linear interpolation error via second derivative.
            err+=h**3/12*hi*(d[j]**2*max(abs(k),abs(K[i-1]))+2*d[j]*abs(k-K[i-1])/h)
            if j==0:
                # Lower bound at any target depth <= Z. For G depth after rescaling equals Z.
                z=(Z-d[0])*h*i
                for side,a in enumerate((K[i-1],k)):
                    if a<0: gain+=a*h/2*exponential(d[0]*h*i)[1]
                    else:
                        # integral of the tent half times exp(-(Z-d[0])*v)
                        left=z-(Z-d[0])*h
                        isleft=(side==0)
                        # convexity on each half with respect to its tent density
                        node=left+(Z-d[0])*h*Q(1 if isleft else 2,3)
                        gain+=a*h/2/exponential(node)[1]
    # Twice integrating piecewise linear functions against the shifted zeta cosine.
    for k,zeta in enumerate([z1,z2],1):
        slopes=[(y-x)/h for x,y in zip(zeta,zeta[1:])]
        err+=(abs(slopes[0])+abs(slopes[-1])+sum(abs(y-x) for x,y in zip(slopes,slopes[1:])))/(25*k)**2
    margin=gain-pole-cost-err
    print(Z,omit,'gain, pole, disk, error, margin (display only)',*[round(float(z),9) for z in (gain,pole,cost,err,margin)])
    return Z,omit,pair,margin

expected=[('.191',0,0,'.0004'),('.205',1,0,'.007'),('.242',2,0,'.016'),
          ('.292',3,0,'.014'),('.254',0,1,'.005'),('.281',0,2,'.004')]
cases=json.loads(Path(__file__).with_name('tilted.json').read_text())
assert len(cases)==len(expected)
for c,(z,j,p,bound) in zip(cases,expected):
    Z,omit,pair,margin=check(c)
    assert (Q(z),j,p)==(Z,omit,pair) and margin>Q(bound)
# Bound in IV.H, using pi > 3
D=4000000
s=Q(1,8000)
assert 8*s+Q(6,2000)*2*(Q('1.01')+Q('.30'))/3+4*Q('.30')/(3*D*s)<Q('.005')
