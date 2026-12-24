"""Exact anchors for the five-constant pressure term (reports/turbmom_ops/b1d/v2_broken_assumption.md). No data file is read, nothing is fitted.
Shear dU1/dx2 = 1, time in S t. x = eps/(S k). Rapid limit: x = 0, no viscosity, isotropic start."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from turbmom_v2_tid_common import LRR, NAMES, SSG, rate


def series(order=4):
    """b(t) of exact linear theory as a power series: average over the directions of k of A(t) (I - kk) A(t)^T."""
    t, z, f = sp.symbols("t z f")
    s = sp.sqrt(1 - z * z)
    k = sp.Matrix([z, s * sp.cos(f), s * sp.sin(f)])
    a1, a2, a3 = sp.symbols("a1 a2 a3")
    K = sp.Matrix([a1, a2 - t * a1, a3])
    inv = sum((2 * t * a1 * a2 - t * t * a1**2)**n for n in range(order + 1))       # 1/k^2, |k(0)| = 1
    M = sp.Matrix(3, 3, lambda i, j: 0 if j != 1 else sp.expand(2 * K[i] * a1 * inv) - (1 if i == 0 else 0))
    cut = lambda e: sum(sp.expand(e).coeff(t, n) * t**n for n in range(order + 1))
    M, A = M.applyfunc(cut), sp.eye(3)
    for _ in range(order):
        A = sp.eye(3) + (M * A).applyfunc(cut).applyfunc(lambda e: sp.integrate(e, t))
        A = A.applyfunc(cut)
    k0 = sp.Matrix([a1, a2, a3])
    Q = (A * (sp.eye(3) - k0 * k0.T) * A.T).applyfunc(cut)

    def mean(e):                                       # average of monomials over the sphere
        out = 0
        for (i, j, l), c in sp.Poly(e, a1, a2, a3).terms():
            if i % 2 == j % 2 == l % 2 == 0:
                d = lambda n: sp.factorial2(n - 1) if n else 1
                out += c * d(i) * d(j) * d(l) / sp.factorial2(i + j + l + 1)
        return sp.expand(out)
    R = Q.applyfunc(mean)
    q = R.trace()
    b = (R / q - sp.eye(3) / 3).applyfunc(lambda e: sp.series(sp.simplify(e), t, 0, order + 1).removeO())
    return t, b


def linear_theory(times, n1=400, n2=96, h=.02):
    """Exact stresses R/k(0) and pressure term phi/k at the given times."""
    T = times[-1]
    c = np.arcsinh(3 * T)
    u, wu = np.polynomial.legendre.leggauss(n1)
    k1 = np.sinh(c * u) / (3 * T)
    w1 = wu * c * np.cosh(c * u) / (3 * T)
    f = 2 * np.pi * (np.arange(n2) + .5) / n2
    s = np.sqrt(1 - k1**2)
    k = np.array([np.repeat(k1[:, None], n2, 1), s[:, None] * np.cos(f), s[:, None] * np.sin(f)])
    w = np.repeat(w1[:, None], n2, 1) / n2 / 2
    A = np.zeros((3, 3) + w.shape)
    A[0, 0] = A[1, 1] = A[2, 2] = 1.
    P0 = np.eye(3)[:, :, None, None] - k[:, None] * k[None]

    def d(t, A):
        K = np.array([k[0], k[1] - t * k[0], k[2]])
        g = 2 * K * k[0] / (K * K).sum(0)
        g[0] -= 1
        return g[:, None] * A[1][None]
    out, t = [], 0.
    for goal in times:
        while t < goal - 1e-9:
            k1_ = d(t, A); k2_ = d(t + h / 2, A + h / 2 * k1_); k3_ = d(t + h / 2, A + h / 2 * k2_); k4_ = d(t + h, A + h * k3_)
            A = A + h / 6 * (k1_ + 2 * k2_ + 2 * k3_ + k4_)
            t += h
        Q = np.einsum("il...,lm...,jm...->ij...", A, P0, A)
        D = np.einsum("il...,lm...,jm...->ij...", d(t, A), P0, A)
        R, dR = (Q * w).sum((-1, -2)), (D * w).sum((-1, -2))
        dR = dR + dR.T
        P = -np.outer([1, 0, 0], R[1]) - np.outer([1, 0, 0], R[1]).T
        kk = np.trace(R) / 2
        out.append((R / 2 / kk - np.eye(3) / 3, (dR - P) / kk, kk))
    return out


def needed(b, phi, g1s=0.):
    """g3s, g4, g5 that the exact pressure term asks for at one instant, given g1s."""
    p = -2 * b[0, 1]
    f = phi + g1s * p * b
    g5 = (f[0, 0] - f[1, 1]) / (2 * b[0, 1])
    g4 = -1.5 * f[2, 2] / b[0, 1]
    size = np.sqrt((b * b).sum())
    g3s = (.8 - 2 * (f[0, 1] - g4 * (b[0, 0] + b[1, 1]) / 2 - g5 * (b[1, 1] - b[0, 0]) / 2)) / size
    return g3s, g4, g5


def steady(p, pe):
    """Steady plain shear of the closed form at P/eps = pe: b11, b22, b12."""
    g1, g1s, g3s, g4, g5 = p
    l = (g1 + g1s * pe + 2 * (pe - 1)) / pe
    m, e = 1 - g5 / 2, g4 / 2 - 1
    D, E, u = 2 * m / l, -2 / 3 * e / l, .02
    for _ in range(500):
        u = max((4 / 15 + g3s * np.sqrt(D * D / 2 + 1.5 * E * E + 2 * u) / 2 - 2 / l * (m * m - e * e / 3)) / 2 / l, 0)
    return np.array([(E + D) / 2, (E - D) / 2, -np.sqrt(u)])


if __name__ == "__main__":
    t, b = series()
    print("1. Exact linear theory from isotropy, power series in S t")
    for n, (i, j) in (("b11", (0, 0)), ("b22", (1, 1)), ("b33", (2, 2)), ("b12", (0, 1))):
        print(f"   {n} = {sp.collect(b[i, j], t)}")
    # the closed form in the same limit: b12 = -(2/15) t + ..., with |b| = sqrt2 (2/15) t at first order
    g1s, g3s, g4, g5 = sp.symbols("g1s g3s g4 g5")
    c11, c22, d3 = b[0, 0].coeff(t, 2), b[1, 1].coeff(t, 2), b[0, 1].coeff(t, 3)
    s12 = -sp.Rational(2, 15)
    m11 = s12 * (-2 + g4 / 6 + g5 / 2 + sp.Rational(2, 3)) / 2
    m22 = s12 * (g4 / 6 - g5 / 2 + sp.Rational(2, 3)) / 2
    sol = sp.solve([m11 - c11, m22 - c22], [g4, g5])
    # third order of b12 with g3s = 0:  db12/dt = [-2(b22+1/3) - g1s p b12 + .4 + g4 (b11+b22)/2 + g5 (b22-b11)/2]/2 - b12 p,  p = -2 b12
    rhs3 = (-2 * c22 + 2 * g1s * s12**2 + g4 * (c11 + c22) / 2 + g5 * (c22 - c11) / 2) / 2 + 2 * s12**2
    gs = sp.solve(rhs3.subs(sol) / 3 - d3, g1s)[0]
    print(f"   t:   g3 = 0.8, met by construction.  t^2 in b12: exact 0; the form gives {sp.nsimplify(sp.sqrt(2)) * sp.Rational(2, 15) / 8} g3s, so g3s = 0")
    print(f"   t^2 in b11, b22: g4 = {sol[g4]} = {float(sol[g4]):.4f}, g5 = {sol[g5]} = {float(sol[g5]):.4f}.  t^3 in b12: g1s = {gs} = {float(gs):.4f}")
    print(f"   the exact-symmetry line at that g5 asks for g4 = 24/7 - 9/7 g5 = {float(sp.Rational(24,7)-sp.Rational(9,7)*sol[g5]):.4f}")
    early = np.array([np.nan, float(gs), 0., float(sol[g4]), float(sol[g5])])

    times = np.array([.02, .5, 1, 2, 3, 4, 6, 8, 12, 16])
    full, half = linear_theory(times, 800, 192), linear_theory(times)
    err = max(abs(a[0] - c[0]).max() for a, c in zip(full, half))
    chk = max(abs(float(b[i, j].subs(t, .5)) - full[1][0][i, j]) for i, j in ((0, 0), (1, 1), (0, 1)))
    print(f"\n2. The same theory over finite time (two direction grids agree within {err:.0e}; series at S t 0.5 within {chk:.0e})")
    print("   Constants the exact pressure term asks for at each instant. Left: g1s = 0. Right: g1s = 1.8 (SSG)")
    print("     S t    b11     b22     b33     b12      g3s    g4     g5        g3s    g4     g5")
    for s, (B, F, _) in zip(times, full):
        print(f"   {s:5.2f}  " + " ".join(f"{v:+.3f}" for v in (B[0, 0], B[1, 1], B[2, 2], B[0, 1])) + "   " + " ".join(f"{v:6.2f}" for v in needed(B, F)) + "    " + " ".join(f"{v:6.2f}" for v in needed(B, F, 1.8)))
    print("   Linear theory against the closed form at x = 0, b11 b22 b12:")
    for n, p in (("early anchors", early), ("SSG", SSG), ("LRR", LRR)):
        g, q, z, row = np.append(np.nan_to_num(p), 0), np.zeros(3), 0., []
        for s in (2, 4, 8, 16):
            while z < s - 1e-9:
                a = rate(q, 0., g, 0.); c = rate(q + .005 * a, 0., g, 0.); e = rate(q + .005 * c, 0., g, 0.); f = rate(q + .01 * e, 0., g, 0.)
                q = np.clip(q + .01 / 6 * (a + 2 * c + 2 * e + f), -1, 1); z += .01
            row.append(f"S t {s}: " + " ".join("%+.2f" % v for v in q))
        print(f"      {n:14s} " + "   ".join(row))
    print("      exact          " + "   ".join(f"S t {s}: " + " ".join("%+.2f" % v for v in (B[0, 0], B[1, 1], B[0, 1])) for s, (B, _, _) in zip(times, full) if s in (2, 4, 8, 16)))

    print("\n3. Long time in linear theory: v dies, b11 -> 2/3 and b22 -> -1/3 with b12 -> 0. A steady state of the closed form there needs, with l = g1s + 2,")
    print(f"   g4 = g5 = 2 - l and l = 0.8 + {1.5*np.sqrt(2/3):.4f} g3s. With g3s = 0: g4 = g5 = 1.2, g1s = -1.2. With g1s >= 0: g3s >= {1.2/(1.5*np.sqrt(2/3)):.2f} and g4 = g5 <= 0")
    chk = rate(np.array([2 / 3, -1 / 3, 0.]), 0., np.array([0, -1.2, 0, 1.2, 1.2, 0]), 0.)
    print(f"   check: rate of change of the closed form there {abs(chk).max():.0e}")

    print("\n4. Early anchors and steady shear together. Only g1 is left. Measured steady state (map, condition 1): +0.212 -0.157 -0.156, spread 0.049 0.035 0.010; P/eps 1.28 to 1.84")
    M, sd = np.array([.212, -.157, -.156]), np.array([.049, .035, .010])
    for pe in (1.28, 1.56, 1.84):
        G = np.linspace(0, 20, 4001)
        dev = np.array([np.max(abs(steady(np.append(g, early[1:]), pe) - M) / sd) if (g + early[1] * pe + 2 * (pe - 1)) > .05 else np.inf for g in G])
        g = G[dev.argmin()]
        q = steady(np.append(g, early[1:]), pe)
        print(f"   P/eps {pe}: closest at g1 = {g:.2f}: " + " ".join("%+.3f" % v for v in q) + f"; worst component {dev.min():.1f} spreads off")
    D, E = M[0] - M[1], M[0] + M[1]
    print(f"   by ratio, whatever g1, g1s, g3s and P/eps: (2 - g4)/(2 - g5) = 3E/D. Early anchors {float((2-sol[g4])/(2-sol[g5])):.2f}; measured {3*E/D:.2f}; range over the spreads {3*(E-.06)/(D+.06):.2f} to {3*(E+.06)/(D-.06):.2f}")

    print("\n4b. The same with the rapid constants linear theory asks for later on (section 2, g1s = 0), kept fixed; only g1 is left")
    for s in (2., 3., 4., 6., 8.):
        B, F, _ = full[list(times).index(s)]
        c = needed(B, F)
        dev_f = 0.
        g, q, z = np.array([0., 0., *c, 0.]), np.zeros(3), 0.
        for goal, (Bx, _, _) in zip(times[1:9], full[1:9]):
            while z < goal - 1e-9:
                k1 = rate(q, 0., g, 0.); k2 = rate(q + .005 * k1, 0., g, 0.); k3 = rate(q + .005 * k2, 0., g, 0.); k4 = rate(q + .01 * k3, 0., g, 0.)
                q = q + .01 / 6 * (k1 + 2 * k2 + 2 * k3 + k4); z += .01
            dev_f = max(dev_f, abs(q - np.array([Bx[0, 0], Bx[1, 1], Bx[0, 1]])).max())
        G = np.linspace(2, 12, 1001)
        dev = np.array([np.max(abs(steady(np.array([v, 0., *c]), 1.56) - M) / sd) for v in G])
        q = steady(np.array([G[dev.argmin()], 0., *c]), 1.56)
        print(f"   from S t {s:.0f}: g3s {c[0]:.2f} g4 {c[1]:.2f} g5 {c[2]:.2f}: largest error of any b against linear theory up to S t 12: {dev_f:.2f};  steady shear at P/eps 1.56: g1 {G[dev.argmin()]:.2f}, "
              + " ".join("%+.3f" % v for v in q) + f", worst component {dev.min():.1f} spreads off")

    print("\n5. Realizability in plane shear (a stress component that reaches zero may not go negative)")
    print("   v = 0: b12 = 0 and P = 0, so the rate is x (g1 - 2)/3: g1 >= 2.  w = 0: rate = P (g1s + g4)/3 + x (g1 - 2)/3: also g1s + g4 >= 0 for fast shear")
    print("   near v = 0, first order in b12: rate of v^2 is b12 (g4/3 - g5 - 2 g1s/3). For stress of the usual sign (b12 < 0) the bracket must be <= 0:")
    for n, p in (("early anchors", early), ("SSG", SSG), ("LRR", LRR)):
        print(f"      {n:14s} {p[3]/3 - p[4] - 2*p[1]/3:+.2f}")

    print("\n6. Same stress, different pressure. Eddies that don't vary along the span, stress isotropic (b = 0), against isotropic eddies: phi_12/(S k)")
    a = 2 * np.pi * (np.arange(64) + .5) / 64
    c, s = np.cos(a), np.sin(a)                        # n = (c, s, 0), in-plane velocity e(-s, c), e^2 = 4k/3, span velocity carries the rest
    print(f"   spanwise-uniform eddies {2*np.mean(c*c*c*c - c*s*s*c)*4/3:.4f}; isotropic eddies 0.4000. Any function of b alone gives one value")

    print("\n7. What each fault would leave: change of b11 b22 b33 b12 when it is switched on. Constant S k/eps; base set g1 3.4, g1s 0, and the rapid constants of linear theory at S t 4")
    tt = np.concatenate([[0.], times[2:]])
    N = np.array([needed(B, F) for B, F, _ in full])
    N = np.vstack([[0., 24 / 7, 0.], N[2:]])
    at4 = N[list(tt).index(4.)]

    def run(sk, fault, goals=(2., 4., 8.)):
        q, z, h, row = np.zeros(3), 0., .02, []
        def f(q, z):
            g = np.array([3.4, 0., *at4, 0.])
            x = 1 / sk
            if fault == "rapid":
                g[2:5] = [np.interp(z, tt, N[:, j]) for j in range(3)]
            if fault == "eps":
                x = .8 / sk
            if fault == "slow":
                g[0] *= 1.3
            if fault == "start":
                g[0] *= 1 - np.exp(-z / 2)
            d = rate(q, x, g, 0.)
            if fault == "eps12":
                d[2] -= .3 * 3.4 * x * q[2] / 2
            return d
        for goal in goals:
            while z < goal - 1e-9:
                a = f(q, z); c = f(q + h / 2 * a, z + h / 2); e = f(q + h / 2 * c, z + h / 2); w = f(q + h * e, z + h)
                q = q + h / 6 * (a + 2 * c + 2 * e + w); z += h
            row.append(np.array([q[0], q[1], -q[0] - q[1], q[2]]))
        return np.array(row)
    for sk in (5., 16.):
        base = run(sk, "")
        print(f"   S k/eps {sk:.0f}                                              S t 2                       S t 4                       S t 8")
        for k, n in (("", "base values"), ("rapid", "rapid constants drift as linear theory asks"), ("slow", "slow term 30% stronger"), ("start", "slow term grows from zero over 2 shear times"),
                     ("eps12", "extra loss of shear stress only, 0.3 g1"), ("eps", "eps/k 20% too low")):
            v = run(sk, k) - (base if k else 0)
            print(f"      {n:45s} " + "    ".join(" ".join("%+.2f" % c for c in q) for q in v))
