"""XVI.B section 1. Circle of length 2*pi, background zero, volume dx.
Fourier Duhamel sums, with a cutoff check and direct quadrature check.
"""
import numpy as np
from scipy.integrate import quad


def response(k, times, extra=24):
    # Positive multiplier for -DF. Both indices range over Z.
    j = np.arange(-k-extra, extra+1, dtype=float)
    lo = np.minimum(j*j, (j+k)**2)
    gap = np.abs(j*j - (j+k)**2)
    t = np.asarray(times)[:, None]
    w = np.broadcast_to(t, (len(t), len(j))).copy()
    np.divide(-np.expm1(-t*gap), gap, out=w, where=gap != 0)
    return (np.exp(-t*lo)*w).sum(axis=1)/(2*np.pi)


def singular(r, x, t):
    cols = [response(0, t)/np.sqrt(2*np.pi)]
    for k in range(1, r+1):
        amp = response(k, t)/np.sqrt(np.pi)
        cols.extend([amp*np.cos(k*x), amp*np.sin(k*x)])
    return np.linalg.svd(np.array(cols).T/np.sqrt(len(t)), compute_uv=False)


for k in (0, 1, 4, 7):
    j = np.arange(-40, 41)
    val = quad(lambda u: np.exp(-(.5-u)*j**2-u*(j+k)**2).sum(), 0, .5)[0]
    assert abs(val/(2*np.pi)-response(k, [.5])[0]) < 1e-13
target = 2*np.exp(-.5*np.arange(-40, 41)**2).sum()/(2*np.pi)**1.5
print(f"Predicted grid limit R^2 sigma_min = {target:.7f}")
print("R   modes   readings  grid_min   scaled_grid   two_site_min")
for r in (2, 4, 6, 8, 12, 16, 32, 64):
    m = 4*r+2
    x = np.arange(m)*2*np.pi/m
    grid = singular(r, x, np.full(m, .5))
    times = np.linspace(.2, 1.5, m//2)
    pair = singular(r, np.repeat([0., np.pi/np.sqrt(2)], m//2), np.tile(times, 2))
    assert np.max(abs(response(r, times)-response(r, times, 48))) < 1e-14
    exact = min(response(k, [.5])[0] for k in range(r+1))/np.sqrt(2*np.pi)
    assert abs(grid[-1]-exact) < 1e-14
    value = f"{pair[-1]:.3e}" if pair[-1] > 1e-14 else "below 1e-14"
    print(f"{r:2} {2*r+1:6} {m:9}   {grid[-1]:.4e} {grid[-1]*r*r:.7f}     {value}")
assert abs(grid[-1]*r*r/target-1) < .002
print("Single site at zero kills every sine mode by symmetry.")
print("Two-site values below the reporting floor are unresolved.")
