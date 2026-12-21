"""Exact certificates for the tilted tests of IV.G and IV.H. Python 3."""
import json
from fractions import Fraction as Q
from pathlib import Path
from math import factorial

def exponential(x):
    assert 0 <= x <= 3
    lo=sum(x**i/factorial(i) for i in range(25))
    return lo,lo+2*x**25/factorial(25)

def check(case,recursive=False):
    Z,h=Q(case['Z']),Q(case['h'])
    omit=case['omit']
    d=[Q('.191'),Q('.191'),Q('.065'),Q('.039')]
    if recursive:
        d=[Q('.192'),Q('.192'),Q('.071'),Q('.042')]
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
        if pair==3:
            pole+=h*(a*a+3*(b*b+x*x)/2+c*c)/(1 if i else 2)
            for col,value in zip(P,[3*(2*a+b+2*c)*x,15*b*x,3*x*x/2+6*b*c,6*c*x,6*x*x]):
                col[i]+=value
            continue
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
            assert abs(p[0])<=[0,Q('.164'),Q('.25'),Q('.426')][omit]
            assert B<=[0,Q('.099'),Q('.168'),Q('.3')][omit]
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

# Auxiliary exclusion via autocorrelation of 1-u^2.
r=Q('.33')
def moment(i):
    return sum(b*Q(2**(i+k+1),i+k+1) for k,b in [(0,1),(2,Q(-5,4)),(3,Q(5,8)),(5,Q(-1,32))])
integral=sum(r**i*moment(i)/factorial(i) for i in range(25))+2*r**25*moment(25)/factorial(25)
assert 2*Q('.707107')**2>1
assert r*(moment(0)-Q('.707107')*integral)>Q('.0428')

single,triple=json.loads(Path(__file__).with_name('recursive.json').read_text())
for case,z,p,bound in [(single,'.192',0,'.00049'),(triple,'.30',3,'.0011')]:
    Z,j,pair,margin=check(case,True)
    assert (Z,j,pair)==(Q(z),0,p) and margin>Q(bound)

# Four repeated frequencies for consecutive scaled gaps <= 1/4.
def alignment(c):
    h=Q(c['h'])
    g=[Q(v,10**8) for v in c['factors'][1]]
    K=[sum((x*y for x,y in zip(g,g[i:])),Q(0)) for i in range(len(g)+1)]
    assert min(K)>=0
    bonus=Q(0)
    for i in range(1,len(K)):
        v=i*h
        cosine=1-v*v/32
        damp=1/exponential(Q('.327')*v)[1] if cosine>=0 else 1
        bonus+=h*(K[i-1]+K[i])/2*cosine*damp
    return bonus*4/15
bonus=alignment(triple)
print('alignment credit',float(bonus))
assert bonus>Q('.003')
z,j,p,margin=check(dict(triple,Z='.301'),True)
assert margin+bonus>0

def rectangle(j,z,X,Y,a,m,b):
    _,omit,_,signal=check(dict(cases[j],Z=z))
    assert omit==j and m%2==0 and m>=2
    W=[0,Q('.164'),Q('.25'),Q('.426')][j]
    B=[0,Q('.099'),Q('.168'),Q('.30')][j]
    mu=[0,Q(1,3),Q('.6'),Q(1)][j]
    c=Q('.708')
    R=max(Q(a,X+a)**(m-2)*Q(a*a,X*(X+a)),
          Q(a*a,Y*Y+a*a)**((m-2)//2)*Q(a,Y))
    J=max(Q(1,X)+Q(b,X*X),Q(1,b)+Q(1,Y)+Q(b,Y*Y))
    upper=W*(m*c/a+(mu+c/a)*R)+B*(mu+c/b)*J
    print('rectangle',j,z,X,Y,'slack',float(signal-upper))
    assert signal>upper
for row in [(1,'.205',180,240,160,8,222),(1,'.20',60,80,52,6,71),
            (1,'.194',30,40,23,4,37),(2,'.205',18,24,18,6,22),
            (3,'.205',20,26,17,6,26),(2,'.242',140,186,118,8,174),
            (3,'.292',350,466,288,10,437)]:
    rectangle(*row)
