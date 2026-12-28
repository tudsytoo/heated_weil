"""Finite diagnostics for XV section 3, not a simulation of a compact quotient."""
import itertools
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad


def bridge(T, rate):
    # Stationary Gaussian chain conditioned to be zero at both endpoints.
    t = np.arange(1, T)
    C = np.exp(-rate * np.abs(t[:, None] - t))
    X = np.exp(-rate * np.stack([t, T-t], axis=1))
    B = np.array([[1, np.exp(-rate*T)], [np.exp(-rate*T), 1]])
    return C - X @ np.linalg.solve(B, X.T)


def signs():
    # Independent centered blocks. Contract the complete covariance of the
    # symmetrized product, using time reversal to fix the first sign vector.
    for k in (1, 2, 3, 4):
        rates = np.linspace(.26, .73, k)
        target = 2.**(1-k)/np.tanh(sum(rates)/2)
        errors = []
        for T in [64, 128, 256, 512]:
            blocks = [bridge(T, r) for r in rates]
            total = 0.
            for rev in itertools.product((False, True), repeat=k):
                a = np.ones_like(blocks[0])
                for flip, b in zip(rev, blocks):
                    a *= b[:, ::-1] if flip else b
                total += a.sum() / T
            actual = total / 2**k
            errors.append(abs(actual-target))
        assert max(errors[1:]/np.array(errors[:-1])) < .6
        assert errors[-1] < .04*target
        print(f"{k} blocks, T=512: {actual:.7f}, limit {target:.7f}, errors decreasing")


def dist(A, B):
    return np.linalg.norm(np.log(np.linalg.svd(np.linalg.solve(A, B), compute_uv=False)))


def endpoints():
    # SL3/SO3. Start n+ exp Z0 and finish exp(TH) n- exp Z1.
    # Exact geodesic computed by a positive definite matrix power.
    H = np.array([.45, .05, -.50])
    Z0 = np.array([.03, -.01, -.02])
    Z1 = np.array([-.01, .04, -.03])
    P = np.array([[1., .03, .02], [0., 1., -.02], [0., 0., 1.]])
    N = np.array([[1., 0., 0.], [.04, 1., 0.], [-.02, .03, 1.]])
    def a(x):
        return np.diag(np.exp(x))
    for T in (2, 4, 6, 8):
        x = P @ a(Z0)
        y = a(T*H) @ N @ a(Z1)
        B = np.linalg.solve(x, y)
        l, Q = eigh(B @ B.T)
        err = []
        for w in np.linspace(0., 1., 41):
            z = (1-w)*Z0+w*Z1
            exact = x @ Q @ np.diag(l**(w/2)) @ Q.T
            proxy = P @ a(T*H) @ N @ a(-T*H) @ a(T*w*H+z)
            err.append(dist(exact, proxy))
            assert dist(exact, a(T*w*H+z)) < .18*(np.exp(-.4*T*w)+np.exp(-.4*T*(1-w)))
        assert max(err) <= max(err[0], err[-1])+1e-7
        assert max(err) < .1*np.exp(-.4*T)
        print(f"SL3, T={T}: maximum proxy error {max(err):.7f}")


def slices():
    # Density xi_1^2 exp(-|xi|^2) on R^2, zero at the origin.
    # Compare angular slice mean and radial integral weighted by 1/|xi|.
    angles = np.arange(60)*np.pi/60
    v = [quad(lambda t: (np.sin(h)*t)**2*np.exp(-t*t), -np.inf, np.inf)[0] for h in angles]
    radial = quad(lambda r: r*r*np.exp(-r*r), 0, np.inf)[0]
    assert abs(np.mean(v)-radial) < 1e-11 and min(v)==0 and max(v)>.8
    print(f"Zero central density, positive mean hyperplane integral {radial:.8f}")


if __name__ == '__main__':
    signs()
    endpoints()
    slices()
