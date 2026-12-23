"""Screen S-ROUGH-A (reports/turbmom_ops/b1d/screen_rough_plan.md, committed first): rough-wall forms at equal Delta U+.

Models only: no flow data is read and no case is a benchmark row. Screen-grade.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d  # noqa: E402
from turbmom.sigma import CONST  # noqa: E402

KAPPA, A, P = CONST["kappa"], CONST["A"], CONST["p"]
CASES = [(395.0, 2.5), (395.0, 5.0), (1000.0, 5.0), (1000.0, 8.0)]
YP = (10.0, 20.0, 40.0)
TOP = 1e6


def grid(top, n):
    return np.expm1(np.linspace(0.0, np.log1p(top), n + 1))


def run(y, S):
    return np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])


def mixing(form, size, y, t):
    """l+ at y+ with the stress ratio t; size is the form's one free size (wall units)."""
    f, s = t**P, np.sqrt(t)
    if form == "F0":
        return -np.expm1(-(y + size) * s / A) * KAPPA * (y + size) * f
    smooth = -np.expm1(-y * s / A) * KAPPA * y * f
    if form == "R2":
        return smooth + KAPPA * size * f
    if form == "R3":
        return -np.expm1(-(y + size) * s / A) * KAPPA * y * f
    return smooth


def shear(l, t):
    return 2.0 * t / (1.0 + np.sqrt(1.0 + 4.0 * l**2 * t))


def layer(form, size, n):
    y = grid(TOP, n)
    return run(y, shear(mixing(form, size, y, np.ones_like(y)), np.ones_like(y)))[-1]


def match(form, dU, n=40000):
    if form == "R1":
        return dU
    base = layer("smooth", 0.0, n)
    f = lambda x: base - layer(form, np.exp(x), n) - dU
    lo, hi = np.log(1e-6), np.log(1e4)
    return None if f(hi) < 0 else float(np.exp(brentq(f, lo, hi, xtol=1e-12)))


def profile(form, size, Re, n):
    y = grid(Re, n)
    t = np.maximum(1.0 - y / Re, 0.0)
    U = run(y, shear(mixing(form, size, y, t), t))
    return y, U - size if form == "R1" else U


def measures(y, Us, Ur):
    Re, d = y[-1], Us - Ur
    band = np.linspace(0.2, 0.3, 201) * Re
    return np.r_[d[-1], np.trapezoid(d, y) / Re, np.mean(np.interp(band, y, d)), np.interp(YP, y, Ur),
                 np.interp(YP, y, d)]


def algebraic(form, dU, Re, n):
    size = match(form, dU)
    if size is None:
        return None, None
    y, Us = profile("smooth", 0.0, Re, n)
    return size, measures(y, Us, profile(form, size, Re, n)[1])


class KOmega:
    """k-omega 2006 with Wilcox's rough-wall omega.  One cold start per wall type; every further case (k_s, Re_tau, finer
    grid) is continued from the nearest solved state and converged to the solver's own tolerance."""

    def __init__(self):
        self.last = {}

    def solve(self, Re, ks, n):
        case = dict(flow="rough_channel", Re_tau=Re, ks_over_delta=ks / Re, utau=1.0)
        r = b1d.CaseRun(case, "kw")
        sol = r._solve(n, self.last.get(ks > 0), ks=ks / Re)
        if not sol.converged:
            raise RuntimeError(f"k-omega did not converge: Re_tau {Re} k_s+ {ks} n {n}")
        self.last[ks > 0] = sol
        x = sol.prob.x * Re
        return np.r_[0.0, x], np.r_[0.0, sol.F["u"]]

    def matched(self, Re, centre, n):
        """k_s+ whose centre-line Delta U+ is `centre`, and the measures."""
        y, Us = self.solve(Re, 0.0, n)
        off = lambda lk: Us[-1] - self.solve(Re, float(np.exp(lk)), n)[1][-1] - centre
        ks = float(np.exp(brentq(off, np.log(4.0), np.log(400.0), xtol=1e-5)))
        yr, Ur = self.solve(Re, ks, n)
        return ks, measures(y, Us, np.interp(y, yr, Ur))


if __name__ == "__main__":
    NAMES = ["M1 centre", "M2 bulk", "M3 band", "y+10", "y+20", "y+40"]
    print("S-ROUGH-A: forms at equal constant-stress Delta U+; models only, no data. Screen-grade.")
    print("columns: smooth minus rough (M1-M3), then rough U+ at y+ 10, 20, 40; brackets: change from the coarser grid")
    table, kw = {}, KOmega()
    for Re, dU in CASES:
        print(f"\nRe_tau {Re:.0f}, input Delta U+ {dU}")
        for form in ("F0", "R1", "R2", "R3", "R4"):
            if form == "R4":
                coarse = kw.matched(Re, table[Re, dU, "F0"][0], 400)[1]
                size, fine = kw.matched(Re, table[Re, dU, "F0"][0], 800)
            else:
                size, fine = algebraic(form, dU, Re, 40000)
                coarse = algebraic(form, dU, Re, 20000)[1]
            if fine is None:
                print(f"  {form}: cannot reach this Delta U+")
                continue
            table[Re, dU, form] = fine
            print(f"  {form} size {size:8.3f}  " + "  ".join(f"{n} {v:7.3f}" for n, v in zip(NAMES, fine[:6]))
                  + f"  (grid {np.max(np.abs(fine - coarse)):.4f})")
    print("\nDifference rival minus F0; * marks more than 0.3")
    count = {}
    for (Re, dU, form), v in table.items():
        if form == "F0":
            continue
        d = v - table[Re, dU, "F0"]
        print(f"  Re_tau {Re:5.0f} dU+ {dU} {form}: " + "  ".join(
            f"{n} {x:+.3f}{'*' if abs(x) > 0.3 else ' '}" for n, x in zip(NAMES, d[:6])))
        for n, x in zip(NAMES, d[:6]):
            if abs(x) > 0.3:
                count.setdefault(n, {}).setdefault(form, []).append((int(Re), dU))
    for n in NAMES:
        hit = {f: len(c) for f, c in count.get(n, {}).items()}
        usable = sum(k >= 2 for k in hit.values()) >= 2
        print(f"  {n}: cases separated {hit or 'none'}; usable {usable}")
    print("\nPost hoc (not in the plan): smooth minus rough at y+ 10, 20, 40, rival minus F0. Each form's own smooth profile")
    print("cancels, so for k-omega (R4) this is the roughness form alone; for R1-R3 it is the row above with the sign changed")
    for (Re, dU, form), v in table.items():
        if form == "R4":
            print(f"  Re_tau {Re:5.0f} dU+ {dU} R4: " + "  ".join(f"{x:+.3f}" for x in (v - table[Re, dU, "F0"])[6:]))
