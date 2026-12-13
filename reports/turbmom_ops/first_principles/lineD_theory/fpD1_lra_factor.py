"""fpD1: the factor c in the LRA response equation and the Kolmogorov constant it implies, as frozen in
LOOPD1_FREEZE.md (6c345f9). Line D, owner sandbox, 2026-12-13. Screen-grade. Exits non-zero unless the verdict is PASS.

fp13_lra_rate.py cannot be imported (it runs and exits at import), so its fixed-point solver is repeated here with
the product c*K_o as the one parameter. Nothing else is taken from it.
"""
import sys
import numpy as np

rng = np.random.default_rng(20261213)
GL = np.polynomial.legendre.leggauss


# ---------------------------------------------------------------- response function for c*K_o = 1
def A_of(x, n=400):
    mu, w = GL(n)
    return np.array([np.sum(w * (1 - mu**2)**2 / (1 + xi**2 - 2 * xi * mu)) for xi in x])


def solve_ghat(nxi, nx, xi_max=30.0):
    xi = np.linspace(0.0, xi_max, nxi)
    lx = np.linspace(np.log(1e-6), np.log(1e6), nx)
    x = np.exp(lx)
    kern = 0.25 * x**(-1 / 3) * A_of(x) * x                          # c K_o / 4 with c K_o = 1; dx = x dln x
    g = np.exp(-xi**2 / 4)
    for it in range(800):
        I = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(xi))])
        Iz = np.interp(np.outer(xi, x**(2 / 3)), xi, I, right=I[-1])
        h = np.sum(0.5 * (kern[1:] * Iz[:, 1:] + kern[:-1] * Iz[:, :-1]) * np.diff(lx), 1)
        H = np.concatenate([[0.0], np.cumsum(0.5 * (h[1:] + h[:-1]) * np.diff(xi))])
        new = np.exp(-H)
        d = np.max(np.abs(new - g))
        g = 0.5 * g + 0.5 * new
        if d < 1e-11:
            break
    I = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(xi))])
    return xi, g, I[-1], h[-1]


# ---------------------------------------------------------------- triad function and flux
def S_triad(k, p, q, E, theta):
    x = (p * p + q * q - k * k) / (2 * p * q)
    y = (k * k + q * q - p * p) / (2 * k * q)
    z = (k * k + p * p - q * q) / (2 * k * p)
    return theta * ((x * y + z**3) / q * E(q) * (k * k * E(p) - p * p * E(k))
                    + (x * z + y**3) / p * E(p) * (k * k * E(q) - q * q * E(k)))


