"""Finite models and symbolic checks for VI. No automorphic moment is evaluated."""


import math
import numpy as np
import sympy as sp


def V_even(x):
    """Exact even-G(s) = exp(s^2) AFE weight satisfying V(x) + V(1/x) = 1."""
    return 0.5 * math.erfc(0.5 * math.log(x))


def verify_trig_flatness():
    print("=== 1. PRE-FLIGHT CHECK 1: SINGLE NORMALIZED SINE ===")
    sigma = 0.125
    for x in [1.0, 2.0, 5.0]:
        z = sigma + 1j * x
        f = np.sin(math.pi * z) / (0.5j * np.exp(-1j * math.pi * sigma + math.pi * x))
        eps = 1e-6
        z2 = sigma + 1j * (x + eps)
        f2 = np.sin(math.pi * z2) / (0.5j * np.exp(-1j * math.pi * sigma + math.pi * (x + eps)))
        df = abs((f2 - f) / eps)
        pred = 2 * math.pi * math.exp(-2 * math.pi * x)
        print(f"  x={x:3.1f}: |f-1|={abs(f-1):.3e}, |df/dx|={df:.3e} (pred {pred:.3e})")
        assert abs(f - 1.0) < 2.0 * math.exp(-2 * math.pi * x)


def verify_plucker_divisibility():
    print("\n=== 2. EXACT PLUCKER DIVISIBILITY ON Gamma_0(p) FOR w_4, w_5, w_6 ===")
    x, y, z, D1, D2, c = sp.symbols("x y z D1 D2 c")
    C = sp.diag(1 / D2, D2 / D1, D1)
    up = sp.Matrix([[1, x, z], [0, 1, y], [0, 0, 1]])
    w4 = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    w5 = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    w6 = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    for name, W in [("w_4", w4), ("w_5", w5), ("w_6", w6)]:
        M = C * W * up
        g31, g32 = sp.simplify(M[2, 0]), sp.simplify(M[2, 1])
        m12 = sp.simplify(M[1:3, [0, 1]].det())
        assert m12 == {"w_4":0, "w_5":D2, "w_6":-D2}[name]
        assert (g32 if name=="w_5" else g31)==D1
        print(f"  {name}: gamma_31 = {g31}, gamma_32 = {g32}, M_12 = {m12}")
    # Check unipotent conjugation compatibility
    u_c1 = sp.Matrix([[1, 0, 0], [0, 1, c], [0, 0, 1]])
    u_c2 = sp.Matrix([[1, c, 0], [0, 1, 0], [0, 0, 1]])
    c_w4 = sp.simplify(((C * w4) * u_c1 * (C * w4).inv())[0, 1])
    c_w5 = sp.simplify(((C * w5) * u_c2 * (C * w5).inv())[1, 2])
    print("  w_4 compatibility: m_2 * ({c_w4}/c) = n_1  =>  m_2 D_1 = n_1 D_2^2  =>  p^2|D_1, p|D_2".format(c_w4=c_w4))
    print("  w_5 compatibility: m_1 * ({c_w5}/c) = n_2  =>  m_1 D_2 = n_2 D_1^2  =>  p|D_1, p^2|D_2".format(c_w5=c_w5))
    assert c_w4 == c * D1 / D2**2 and c_w5 == c * D2 / D1**2
    # Symbolic check of the centered anisotropic w4 geometric-mean bound and ramified-prime comparison:
    p_s, T_s, u_s = sp.symbols("p T u", positive=True)
    w4_A = T_s**4 / p_s
    w4_B = sp.sqrt(p_s) * T_s**sp.Rational(5, 2)
    assert sp.simplify(w4_A**sp.Rational(1, 3) * w4_B**sp.Rational(2, 3) - T_s**3) == 0
    # At p = T^(1/3), p^(-1 - 2u) / (p T)^(-u) = T^(-1/3 + 2u/3) <= 1 for u <= 1/2
    ratio_ram = sp.simplify((T_s**sp.Rational(1, 3))**(-1 - 2*u_s) / (T_s**sp.Rational(4, 3))**(-u_s))
    assert sp.simplify(ratio_ram - T_s**(sp.Rational(2, 3)*u_s - sp.Rational(1, 3))) == 0
    print("  Centered anisotropic w4 geometric mean = T^3 identically; ramified prime ratio at p=T^(1/3) is T^((2u-1)/3) <= 1 for u<=1/2.")


def mobius_upto(N):
    mu = [0] * (N + 1)
    mu[1] = 1
    for a in range(2, N + 1):
        tmp, p, cnt, sq = a, 2, 0, False
        while p * p <= tmp:
            if tmp % p == 0:
                tmp //= p
                cnt += 1
                if tmp % p == 0:
                    sq = True
                    break
            p += 1
        if not sq:
            if tmp > 1:
                cnt += 1
            mu[a] = -1 if cnt % 2 else 1
    return mu


