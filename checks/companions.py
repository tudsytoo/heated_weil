"""Rational bounds for IV.H Section 33, conditional on the Section 20 comparison."""
from fractions import Fraction as F

d = F(232,840)
gap = F(1,3)-d
assert d == F(29,105) and gap == F(2,35)
a, b = F(425,1000), F(61,100)
for y in (F(1,3), F(1)):
    ratio = y*y/((y-a)*(y-b))
    print("edge ratio",ratio)
    assert ratio < 5
pi_upper = F(22,7)
first = (b-a)*(F(1,3)-5*gap)/pi_upper
second = (F(1,3)-(1+pi_upper)*gap)/pi_upper
print("lower constants", first, second)
assert first > F(28,10000) and second > F(3,100)
