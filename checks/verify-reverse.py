from fractions import Fraction as Q
from math import factorial
# Machin with alternating bound
def atan(q):
    return sum(Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(22))
pi=16*atan(5)-4*atan(239)
assert abs(pi-Q('3.14159265358979323846264338328'))<Q(1,10**26)
N=1024; D=10**10
def grid(i):
    # use fixed rational pi accurate to 19 places
    t=Q('3.14159265358979323846')*i/N
    return int(D*sum((-t*t)**j/factorial(2*j) for j in range(16)))
cs=[grid(i) for i in range(N+1)]
def cos(i):
    i%=2*N
    return cs[min(i,2*N-i)]
def test(rank,l,co):
    a,b,c=l
    # coefficients millionths. Even polynomial scaled by 10^18.
    even=[a*(u*u-10**6)*10**12+b*(u**4-2*10**12)*10**6+c*(u**6-5*10**18) for u in range(5001 if rank==2 else 2501)]
    value=0
    for i in range(N+1):
        z=cos(i)
        if rank==2:
            k=1000000*z+sum(val*cos((j+2)*i) for j,val in enumerate(co))
            v=min(E*D+k*(u*u-10**6)*10**12 for u,E in enumerate(even))
        else:
            k=sum(val*cos((2*j+1)*i) for j,val in enumerate(co))-2000000*z
            v=min(E*D-abs(1000000*z*u*u+k*10**6)*u*10**9 for u,E in enumerate(even))
        value+=v*(1 if i in (0,N) else 2)
    err_cos=Q(2*(10**6+sum(abs(x) for x in co)),10**6)*Q(2,D)
    assert err_cos<Q(1,10**7)
    return -Q(value,2*N*D*10**24)+Q(500,8*10**6)+Q(140 if rank==2 else 32,8)*(Q(22,7)/N)**2+Q(1,10**7)
rows= [(3,[1282593,-1288345,324771],[]),(3,[714310,-824920,241312],[201517,-46548]),(2,[-398601,271710,0],[]),(2,[254395,97532,0],[410368]),(2,[469658,31082,0],[594402,249933]),(2,[-73293,183211,0],[204644])]
# Angle and trace interpolation constants are justified in IV.H section 13.
assert Q(22,7)**32/factorial(32)<Q(1,10**18)
for row,cap in zip(rows,['.70405','.6895','.688','.644','.595','.6599']):
    val=test(*row)
    assert val<Q(cap)
    print('phase',row,float(val),cap)
def moment(i):
    return sum(b*Q(2**(i+k+1),i+k+1) for k,b in [(0,1),(2,Q(-5,4)),(3,Q(5,8)),(5,Q(-1,32))])
def integral(r):
    assert abs(2*r)<2
    return sum(r**i*moment(i)/factorial(i) for i in range(25))+2*abs(r)**25*moment(25)/factorial(25)
for cap,r,d,mu in [('.70405','.334','.0438',1),('.688','.355','.082',Q('.6')),('.6599','.393','.083',Q('.6')*(1+Q('.204644')))]:
    r=Q(r)
    margin=r*(moment(0)-Q(cap)*integral(r))-mu*Q(d)
    print('depth',d,float(margin))
    assert margin>0

def box(mu,B,X,Y,a,m,b):
    R=max(Q(a,X+a)**(m-2)*Q(a*a,X*(X+a)),Q(a*a,Y*Y+a*a)**((m-2)//2)*Q(a,Y))
    J=max(Q(1,X)+Q(b,X*X),Q(1,b)+Q(1,Y)+Q(b,Y*Y))
    c=Q('.708')
    return m*c/a+(mu+c/a)*R+B*(mu+c/b)*J
def reverse(d,z,R,cap,cost,coeff,mu,boxdata):
    d,z,R,cap,coeff=map(Q,(d,z,R,cap,coeff))
    t=(z-d)*R
    gain=sum((-t)**i*moment(i)/factorial(i) for i in range(26))
    signal=(R*(gain-cap*integral(d*R))-cost)/coeff
    u=2*d*R
    assert u<=13
    upper=sum(u**i/factorial(i) for i in range(25))+2*u**25/factorial(25)
    B=d+upper*(2/R+2*d+2*R*d*d)
    bound=box(mu,B,*boxdata)
    print('reverse',z,boxdata,float(B),float(signal),float(bound))
    assert signal>bound
for z,R,boxdata in [('.044','8',(6,8,7,4,6)),('.045','7.85',(18,24,16,4,21))]:
    reverse('.0438',z,R,'.6895',1+Q('.201517')/3,'.046548',Q(1,3),boxdata)
reverse('.083','.1','4.2','.644',Q('.6'),'.410368',Q('.6'),(80,105,60,6,96))
reverse('.083','.13','3.85','.595',Q('.6'),'.844335',Q('.6'),(165,215,130,8,196))

# Bound the second derivatives by absolute coefficients on [-5/2,5/2].
# Beyond M check coefficients in powers of |X|-M of a lower
# bound for the outward derivative, uniformly in angle and trace sign.
from math import comb

for rank,l,co in rows:
    M=Q(5) if rank==2 else Q(5,2)
    a,b,c=[Q(n,10**6) for n in l]
    h=[Q(abs(n),10**6) for n in co]
    hxx=2*abs(a)+12*abs(b)*M**2+30*abs(c)*M**4
    if rank==3:
        assert hxx+6*M<=500
        assert M**3+2*M+M*sum(v*(2*j+1)**2 for j,v in enumerate(h))<=32
        poly=[-2-sum(h),2*a,-3,4*b,0,6*c]
    else:
        assert hxx+2*(1+sum(h))<=500
        assert (M*M-1)*(1+sum(v*(j+2)**2 for j,v in enumerate(h)))<=140
        poly=[0,2*(a-1-sum(h)),0,4*b,0,6*c]
    assert all(sum(comb(i,j)*v*M**(i-j) for i,v in enumerate(poly) if i>=j)>=0 for j in range(6))
print("Trace tails and interpolation bounds passed")
