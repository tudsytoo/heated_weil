"""Exact certificates for the tilted tests of IV.G and IV.H. Python 3."""
import json
from fractions import Fraction as Q
from pathlib import Path
from math import factorial

def exponential(x):
    assert 0 <= x <= 3
    lo=sum(x**i/factorial(i) for i in range(25))
    return lo,lo+2*x**25/factorial(25)

def check(case,recursive=False,feedback=False):
    Z,h=Q(case['Z']),Q(case['h'])
    omit=case['omit']
    d=[Q('.191'),Q('.191'),Q('.065'),Q('.039')]
    if recursive:
        d=[Q('.192'),Q('.192'),Q('.071'),Q('.042')]
    if feedback: d=list(map(Q, [".193",".193",".082",".0438"]))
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

def exp_any(x):
    lo,hi=Q(1),Q(1)
    while x>3:
        l,u=exponential(Q(3))
        lo*=l; hi*=u; x-=3
    l,u=exponential(x)
    return lo*l,hi*u

# Inner exclusion for a shallow standard target (Z=.205) using the recursive single certificate.
def inner_exclusion(case,Z_str,j,D_str,Y_str):
    _,_,_,base=check(dict(case,Z=Z_str),True)
    h=Q(case['h']); D,Y=Q(D_str),Q(Y_str)
    dj=[Q('.192'),Q('.192'),Q('.071'),Q('.042')][j]
    g=[Q(v,10**8) for v in case['factors'][j]]
    n=len(g)
    K=[sum((g[k]*g[k+i] for k in range(n-i)),Q(0)) for i in range(n+1)]
    assert min(K)>=0
    bonus=Q(0)
    for i in range(1,n+1):
        l,u=(i-1)*h,i*h
        q=1-(Y*u)**2/2
        if q>=0:
            for side,a in enumerate((K[i-1],K[i])):
                node=l+h*Q(1 if side==0 else 2,3)
                bonus+=a*h/2*q/exp_any((D-dj)*node)[1]
        else:
            bonus+=h*(K[i-1]+K[i])/2*max(Q(-1),q)
    print('inner',Z_str,j,D_str,Y_str,'slack',float(base+bonus))
    assert base+bonus>0

for Z_str,j,D_str,Y_str in [('.205',1,'3.1','.25'),('.205',1,'1.1','.5'),
                            ('.205',2,'5.0','.25'),('.205',3,'3.1','.25')]:
    inner_exclusion(single,Z_str,j,D_str,Y_str)

# Reverse cube (L3 at t -> L1 at 3t) and square (L2 at t -> L2 at 2t) SOS certificates over all real X.
def ldlt_positive(G):
    n=len(G); D=[]; L=[[Q(0)]*n for _ in range(n)]
    for i in range(n):
        L[i][i]=Q(1)
        s=G[i][i]-sum(L[i][k]**2*D[k] for k in range(i))
        assert s>0
        D.append(s)
        for j in range(i+1,n):
            L[j][i]=(G[j][i]-sum(L[j][k]*L[i][k]*D[k] for k in range(i)))/s

def verify_sos_cert(cert):
    assert len(cert['blocks'])==len(cert['multipliers'])==len(cert['G'])
    for mult in cert['multipliers']:
        assert mult in ([[[0,0],1]], [[[0,0],1],[[0,2],-1]])
    poly={}
    for basis,mult,G_str in zip(cert['blocks'],cert['multipliers'],cert['G']):
        G=[[Q(v) for v in row] for row in G_str]
        n=len(G)
        assert len(basis)==n and all(len(row)==n for row in G)
        for i in range(n):
            for j in range(i+1,n): assert G[i][j]==G[j][i]
        ldlt_positive(G)
        for i,(x1,t1) in enumerate(basis):
            for j,(x2,t2) in enumerate(basis):
                gij=G[i][j]
                if gij==0: continue
                for (mx,mt),mv in mult:
                    k=(x1+x2+mx,t1+t2+mt)
                    poly[k]=poly.get(k,Q(0))+gij*mv
    # Remove zero entries and verify exact decomposition into allowed channels.
    poly={k:v for k,v in poly.items() if v!=0}
    w_omit=Q(cert['w_omit'])
    if cert['mode']=='cube':
        # Subtract target (X^3 - 2X)*t and omitted w_omit*X*(4t^3 - 3t)
        for k,v in [((3,1),Q(-1)),((1,1),Q(2)),((1,3),-4*w_omit),((1,1),3*w_omit)]:
            poly[k]=poly.get(k,Q(0))+v
        # Remaining polynomial must have ONLY unshifted X^(2k) (k=0..3) and pure zeta t^(2m) (m=1..2)
        for (dx,dt),v in poly.items():
            if v==0: continue
            assert (dt==0 and dx in (0,2,4,6)) or (dx==0 and dt in (2,4)), f'forbidden {(dx,dt)}: {v}'
        # Convert pure zeta part in t^2, t^4 to Chebyshev T_0, T_2, T_4:
        # t^2 = (1 + T_2)/2, t^4 = (3 + 4 T_2 + T_4)/8 -> constant (mean) contribution is c2/2 + 3*c4/8
        c0=poly.get((0,0),Q(0))+poly.get((0,2),Q(0))/2+3*poly.get((0,4),Q(0))/8
        pole=c0+poly.get((2,0),Q(0))+2*poly.get((4,0),Q(0))+5*poly.get((6,0),Q(0))
    else:
        assert cert['mode']=='square'
        # Subtract target (X^2 - 1)*t and omitted w_omit*(X^2 - 1)*(2t^2 - 1)
        for k,v in [((2,1),Q(-1)),((0,1),Q(1)),((2,2),-2*w_omit),((2,0),w_omit),((0,2),2*w_omit),((0,0),-w_omit)]:
            poly[k]=poly.get(k,Q(0))+v
        for (dx,dt),v in poly.items():
            if v==0: continue
            assert (dt==0 and dx in (0,2,4)) or (dx==0 and dt in (1,2,3,4,5,6)), f'forbidden {(dx,dt)}: {v}'
        # Constant (mean) of t^(2m) is C(2m,m)/4^m: t^2->1/2, t^4->3/8, t^6->5/16; odd powers have mean 0.
        c0=poly.get((0,0),Q(0))+poly.get((0,2),Q(0))/2+3*poly.get((0,4),Q(0))/8+5*poly.get((0,6),Q(0))/16
        pole=c0+poly.get((2,0),Q(0))+2*poly.get((4,0),Q(0))
    assert pole==Q(cert['pole'])
    print('sos',cert['mode'],'pole',round(float(pole),6),'w_omit',round(float(w_omit),6))
    return pole,abs(w_omit)

