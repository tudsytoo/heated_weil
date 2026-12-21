"""Exact rational certificates. Python 3, no dependencies."""
from fractions import Fraction as Q
from math import comb, factorial
# Taylor / prime-power inequalities in Sections 2 and 3.
assert 2*Q(121,2)<125
assert 1-Q(10*(2-2+1)-(5-4+1),125)==Q('.936')
assert Q(1,31)-Q('.936')/30-Q('.00012')-Q(1,4000)>Q('.0005')
assert Q(12,100000)==Q('.00012')
assert 2*Q('.708')**2>1
print("Taylor margin after required saving",Q(1,31)-Q('.936')/30-Q('.00012')-Q(1,4000)-Q('.0005'))
def check(m,h,loss,R,a,b,c,d,e):
    h,loss,R,a,b,c,d,e=map(Q,(h,loss,R,a,b,c,d,e))
    assert 2*h*R<1 and 0<=d<1 and e>=0
    A=a*a+b*b/2+c*c+Q(1,2)
    B=2*a+b+2*c
    D=B+4*c+(2*a*b+Q(1,2))/2+3*(2*b*c+Q(1,2))/2+b+b*b/4
    g={0:Q(1),2:-1-d,4:d+e,6:-e}
    # G(u)=integral from -1 to 1-u of g(v)g(v+u)dv.
    G=[Q(0)]*14
    for i,x in g.items():
        for j,y in g.items():
            for r in range(j+1):
                z=i+j-r+1
                coef=x*y*comb(j,r)/z
                G[r]-=coef*(-1)**z
                for l in range(z+1):
                    G[r+l]+=coef*comb(z,l)*(-1)**l
    def moment(j):return sum(x*Q(2**(i+j+1),i+j+1) for i,x in enumerate(G))
    assert moment(0)==2*sum(x/(i+1) for i,x in g.items())**2
    I=sum((-loss*R)**j/factorial(j)*(moment(j)-(R*h)**2*moment(j+2)/2) for j in range(32))
    margin=R*(m*B*I-A*moment(0))/G[0]-(D-(2*a*b+Q(1,2))/2-b*b/4)/2
    print(m,h,loss,R,'margin (before compulsory gains) floored in units of','10^-8:',margin*10**8//1)
    return margin,B
def primary(z):
    return check(1,'0',z,'6.26','.592','.391','.331','.397','.051')
def auxiliary():
    R=Q('4.55')
    d,e=Q('.307'),Q('.032')
    g={0:Q(1),2:-1-d,4:d+e,6:-e}
    # G(u)=integral from -1 to 1-u of g(v)g(v+u)dv.
    G=[Q(0)]*14
    for i,x in g.items():
        for j,y in g.items():
            for r in range(j+1):
                z=i+j-r+1
                coef=x*y*comb(j,r)/z
                G[r]-=coef*(-1)**z
                for l in range(z+1):
                    G[r+l]+=coef*comb(z,l)*(-1)**l
    def moment(j):return sum(x*Q(2**(i+j+1),i+j+1) for i,x in enumerate(G))
    assert moment(0)==2*sum(x/(i+1) for i,x in g.items())**2
    I=sum((-Q(".0786")*R)**j/factorial(j)*(moment(j)) for j in range(32))
    margin=R*(I-Q('.707107')*moment(0))/G[0]-Q(1,2)
    assert margin>Q(".001") and 2*Q('.707107')**2>1
    print("auxiliary margin x 10^8 floored",margin*10**8//1)
auxiliary()
assert primary('.13295')[0]>Q('.00015')
t,B=primary('.13454')
b=Q('.391'); c=Q('.331')
for j,p,d0,z0,sel in [(1,B,6,'.1329',1),(1,b,3,'.1329',0),(2,Q('.5')+2*b*c,2,'.052',0),(3,2*c,Q('1.5'),'.039',0)]:
    gain=p*Q(z0)/(Q(z0)+d0)*(Q(j+1,4)-(Q('.708')+sel)/d0)
    print("gain x 10^8 floored",gain*10**8//1)
    t+=gain
print("final margin x 10^8 floored",t*10**8//1)
assert t>Q(".0010")
