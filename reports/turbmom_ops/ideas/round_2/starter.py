"""Starter for the growers of idea round 2: the only way to solve a mean profile here, and the table of measured ratios.

    from starter import solve, control, table           # run from the repository root, with this folder on sys.path
    y, S, U, Ub = solve("channel", 5186, shear)          # shear(y, tau, h) -> S+ in wall units, vectorised
    solve("pipe", 181, shear, pipe_term="area ratio in the source")   # name the term that knows the pipe's geometry

A law without a pipe term has the channel's profile in a pipe of the same Re_tau: equations count, not names (coordinator's ruling, 2026-12-23).  So a pipe solve
without pipe_term is held against the channel's data-only list and shown to the guard as a channel too, and counted as both.  A term that is there but changes
nothing doesn't count as one.  The cards' scripts were run before this rule; replay them at commit 8b92c03.

solve() refuses the conditions that are "data only", asks the row guard before and after every solve, and counts.  A law that needs the wall's pressure gradient or the area
of a pipe takes them from its own closure: write shear() inside a function that knows the flow.  Don't write another solver for channel or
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
EXAMINED = (181, 361, 550, 1000)     # the simulated pipes, by nominal Re_tau
COUNT = {}
_declared = False
_guard = RowGuard("idea round 2", log=lambda s: "STOPPED" in s and print(s))


def _profile(flow, Re, shear, n):
    y = Re * (np.expm1(6 * np.linspace(0, 1, n)) / np.expm1(6))
    S = np.asarray(shear(y, 1 - y / Re, Re), float)
    U = np.concatenate([[0], np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)])
    Ub = np.trapezoid(U, y) / Re if flow == "channel" else np.trapezoid(2 * U * (Re - y), y) / Re**2
    return y, S, U, float(Ub)


def declare_for_examiners():
    """Examiners only (coordinator, 2026-12-23): the four pipes in EXAMINED are declared as calibration flows for every law on every card, channel twins included.
    It lifts only the check against the channel twins, only for a pipe within 10% of one of the four, and says so.  The check against pipe rows stays for every point."""
    global _declared
    _declared = True
    print("starter: DECLARED as calibration flows for every law, channel twins included, within 10%: pipe at Re_tau", ", ".join(map(str, EXAMINED)))


def _near_declared(Re):
    return _declared and any(abs(Re / k - 1) <= 0.10 for k in EXAMINED)


def at_bulk(flow, Re_b, Re_tau, limit, shear, n=4000, tol=1e-6):
    """Examiners: a law at a given bulk number, without a search that travels (step 4a of the brief).  Re_b = 2 U_b R/nu (pipe) or U_b h/nu (channel, like the guard);
    Re_tau is the data's own; limit is the dead limit on friction as a fraction (0.02 for 2%).  Two solves at Re_tau sqrt(1 -+ (limit + 0.003)); if Re_b isn't between
    their results the law is outside and no size is given; otherwise the search stays inside.  Every solve goes past the guard.  Returns a dict with "state"."""
    factor = 2 if flow == "pipe" else 1
    ends = [Re_tau * np.sqrt(1 + sign * (limit + 0.003)) for sign in (-1, 1)]
    bulk = lambda Re: factor * Re * solve(flow, Re, shear, n, asked=Re_b)[3]
    low, high = (bulk(Re) for Re in ends)
    if not high > low:
        return dict(state="undecided: the bulk number doesn't rise with Re_tau", ends=ends, bulk=(low, high))
    if Re_b < low:      # below both: friction too low; above both: too high
        return dict(state=f"outside: friction too low, beyond -{100 * limit + 0.3:.1f}%", ends=ends, bulk=(low, high))
    if Re_b > high:
        return dict(state=f"outside: friction too high, beyond +{100 * limit + 0.3:.1f}%", ends=ends, bulk=(low, high))
    (a, b), (fa, fb) = ends, (low - Re_b, high - Re_b)
    seen = {a: low, b: high}
    for _ in range(60):
        c = a - fa * (b - a) / (fb - fa)
        y, S, U, Ub = solve(flow, c, shear, n, asked=Re_b)
        seen[c] = factor * c * Ub
        order = [seen[k] for k in sorted(seen)]
        if any(q <= p for p, q in zip(order, order[1:])) and abs(seen[c] - Re_b) >= tol * Re_b:
            return dict(state="undecided: the bulk number doesn't rise with Re_tau", points=seen)
        fc = factor * c * Ub - Re_b
        if abs(fc) < tol * Re_b:
            return dict(state="inside", Re_tau=c, friction_error=(c / Re_tau) ** 2 - 1, y=y, S=S, U=U, U_b=Ub)
        a, b, fa, fb = (c, b, fc, fb) if fc < 0 else (a, c, fa, fc)
    return dict(state="unconverged", ends=ends)


def _same_as_channel(Re, Ub=None):
    """a pipe law without a pipe term, compared with the channel rows; Ub: the channel's own bulk velocity once known"""
    if any(a <= Re <= b for a, b in DATA_ONLY["channel"]):
        raise ValueError(f"pipe at Re_tau {Re} without a pipe term is the channel at {Re}: data only")
    return dict(Re_tau=float(Re), Re_b=float(Re * (2.5 * np.log(Re) + 1.7 if Ub is None else Ub)))


