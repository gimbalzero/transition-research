"""Exploration, screen-grade, paper only: steady box turbulence in Kaneda's Lagrangian theory (LRA), same box as turbmom_v2_smallest_swirls.py.
Page with the demands, pushed before this file: reports/turbmom_ops/ideas/v2_lra_box.md.   Units: viscosity 1, stirring rate 1.
   dG/dt = -[k^2 + mu] G,  mu(k,t) = int dp k p J(p/k) E(p) int_0^t G(p,s) ds,  J(x) = (x/2) int (1-m^2)^2/(1+x^2-2xm) dm,  theta = int_0^inf G_k G_p G_q dt
Solved in turns: the memory G for the present spectrum, then the spectrum (Newton) for the present theta, until neither moves."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_smallest_swirls import CASES as BOXES, Box, gauss  # noqa: E402


def J(x):
    """closed form with its small-x series; J(x) = J(1/x)"""
    x = np.where(x > 1, 1 / x, x)
    m, w = np.polynomial.legendre.leggauss(60)
    near = (x[..., None] / 2 * w * (1 - m * m) ** 2 / (1 + x[..., None] ** 2 - 2 * x[..., None] * m)).sum(-1)
    return near


class Lagrangian(Box):
    def __init__(self, kf, nk, ns, nl, nt, **kw):
        super().__init__(kf, nk, ns, nl, **kw)
        k, L = self.k, np.log(self.k)
        self.J = np.empty((nk, nk))                                      # mu = J @ (E * int G): spline in ln p, broken at p = k
        sp = CubicSpline(L, np.eye(nk))
        for i, a in enumerate(k):
            cuts = np.unique(np.concatenate([np.linspace(L[0], L[-1], 25), [L[i]]]))
            t, w = gauss(cuts[:-1], cuts[1:], 6)
            p, w = np.exp(t).ravel(), w.ravel()
            self.J[i] = (w * p * a * p * J(p / a)) @ sp(np.log(p))
        self.nt, self.visc = nt, 1.0
        self.first = np.searchsorted(self.i, np.arange(nk))

    def memory(self, E, Phi=None):
        """Phi = -ln G on a time grid common to all sizes: fine at the start for the smallest swirls, geometric to the longest memory"""
        k, nk = self.k, len(self.k)
        fast = self.visc * k[-1] ** 2 + np.sqrt(self.J @ E).max()
        slow = np.sqrt(self.J @ E).min()
        self.t = t = np.concatenate([[0], np.geomspace(0.02 / fast, 14 / slow, self.nt)])
        dt = np.diff(t)
        if Phi is None or Phi.shape[1] != len(t):
            Phi = self.visc * k[:, None] ** 2 * t + 0.5 * (self.J @ E)[:, None] * t ** 2 / (1 + np.sqrt(self.J @ E)[:, None] * t)
        for it in range(300):
            G = np.exp(-Phi)
            I = np.concatenate([np.zeros((nk, 1)), np.cumsum(self.piece(Phi, dt), 1)], 1)
            mu = self.J @ (E[:, None] * I)
            new = self.visc * k[:, None] ** 2 * t + np.concatenate([np.zeros((nk, 1)), np.cumsum(0.5 * (mu[:, 1:] + mu[:, :-1]) * dt, 1)], 1)
            off = np.abs(np.exp(-new) - G).max()
            Phi = 0.5 * (Phi + new)
            if off < 1e-10:
                break
        self.settled = off < 1e-10
        return Phi

    @staticmethod
    def piece(Phi, dt):
        """int G over each step with ln G linear in t inside it: exact for pure viscous decay"""
        d = np.diff(Phi, axis=-1)
        small = np.abs(d) < 1e-6
        return np.exp(-Phi[..., :-1]) * dt * np.where(small, 1 - d / 2, -np.expm1(-d) / np.where(small, 1, d))

    def theta(self, Phi):
        logs = np.log(np.maximum(Phi[:, 1:], 1e-300))
        out = np.empty(len(self.i))
        dt = np.diff(self.t)
        for a in range(0, len(out), 4000):
            c = slice(a, a + 4000)
            P = Phi[self.i[c], 1:] + np.exp(self.Is[c] @ logs) + np.exp(self.Ig[c] @ logs)
            out[c] = self.piece(np.concatenate([np.zeros((len(P), 1)), np.minimum(P, 700)], 1), dt).sum(1)
        return out

    def balance(self, lE, th, slope=False):
        E, k, n = np.exp(lE), self.k, len(self.k)
        Es, Eg = np.exp(self.Is @ lE), np.exp(self.Ig @ lE)
        T, D = 0, np.zeros((n, n))
        for (c, p, q, _), Ep, Eq, Ip, Iq in zip(self.geo, (Es, Eg), (Eg, Es), (self.Is, self.Ig), (self.Ig, self.Is)):
            w = self.W * th * c * Eq
            gain, loss = w * k[self.i] ** 2 * Ep, w * p * p * E[self.i]
            T = T + gain - loss
            if slope:                                                    # rows of one size lie together in the triad list
                rows = gain[:, None] * Ip + (gain - loss)[:, None] * Iq
                D += np.add.reduceat(rows, self.first, 0) - np.diag(np.bincount(self.i, loss, n))
        self.T = np.bincount(self.i, T, n)
        r = k * (self.T + self.F - 2 * self.visc * k * k * E)
        return (r, k[:, None] * D - np.diag(2 * self.visc * k ** 3 * E)) if slope else r

    def solve(self, verbose=False):
        k, n, Phi, dt = self.k, len(self.k), None, 0.1
        lE = np.log(1.7 * k ** (-5 / 3) * np.exp(-5 * k) * np.minimum(1, (k / k[0] / 4) ** 4))
        for turn in range(200):
            Phi = self.memory(np.exp(lE), Phi)
            th, old = self.theta(Phi), lE.copy()
            for it in range(60):
                r, Jac = self.balance(lE, th, slope=True)
                scale = 1 / (self.k * np.exp(lE) * self.k ** (2 / 3))
                step = np.linalg.solve(np.eye(n) / dt - scale[:, None] * Jac, scale * r)
                step *= min(1, 0.7 / np.abs(step).max())
                lE = lE + step
                dt = min(dt * 3, 1e9)
                if np.abs(step).max() < 1e-9 and dt > 1e3:
                    break
            move = np.abs(lE - old).max()
            if verbose:
                print(turn, it, move, self.settled, flush=True)
            if move < 1e-6:
                break
            lE = 0.5 * (lE + old)
            dt = 1e3
        self.E, self.ok = np.exp(lE), move < 1e-6 and self.settled
        self.balance(lE, th)
        return self


# box, then points in time
CASES = {"coarse": BOXES["coarse"] + (80,), "coarse, twice the times": BOXES["coarse"] + (160,), "fine": BOXES["fine"] + (120,)}


def power_law():
    b = Lagrangian(0.005, 60, 12, 10, 120)
    b.visc = 0.0
    E = 1.72 * b.k ** (-5 / 3)
    b.balance(np.log(E), b.theta(b.memory(E)))
    i = len(b.k) // 2
    return -np.trapezoid((b.T * b.k)[:i], np.log(b.k[:i]))


def run(name):
    return name, Lagrangian(*CASES[name]).solve().numbers()


if __name__ == "__main__":
    a = power_law()
    print("(1) power law 1.72 k^(-5/3): flux %.3f, ends of the range cut off:" % a, "holds" if abs(a - 1) < 0.03 else "FAILS")
    with ProcessPoolExecutor(3) as ex:
        res = dict(ex.map(run, CASES))
    for n, r in res.items():
        print("%-26s steady %s  R_lambda %.0f  -S %.3f  dissipation/stirring %.4f  sum of transfer %.4f  peak of k^2 E at k = %.2f"
              % (n, r["steady"], r["R"], r["S"], r["eps"], r["T"], r["peak"]))
    f = res["fine"]
    good = all(r["steady"] and abs(r["T"]) < 0.01 and abs(r["eps"] - 1) < 0.01 and abs(r["S"] / f["S"] - 1) < 0.02 for r in res.values())
    print("(2) balance, grids and time steps:", "holds" if good else "FAILS")
    print("(3) -S = %.3f, published 0.66 (within 3%%):" % f["S"], "holds" if abs(f["S"] / 0.66 - 1) < 0.03 else "FAILS")
    print("(4) -S = %.3f at R_lambda %.0f, asked 0.48 to 0.63 between 240 and 300:" % (f["S"], f["R"]), "holds" if 0.48 <= f["S"] <= 0.63 and 240 <= f["R"] <= 300 else "FAILS")
