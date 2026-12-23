"""Shared by the examiner's runs.  All channel and pipe solves go through starter.solve.
The channel data whose rights are reserved are read from the file named by EXAM_LOCAL (kept outside the repository).
Run logs stay outside the repository too: the guard prints bulk numbers."""
import importlib.util
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
ROOT = HERE.parents[4]
sys.path[:0] = [str(ROUND), str(HERE)]
import starter  # noqa: E402
import laws  # noqa: E402

starter.declare_for_examiners()


def script(card):
    spec = importlib.util.spec_from_file_location(f"card_{card}", ROUND / "exam" / f"card_{card}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def script_law(card, geom, const=None, **mv):
    m = script(card)
    if const is None or card == 3:
        return m.law(geom)
    if card == 6:
        return m.law(geom, KAPPA=const)
    if card == 8:
        return m.law(geom, R1=const)
    return m.law(geom, A=const)


def flows():
    """name -> (kind, Re_tau, U_b+, Re_b as the guard counts it)"""
    out = {}
    for n, key in ((180, "181"), (360, "361"), (550, "550"), (1000, "1000")):
        d = np.loadtxt(ROOT / f"data/wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        y, S = d[:, 1], -d[:, 6]
        R = y[-1]
        U = np.r_[0, np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)]
        Ub = np.trapezoid(2 * U * (R - y), y) / R**2
        out["p" + key] = ("pipe", float(R), float(Ub), float(2 * R * Ub))
    for k, v in json.loads(Path(os.environ["EXAM_LOCAL"]).read_text())["ch"].items():
        out["c" + k] = ("channel", v[0], v[1], v[2])
    d = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    y, U = d[:, 1], d[:, 2]
    R = 5185.897
    Ub = float(np.trapezoid(np.r_[U, U[-1]], np.r_[y, R]) / R)
    out["c5186"] = ("channel", 5186.0, Ub, 5186.0 * Ub)
    return out


LIMIT = {"p361": 0.02, "p550": 0.02, "p1000": 0.02, "p181": 0.03, "c109": 0.03, "c150": 0.03,
         "c298": 0.02, "c396": 0.02, "c643": 0.02}
LINE = {"p361": "W1", "p550": "W1", "p1000": "W1", "p181": "W2", "c109": "W2", "c150": "W2",
        "c298": "W6", "c396": "W6", "c643": "W6"}


def ub_second(kind, y, S, h):
    """bulk velocity by parts: channel int S (1 - y/h) dy, pipe int S (1 - y/h)^2 dy"""
    return float(np.trapezoid(S * (1 - y / h) ** (1 if kind == "channel" else 2), y))


def my_at_bulk(flow, Re_b, Re_data, limit, shear, n=4000, pipe_term=""):
    """step 4a, the examiner's own: two solves at the dead limit, then bisection/secant (Illinois) inside"""
    fac = 2 if flow == "pipe" else 1

    def run(Re):
        y, S, U, Ub = starter.solve(flow, Re, shear, n, pipe_term=pipe_term, asked=Re_b)
        return fac * Re * Ub - Re_b, fac * Re * ub_second(flow, y, S, Re) - Re_b, y, S, Ub
    a, b = (Re_data * np.sqrt(1 - (limit + 0.003)), Re_data * np.sqrt(1 + (limit + 0.003)))
    ra, rb = run(a), run(b)
    fa, fb = ra[0], rb[0]
    ends = dict(fa=fa / Re_b, fb=fb / Re_b, fa2=ra[1] / Re_b, fb2=rb[1] / Re_b)
    if not fb > fa:
        return dict(state="norise", **ends)
    if fa > 0:
        return dict(state="above", err=None, **ends)      # bulk number asked lies below both: friction too low
    if fb < 0:
        return dict(state="below", err=None, **ends)
    side = 0
    pts = {a: fa, b: fb}
    for _ in range(80):
        c = (a * fb - b * fa) / (fb - fa)
        if not a < c < b:
            c = (a + b) / 2
        r = run(c)
        fc = r[0]
        pts[c] = fc
        if abs(fc) < 1e-7 * Re_b:
            break
        if fc < 0:
            a, fa = c, fc
            if side < 0:
                fb /= 2
            side = -1
        else:
            b, fb = c, fc
            if side > 0:
                fa /= 2
            side = 1
    else:
        return dict(state="unconverged", **ends)
    keys = sorted(pts)
    rise = all(pts[q] > pts[p] for p, q in zip(keys, keys[1:]) if abs(pts[q] - pts[p]) > 2e-6 * Re_b)
    y, S, Ub = r[2], r[3], r[4]
    err = (c / Re_data) ** 2 - 1
    d2 = r[1] / Re_b                                      # second quadrature: relative miss of the bulk number
    slope = (Ub + 2.5) / Ub
    return dict(state="inside" if rise else "norise", err=float(err), err2=float((c * (1 - d2 / slope) / Re_data) ** 2 - 1),
                y=y, S=S, **ends)


def states(err, limit):
    """held / undecided / dead on the signed bands"""
    e = abs(err)
    if e < limit - 0.003:
        return "held"
    if e > limit + 0.003:
        return "dead"
    return "undecided"
