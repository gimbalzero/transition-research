"""The law of form 1 with its own D and Q* in a state that keeps its shape (reports/turbmom_ops/b1d/v2_rapid_law.md, section 5). Stresses of plain shear only; no split data.
Unknown: the weights over eddies (nine multipliers). Every linear term of the balances of R, D, Q* is an average of what the mean flow does to one eddy, so form 1 closes all of
them. S = 1; x = eps/k = (P/k)/lam, lam = P/eps; growth = P/k = -2 b12.
    0 = <change of f by the mean flow> - growth f - (c/2 - 1) x (f - f_isotropic),    c = g1 for R, c_D for D and Q*"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import fsolve

from turbmom_v2_rapid_law_form1 import Eddies, phi, stress_only
from turbmom_v2_rapid_law_state import B, I, linear_theory, parts
from turbmom_v2_route_a_screen import sources

G = np.zeros((3, 3))
G[0, 1] = 1.
ISO = np.array([1/3, 1/3, 0, 1/3, 1/3, 0, 0, 0, 0])


def features(u, n):
    """energy-weighted: uu (11 22 12), u.u nn (11 22 12), Q* (113 223 123); u not normalised; works for complex steps"""
    c = np.stack([u[:, 1] * n[:, 2] - u[:, 2] * n[:, 1], u[:, 2] * n[:, 0] - u[:, 0] * n[:, 2], u[:, 0] * n[:, 1] - u[:, 1] * n[:, 0]], 1)
    e = (u * u).sum(1)
    q = lambda a, b, d: sum(c[:, i] * u[:, j] * n[:, k] for i, j, k in ((a, b, d), (a, d, b), (b, a, d), (b, d, a), (d, a, b), (d, b, a))) / 6
    return np.stack([u[:, 0]**2, u[:, 1]**2, u[:, 0] * u[:, 1], e * n[:, 0]**2, e * n[:, 1]**2, e * n[:, 0] * n[:, 1], q(0, 0, 2), q(1, 1, 2), q(0, 1, 2)], 1)


class Law:
    def __init__(self, R=0., size=(24, 48, 12)):
        self.R, self.E = R, Eddies(*size)
        u, n, Om = self.E.e, self.E.n, -R / 2
        ph = 2 * np.einsum("mn,tm,tn->t", B(R), n, u)
        du = n * ph[:, None]
        du[:, 0] += -u[:, 1] + 2 * Om * u[:, 1]
        du[:, 1] += -2 * Om * u[:, 0]
        dn = -n @ G + n * np.einsum("ti,ij,tj->t", n, G, n)[:, None]
        self.df = features(u + 1e-20j * du, n + 1e-20j * dn).imag / 1e-20
        self.f = features(u, n)

    def averages(self, x):
        a = self.f @ x + np.log(self.E.w)
        p = np.exp(a - a.max())
        p /= p.sum()
        return p, p @ self.f, p @ self.df

    def balance(self, x, g1, cD, cQ, lam):
        p, f, df = self.averages(x)
        grow = -2 * f[2]
        c = np.r_[np.full(3, g1), np.full(3, cD), np.full(3, cQ)]
        return df - grow * f - (c / 2 - 1) * grow / lam * (f - ISO)

    def solve(self, lam, g1=None, cD=None, cQ=None, want=None, start=None):
        """constants given, or want = (b11 - b22, b12): then g1 and c_D (= c_Q) are found"""
        def F(y):
            if want is None:
                return self.balance(y[:9], g1, cD, cQ, lam)
            f = self.averages(y[:9])[1]
            return np.r_[self.balance(y[:9], y[9], y[10], y[10] if cQ is None else cQ, lam), f[0] - f[1] - want[0], f[2] - want[1]]
        y, _, ok, _ = fsolve(F, start, full_output=True, xtol=1e-11)
        return (y, abs(F(y)).max()) if abs(F(y)).max() < 1e-7 else (None, abs(F(y)).max())

    def report(self, x):
        p, f, _ = self.averages(x)
        M = self.E.M(p)
        return np.array([f[0] - 1/3, f[1] - 1/3, f[2]]), f[3:6] - ISO[3:6], f[6:], phi(M, B(self.R))


def linear_class(lam, g1, g1s, g3s, g4, g5, g2=0., R=0.):
    """steady stresses of a constant set, by the full balance"""
    W = (G - G.T) / 2 * (1 + R)

    def F(v):
        b = np.array([[v[0], v[2], 0], [v[2], v[1], 0], [0, 0, -v[0] - v[1]]])
        x = -2 * v[2] / lam
        made = np.array([-4 * (1 + 2 * R) * v[2], 0, -2 / 3 - 2 * (1 + R) * v[1] + 2 * R * v[0]])
        bb = b @ b - np.trace(b @ b) * I / 3
        three = lambda t: np.array([t[0, 0] - t[1, 1], t[2, 2], t[0, 1]])
        slow = three(-g1 * x * b + g2 * x * bb)
        grow = 2 * -2 * v[2] * (1 - 1 / lam)              # (dk/dt)/k times 2 b, from d(2 k b)/dt
        return made + np.array([0, 2 / 3 * 2 * v[2], 0]) + stress_only(b + I / 3, None, G, W, g1s, g3s, g4, g5) + slow - grow * three(b)
    v, _, ok, _ = fsolve(F, (.2, -.15, -.15), full_output=True)
    return v if ok == 1 else None


KNOWN = {"LRR": (3., 0, 0, 1.745, 1.309), "SSG, linear part": (3.4, 1.8, 1.3, 1.25, .4), "SSG, whole": (3.4, 1.8, 1.3, 1.25, .4, 4.2)}


def data():
    v = np.array(list(sources().values()))
    return v.mean(0), v.std(0, ddof=1), v


def lrr_form(C2):
    return 2 * (9 * C2 + 6) / 11, 2 * (10 - 7 * C2) / 11


if __name__ == "__main__":
    print("A. Check of the solver: with one rate for all three tensors the eddies' own equations close without form 1 (linear theory from isotropy, renewed at the rate (c/2 - 1) eps/k).")
    print("   growing with P/eps = 1.661; b11 b22 b12, then rapid 11-22 33 12 over S k: exact renewal / form 1 with its own D and Q*")
    L = Law()
    for c in (6., 8.):
        lam, s = 1.661, linear_theory(0., 24.)
        T = 3.
        for _ in range(60):                               # weight exp(-t/T) on unnormalised states; 1/T = growth + (c/2 - 1) growth/lam
            Ma = sum((.5 if t == 0 else 1.) * np.exp(-t / T) * M for t, M in s)
            m, r, d, Q = parts(Ma)
            T = .5 * T + .5 / (-2 * r[0, 1] * (1 + (c / 2 - 1) / lam))
        x, err = L.solve(lam, c, c, c, start=np.r_[.3, -.5, -1., -1., .3, -.6, 0, 0, 0])
        b = r - I / 3
        print(f"   c {c:.0f}, life {T:.2f}: " + " ".join("%+.3f" % v for v in (b[0, 0], b[1, 1], b[0, 1], *phi(m, B(0.)))) + "  /  " + ("none" if x is None else " ".join("%+.3f" % v for v in np.r_[L.report(x)[0], L.report(x)[3]])))
        print(f"            Q* 113 223 123: exact " + " ".join("%+.3f" % Q[i] for i in ((0, 0, 2), (1, 1, 2), (0, 1, 2))) + ("" if x is None else "; form 1 " + " ".join("%+.3f" % v for v in L.report(x)[2])))
    mean, sd, v = data()
    print("\nB. The check, for the known laws. Plain shear, seven sources: mean and standard deviation of b11 b22 b12 P/eps: " + " ".join("%+.3f" % x for x in mean) + " / " + " ".join("%.3f" % x for x in sd))
    b33 = -(v[:, 0] + v[:, 1])
    print(f"   setting numbers: b11 - b22 = {mean[0]-mean[1]:.3f}, b12 = {mean[2]:.3f} at P/eps = {mean[3]:.3f}. Check: b33 = {b33.mean():+.3f}, standard deviation {b33.std(ddof=1):.3f}, range {b33.min():+.3f} to {b33.max():+.3f}; limit 2 standard deviations = {2*b33.std(ddof=1):.3f}")
    for k, c in KNOWN.items():
        s = linear_class(mean[3], *c)
        print(f"   {k:18s} own constants: b11 b22 b12 " + " ".join("%+.3f" % x for x in s) + f"; b33 {-s[0]-s[1]:+.3f}, off by {-s[0]-s[1]-b33.mean():+.3f}")
    F = lambda y: (lambda s: [1, 1] if s is None else [s[0] - s[1] - mean[0] + mean[1], s[2] - mean[2]])(linear_class(mean[3], y[0], 0, 0, *lrr_form(y[1])))
    y, _, ok, _ = fsolve(F, (3., .4), full_output=True)
    s = linear_class(mean[3], y[0], 0, 0, *lrr_form(y[1]))
    print(f"   LRR's form, its two constants set the same way: g1 {y[0]:.2f}, C2 {y[1]:.3f} ({'solved' if ok == 1 else 'NOT SOLVED'}); b33 {-s[0]-s[1]:+.3f}, off by {-s[0]-s[1]-b33.mean():+.3f}")
