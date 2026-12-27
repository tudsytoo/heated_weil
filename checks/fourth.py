"""Interval and integer verification of the four-jump bound in IV.H."""
from mpmath import iv
iv.dps=30
m=iv.mpf
c,z,U=m('.696222'),m('.28'),m('.225')
N=600
B=10**10
h=(1-U)/N
def weight(i):
    v=U+i*h
    return h*c*iv.exp(z*v)/v
upper=[int((B*weight(i)).b)+1 for i in range(N)]
lower=[int((B*weight(i+1)).a) for i in range(N)]
# Cells indexed from zero. A pair is possible at the two left endpoints
# and guaranteed at the right endpoints if the corresponding sum is <=1.
k=N*22//31
assert k*31<=N*22<(k+1)*31  # (1-2U)/(1-U)=22/31
w=[sum(upper[:k-i+1]) for i in range(k+1)]
assert max(w)<B
pair=loss=0
for i,a in enumerate(w):
    for j in range(k-i+1):
        b=w[j]
        if i+j+2<=k:
            pair+=lower[i]*lower[j]
        if a+b>B:
            # Bound loss in units 1/B by rounding the tangent bound up.
            cost=1+B*(a+b-B)**2//(2*a*b)
            loss+=upper[i]*upper[j]*cost
linear=m(sum(upper))/B
gain=m(pair)/(2*B**2)
penalty=m(loss)/(2*B**3)
third=(c/U)**3*iv.exp(z)*(1-3*U)**3/36*(1+3*U/(1-2*U))/4
fourth=(c/U)**4*iv.exp(z)*(1-4*U)**4/576
margin=1-linear+gain-penalty-third-fourth
print('linear, pair, loss',linear,gain,penalty)
print('third, fourth, margin',third,fourth,margin)
assert margin>m('.005')
