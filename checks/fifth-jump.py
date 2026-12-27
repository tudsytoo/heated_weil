"""Integer envelopes for the paired and unpaired tests, IV.H."""
from math import factorial
N=10000
U=1950
B=10**14
H=2*N
def floorweight(i):
    # floor of degree 16 lower Taylor polynomial for h*f
    t=28*i
    d=100*N
    a=1
    for j in range(1,17):
        a=a*d*j+t**j
    return (B*696222*a)//(10**6*i*d**16*factorial(16))
def masses(n):
    v=[0]*U+[floorweight(i) for i in range(U,n+1)]
    v[U]//=2
    v[n]//=2
    # linear interpolation integrated against nodal hats
    return [((4*x if U<i<n else 2*x)+(v[i-1] if i>U else 0)+(v[i+1] if i<n else 0))//6 if i>=U else 0 for i,x in enumerate(v)]
def pack(a):
    return int.from_bytes(b''.join(x.to_bytes(16,'little') for x in a),'little')
def powers(v):
    n=len(v)-1
    assert 10*sum(v)<42*B
    a=[B]+[0]*n
    m=pack(v)
    for j in range(1,n//U+1):
        assert sum(a)<70*B and 300*B**2<2**128
        p=(pack(a)*m).to_bytes(16*(2*n+1),'little')
        a=[int.from_bytes(p[i:i+16],'little')//(j*B) for i in range(0,16*(n+1),16)]
        yield a
def paired():
    k=[B*i for i in range(H+1)]
    for j,p in enumerate(powers([2*x for x in masses(H)]),1):
        a=b=0
        for i,x in enumerate(p):
            k[i]+=(-1)**j*b
            a+=x
            b+=a
    # lower by .0001 uniformly
    return [x-N*B//10000 for x in k]
k=paired()
print('kernel',k[H]/N/B,min(k[U:H-U+1])/N/B)
assert min(k[U:H-U+1])>0 
f=masses(N+5)
total=B
for j,p in enumerate(powers(f),1):
    total+=(sum(p[:N+1-j]) if j==2 else -sum(p[:N+1+j]))
print('unpaired',total/B)
M=20
assert min(k[2*U:H-2*U+1])*40>N*B
# grid size .0005
step=5
W=0
rat=[]
for i in range(N-U-step,U-1,-step):
    # w(u) for u in [i,i+step]/N, upper rectangles
    W+=step*(floorweight(N-i-step)+2)
    g=N*B+N*B*85//1000+M*min(k[H-i-step:H-i+1])
    rat.append((W*N*B+g-1)//g)
assert max(rat)<B
rat.reverse()
loss=0
v=[step*(floorweight(i)+2) for i in range(U,N-U,step)]
for i,a in enumerate(rat):
    for j in range(len(rat)-i):
        b=rat[j]
        if a+b>B:
            loss+=v[i]*v[j]*(1+B*(a+b-B)**2//(2*a*b))
margin=total/B-loss/(2*B**3)+M*k[H]/(2*N*B)-.0001-.5*.085**2
print('loss, margin',loss/(2*B**3),margin)
assert 2*N*B**2*total-N*loss+M*B**2*k[H]>2*N*B**3*84125//10000000
