"""Interval certificate for the continuous comparison in IV.H Section 34."""
from mpmath import iv
iv.dps=25
r=iv.mpf
x,a,c=r("2.7"),r(".28"),r(".696222")
edges=[r(i)/100 for i in (130,135,140,145,150,170,175,275,280,345,390,395)]
values=[r(i)/10000 for i in (-445,-4207,-8990,-15000,-19335,-15541,4026,-2002,-2669,1217,546)]
def g(t):
    return iv.exp(x*t)*(iv.exp(-a*t)-c)
b=edges[0]
assert g(b)<0 and (x-a)*iv.exp(-a*b)<c*x
assert c*iv.exp(x*b)>2
for t,w in zip(edges,values):
    assert g(t)<=w and abs(w)<2
# The initial segment has just one maximum.
p=iv.log((x-a)/(c*x))/a
assert p>0 and p<b and g(p)<2
seq=[g(p),g(b)]+values+[r(0)]
variation=sum(abs(w-v) for v,w in zip(seq,seq[1:]))
assert variation<12
print('variation bound',variation)
def initial(k,y):
    return (iv.exp(k*b)*(k*iv.cos(y*b)+y*iv.sin(y*b))-k)/(k*k+y*y)
def cosine(y):
    sine=[iv.sin(y*t)/y for t in edges] if y>0 else edges
    return initial(x-a,y)-c*initial(x,y)+sum(w*(v-u) for u,v,w in zip(sine,sine[1:],values))
top=max(cosine(r(j)/40).b for j in range(1001))
assert top<r('.495')
assert top+(r(128)/3)/(8*40**2)<r('.5')
print('grid upper bound',top)
