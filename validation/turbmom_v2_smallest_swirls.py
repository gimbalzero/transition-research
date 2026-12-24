"""Exploration, screen-grade, paper only: steady box turbulence from the stirring to the viscous end, fifth form without walls or shear.
Page with the demands, pushed before this file: reports/turbmom_ops/ideas/v2_smallest_swirls.md.   Units: viscosity 1, stirring rate 1, so the smallest swirl has k = 1.
   0 = T(k) + F(k) - 2 k^2 E(k),   T = int int theta (k/(p q)) b [k^2 E(p) E(q) - p^2 E(q) E(k)] dp dq,   b = (p/k)(x y + z^3)
   theta = 1/(H_k + H_p + H_q),  H = h + k^2,   h(k) = int d3p k^2 ln(q/k)^2 (1 - mu^2) E(p)/(4 pi p^2) theta"""
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.interpolate import CubicSpline


def gauss(a, b, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (a + b)[..., None] / 2 + (b - a)[..., None] / 2 * x, (b - a)[..., None] / 2 * w


class Box:
    def __init__(self, kf, nk, ns, nl, top=6.0, width=0.3):
        k = self.k = np.geomspace(kf / 4, top, nk)
        L = np.log(k)
        self.w = CubicSpline(L, np.eye(nk)).integrate(L[0], L[-1]) * k                # integral over k
        f = np.exp(-0.5 * (np.log(k / kf) / width) ** 2)
        self.F = f / (self.w @ f)
        # smaller leg s in log pieces, broken at k/2; larger leg l from max(s, |k-s|) to k + s
        K, S, G, W = [], [], [], []
        for i, a in enumerate(k):
            cuts = np.unique(np.clip([L[0], np.log(a / 2) - 2, np.log(a / 2) - 0.7, np.log(a / 2), np.log(a / 2) + 0.7, L[-1]], L[0], L[-1]))
            t, wt = gauss(cuts[:-1], cuts[1:], ns)
            s, ws = np.exp(t).ravel(), (wt * np.exp(t)).ravel()
            l, wl = gauss(np.maximum(s, np.abs(a - s)), a + s, nl)
            ok = l < k[-1]
            K.append(np.full(ok.sum(), i)); S.append(np.broadcast_to(s[:, None], l.shape)[ok]); G.append(l[ok]); W.append((ws[:, None] * wl)[ok])
        self.i, s, g, self.W = map(np.concatenate, (K, S, G, W))
        sp = CubicSpline(L, np.eye(nk))
        self.Is, self.Ig, self.s, self.g = sp(np.log(s)), sp(np.log(g)), s, g
        a = k[self.i]
        self.geo = []
        for p, q in ((s, g), (g, s)):
            x, y, z = (p * p + q * q - a * a) / (2 * p * q), (a * a + q * q - p * p) / (2 * a * q), (a * a + p * p - q * q) / (2 * a * p)
            self.geo.append((a / (p * q) * (p / a) * (x * y + z ** 3), p, q, 0.5 * (1 - z * z) * q * a / p * np.log(q / a) ** 2))

    def rates(self, y):
        """residuals of the energy balance (times k) and of the equation for h"""
        n = len(self.k)
        lE, lh = y[:n], y[n:]
        E, h, k = np.exp(lE), np.exp(lh), self.k
        Es, Eg, hs, hg = (np.exp(M @ v) for v in (lE, lh) for M in (self.Is, self.Ig))
        a = k[self.i]
        th = self.W / (h[self.i] + a * a + hs + self.s ** 2 + hg + self.g ** 2)
        T = fade = 0
        for (c, p, q, f), Ep, Eq in zip(self.geo, (Es, Eg), (Eg, Es)):
            T = T + th * c * Eq * (a * a * Ep - p * p * E[self.i])
            fade = fade + th * f * Ep
        self.T = np.bincount(self.i, T, n)
        return np.concatenate([k * (self.T + self.F - 2 * k * k * E), np.bincount(self.i, fade, n) / h - 1])

    def solve(self, verbose=False):
        k, n = self.k, len(self.k)
        E = 2.0 * k ** (-5 / 3) * np.exp(-4 * k) * np.minimum(1, (k / k[0] / 4) ** 4)
        y = np.log(np.concatenate([E, 0.78 * k ** (2 / 3)]))
        dt = 0.02                                                       # pseudo-time in local units, grown to Newton
        scale = np.concatenate([1 / (k * E * k ** (2 / 3)), np.ones(n)])
        r = self.rates(y)
        for it in range(400):
            J = np.empty((2 * n, 2 * n))
            for j in range(2 * n):
                d = np.zeros(2 * n); d[j] = 1e-6
                J[:, j] = (self.rates(y + d) - r) / 1e-6
            scale[:n] = 1 / (k * np.exp(y[:n]) * k ** (2 / 3))
            step = np.linalg.solve(np.eye(2 * n) / dt - scale[:, None] * J, scale * r)
            step *= min(1, 0.7 / np.abs(step).max())
            y = y + step
            r = self.rates(y)
            size = np.abs(step).max()
            if verbose and it % 5 == 0:
                print(it, dt, size, np.abs(r[:n]).max(), flush=True)
            dt *= 2 if size < 0.35 else 1.1 if size < 0.7 else 0.8
            if size < 1e-8 and dt > 1e3:
                break
        self.E, self.h, self.ok = np.exp(y[:n]), np.exp(y[n:]), size < 1e-8
        return self

    def numbers(self):
        k, E, w = self.k, self.E, self.w
        eps = 2 * w @ (k * k * E)
        flat = k ** (5 / 3) * E
        mid = (k > 6 * k[0] * 4) & (k < 0.05)
        return dict(steady=bool(self.ok), R=2 / 3 * (w @ E) * np.sqrt(15 / eps), S=6 * np.sqrt(30) / 14 * (w @ (k ** 4 * E)) / (w @ (k * k * E)) ** 1.5, eps=eps,
                    T=w @ self.T, peak=k[np.argmax(k ** 2 * E)], Ko=flat[mid].min() if mid.any() else np.nan)


# the stirring size only sets R_lambda; 0.008 puts it inside the range asked for
CASES = {"coarse": (0.008, 48, 8, 8), "fine": (0.008, 64, 12, 10), "stirred at twice the size": (0.004, 54, 8, 8), "stirred at half the size": (0.016, 44, 8, 8)}


def power_law():
    """known answer (validation/turbmom_v2_component_size.py): E = 2.029 k^(-5/3) carries flux 1 with h = 0.784 k^(2/3); viscosity made negligible by speeding all up"""
    b, c = Box(0.005, 60, 12, 10), 1e6
    k = b.k
    r = b.rates(np.log(np.concatenate([2.029 * k ** (-5 / 3) * c * c, 0.784 * k ** (2 / 3) * c])))
    T = b.T / c ** 3 * k
    i = len(k) // 2
    return -np.trapezoid(T[:i], np.log(k[:i])), 1 + r[len(k):][i // 2]


def run(name):
    return name, Box(*CASES[name]).solve().numbers()


if __name__ == "__main__":
    a, b = power_law()
    print("(0) power law: flux %.3f, fading rate %.3f of the known values, ends of the range cut off:" % (a, b), "holds" if max(abs(a - 1), abs(b - 1)) < 0.03 else "FAILS")
    with ProcessPoolExecutor(4) as ex:
        res = dict(ex.map(run, CASES))
    for n, r in res.items():
        print("%-26s steady %s  R_lambda %.0f  -S %.3f  dissipation/stirring %.4f  sum of transfer %.4f  peak of k^2 E at k = %.2f  lowest k^(5/3) E in the middle %.2f"
              % (n, r["steady"], r["R"], r["S"], r["eps"], r["T"], r["peak"], r["Ko"]))
    c, f = res["coarse"], res["fine"]
    good = all(r["steady"] and abs(r["T"]) < 0.01 and abs(r["eps"] - 1) < 0.01 for r in res.values()) and abs(c["S"] / f["S"] - 1) < 0.02
    print("(1) balance and grids:", "holds" if good else "FAILS")
    print("(2) -S = %.3f at R_lambda %.0f, asked 0.48 to 0.63 between 240 and 300:" % (f["S"], f["R"]), "holds" if 0.48 <= f["S"] <= 0.63 and 240 <= f["R"] <= 300 else "FAILS")
    a, b = res["stirred at twice the size"]["S"], res["stirred at half the size"]["S"]
    print("(3) other stirring sizes within 5%%: %.3f %.3f:" % (a, b), "holds" if max(abs(a / c["S"] - 1), abs(b / c["S"] - 1)) < 0.05 else "FAILS")
