"""Rational certificates for IV.H: paired support and companion thresholds."""
from fractions import Fraction as Q
from math import factorial, comb
def atan(q):
    return sum(Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(22))
pi=16*atan(5)-4*atan(239)
N=512
D=10**10
assert abs(pi-Q('3.14159265358979323846'))<Q(1,10**19)
assert Q(22,7)**32/factorial(32)<Q(1,10**18)
def grid(i):
    t=Q('3.14159265358979323846')*i/N
    return int(D*sum((-t*t)**j/factorial(2*j) for j in range(16)))
cs=[grid(i) for i in range(N+1)]
def cos(i):
    i%=2*N
    return cs[min(i,2*N-i)]
# A2 A4 A6 T S C, all in millionths
rows=[
(495200,-47255,2796,0,0,0),
(631358,-121713,13115,-151192,0,0),
(619405,-162812,22447,0,185184,0),
(106629,220042,100,0,0,511801),
(596376,-193887,30726,243309,282240,0),
(153901,223421,100,-131549,0,595070),
(249451,117217,100,0,260686,471399),
]
def phase(row):
    a,b,c,t,s,r=row
    M=4 if row==rows[-1] else 3
    hxx=2*abs(a)+12*abs(b)*M**2+30*c*M**4+2*abs(s)+6*M*abs(r)
    htt=(10**6+9*abs(t))*M+4*abs(s)*(M*M-1)+abs(r)*(M**3+2*M)
    poly=[-10**6-abs(t)-2*abs(r),2*a-2*abs(s),-3*abs(r),4*b,0,6*c]
    assert all(sum(comb(i,j)*v*M**(i-j) for i,v in enumerate(poly) if i>=j)>=0 for j in range(6))
    xs=[(u,(u*u-10**6)*10**12,(u**3-2*10**6*u)*10**9,
         (a*(u*u-10**6)*10**12+b*(u**4-2*10**12)*10**6+c*(u**6-5*10**18))*D)
        for u in range(1000*M+1)]
    value=0
    for i in range(N//2+1):
        z=cos(i)
        h=(10**6*z+t*cos(3*i))*10**15
        k=s*cos(2*i)
        l=r*z
        val=min(e+k*w-abs(h*u+l*v) for u,w,v,e in xs)
        value+=val*(1 if i in (0,N//2) else 2)
    err_cos=Q((10**6+abs(t))*M+abs(s)*(M*M-1)+abs(r)*(M**3+2*M),10**6)*Q(2,D)
    assert err_cos<Q(1,10**7)
    return -Q(value,N*D*10**24)+Q(hxx,8*10**12)+Q(htt,8*10**6)*(Q(22,7)/N)**2+Q(1,10**7)
caps=['.696222','.6828','.6102','.649','.5637','.621','.4992']
for row,cap in zip(rows,caps):
    bound=phase(row)
    print('phase',row,float(bound),cap,flush=True)
    assert bound<Q(cap)
# Lower bound for M(-a,m-a,z) on [0,Z]. If a>1 the
# terms from n=2 on are positive. Check monotonicity of truncated sum.
def lower(a,m,Z):
    b=m-a
    assert 0<a<2 and b>0
    t=-a*Z/b
    if a>=1:
        total=1+t
        deriv=t
        for n in range(2,13):
            t*=Z*(n-1-a)/(n*(b+n-1))
            total+=t
            deriv+=n*t
        assert deriv<0
        return total
    total=1+t
    for n in range(2,18):
        t*=Z*(n-1-a)/(n*(b+n-1))
        total+=t
    assert Z<9
    return total+t  # remaining ratios <= Z/18
for j,c,B,depths in [(1,'.6964',Q(4,3),['.347','1.61','2.94']),
                     (2,'.688',Q(12,5),['.200','.909','1.65']),
                     (3,'.70405',Q(4),['.111','.531','.974'])]:
    for k,d in enumerate(depths,1):
        z=B*Q(d)
        a=2*Q(c)
        val=lower(a,2*k,z)
        assert val>0
        print(j,k,d,float(val))
assert 5*Q('.447214')**2>1
for c,d in zip(caps[1:]+['.447214'],['.369','.501','.428','.598','.480','.752','.895']):
    val=lower(2*Q(c),2,Q(4,3)*Q(d))
    assert val>0
    print('companion',c,d,float(val))
# At most one, common scaled midpoint gap <= 1.57
a=Q('1.3928')
Z=Q('.56')
Y=Q('1.57')
t=Q(1)
loss=0
for n in range(1,11):
    t*=Y**2/((4-a+2*n-2)*(4-a+2*n-1))
    if n%2:
        loss+=(n+1)*t
assert lower(a,4,Z)>loss+22*t
assert Q('1.26')**2-6*Q('1.26')+6>0
print('close pair slack',float(lower(a,4,Z)-loss-22*t))
# One-jump estimate
def exp_bound(z,n):
    return sum((-z)**i/factorial(i) for i in range(n+1))
def power(y,upper=False):
    # y^(-.3928), y in (0,1]. Use binomial series in 1-y.
    t=total=Q(1)
    for k in range(1,41):
        t*=(a-2+k)*(1-y)/k
        total+=t
    return total+(t*(1-y)/y if upper else 0)
assert lower(a,2,Z*Q('.826'))>0
for i in range(826,1000):
    l,r=Q(i,1000),Q(i+1,1000)
    assert min(Q(0),lower(a,2,Z*r))*power(l,True)*exp_bound(Z*l,10)>-Q('.111')
# Lower step function on [.18,.825], width .005.
weights=[]
for i in range(36,165):
    u=Q(i,200)
    y=1-u
    v=Q('.6964')*power(y)*exp_bound(Z*y,11)*lower(a,2,Z*y)/(u+Q(1,200))
    weights.append(int(v*10**6))
assert min(weights)>0 and weights==sorted(weights)
mass=Q(sum(weights),200*10**6)
assert mass/2-Q(weights[-1],24*10**6)>Q('.111')
# Midpoint quadrature, Lipschitz bounds 12 in u and .825 in frequency.
# Use exact Taylor with a fixed denominator and reduce mod 2pi.
from functools import lru_cache
@lru_cache(None)
def cos_upper(n):
    z=Q(n,20000)
    p=Q('3.14159265358979323846')
    z=(z+p)%(2*p)-p
    return int(D*sum((-z*z)**j/factorial(2*j) for j in range(16)))+2
# Refine midpoint integration by using second derivative <= 288.
worst=10**30
for k in range(157,1201):
    val=sum(w*(D-cos_upper(k*(2*i+1))) for i,w in enumerate(weights,36))
    worst=min(worst,val)
value=Q(worst,2*200*10**6*D)-mass*(Q(288,24*200**2)+Q(825,200000))
assert value>Q('.111')
print('oscillatory lower bound',float(value),'large frequencies',float(mass/2-Q(weights[-1],24*10**6)))