def flux(theta_fn, n1, n2, vmax=1e5):
    """Pi for E = k^(-5/3), Kraichnan's form; theta_fn(v, w) is the triple relaxation time of the triad (1, v, w)."""
    E = lambda k: k**(-5.0 / 3.0)
    # region 1: v, w < 1 < v + w.  v = exp(-u) on (0, 1); w = 1 - v t
    xu, wu = GL(n1)
    xt, wt = GL(n1 // 2)
    edges = np.linspace(0.0, 30.0, 16)
    tot1 = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        u = 0.5 * (b - a) * xu + 0.5 * (a + b)
        v = np.exp(-u)[:, None]
        t = (0.5 * xt + 0.5)[None, :]
        w = 1 - v * t
        f = S_triad(1.0, v, w, E, theta_fn(v + 0 * w, w)) * np.log(1 / np.maximum(v, w)) * v * v   # dv dw = v du * v dt
        tot1 += 0.5 * (b - a) * np.sum(wu[:, None] * (0.5 * wt)[None, :] * f)
    # region 2: v, w > 1, |v - w| < 1
    tot2 = 0.0
    xv, wv = GL(n2)
    xw, ww = GL(n2 // 2)
    edges = np.concatenate([[0.0], np.linspace(np.log(2.0), np.log(vmax), 14)])
    for a, b in zip(edges[:-1], edges[1:]):
        lv = 0.5 * (b - a) * xv + 0.5 * (a + b)
        v = np.exp(lv)[:, None]
        lo = np.maximum(1.0, v - 1)
        hi = v + 1
        w = lo + (hi - lo) * (0.5 * xw + 0.5)[None, :]
        f = S_triad(1.0, v, w, E, theta_fn(v + 0 * w, w)) * np.log(np.minimum(v, w)) * v * (hi - lo)
        tot2 += 0.5 * (b - a) * np.sum(wv[:, None] * (0.5 * ww)[None, :] * f)
    return 0.5 * (tot1 - tot2), 0.5 * tot1, -0.5 * tot2


def theta_from_g(xi, g, c_tail, nt=160):
    xt, wt = GL(nt)
    T = 24.0                                                         # in units of the fastest member's time

    def gfun(z):
        out = np.interp(z, xi, g)
        far = z > xi[-1]
        out[far] = g[-1] * np.exp(-c_tail * (z[far] - xi[-1]))
        return out

    def theta(v, w):
        m = np.maximum(1.0, np.maximum(v, w))**(2 / 3)
        tot = np.zeros_like(v)
        for a, b in ((0.0, 2.0), (2.0, 6.0), (6.0, T)):
            for x_, w_ in zip(xt, wt):
                t = (0.5 * (b - a) * x_ + 0.5 * (a + b)) / m
                tot += 0.5 * (b - a) * w_ / m * gfun(t) * gfun(v**(2 / 3) * t) * gfun(w**(2 / 3) * t)
        return tot

    return theta


# ---------------------------------------------------------------- self-checks
ok = True
# S1: tensor contraction of eq. (23) against the reduced kernel
worst = 0.0
for xq in (0.3, 1.7):
    k = np.array([0.0, 0.0, 1.0])
    mu, wm = GL(200)
    ph = (np.arange(64) + 0.5) * 2 * np.pi / 64
    acc = 0.0
    for m_, w_ in zip(mu, wm):
        for f_ in ph:
            s = np.sqrt(1 - m_ * m_)
            q = xq * np.array([s * np.cos(f_), s * np.sin(f_), m_])
            p = k - q
            Pk = np.eye(3) - np.outer(k, k)
            Qq = np.eye(3) - np.outer(q, q) / (q @ q)
            T_il = np.einsum("ib,a,b,c,l,ca->il", Pk, k, p, p, p, Qq) / (p @ p)   # P_ib k_a p_b p_c p_l Q_ca / p^2
            acc += w_ / 64 * 0.5 * np.trace(T_il @ Pk)                              # half trace on G_lj = P_lj
    ref = 0.5 * np.sum(wm * (1 - mu**2)**2 * xq**2 / (1 + xq**2 - 2 * xq * mu))
    worst = max(worst, abs(acc / ref - 1))
s1 = worst < 0.01
ok &= s1
print(f"S1 tensor contraction of (23) against the reduced kernel, largest relative difference {worst:.1e}: {'PASS' if s1 else 'FAIL'}")

# S2: the two Wick pairings of step 4 are equal
C = rng.standard_normal((6, 6)); C = C @ C.T
sv = rng.standard_normal(3)
a = np.einsum("a,c,a,c->", sv, sv, C[0, 1:4], C[1:4, 5])
b = np.einsum("a,c,c,a->", sv, sv, C[0, 1:4], C[1:4, 5])
s2 = abs(a - b) < 1e-12 * abs(a)
ok &= s2
print(f"S2 the two pairings are equal (difference {abs(a-b):.1e}): {'PASS' if s2 else 'FAIL'}")

# S3: detailed conservation of the triad function
Earb = lambda k: k**1.3 * np.exp(-0.7 * k) + 0.2 / (1 + k**2)
th = lambda k, p, q: 1.0 / (k**0.4 + p**0.4 + q**0.4)                # any function symmetric in the three
res = 0.0
for _ in range(2000):
    k, p = rng.uniform(0.2, 3, 2)
    q = rng.uniform(abs(k - p) + 1e-3, k + p - 1e-3)
    parts = [S_triad(k, p, q, Earb, th(k, p, q)), S_triad(p, q, k, Earb, th(k, p, q)), S_triad(q, k, p, Earb, th(k, p, q))]
    res = max(res, abs(sum(parts)) / max(abs(v) for v in parts))
s3 = res < 1e-10
ok &= s3
print(f"S3 detailed conservation S(k,p,q) + S(p,q,k) + S(q,k,p) = 0, largest relative residual {res:.1e}: {'PASS' if s3 else 'FAIL'}")

# S4: EDQNM benchmark, K_o = 2.76 lambda^(2/3)
th_e = lambda v, w: 1.0 / (1 + v**(2 / 3) + w**(2 / 3))
PiE, _, _ = flux(th_e, 120, 120)
PiE2, _, _ = flux(th_e, 180, 180, vmax=1e6)
coef = (np.sqrt(0.75) / PiE)**(2 / 3)
s4 = abs(coef / 2.76 - 1) < 0.015 and abs(PiE2 / PiE - 1) < 0.01
ok &= s4
print(f"S4 EDQNM benchmark: K_o = {coef:.3f} lambda^(2/3) (published 2.76; flux number {PiE:.5f}, refined {PiE2:.5f}): {'PASS' if s4 else 'FAIL'}")

# ---------------------------------------------------------------- the response function and the Kolmogorov constant
xi, g, Ihat, chat = solve_ghat(3001, 900)
xi2, g2, Ihat2, chat2 = solve_ghat(6001, 1500)
Pi1, r1a, r1b = flux(theta_from_g(xi, g, chat), 96, 96)
Pi2, r2a, r2b = flux(theta_from_g(xi2, g2, chat2, nt=220), 144, 144, vmax=1e6)
s5 = abs(Pi2 / Pi1 - 1) < 0.01 and abs(Ihat2 / Ihat - 1) < 0.005
ok &= s5
print(f"S5 refinement: Fhat = {Pi1:.5f} (refined {Pi2:.5f}; the two regions {r2a:.5f}, {r2b:.5f}); Ihat = {Ihat:.4f} (refined {Ihat2:.4f}); "
      f"long-time decay rate chat = {chat:.4f} (refined {chat2:.4f}): {'PASS' if s5 else 'FAIL'}")
Ko = {c: c**(1 / 3) * Pi2**(-2 / 3) for c in (1, 2)}
print(f"Kolmogorov constant implied by the reduction: K_o(c=1) = {Ko[1]:.3f}, K_o(c=2) = {Ko[2]:.3f}; published 1.72")
for c in (1, 2):
    a = np.sqrt(c * Ko[c])
    print(f"   c = {c}, self-consistent K_o = {Ko[c]:.3f}: I_inf = {Ihat2/a:.4f}, g at xi = 0.5 .. 3: "
          + " ".join(f"{np.interp(a*v, xi2, g2):.3f}" for v in (0.5, 1, 1.5, 2, 2.5, 3)))
a = np.sqrt(2 * 1.72)
print(f"   c = 2 with the published K_o = 1.72: I_inf = {Ihat2/a:.4f}, decay rate c_inf = {chat2*a:.4f}, g at xi = 0.52 .. 3.02: "
      + " ".join(f"{np.interp(a*v, xi2, g2):.3f}" for v in (0.52, 1.02, 1.52, 2.02, 2.52, 3.02)))
print("   figure 1 of the paper read at 400 dpi (LOOP9), xi = 0.52 .. 3.02:            0.817 0.513 0.273 0.132 0.058 0.025")
h2 = abs(Ko[2] / 1.72 - 1) < 0.02
h1 = abs(Ko[1] / 1.72 - 1) < 0.02
verdict = "PASS" if (ok and h2) else ("FAIL-A" if (ok and h1) else "FAIL-B")
print(f"VERDICT: {verdict}")
sys.exit(0 if verdict == "PASS" else 1)
