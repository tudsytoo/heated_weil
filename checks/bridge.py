"""Check numerical implications in IV.H 31–32, assuming the Section 20 bound."""
from fractions import Fraction as F
from mpmath import iv

iv.dps = 35
assert F(13,100)**2 * F(420,1000) < F(85,1000)**2
mass = (F(232,420)-F(2,5))/(F(2,3)-F(2,5))
assert mass == F(4,7)
ep = iv.exp(iv.pi)
x = iv.mpf(4)/7 - 1 + (ep-1)/(ep+1)
q = iv.log((1+x)/(1-x))/iv.pi
assert q > iv.mpf("0.34")
print("Block cutoff 0.085 verified by rational squaring")
print("Weighted mass threshold", mass)
print("Interval fraction threshold", q)