def solve(flow, Re, shear, n=4000, pipe_term="", asked=None):
    """mean profile in wall units from S+ = shear(y+, tau+, h+), h+ = Re = half height or radius; returns y, S, U, bulk velocity.
    asked: the bulk number the solve is meant for (U_b h/nu or 2 U_b R/nu); the guard sees it before the solve, an estimate otherwise"""
    if any(a <= Re <= b for a, b in DATA_ONLY[flow]):
        raise ValueError(f"{flow} at Re_tau {Re}: data only, no formula is evaluated here")
    known = flow == "pipe" and _near_declared(Re)
    twin = flow == "pipe" and not pipe_term.strip() and not known
    if twin:
        with _guard.solve("plane", **_same_as_channel(Re)) as g:
            y, S, U, Ub = _profile("channel", Re, shear, n)
            g.result(**_same_as_channel(Re, Ub))
        COUNT["channel (as pipe)", Re] = COUNT.get(("channel (as pipe)", Re), 0) + 1
    guess = 2.5 * np.log(Re) + 1.7
    if asked is not None:
        guess = asked / Re / (1 if flow == "channel" else 2)
    how = dict(Re_tau=float(Re), Re_b=float(Re * guess)) if flow == "channel" else dict(Re_b=float(2 * Re * guess))
    with _guard.solve("plane" if flow == "channel" else "pipe", **how) as g:
        y, S, U, Ub = _profile(flow, Re, shear, n)
        g.result(**(dict(Re_tau=float(Re), Re_b=float(Re * Ub)) if flow == "channel" else dict(Re_b=float(2 * Re * Ub))))
    COUNT[flow, Re] = COUNT.get((flow, Re), 0) + 1
    return y, S, U, Ub


def forced(which, shear, n=4000):
    """thought experiments, the same for all six ideas; no benchmark flow and no data.  Returns y, tau, S.
    E1: channel h+ = 140, driven by a uniform body force beyond h/2 only (tau = 1 up to h/2, then linear to 0).
    E2: the same channel, force only within h/2 of the wall (tau linear to 0 at h/2, 0 beyond).
    E3: channel h+ = 1400 with a dip: tau is lower by 0.30 at y+ 70, linearly back to 1 - y/h at y+ 30 and 110, wall stress unchanged."""
    h = 1400.0 if which == "E3" else 140.0
    y = h * (np.expm1(6 * np.linspace(0, 1, n)) / np.expm1(6))
    tau = {"E1": np.minimum(1, 2 * (1 - y / h)), "E2": np.maximum(0, 1 - 2 * y / h),
           "E3": 1 - y / h - 0.30 * np.maximum(0, 1 - abs(y - 70) / 40)}[which]
    COUNT["forced", which] = COUNT.get(("forced", which), 0) + 1
    return y, tau, np.asarray(shear(y, tau, h), float)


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
