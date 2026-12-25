"""Exploration, screen-grade, paper only, no benchmark flow: how long does a swirl keep its temperature?  Round low-speed turbulence, similar range.
Page with the marks, pushed before this file: reports/turbmom_ops/pieces/heat/memory_of_heat.md.
Spectra U = Ko/(4 pi) k^(-11/3), Q (temperature) and f (heat flux under a uniform gradient, F_n;g = P_ng f).  Three-swirl correlations are built as tensors
from the exact coefficients; every constant follows from one balance at k = 1.  d3p = 2 pi p q dp dq, smaller leg in logs, both assignments summed."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_pressure_partner import memory  # noqa: E402

E = lambda spec, *a: np.einsum(spec, *a, optimize=True)
OUT = 0.784, 2.029                                                                     # fading rate and Ko of the 5th form (turbmom_v2_component_size, _smallest_swirls)


class Triads:
    """k = p + q at k = 1, k along z; p and q in the plane x-z"""
    def __init__(self, ns, nl, nt, lo=1e-6):
        cuts = np.log([lo, 1e-4, 1e-2, 0.1, 0.3, 0.5, 0.8, 1.3, 3, 10, 1e2, 1e4])
        x, w = np.polynomial.legendre.leggauss(ns)
        a, b = cuts[:-1, None], cuts[1:, None]
        s = np.exp((a + b) / 2 + (b - a) / 2 * x).ravel()
        ws = ((b - a) / 2 * w).ravel() * s
        x, w = np.polynomial.legendre.leggauss(nl)
        a, b = np.maximum(s, 1 - s)[:, None], 1 + s[:, None]
        l, wl = (a + b) / 2 + (b - a) / 2 * x, (b - a) / 2 * w
        s, W = np.broadcast_to(s[:, None], l.shape).ravel(), (ws[:, None] * wl).ravel()
        l = l.ravel()
        self.p, self.q = np.concatenate([s, l]), np.concatenate([l, s])
        self.W = 2 * np.pi * self.p * self.q * np.concatenate([W, W])
        z = (1 + self.p ** 2 - self.q ** 2) / 2
        r = np.sqrt(np.maximum(self.p ** 2 - z * z, 0))
        self.P = np.stack([r, 0 * r, z], 1)
        self.K = np.zeros_like(self.P); self.K[:, 2] = 1
        self.Q = self.K - self.P
        self.lt = np.linspace(np.log(1e-6), np.log(1e6), nt)

    def time(self, *legs):
        """int_0^inf ds of the product of memories; legs = (curve, wave number)"""
        fast = np.max([k for _, k in legs], 0) ** (2 / 3)
        d, tot = self.lt[1] - self.lt[0], 0
        for u in self.lt:
            s, m = np.exp(u) / fast, 1
            for g, k in legs:
                m = m * g(k ** (2 / 3) * s) * (k ** (-2 / 3) if getattr(g, "gain", 0) else 1)
            tot = tot + d * s * m
        return tot


proj = lambda k: np.eye(3) - k[:, :, None] * k[:, None, :] / (k * k).sum(1)[:, None, None]
num = lambda k: np.sqrt((k * k).sum(1))


def M(k):
    """u_a(k)' = M_amn u_m u_n, without the factor -i; both orders of the pair"""
    P = proj(k)
    return E("tm,tan->tamn", k, P) + E("tn,tam->tamn", k, P)


def source_uuu(k1, k2, k3, U):
    A, B, C = (proj(k) * U(num(k))[:, None, None] for k in (k1, k2, k3))
    return -1j * (E("tamn,tmb,tnc->tabc", M(k1), B, C) + E("tbmn,tma,tnc->tabc", M(k2), A, C) + E("tcmn,tma,tnb->tabc", M(k3), A, B))


def source_uut(k1, k2, k3, U, f):
    """<u_a(k1) u_b(k2) theta(k3)>, last index: direction of the mean gradient"""
    A, B = (proj(k) * U(num(k))[:, None, None] for k in (k1, k2))
    F1, F2, F3 = (proj(k) * f(num(k))[:, None, None] for k in (k1, k2, k3))
    return -1j * (E("tamn,tmb,tng->tabg", M(k1), B, F3) + E("tbmn,tma,tng->tabg", M(k2), A, F3) + E("tj,tja,tbg->tabg", k3, A, F2) + E("tj,tjb,tag->tabg", k3, B, F1))


def slope(T):
    """constant flux carried by the similar state: transfer at k = 1 vanishes there, and flux = - d(transfer)/d(exponent)"""
    d = 0.01
    a, b, z = T(d), T(-d), T(0.0)
    return -(a - b) / (2 * d), z / abs((a - b) / (2 * d))


def velocity(t, g, Ko):
    th = t.time((g, np.ones(len(t.p))), (g, t.p), (g, t.q))

    def T(d):                                                                          # dE/dt = 2 pi k^2 d<u_i u_i>/dt
        S = source_uuu(t.P, t.Q, -t.K, lambda k: Ko / (4 * np.pi) * k ** (-11 / 3 + d))
        return 2 * np.pi * (t.W * th * 2 * E("tm,tin,tmni->t", -1j * t.K, proj(t.K), S).real).sum()
    f, z = slope(T)
    return f / 2, z                                                                    # quadratic: two perturbed factors


def variance(t, g, gt, Ko):
    th = t.time((g, t.p), (gt, t.q), (gt, np.ones(len(t.p))))
    kk = t.W * th * E("ti,tij,tj->t", t.K, proj(t.P), t.K) * Ko / (4 * np.pi) * t.p ** (-11 / 3)
    return slope(lambda d: 2 * (kk * (t.q ** (-11 / 3 + d) - 1)).sum())                   # d<theta theta*>/dt is twice the sum; E_theta = 2 pi k^2 <theta theta*>, so 2 pi cancels