def verify_combined_afe_cancellation():
    print("\n=== 3. SCALAR SMOOTHING EXPERIMENT ===")
    theta_Q, eta_1 = 0.40, 0.80
    for Q in [2500, 10000, 40000]:
        Y2 = int(round(Q**theta_Q))
        Y1 = int(round(Y2**eta_1))
        mu = mobius_upto(Y2)
        ly = math.log(Y2 / Y1)
        P = [0.0] + [1.0 if a <= Y1 else math.log(Y2 / a) / ly for a in range(1, Y2 + 1)]
        u = 1.0 / math.log(Y1)
        primal, dual = 0.0, 0.0
        active = [a for a in range(1, Y2 + 1) if mu[a] != 0]
        for a1 in active:
            w1 = mu[a1] * P[a1]
            for a2 in active:
                w12 = w1 * mu[a2] * P[a2]
                g = math.gcd(a1, a2)
                a1p, a2p = a1 // g, a2 // g
                prod_p = a1p * a2p
                lcm_v = g * prod_p
                k_max = int(math.sqrt(300.0 * Q / prod_p)) + 1
                sp_s, sd_s = 0.0, 0.0
                for k in range(1, k_max + 1):
                    x = (prod_p * k * k) / Q
                    if x > 300.0:
                        break
                    vx = V_even(x)
                    if vx < 1e-12:
                        break
                    sp_s += vx * ((lcm_v * k) ** (-1.0 - 2.0 * u))
                    sd_s += vx * (k ** (-1.0 + 2.0 * u))
                primal += w12 * sp_s
                dual += w12 * (g ** (-1.0 - 2.0 * u)) * (prod_p ** (-1.0)) * sd_s
        dual *= Q ** (-2.0 * u)
        tot = primal + dual
        ratio = (tot - 1.0) / (Y1 ** (-2.0 * u))
        print(f"  Q={Q:5d} (Y1={Y1:2d}, Y2={Y2:2d}, thQ=0.40): SUM={tot:.5f}, (SUM-1)/Y1^(-2u)={ratio:.4f}")
        assert 0.0 < ratio < 1.0