def reverse_rect(mode,pole,w_abs,mu,d_str,mu_omit,Z_str,r_str,X,Y,a,m,b):
    d,Z,r=Q(d_str),Q(Z_str),Q(r_str)
    # Exact lower bound on int_0^2 F(u) exp(-(Z/d - 1)*r*u) du using degree-25 Taylor lower bound on exp(-x)
    # (for x >= 0, sum_{i=0}^{25} (-x)^i/i! is a lower bound; here x = (Z/d - 1)*r*u <= 1)
    q_exp=(Z/d-1)*r
    assert 0<=q_exp<=1
    gain_int=sum((-q_exp)**i*moment(i)/factorial(i) for i in range(26))
    pole_int=sum(r**i*moment(i)/factorial(i) for i in range(25))+2*r**25*moment(25)/factorial(25)
    sig_d=r*(gain_int-pole*pole_int)-d*mu
    assert sig_d>0
    req=sig_d/(d*w_abs)
    # Exact upper bound on B = d + (d/r)*int_0^2 e^{r u} |r^2 F(u) + 2r F'(u) + F''(u)| du
    # Evaluate on 40 uniform cells of [0,2], bounding |P(u)| <= |P(mid)| + (h/2)*max|P'| on each cell
    def P_val(u):
        F=1-Q(5,4)*u**2+Q(5,8)*u**3-Q(1,32)*u**5
        Fp=Q(-5,2)*u+Q(15,8)*u**2-Q(5,32)*u**4
        Fpp=Q(-5,2)+Q(15,4)*u-Q(5,8)*u**3
        return r*r*F+2*r*Fp+Fpp
    # Global bound on |P'(u)| on [0,2]: |r^2 F'| <= 2 r^2, |2r F''| <= 5 r, |F'''| <= 15/4
    M1=2*r*r+5*r+Q(15,4)
    N=40; step=Q(2,N); var_int=Q(0)
    for k in range(N):
        mid=(k+Q(1,2))*step; u_hi=(k+1)*step
        var_int+=step*exponential(r*u_hi)[1]*(abs(P_val(mid))+step/2*M1)
    B=d+(d/r)*var_int
    c=Q('.708')
    a,b=Q(a),Q(b)
    R=max(Q(a,X+a)**(m-2)*Q(a*a,X*(X+a)),
          Q(a*a,Y*Y+a*a)**((m-2)//2)*Q(a,Y))
    J=max(Q(1,X)+Q(b,X*X),Q(1,b)+Q(1,Y)+Q(b,Y*Y))
    upper=m*c/a+(mu_omit+c/a)*R+B*(mu_omit+c/b)*J
    print('reverse',mode,Z_str,X,Y,'req',round(float(req),5),'B',round(float(B),5),'slack',round(float(req-upper),6))
    assert req>upper

rev_certs=json.loads(Path(__file__).with_name('reverse.json').read_text())
cube_pole,cube_w=verify_sos_cert(rev_certs[0])
sq_pole,sq_w=verify_sos_cert(rev_certs[1])
reverse_rect('cube',cube_pole,cube_w,Q(1),'.042',Q(1,3),'.044','.323',8,10,'5.6',2,'6.4')
reverse_rect('cube',cube_pole,cube_w,Q(1),'.042',Q(1,3),'.0444','.320',45,60,30,4,42)
reverse_rect('square',sq_pole,sq_w,Q('.6'),'.071',Q('.6'),'.085','.339',20,27,14,4,16)
reverse_rect('square',sq_pole,sq_w,Q('.6'),'.071',Q('.6'),'.095','.304',100,133,50,4,80)


feedback=json.loads(Path(__file__).with_name('feedback.json').read_text())
z,j,p,margin=check(feedback,feedback=True)
assert (z,j,p)==(Q('.193'),0,0) and margin>Q('.00016')
