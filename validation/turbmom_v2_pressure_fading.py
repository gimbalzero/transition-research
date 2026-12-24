"""Exploration, screen-grade, paper only: the sixth form (fading through pressure) without walls: Kolmogorov constant and steady box turbulence.
Page with the demands, pushed before this file: reports/turbmom_ops/ideas/v2_equation_6.md.   Units: viscosity 1, stirring rate 1.
   h(k) = int dp k p J(p/k) E(p)/(h(p) + p^2),   theta = 1/(sum of h + k^2 over the triad);  box and spectrum solver: turbmom_v2_lra_box.py"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_lra_box import J, Lagrangian  # noqa: E402


class Pressure(Lagrangian):
    def __init__(self, kf, nk, ns, nl, **kw):
        super().__init__(kf, nk, ns, nl, 2, **kw)

    def memory(self, E, h=None):
        k = self.k
        h = np.sqrt(self.J @ E) if h is None else h
        for it in range(500):
            new = self.J @ (E / (h + self.visc * k * k))
            off = np.abs(new / h - 1).max()
            h = np.sqrt(h * new)
            if off < 1e-11:
                break
        self.settled, self.h = off < 1e-11, h
        return h

    def theta(self, h):
        f, L, v = CubicSpline(np.log(self.k), np.log(h)), np.log(self.k), self.visc
        H = [h[self.i] + v * self.k[self.i] ** 2] + [np.exp(f(np.log(q))) + v * q * q for q in (self.s, self.g)]
        return 1 / sum(H)


def check_kernel():
    """(1/2) <|C[a] v|^2> from the pressure source itself, random directions, against k p J(p/k) E(p)"""
    rng, n = np.random.default_rng(1), 400000
    out = []
    for r in (0.3, 1.7):                                                 # stirrer p = r, swirl k = 1 along z
        d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
        p, k = r * d, np.array([0, 0, 1.0])
        a = rng.normal(size=(n, 3)); a -= (a * d).sum(1)[:, None] * d     # variance 1 per component: a.a = 2, that is E = 1 at |a|^2/2 = 1
        v = rng.normal(size=(n, 3)); v[:, 2] = 0                         # |v|^2 = 2
        q = p + k
        src = 2 * (a @ k) * (v * p).sum(1)                               # d_i a_j d_j v_i: (a.k)(v.p)
        out.append(0.5 * np.mean(src ** 2 / (q * q).sum(1)) / 2 / (r * J(np.array([r]))[0]))
    return out


def constant():
    """E = Ko k^(-5/3), h = A k^(2/3): flux 1 = 0.3433/1.3428^2 Ko^2/A (known classical value), A^2 = Ko int J(x) x^(-4/3) dx"""
    t = np.linspace(-40, 40, 16001)
    I = np.trapezoid(np.concatenate([J(np.exp(c)) for c in np.array_split(t, 40)]) * np.exp(-t / 3), t)
    c = 0.3433 / 1.3428 ** 2                                             # Ko^2 c = A = sqrt(Ko I)
    Ko = (np.sqrt(I) / c) ** (2 / 3)
    return Ko, np.sqrt(Ko * I)


CASES = {"coarse": (0.006, 50, 8, 8), "fine": (0.006, 66, 12, 10), "stirred at a quarter of the size": (0.0015, 62, 8, 8)}


def run(name):
    return name, Pressure(*CASES[name]).solve().numbers()


if __name__ == "__main__":
    a = check_kernel()
    print("(0) fading from the pressure source itself over the formula: %.3f %.3f:" % tuple(a), "holds" if max(abs(x - 1) for x in a) < 0.02 else "FAILS")
    Ko, A = constant()
    b = Pressure(0.005, 60, 12, 10)
    b.visc = 0.0
    E = Ko * b.k ** (-5 / 3)
    b.balance(np.log(E), b.theta(b.memory(E)))
    i = len(b.k) // 2
    fl = -np.trapezoid((b.T * b.k)[:i], np.log(b.k[:i]))
    print("    that power law in the box program: flux %.3f, ends of the range cut off:" % fl, "holds" if abs(fl - 1) < 0.03 else "FAILS")
    print("(1) Ko = %.3f, h = %.3f k^(2/3), asked 1.5 to 1.7:" % (Ko, A), "holds" if 1.5 <= Ko <= 1.7 else "FAILS")
    with ProcessPoolExecutor(3) as ex:
        res = dict(ex.map(run, CASES))
    for n, r in res.items():
        print("%-32s steady %s  R_lambda %.0f  -S %.3f  dissipation/stirring %.4f  sum of transfer %.4f  peak of k^2 E at k = %.2f"
              % (n, r["steady"], r["R"], r["S"], r["eps"], r["T"], r["peak"]))
    c, f = res["coarse"], res["fine"]
    good = all(r["steady"] and abs(r["T"]) < 0.01 and abs(r["eps"] - 1) < 0.01 for r in res.values()) and abs(c["S"] / f["S"] - 1) < 0.02
    print("(2) balance and grids:", "holds" if good else "FAILS")
    print("    -S = %.3f at R_lambda %.0f, asked 0.48 to 0.63 between 240 and 300:" % (f["S"], f["R"]), "holds" if 0.48 <= f["S"] <= 0.63 and 240 <= f["R"] <= 300 else "FAILS")
