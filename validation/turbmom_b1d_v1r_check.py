"""Checks of principle-c1r (src/turbmom/b1d_v1r.py) that SPEC section 8 asks for, and that every smooth case is version 1.

Off the rows only: every rough solve goes through tools/b1d_row_guard.py.  No target is read.
  A  rule off (l = 0): the exact laminar solution with U = 0 up to delta, within 0.01%
  B  manufactured solutions, planar (rough channel) and in r (rough pipe), with the observed order of accuracy
  D  against the second, independent code (validation/turbmom_rough_second.log, its block "Revision 2"), within 0.1%
  E  smooth cases: the same numbers as version 1's own solver, to the last bit
"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import b1d_rough as R  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402
from turbmom import b1d_v1r as X  # noqa: E402
from turbmom_rough_first import CASES  # noqa: E402

failed = 0
guard = RowGuard("v1r check", log=lambda *a: None)
PIPE, CHANNEL = dict(Re_b=7e5, ks=1 / 40), dict(Re_tau=600.0, ks=0.084)


def say(text, ok):
    global failed
    failed += not ok
    print(f"{text}  {'PASS' if ok else 'FAIL'}")


def case(flow):
    return dict(PIPE if flow == "rough_pipe" else CHANNEL, flow=flow, row_flow="rough_wall", utau=0.07)


def guarded(flow, c):
    ask = dict(Re_b=c["Re_b"], ks_over_R=c["ks"]) if flow == "rough_pipe" else dict(Re_tau=c["Re_tau"], ks_over_h=c["ks"])
    with guard.solve(flow, **ask) as s:
        s.result(**ask)


for flow in ("rough_pipe", "rough_channel"):
    guarded(flow, case(flow))

# A: S = tau/nu above delta.  delta comes from the rule's own table, made before the length is switched off
R.canonical()
length = V.length
V.length = lambda d, *a, **k: np.zeros_like(d)
got = R.solve(case("rough_pipe"), 6400)[0]
tw, nu = got["lambda"] / 8, 2 / PIPE["Re_b"]
dl = R.shift(PIPE["ks"] * math.sqrt(tw) / nu) * nu / math.sqrt(tw)
exact = 1 / got["Ub_plus"] ** 2 * (1 - dl) ** 4 / (4 * nu)          # u_b of S = tau_w (1 - d)/nu from delta: must be 1
say(f"A rough_pipe     bulk velocity from the exact profile {exact:.8f}", abs(exact - 1) < 1e-4)
got = R.solve(case("rough_channel"), 6400)[0]
Re = CHANNEL["Re_tau"]
dl = R.shift(CHANNEL["ks"] * Re) / Re
for name, value, want in (("U_b+", got["Ub_plus"], Re * (1 - dl) ** 3 / 3), ("U_c+", got["Uc_plus"], Re * (1 - dl) ** 2 / 2),
                          ("U_band+", got["Uband_plus"], Re * (0.25 - 0.19 / 6 - dl + dl**2 / 2))):
    say(f"A rough_channel  {name} {value:.6f} exact {want:.6f}", abs(value / want - 1) < 1e-4)
V.length = length

# B: a chosen shear above delta; the added stress is what the equation then lacks
A0 = 3.0


def made(flow, tw, nu, ks, scale):
    """(source(d), exact bulk integral) for S_m = scale (1 + sin(A0 d)) (1 - d)."""
    ut = math.sqrt(tw)
    dl = R.shift(ks * ut / nu) * nu / ut
    pipe = flow == "rough_pipe"

    def Sm(d):
        return scale * (1 + np.sin(A0 * d)) * (1 - d)

    def source(d):
        tau = tw * (1 - d)
        l = V.length(d, d * ut / nu, 1 - d, 1 - d if pipe else 1.0)
        return (nu + l * l * np.abs(Sm(d))) * Sm(d) - tau
    x, w = np.polynomial.legendre.leggauss(60)
    d = dl + (1 - dl) * (x + 1) / 2
    return source, float(np.sum(w * Sm(d) * (1 - d) ** (2 if pipe else 1)) * (1 - dl) / 2), Sm, dl


def order(name, errors):
    p = [math.log2(a / b) for a, b in zip(errors, errors[1:])]
    say(f"B {name:15s}  errors " + " ".join(f"{e:.2e}" for e in errors) + "  order " + " ".join(f"{x:.2f}" for x in p),
        abs(p[-1] - 2) < 0.1 and errors[-1] < 1e-4)


GRIDS = (200, 400, 800, 1600)
tw, nu = 0.0047, 2 / PIPE["Re_b"]
_, unit, _, _ = made("rough_pipe", tw, nu, PIPE["ks"], 1.0)
source = made("rough_pipe", tw, nu, PIPE["ks"], 1 / unit)[0]          # u_b = 1 exactly at tau_w = tw
order("rough_pipe", [abs(R.pipe(case("rough_pipe"), n, source=source)[0]["lambda"] / (8 * tw) - 1) for n in GRIDS])
source, bulk, Sm, dl = made("rough_channel", 1.0, 1 / Re, CHANNEL["ks"], 20.0)
y = np.linspace(0.2, 0.3, 2001)
anti = lambda d: 20.0 * (d - d**2 / 2 - np.cos(A0 * d) / A0 + d * np.cos(A0 * d) / A0 - np.sin(A0 * d) / A0**2)
band = float(np.trapezoid(anti(y) - anti(dl), y) / 0.1)
runs = [R.channel(case("rough_channel"), n, source=source)[0] for n in GRIDS]
order("rough_channel", [abs(g["Ub_plus"] / bulk - 1) for g in runs])
order("rough_channel", [abs(g["Uband_plus"] / band - 1) for g in runs])

# D: the second code's values of the same form, cases 1 to 6 of b1d/rough_equations.md section 4
block = (ROOT / "validation/turbmom_rough_second.log").read_text().split("Revision 2")[1]
theirs, i = {}, 0
for line in block.splitlines():
    if m := re.match(r"case\s+(\d+)\s", line):
        i = int(m[1])
    elif m := re.match(r"\s+(\S+)\s+coarse \S+\s+fine (\S+)", line):
        theirs[i, m[1]] = float(m[2])
smooth_band = {}
for i in range(1, 7):
    c = dict(CASES[i - 1], row_flow="rough_wall")
    guarded(c["flow"], c)
    q, name = ("lambda", "lambda") if c["flow"] == "rough_pipe" else ("Uband_plus", "U_band+")
    a, b = R.solve(c, 3200)[0][q], theirs[i, name]
    say(f"D {c['flow']:14s} {q:10s} first {a:.8g}  second {b:.8g}  diff {abs(a / b - 1):.1e}", abs(a / b - 1) < 1e-3)

# E
cases = json.loads((ROOT / "reports/turbmom_ops/b1d/v1_cases.json").read_text())["cases"]
for name, c in cases.items():
    n = 200
    mine, theirs_ = X.solve(dict(c), n), V.solve(dict(c), n)
    say(f"E {name:20s} {len(mine[0])} values and nu_t equal version 1 bit for bit", mine == theirs_)
say("E the smooth path is version 1's own function, called with the case unchanged",
    "return V.solve(case, n, start, tol, **kw)" in (ROOT / "src/turbmom/b1d_v1r.py").read_text())
guard.close()
print(f"rough solves compared with every row: at least 2% away\nfailed: {failed}")
