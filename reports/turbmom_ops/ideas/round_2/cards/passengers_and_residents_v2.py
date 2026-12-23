"""Screen-grade numbers of passengers_and_residents_v2.md.  Run from the repository root:  OMP_NUM_THREADS=1 python3 <this file>
Channel and pipe are solved only through ideas/round_2/starter.py."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, least_squares

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve, forced, table  # noqa: E402

AT = np.array([5, 7, 10, 15, 20, 30, 40.0])
CH = {109: [.71, .72, .72, .71, .71, .72, .70], 150: [.80, .81, .82, .82, .82, .83, .80]}   # packet table, l+ ratios
RISE_CH = {109: 0.140, 150: 0.073}
T, H0, UB0, YS = 52.0, 5185.897, 24.077, np.arange(10.0, 40.1, 1.0)
CHI = 2 / 3
MEAS = {("pipe 1000" if k == "pipe 999" else k): v for k, v in table(show=False).items()}


def damp(y, A):
    return -np.expm1(-y / A)


def factors(form, p, y, A, c):
    """(damping length, factor on the length) for load key p (per wall unit)."""
    if form == "F0":
        return A, 1.0
    if form in ("F1", "F11", "F12", "F13"):
        return A, np.exp(-(T * p) ** 1.5)
    if form == "F8":
        return A, np.exp(-(11.25 * p + 2756 * p * p))
    if form == "F10":                       # linear part lengthens the damping, quadratic part is a common factor
        return A * np.exp(c[0] * p), np.exp(-(c[1] * p) ** 2)
    if form == "F14":                       # published kind: A+ = A / sqrt(1 - 11.8 p+) (Cebeci, from memory)
        return A / np.sqrt(max(1 - 11.8 * p, 1e-6)), 1.0
    raise ValueError(form)


def key(form, flow, h):
    """flux = pressure gradient; slope = -U''(0); norm = |grad mean vorticity| at the wall."""
    flux = (2.0 if flow == "pipe" else 1.0) / h
    if flow != "pipe":
        return flux
    if form in ("F1", "F8", "F10"):
        return CHI * flux                    # flux with the chosen ring factor
    if form == "F11":
        return flux / 2                      # slope
    if form == "F12":
        return flux                          # flux, no ring factor
    if form == "F13":
        return flux / np.sqrt(2)             # norm
    return flux / 2 if form == "F0" else flux


def law(form, p, A, c=None):
    def shear(y, tau, h):
        a, f = factors(form, p, y, A, c)
        w = 0.40 * y * damp(y, a)
        length = f * w / (1 + (w / (0.12 * h)) ** 4) ** 0.25
        t = np.maximum(tau, 0)
        return 2 * t / (1 + np.sqrt(1 + 4 * length**2 * t))
    return shear


def short(form, p, A, c=None):
    a, f = factors(form, p, AT, A, c)
    return -np.log(f * damp(AT, a) / damp(AT, A))


def fit_split():
    """two numbers of F10 on the four pipes' table, heights 5 to 40"""
    def res(c):
        return np.concatenate([short("F10", CHI * 2 / re, 26.2, c) - MEAS[f"pipe {re}"][0] for re in (181, 361, 550, 1000)])
    return least_squares(res, [20, 60], bounds=([0, 0], [100, 200])).x


def main():
    c10 = fit_split()
    print("F10 numbers", np.round(c10, 2))
    for form in ["F0", "F1", "F8", "F10", "F11", "F12", "F13", "F14"]:
        c = c10 if form == "F10" else None
        A = brentq(lambda A: solve("channel", H0, law(form, 1 / H0, A, c))[3] - UB0, 22, 32, xtol=1e-4)
        y0, S0, _, _ = solve("channel", H0, law(form, 1 / H0, A, c))
        ref = np.interp(YS, y0, S0)
        print(f"\n{form}  A={A:.3f}")
        cases = [("channel", 109), ("channel", 150)] + [("pipe", r) for r in (181, 361, 550, 1000)]
        for flow, h in cases:
            p = key(form, flow, h)
            y, S, U, Ub = solve(flow, h, law(form, p, A, c))
            rise = np.mean(np.log(np.interp(YS, y, S) / ref))
            sh = short(form, p, A, c)
            obs = -np.log(CH[h]) if flow == "channel" else MEAS[f"pipe {h}"][0]
            extra = ""
            if flow == "pipe":
                seen = MEAS[f"pipe {h}"][1]
                d = np.loadtxt(Path(__file__).resolve().parents[5] / f"data/wall_budget_dns/pipe_el_khoury/pipe_{ {181:180,361:360,550:550,1000:1000}[h]}.dat")
                d = d[np.argsort(d[:, 1])]
                Ud = np.concatenate([[0], np.cumsum(np.diff(d[:, 1]) * -(d[1:, 6] + d[:-1, 6]) / 2)])
                Ubd = 2 * np.trapezoid(Ud * (d[-1, 1] - d[:, 1]), d[:, 1]) / d[-1, 1] ** 2
                extra = f"  Ub err {100*(Ub/Ubd-1):+.1f}%"
            print(f"  {flow} {h}: rise {rise:+.3f}  -ln l at y {np.round(sh,3)}  rms vs data {np.sqrt(np.mean((sh-obs)**2)):.3f}{extra}")
        for which in ("E1", "E2"):
            p = {"E1": 0.0, "E2": 2 / 140}[which]
            y, tau, S = forced(which, law(form, p, A, c))
            print(f"  {which}: {np.mean(np.log(np.interp(YS, y, S) / ref)):+.3f}")
        y, tau, S = forced("E3", law(form, 1 / 1400, A, c))
        _, S1, _, _ = solve("channel", 1400, law(form, 1 / 1400, A, c))
        yy = 1400 * (np.expm1(6 * np.linspace(0, 1, 4000)) / np.expm1(6))
        print("  E3 at 15, 25:", np.round(np.log(np.interp([15, 25], y, S) / np.interp([15, 25], yy, S1)), 4))
    print("\nkeys on a cylinder of radius 21 (flow along it): flux 0, slope", round(1 / 21, 4), "norm", round(np.sqrt(2) / 21, 4),
          " F-factor at T=52:", [round(float(np.exp(-(T * p) ** 1.5)), 3) for p in (0, 1 / 21, np.sqrt(2) / 21)])


if __name__ == "__main__":
    main()
