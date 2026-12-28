"""XVI.B: Fourier sums on the flat (2*pi)^d torus at V=0.
Mode (R,0,...,0), amplitude convention cos(R x_1). Compare local
sensitivity per square root of baseline count and raw exposure.
"""
import numpy as np
from scipy.integrate import quad


def rows(R, t, d, cutoff=8):
    J = int(np.ceil(cutoff/np.sqrt(t)))
    k = np.arange(-J-R, J+1, dtype=float)
    base = np.exp(-t*k*k).sum()
    gap = np.abs((k+R)**2-k*k)
    phi = np.full_like(gap, t)
    np.divide(-np.expm1(-t*gap), gap, out=phi, where=gap != 0)
    b = (np.exp(-t*np.minimum(k*k, (k+R)**2))*phi).sum()/base
    return np.array([b, b*(base/(2*np.pi))**(d/2)])


print("t=R^-2,  R^2 baseline,  R^(2-d/2) raw Poisson exposure")
brownian = quad(lambda v: np.exp(-v*(1-v)), 0, 1)[0]
for d in (1, 2, 3, 4, 5):
    for R in (4, 16, 64):
        t = R**-2
        pair = rows(R, t, d)
        np.testing.assert_allclose(pair, rows(R, t, d, 11), rtol=1e-12)
        scaled = pair*np.array([R**2, R**(2-d/2)])
        np.testing.assert_allclose(scaled, brownian*np.array(
            [1., (4*np.pi)**(-d/4)]), rtol=1e-11)
    print(f"d={d}  R=4,16,64  {scaled[0]:.8f}  {scaled[1]:.8f}")
print("R=16, t -> t/16, raw exposure sensitivity ratio")
for d in range(1, 6):
    t = 1e-5
    ratio = rows(16, t/16, d)[1]/rows(16, t, d)[1]
    theory = 16**(d/4-1)
    assert abs(ratio/theory-1) < .001
    print(f"d={d}  observed={ratio:.6f} limit={theory:.6f}")
print("Independent Poisson and Gaussian simulation at one site, V=0")
rng = np.random.default_rng(20261228)
for B in (100, 10000):
    y = rng.poisson(B, 100000)/B
    z = rng.normal(1., B**-.5, 100000)
    normalized = np.array([y.std(), z.std()])*np.sqrt(B)
    assert np.max(abs(normalized-1)) < .02
    print(f"B={B}  sqrt(B) x sd: {normalized[0]:.4f}  {normalized[1]:.4f}")
