"""Exact rational certificates. Python 3, no dependencies."""
from fractions import Fraction as Q
from math import comb, factorial
assert 2*Q(121,2)<125
assert 1-Q(10*(2-2+1)-(5-4+1),125)==Q('.936')
assert Q(1,31)-Q('.936')/30-Q('.00012')-Q(1,4000)>Q('.0005')
assert Q(12,100000)==Q('.00012')
assert 2*Q('.708')**2>1
def check(m,h,loss,R,a,b,c,d,e,pair=False,near=False):
    h,loss,R,a,b,c,d,e=map(Q,(h,loss,R,a,b,c,d,e))
    assert 2*h*R<1 and 0<=d<1 and e>=0
    A=a*a+b*b/2+c*c+Q(1,2)
    B=2*a+b+2*c
    cost=(B+b)/3+2*c+Q(".6")*(2*c*b+Q(".5"))
    if pair:
        A=a*a+b*b+c*c+1
        B*=2
        cost=(B+6*b)/3+4*c+Q(".6")*(3-int(near)+4*b*c)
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
    if pair:
        assert G[0]>Q(1,2) and 2*e<d
        assert 4*(1+b*b/4)/(R*25**2)<Q('.00184' if near else '.00215')
    def moment(j):return sum(x*Q(2**(i+j+1),i+j+1) for i,x in enumerate(G))
    assert moment(0)==2*sum(x/(i+1) for i,x in g.items())**2
    I=sum((-loss*R)**j/factorial(j)*(moment(j)-(R*h)**2*moment(j+2)/2) for j in range(32))
    margin=R*(m*B*I-A*moment(0))/G[0]-cost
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

b,c=Q('.434'),Q('.275')
for z in ('.17083','.17285'):
    t,B=check(1,'0',z,'4.73','.610',b,c,'.392','.050')
    if z=='.17083': assert t>Q('.00010')
    for p,C,d,s,m in [(B,Q(1,3),'.1708',10,1),(b,Q(1,3),'.1708',4,0),(Q('.5')+2*b*c,Q('.6'),'.065',Q('2.4'),0),(2*c,1,'.039',Q('1.5'),0)]:
        t+=p*Q(d)/(Q(d)+s)*(C-(Q('.708')+m)/s)
    print('after gains, margin times 10^8 floored',t*10**8//1)
    assert t>Q(".00013")
for m,z,R,a,b,c in [(2,'1.049','1.29','.820','.493','0'),(3,'2','1','1.173','.253','.119')]:
    t,B=check(m,0,z,R,a,b,c,'.392','.050')
    b,c=map(Q,(b,c))
    for p,C,d,s,n in [(B,Q(1,3),'.1728',6*m+4,m),(b,Q(1,3),'.1728',4,0),(Q('.5')+2*b*c,Q('.6'),'.065',Q('2.4'),0),(2*c,1,'.039',Q('1.5'),0)]:
        t+=p*Q(d)/(Q(d)+s)*(C-(Q('.708')+n)/s)
    print('multiplicity corrected',float(t))
    assert t>Q('.00005' if m==2 else '.0013')
assert check(1,0,'.2283','4.80','1.076','.113','.515','.392','.050',True)[0]>Q('.00215')
assert check(1,0,'.253','4.21','1.064','.074','.435','.438','.062',True,True)[0]>Q('.00184')
