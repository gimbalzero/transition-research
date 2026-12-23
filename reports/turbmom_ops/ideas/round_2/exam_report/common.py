"""Shared harness for the examination.  All channel and pipe solves go through starter.solve.  Reserved data numbers are read from $FERRIS_DATA (a local file
outside the repository) and nothing that lets them be read back is printed or saved."""
import importlib.util
import json
import os
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
REPO = HERE.parents[4]
sys.path[:0] = [str(HERE), str(ROUND)]
import starter                                  # noqa: E402
from starter import solve, control, forced      # noqa: E402
import laws                                     # noqa: E402

starter.declare_for_examiners()
DATA = REPO / "data"


def script(card):
    spec = importlib.util.spec_from_file_location(f"card_{card}", ROUND / "exam" / f"card_{card}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def shear_of(card, geom, p):
    return lambda y, tau, h: laws.LAWS[card](y, tau, h, geom, p, prof=(y, tau))


# ------------------------------------------------------------- data
def lm():
    d = np.loadtxt(DATA / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    y, U = d[:, 0], d[:, 2]
    Re = 5185.897
    return Re, float(np.trapezoid(np.r_[U, U[-1]], np.r_[y, 1.0])), d


def pipe_data(n):
    d = np.loadtxt(DATA / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    y, S = d[:, 1], -d[:, 6]
    R = y[-1]
    U = np.r_[0, np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)]
    Ub = np.trapezoid(2 * U * (R - y), y) / R**2
    return float(R), float(2 * R * Ub)


PIPE_FILE = {181: 180, 361: 360, 550: 550, 1000: 1000}


def flow_data(flow, name):
    """(Re_tau of the data, its bulk number)"""
    if flow == "pipe":
        return pipe_data(PIPE_FILE[name])
    Re, Ub = json.loads(Path(os.environ["FERRIS_DATA"]).read_text())[str(name)]
    return Re, Re * Ub


LINE_FLOWS = [("W1", "pipe", 361, 0.02), ("W1", "pipe", 550, 0.02), ("W1", "pipe", 1000, 0.02),
              ("W2", "channel", 109, 0.03), ("W2", "channel", 150, 0.03), ("W2", "pipe", 181, 0.03),
              ("W6", "channel", 298, 0.02), ("W6", "channel", 396, 0.02), ("W6", "channel", 643, 0.02)]


# ------------------------------------------------------------- second method for a bulk velocity
def quad_ub(card, geom, p, Re):
    """U_b = int S (1-y/h)^m dy, m = 1 channel, 2 pipe (integration by parts of the mean of U); composite Gauss, no grid of the solver"""
    edges = np.union1d(np.r_[0, np.geomspace(0.05, Re, 240)], np.linspace(0, Re, 241))
    gx, gw = np.polynomial.legendre.leggauss(12)
    half = np.diff(edges)[:, None] / 2
    y = (edges[:-1, None] + half + half * gx).ravel()
    w = (half * gw).ravel()
    S = laws.LAWS[card](y, 1 - y / Re, Re, geom, p, prof=None)
    return float(np.sum(w * S * (1 - y / Re) ** (1 if geom == "channel" else 2)))


# ------------------------------------------------------------- the constant at 5186
def set_constant(card, n=4000, **over):
    """value of the card's constant that gives the data's U_b at Re_tau 5186 (= zero friction error at the data's bulk number); None if outside the bracket"""
    name, value, bracket = laws.CONST[card]
    Re, Ub, _ = lm()
    if name is None:
        return None
    lo, hi = bracket if bracket else (0.6 * value, 1.6 * value)
    f = lambda c: solve("channel", Re, shear_of(card, "channel", laws.params(card, **over, **{name: c})), n)[3] - Ub
    a, b = f(lo), f(hi)
    if a * b > 0:
        return None
    return float(brentq(f, lo, hi, xtol=1e-7 * value))


# ------------------------------------------------------------- step 4a, my own check of it
def my_at_bulk(flow, Re_b, Re_data, limit, shear, pipe_term="", n=4000):
    factor = 2 if flow == "pipe" else 1
    seen = {}

    def bulk(Re):
        if Re not in seen:
            seen[Re] = factor * Re * solve(flow, Re, shear, n, pipe_term=pipe_term, asked=Re_b)[3]
        return seen[Re] - Re_b

    lo, hi = (float(Re_data * np.sqrt(1 + s * (limit + 0.003))) for s in (-1, 1))
    a, b = bulk(lo), bulk(hi)
    if not b > a:
        return dict(state="rise", seen=seen)
    if a > 0:
        return dict(state="low", seen=seen)         # bulk asked for below both results: friction too low
    if b < 0:
        return dict(state="high", seen=seen)
    root = brentq(bulk, lo, hi, rtol=1e-9)
    keys = sorted(seen)
    if any(seen[q] <= seen[k] and abs(seen[q] - seen[k]) > 1e-6 * Re_b for k, q in zip(keys, keys[1:])):
        return dict(state="rise", seen=seen)
    return dict(state="inside", Re=root, error=(root / Re_data) ** 2 - 1, seen=seen)


def band_state(limit, r):
    if r["state"] == "rise":
        return "undecided (bulk not rising)"
    if r["state"] in ("low", "high"):
        sign = "-" if r["state"] == "low" else "+"
        return f"dead, beyond {sign}{100 * limit + 0.3:.1f}%"
    e = abs(r["error"])
    if e < limit - 0.003:
        return "held"
    return "dead" if e > limit + 0.003 else "undecided"
