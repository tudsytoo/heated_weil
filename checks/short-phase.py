"""IV.H 21--23. Interval inequalities for phase, displacement and two large jumps."""
from mpmath import iv
iv.dps=35
m=iv.mpf
c=m('.696222')
def M(a,d,x):
    # M(-a;d;x). For x<1, d>0 and 0<a<2, ratios past n=20 < 1/2.
    assert a>0 and a<2 and d>0 and x>0 and x<1
    t=total=m(1)
    for n in range(1,21):
        t*=x*(n-1-a)/(n*(d+n-1))
        total+=t
    return total+iv.mpf([-2,2])*abs(t)

a=m('1.3068')
assert M(a,2-a,m('.56'))>m('.00061')
assert m('.56')*(a-1)/(3-a)<m('.102')
for alpha,delta,cap,threshold in [
    ('.185184','0','.6102','.233'),
    ('0','.511801','.649','.0085')]:
    assert (m('.6534')-m(cap))/(m(alpha)+m(delta))>m(threshold)
assert c+4*m('.260686')*m('.708')+m('.471399')*m('.708')<m('1.78')
print('Rotated phase bounds passed')

# Displacement in coordinates b*w
R=m(20000)
d=m('.0016')
A=m('1.46')
s=m('1.2')
budget=m('.5')+c/s-1/(s+m('.28'))
gap=m('.008')
X=m('1.25')
assert (s+X)/((s+X)**2+gap**2)>budget
low=gap*budget*(s+X+gap**2/(s+X))*(1-(1+A*X)*iv.exp(-A*X))/X**2
tail=4*(m('.5')+c/R)/R*2*R**2/(R-2000)*(10/(d*(R-2000)))**10
count=4*R*(m('.5')+c/R)
match=count*A**2/2*m('1e-8')
total=low+tail+match+2*c*d
print('low, tail, matching, total',low,tail,match,total)
assert total<m('.006')
assert 2*c*(1+iv.log(2000*A/2))/2000<m('.006')
# Short prime detector
q=1-c
z=m('.28')
A=m('1.035')
U=A/3
def k(y):
    return y**(-c)*iv.exp(-z*y)*M(c,q,z*y)
s=A-U
W=U**q/(q*s)*(1+q/(1+q))/k(s)
lam=1/W
t=A-U*q/(1+q)
cost=U**q/q*2*iv.log(t/U-1)/t
assert 0<lam and lam<c
margin=k(A)-(c-lam)**2/4*cost
main=q*(1-2*c*U)*margin
n=7
h=(A-1)/(2*n)
T=m(100000)
eta=m('2e-8')
B=2*c*iv.log(3)
fac=1+B+B*B/2
err=fac/iv.pi*(eta*iv.exp(T*eta)*h**(-1-c)*(1/(1+c)+1/(n-1-c))+
                6*h**(-n)*T**(m('2.1')-n)/(n-m('2.1')))
print('W, pair cost, main, error',W,cost,main,err)
assert main>err
assert (eta-c*m('1e-9'))*2/3>m('1.28e-8')
