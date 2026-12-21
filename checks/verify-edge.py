"""Exact rational certificates. Python 3, no dependencies."""
from fractions import Fraction as Q
from math import comb, factorial
k=Q(44721359,10**8)
assert 5*k*k<1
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
    margin=R*(m*B*I-A*moment(0))/G[0]-(1-k)*D
    print(m,h,loss,R,'margin exceeds',margin*10**8//1,'x 10^-8')
    assert margin>0
    if m==1:
        slope=B*R**2*sum((-loss*R)**j/factorial(j)*moment(j+1) for j in range(33))/G[0]
        second=sum(2*i*j*x*y/(i+j-1) for i,x in g.items() for j,y in g.items() if i*j)/G[0]
        print("slope, variance",float(slope),float(second/R**2))
        assert slope<Q('28.60') and second/R**2<Q('.043') and B==Q('2.248')
        for s,h0,C in [('.110','5','230'),('.120','.85','7'),('.150','.38','1.8')]:
            rhs=Q('28.60')*(Q(s)-loss)-Q('.00027')
            gap=min(B*z/(z*z+Q(h0)**2+Q('.043')) for z in [Q('.109'),Q(C)])-rhs
            print('repulsion',s,h0,C,'gap exceeds',gap*10**8//1,'x 10^-8')
            assert gap>0
    assert margin>{1:Q('.00027'),2:Q('.00628'),3:Q('.02246')}[m]
check(1,'0','.10966','7.643','.584','.338','.371','.398','.052')
check(2,'.1','.560','2.60','.810','.130','.231','.503','.079')
check(3,'.1','1.14','1.18','.896','.188','.147','.238','.080')
