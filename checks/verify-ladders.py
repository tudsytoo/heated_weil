"""Exact rational certificates. Python 3, no dependencies."""
from fractions import Fraction as Q
from math import comb, factorial
def check(omit,loss,R,a,b,c,d,e):
    m,h=1,0
    h,loss,R,a,b,c,d,e=map(Q,(h,loss,R,a,b,c,d,e))
    assert 2*h*R<1 and 0<=d<1 and e>=0
    A=a*a+b*b/2+c*c+Q(1,2)
    B=2*a+b+2*c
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
    costs={1:b/3, 2:Q(3,5)*(2*b*c+Q(1,2)),3:2*c}
    margin=R*(B*I-A*moment(0))/G[0]-B/3-sum(val for k,val in costs.items() if k not in omit)
    print(omit,loss,'lower margin x 10^8 floored:',margin*10**8//1)
    thresholds={(1,):391,(2,):181,(3,):255,(2,3):45,(1,2,3):79}
    assert margin>Q(thresholds[tuple(omit)],100000)
check([1],'.187','4.11','.607','.533','.203','.386','.049')
check([2],'.225','3.51','.584','.465','.226','.389','.050')
check([3],'.274','2.928','.557','.146','.519','.392','.050')
check([2,3],'.418','2.04','.481','.275','.481','.400','.052')
check([1,2,3],'.486','1.795','.447','.447','.447','.404','.053')