def verify_central_second_moment():
    print("\n=== 4. CENTRAL-VALUE (u = 0) SCALAR MODEL COMPARED WITH 1 + 1/theta_Q ===")
    # For standard Selberg mollifier P(a) = log(Y/a)/log Y (Y = Q^{theta_Q}) in the 4-zeta Combined AFE at u = 0:
    # Primal + Dual = 2 * sum_{a1, a2 <= Y} (mu(a1)mu(a2) P(a1)P(a2) / [a1, a2]) * sum_k (1/k) V_even(prod_p * k^2 / Q)
    # Wait: at u = 0, sum_k (1/k) V(prod_p k^2 / Q) = (1/2) log(Q / prod_p) + gamma + O(1/Q^c)!
    # Multiplying by 2 (Primal + Dual are IDENTICAL at u = 0!):
    #   M_2(0) = sum_{a1, a2 <= Y} (mu(a1)mu(a2) P(a1)P(a2) / lcm(a1, a2)) * (log(Q / (a1*a2/g^2)) + 2*gamma)
    # Let's evaluate this EXACT Selberg quadratic form and verify it converges to 1 + 1/theta_Q (NO zeta(2) factor!!)!
    gamma_e = 0.5772156649015329
    for theta_Q in [0.25, 0.50]:
        vals = []
        for Y in [100, 500, 2000]:
            Q = Y ** (1.0 / theta_Q)
            logQ = math.log(Q)
            mu = mobius_upto(Y)
            logY = math.log(Y)
            P = [0.0] + [math.log(Y / a) / logY for a in range(1, Y + 1)]
            active = [a for a in range(1, Y + 1) if mu[a] != 0]
            # Fast Mobius inversion over g = gcd(a1, a2):
            # Better: direct sum for Y <= 300 takes < 0.05s using g | d trick!
            # Remember: 1/lcm(a1, a2) = (gcd(a1, a2)) / (a1 * a2) = (1/(a1*a2)) sum_{d|a1, d|a2} phi(d)
            # And log(Q * g^2 / (a1 * a2)) = log Q - log a1 - log a2 + 2 log g!
            # Write g * 2 log g = sum_{d | g} f(d) where f = (n * 2 log n) * mu!
            phi = list(range(Y + 1))
            for i in range(2, Y + 1):
                if phi[i] == i:
                    for j in range(i, Y + 1, i):
                        phi[j] -= phi[j] // i
            # Compute f_log(d) = sum_{e | d} mu(d/e) * (e * 2 log e)
            f_log = [0.0] * (Y + 1)
            for e in range(1, Y + 1):
                val_e = 2.0 * e * math.log(e)
                for m in range(1, Y // e + 1):
                    if mu[m] != 0:
                        f_log[e * m] += mu[m] * val_e
            # Now M_2(0) = sum_{d <= Y} [ phi(d) * (logQ + 2*gamma) * S0(d)^2 - 2*phi(d)*S0(d)*S1(d) + f_log(d)*S0(d)^2 ]
            # where S0(d) = sum_{d | a} mu(a) P(a) / a,  S1(d) = sum_{d | a} mu(a) P(a) log(a) / a!
            M2 = 0.0
            for d in range(1, Y + 1):
                s0 = 0.0
                s1 = 0.0
                for a in range(d, Y + 1, d):
                    if mu[a] != 0:
                        t = mu[a] * P[a] / a
                        s0 += t
                        s1 += t * math.log(a)
                M2 += phi[d] * ((logQ + 2.0 * gamma_e) * s0 * s0 - 2.0 * s0 * s1) + f_log[d] * s0 * s0
            vals.append((Y, M2))
        pred = 1.0 + 1.0 / theta_Q
        print(f"  theta_Q={theta_Q:.2f} (pred 1+1/thQ = {pred:.4f}): " +
              ", ".join(f"Y={Y}: {v:.4f}" for Y, v in vals))
        assert vals[0][1] < vals[1][1] < vals[2][1] < pred and abs(vals[-1][1] - pred) < 0.40


if __name__ == "__main__":
    # Determinant expansion, Haar moments E tr = E tr^2 = 0, E |tr|^2 = 1.
    a,b,y=sp.symbols("a b y")
    poly=sp.Poly((1-a*y+b*y**2-y**3)**2,a,b)
    assert sp.expand(poly.coeff_monomial(1)+poly.coeff_monomial(a*b))==1-4*y**3+y**6
    # Verify Proposition 2: E[D(y1)D(y2)/(D(x1)D(x2))] - 1 has minimum total degree 3 and vanishes at x_i=y_i.
    x1,x2,y1,y2=sp.symbols("x1 x2 y1 y2")
    d1,d2=1-y1**3,1-y2**3
    ca,cb=-y1*d2-y2*d1,y1**2*d2+y2**2*d1
    caa,cab,cbb=y1*y2,-y1*y2*(y1+y2),y1**2*y2**2
    hloc=sp.expand(d1*d2+cab+(cb+caa)*(x1+x2)+(ca+cbb)*x1*x2+caa*(x1*x2)**2+cbb*(x1**2+x1*x2+x2**2)+cab*x1*x2*(x1+x2))
    assert min(sum(m) for m,c in sp.Poly(hloc-1,x1,x2,y1,y2).terms() if c!=0)==3
    assert sp.simplify(hloc.subs({x1:y1,x2:y2})-1)==0
    # Verify exact local p-adic w6 Kloosterman evaluation:
    # S_{BFG}^{(p)}(a1, a2, b1, b2; p^a, p^b) = delta_{b=2} * p * S(a1, b1; p^{a-1}) for p^2 | a2, (a1*b1*b2, p) = 1.
    import cmath
    def kl2(u, v, m):
        if m == 1: return 1.0
        return sum(cmath.exp(2j*math.pi*(u*x + v*pow(x, -1, m))/m) for x in range(1, m) if math.gcd(x, m) == 1)
    for p_val in [3, 5]:
        a1, a2, b1, b2 = 1, p_val*p_val, 2, 1
        for a_exp, b_exp in ([(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2)] if p_val==3 else [(1,1),(1,2),(1,3),(2,1),(2,2)]):
            D1, D2 = p_val**a_exp, p_val**b_exp
            tot = 0j
            for B1 in range(0, D1, p_val):
                for C1 in range(D1):
                    if math.gcd(C1, p_val) != 1: continue
                    Z1 = pow(C1, -1, D1)
                    for B2 in range(D2):
                        rhs = -(B1*B2 + D2*C1)
                        if rhs % D1 != 0: continue
                        C2 = (rhs // D1) % D2
                        if math.gcd(math.gcd(B2, C2), p_val) != 1: continue
                        Y2, Z2 = (0, pow(C2, -1, D2)) if math.gcd(C2, p_val) == 1 else (pow(B2, -1, D2), 0)
                        tot += cmath.exp(2j*math.pi*((a1*B1 - b1*Z1*B2)/D1 + (a2*B2 + b2*(Y2*D1 - Z2*B1))/D2))
            expected = (p_val * kl2(a1, b1, p_val**(a_exp - 1))) if b_exp == 2 else 0.0
            assert abs(tot - expected) < 1e-8, f"Mismatch at p={p_val}, ({a_exp},{b_exp}): {tot} vs {expected}"
    # Verify exact root-number square identity eps(pi)^2 = conj(A(1,p)) - A(p,1) for alpha_p=p^(-1/2-rho), beta_p=p^(2*rho)
    p_s, r_s = sp.symbols("p rho", positive=True)
    alpha_p, beta_p = p_s**(-sp.Rational(1, 2) - sp.I*r_s), p_s**(2*sp.I*r_s)
    A1p_conj = sp.conjugate(alpha_p + beta_p)
    Ap1 = alpha_p * beta_p
    assert sp.simplify((A1p_conj - Ap1) - p_s**(-2*sp.I*r_s)) == 0
    # Verify non-negativity of BB (5.7)-(5.8) h^{e1,e2}(t,r) across all 30 extreme rays for all 4 sign pairs
    import itertools
    for e1, e2 in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
        for bits in itertools.product((0, 1), repeat=5):
            if bits == (0, 0, 0, 0, 0) or bits == (1, 1, 1, 1, 1):
                continue
            t1, mt2, r1, r2, r3 = bits
            t2 = -mt2
            h_val = (-e2*abs(r1-r2) - e1*e2*abs(r1-r3) - e1*abs(r2-r3) - e1*e2*abs(t1+t2)
                     + e1*e2*abs(t1-r1) + e1*abs(t1-r2) + abs(t1-r3)
                     + abs(t2+r1) + e2*abs(t2+r2) + e1*e2*abs(t2+r3))
            assert h_val >= 0, f"Negative h^({e1},{e2}) = {h_val} at {bits}"
    verify_trig_flatness()
    verify_plucker_divisibility()
    verify_combined_afe_cancellation()
    verify_central_second_moment()
    print("\nAll finite algebraic, p-adic Kloosterman, and scalar model checks passed.")
    # Dual Piece 2 permits D1=p,D2=1. Check the actual representative.
    p=sp.symbols('p',positive=True)
    g=sp.Matrix([[0,1,0],[-1,0,0],[p,0,1]])
    assert g.det()==1
    assert g==sp.Matrix([[1,0,0],[0,1,-1/p],[0,0,1]])*sp.diag(1,1/p,p)*sp.Matrix([[0,1,0],[0,0,1],[1,0,0]])*sp.Matrix([[1,0,1/p],[0,1,0],[0,0,1]])
    T=sp.symbols('T',positive=True)
    for X,Y,expected in [(sp.sqrt(p),p**sp.Rational(3,4),T**sp.Rational(3,2)*p**sp.Rational(3,4)),(p/T,sp.sqrt(p*T),T**3)]:
        assert sp.simplify(sp.sqrt(p*T**3/X)*Y**2/p-expected)==0
    print("Dual Piece 2 cell and cutoff identities passed.")
    # Verify GL(3) Cauchy identity term-by-term inequality c_pi(l^k) >= |A_pi(1, l^k)|^2 (used in Proposition 9(3))
    a1,a2,a3,b1,b2,b3,X_s=sp.symbols('a1 a2 a3 b1 b2 b3 X')
    # Compute truncated product prod_{i,j} (1 + a_i b_j X + (a_i b_j X)^2 + (a_i b_j X)^3) mod X^4
    c0, c1, c2, c3 = sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0)
    for ai in (a1,a2,a3):
        for bj in (b1,b2,b3):
            u = ai*bj
            c3 = sp.expand(c3 + c2*u + c1*u**2 + c0*u**3)
            c2 = sp.expand(c2 + c1*u + c0*u**2)
            c1 = sp.expand(c1 + c0*u)
    def h_poly(k, xs):
        return sum(xs[0]**i * xs[1]**j * xs[2]**(k-i-j) for i in range(k+1) for j in range(k+1-i))
    assert sp.expand(c1 - h_poly(1,(a1,a2,a3))*h_poly(1,(b1,b2,b3))) == 0
    e2a, e2b = a1*a2+a1*a3+a2*a3, b1*b2+b1*b3+b2*b3
    assert sp.expand(c2 - h_poly(2,(a1,a2,a3))*h_poly(2,(b1,b2,b3)) - e2a*e2b) == 0
    s21a = sp.expand(h_poly(1,(a1,a2,a3))*e2a - a1*a2*a3)
    s21b = sp.expand(h_poly(1,(b1,b2,b3))*e2b - b1*b2*b3)
    assert sp.expand(c3 - h_poly(3,(a1,a2,a3))*h_poly(3,(b1,b2,b3)) - s21a*s21b - a1*a2*a3*b1*b2*b3) == 0
    print("GL(3) Cauchy identity term-by-term positivity passed.")
