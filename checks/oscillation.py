"""Scalar constants only for Section 30."""
from mpmath import iv
iv.dps=30
m=iv.mpf
d=m('.348')
C=2*iv.sqrt(m('.420'))
C1=m('1.378')
def acosh(x):
    return iv.log(x+iv.sqrt(x*x-1))
assert 2*C1*C1/3<3-iv.sqrt(3)
ratio=acosh(C/(2*iv.sqrt(d)))/acosh(C1/(2*iv.sqrt(d)))
assert ratio<m('.771')
print('exponents',2*iv.sqrt(d),C)
print('lower density',1-ratio)