def gained(g, gt, x):
    """temperature gained from the mean gradient during the memory: h(x) = int_0^x gt(x)/gt(r) g(r) dr"""
    a, b = np.maximum(gt(x), 1e-290), g(x)
    r = b / a
    I = np.concatenate([[0], np.cumsum((r[1:] + r[:-1]) / 2 * np.diff(x))])
    h = lambda s, v=a * I: np.interp(s, x, v) if gt(1e9) == 0 else np.interp(s, x, I)
    h.gain = 1
    return h


def flux(t, g, gt, Ko, x, plain=False):
    U = lambda k: Ko / (4 * np.pi) * k ** (-11 / 3)
    f = lambda k: k ** (-13 / 3)
    one, k, p, q = np.ones(len(t.p)), t.K, t.P, t.Q
    h = gained(g, gt, x)
    P = proj(k)

    def L(sa, sb, ta, tb):
        a = E("tm,tgn,tmng->t", -1j * k, P, sa)
        b = E("tj,tgjg->t", 1j * k, sb)
        return (t.W * (ta * a + tb * b)).sum().real
    A = L(source_uut(p, q, -k, U, f), source_uut(k, -p, -q, U, f), t.time((g, t.p), (g, t.q), (gt, one)), t.time((g, one), (g, t.p), (gt, t.q)))
    B = 0 if plain else L(source_uuu(p, q, -k, U), source_uuu(k, -p, -q, U), t.time((g, t.p), (g, t.q), (h, one)), t.time((g, one), (g, t.p), (h, t.q)))
    # gradient 1, f = -c k^(-13/3):   0 = -2 U - c A - B
    c = -(2 * U(1.0) + B) / A
    return 8 * np.pi / 3 * c, B / (2 * U(1.0))


def size_curve(g, Ko, x):
    """H2: d ln gt/ds = - int_0^s dr K(r),  K = int dp p^(-5/3) Ko <ln^2(q) sin^2> g(p^(2/3) r)"""
    m, w = np.polynomial.legendre.leggauss(200)
    c = -1 + 2 * ((m + 1) / 2) ** 3; w = 3 * ((m + 1) / 2) ** 2 * w                      # crowded at q -> 0
    y = np.linspace(-25, 25, 2001); p = np.exp(y)
    J = (np.log(np.maximum(1 + p[:, None] ** 2 + 2 * p[:, None] * c, 1e-300)) ** 2 / 4 * (1 - c * c) * w / 2).sum(1)
    K = np.array([(Ko * p ** (-2 / 3) * J * g(p ** (2 / 3) * r)).sum() * (y[1] - y[0]) for r in x])
    I = np.concatenate([[0], np.cumsum((K[1:] + K[:-1]) / 2 * np.diff(x))])
    return np.exp(-np.concatenate([[0], np.cumsum((I[1:] + I[:-1]) / 2 * np.diff(x))]))


def curves(n):
    x, G, ok = memory("kaneda", 1.72, n)
    g = lambda s: np.interp(s, x, G, right=0.0)
    S = size_curve(g, 1.72, x)
    one = lambda s: np.ones_like(np.asarray(s, float))
    e = lambda s: np.exp(-OUT[0] * s)
    xe = np.linspace(0, 60, 2 * n)
    return ok, {"H0": (g, one, 1.72, x), "H1": (e, e, OUT[1], xe), "H2": (g, lambda s: np.interp(s, x, S, right=0.0), 1.72, x), "H4": (g, g, 1.72, x)}


if __name__ == "__main__":
    res = []
    for grid, n in (((10, 12, 300), 801), ((16, 20, 500), 1201)):
        t = Triads(*grid)
        ok, C = curves(n)
        r = {}
        for name in ("H0", "H1"):
            g, _, Ko, _ = C[name]
            F, z = velocity(t, g, Ko)
            r["Ko " + name] = Ko * F ** (-2 / 3); r["zero " + name] = abs(z)
        for name, (g, gt, Ko, x) in C.items():
            F, z = variance(t, g, gt, Ko)
            CF, share = flux(t, g, gt, Ko, x)
            r[name] = 1 / F, CF, flux(t, g, gt, Ko, x, True)[0], share, abs(z)
        res.append(r)
        print("grid", grid, "Kaneda's curve settled", ok)
        print("   Ko: 7th form %.3f, 5th form %.3f; transfer at the similar state over flux %.0e %.0e" % (r["Ko H0"], r["Ko H1"], r["zero H0"], r["zero H1"]))
        for name in C:
            print("   %s  K_theta %.3f   C_F %.3f (without the gradient inside the memory %.3f; that part / supply %+.3f)   transfer at the similar state %.0e" % ((name,) + r[name]))
    a, b = res
    m0 = abs(b["Ko H0"] / 1.72 - 1) < 0.02 and abs(b["Ko H1"] / 2.03 - 1) < 0.02 and abs(b["H0"][0] / 0.337 - 1) < 0.02 and max(b[h][4] for h in C) < 0.01
    print("(0) program against known answers:", "holds" if m0 else "FAILS")
    for h in C:
        g = max(abs(a[h][i] / b[h][i] - 1) for i in (0, 1))
        print("%s  (1) K_theta %.3f in 0.6 to 0.9: %s   (2) C_F %.3f in 1.35 to 1.65: %s   (3) grids %.2f%%: %s"
              % (h, b[h][0], "holds" if 0.6 <= b[h][0] <= 0.9 else "FAILS", b[h][1], "holds" if 1.35 <= b[h][1] <= 1.65 else "FAILS", 100 * g, "holds" if g < 0.01 else "FAILS"))
