"""Starter for the growers of idea round 2: the only way to solve a mean profile here, and the table of measured ratios.

    from starter import solve, control, table           # run from the repository root, with this folder on sys.path
    y, S, U, Ub = solve("channel", 5186, shear)          # shear(y, tau, h) -> S+ in wall units, vectorised
    solve("pipe", 181, shear)

solve() refuses the conditions that are "data only", asks the row guard before and after every solve, and counts.  Don't write another solver for channel or
pipe; root searches for a constant call solve() too.  control() is a law with no idea in it (fixed damping, fixed length): give its numbers beside yours.
"""
import atexit
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard  # noqa: E402

DATA_ONLY = {"channel": ((176, 190), (530, 562), (910, 1025), (1940, 2060), (4050, 4310)), "pipe": ((485, 505),)}
COUNT = {}
_guard = RowGuard("idea round 2", log=lambda s: "STOPPED" in s and print(s))


def solve(flow, Re, shear, n=4000):
    """mean profile in wall units from S+ = shear(y+, tau+, h+), h+ = Re = half height or radius; returns y, S, U, bulk velocity"""
    if any(a <= Re <= b for a, b in DATA_ONLY[flow]):
        raise ValueError(f"{flow} at Re_tau {Re}: data only, no formula is evaluated here")
    guess = 2.5 * np.log(Re) + 1.7
    how = dict(Re_tau=float(Re), Re_b=float(Re * guess)) if flow == "channel" else dict(Re_b=float(2 * Re * guess))
    with _guard.solve("plane" if flow == "channel" else "pipe", **how) as g:
        y = Re * (np.expm1(6 * np.linspace(0, 1, n)) / np.expm1(6))
        S = np.asarray(shear(y, 1 - y / Re, Re), float)
        U = np.concatenate([[0], np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)])
        Ub = np.trapezoid(U, y) / Re if flow == "channel" else np.trapezoid(2 * U * (Re - y), y) / Re**2
        g.result(**(dict(Re_tau=float(Re), Re_b=float(Re * Ub)) if flow == "channel" else dict(Re_b=float(2 * Re * Ub))))
    COUNT[flow, Re] = COUNT.get((flow, Re), 0) + 1
    return y, S, U, float(Ub)


def control(A=26.0, kappa=0.40, outer=0.12):
    """no idea in it: van Driest damping at fixed A, length capped at outer h, local balance S + l^2 S^2 = tau"""
    def shear(y, tau, h):
        w = kappa * y * -np.expm1(-y / A)
        length = w / (1 + (w / (outer * h)) ** 4) ** 0.25
        return 2 * tau / (1 + np.sqrt(1 + 4 * length**2 * tau))
    return shear


AT = np.array([5, 7, 10, 15, 20, 30, 40.0])


def table(show=True):
    """measured -ln(l/l_5186) and ln(S/S_5186) at fixed y+, l = sqrt(-uv)/S with -uv from the files, free conditions only; channel 109, 150 are not in the repository"""
    data = ROOT / "data"
    def at(y, S, uv):
        k = (y > 0) & (S > 0) & (uv > 0)
        f = lambda q: np.exp(np.interp(np.log(AT), np.log(y[k]), np.log(q[k])))
        return f(S), f(np.sqrt(np.maximum(uv, 0)) / np.where(S > 0, S, 1))
    c = np.loadtxt(data / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    S0, l0 = at(c[:, 1], c[:, 3], 1 - c[:, 0] - c[:, 3])
    out = {}
    for n in (180, 360, 550, 1000):
        d = np.loadtxt(data / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        out[f"pipe {round(d[-1, 1])}"] = at(d[:, 1], -d[:, 6], d[:, 5])
    for n in ("0670", "1000"):
        d = np.loadtxt(data / f"bl_dns/vel_{n}_dns.prof", comments="%")
        out[f"plate Re_theta {n}"] = at(d[:, 1], d[:, 12], -d[:, 6])
    out = {k: (-np.log(l / l0), np.log(S / S0)) for k, (S, l) in out.items()}
    if show:
        print("y+".ljust(22), *(f"{a:7.0f}" for a in AT))
        for k, (dl, dS) in out.items():
            print((k + "  -ln l").ljust(22), *(f"{v:+7.3f}" for v in dl))
            print((k + "   ln S").ljust(22), *(f"{v:+7.3f}" for v in dS))
    return out


@atexit.register
def _close():
    _guard.close()
    if COUNT:
        print("starter: solves by condition:", ", ".join(f"{f} {r}: {n}" for (f, r), n in sorted(COUNT.items())))
