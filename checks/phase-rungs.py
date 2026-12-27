"""Interval checks for the two separated-height Kummer kernels in the research note."""
from mpmath import iv
iv.dps=40
for m,num in [(2,4),(4,8)]:
    a=num/iv.pi
    z=iv.mpf('0.6') if m==2 else iv.mpf(11)/15
    b=m-a
    if m==2:
        # All terms from degree two on are positive. At the endpoint
        # the ratios of successive absolute derivative terms for j>=2
        # are z*(j-a)/(j*(j+b)) < z/j <= 0.3.
        upper=-a/b+(a*(a-1)*z/(b*(b+1)))/(1-z/2)
        N=3
    else:
        # All terms from degree three on are negative.
        upper=-a/b+a*(a-1)*z/(b*(b+1))
        N=12
    assert upper<0
    term=total=iv.mpf(1)
    for j in range(1,N+1):
        term*=z*(j-1-a)/((b+j-1)*j)
        total+=term
    if m==4:
        total-=abs(term) # ratios below 1/2
    assert total>0
    print('degree',m,'endpoint lower estimate',total)
