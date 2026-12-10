"""Shared helpers for the Result 89 scripts (not a validation script itself). Rule: reports/turbmom_results/R89.md."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
from scipy.optimize import brentq
from turbmom import cpflow as CP

GRIDS = (800, 1600)
CAPS = (("A", "ls"), ("B", "W"))
# D7 rule, to-wall y*, channel bulk-velocity error % (validation/turbmom_r87_width.log, PART 1, D7 to wall y*)
_RT = np.log([180.0, 550.0, 934.0, 2000.0, 4179.0]); _E = [-4.47, 0.91, -0.06, -0.23, 0.32]


_EX = {}


def E_ch(re_tau, nexp=2.0):
    """rule (n 2): the committed table. Other blend exponents (diagnostics only): the same five DNS channels solved
    here with that exponent (cpflow, fixed walls, grid 1600)."""
    if nexp == 2.0:
        return float(np.interp(np.log(re_tau), _RT, _E))
    if nexp not in _EX:
        from turbmom import data as DT
        e = {}
        for nm, p in DT.by_name(DT.load_all()).items():
            if p.geometry == "channel":
                o = CP.solve(p.Re_tau, mode="G", U0=0, U2=0, G=1.0, cap="W", n=1600, ret=p.Re_tau, nexp=nexp)
                e[p.Re_tau] = 100 * (o["Ub"][0] / float(p.bulk()) - 1)
        _EX[nexp] = (np.log(sorted(e)), [e[r] for r in sorted(e)])
    x, y = _EX[nexp]
    return float(np.interp(np.log(re_tau), x, y))


def conv(a, b):
    return abs(a / b - 1) < 0.02


class Log:
    def __init__(self, path):
        self.path, self.lines = Path(path).with_suffix(".log"), []

    def __call__(self, s=""):
        self.lines.append(s); print(s, flush=True)

    def save(self):
        self.path.write_text("\n".join(self.lines) + "\n")


def zsf(re_tau, cap, n, nexp=2.0):
    """Zero stress at wall 2 (s = 2), unit stress at wall 1, nu = 1/Re_tau. Returns Uw+ (half the velocity jump),
    Ub+ relative to the mid-velocity frame (Cheng), the solution."""
    o = CP.solve(re_tau, mode="tau", T1=1.0, G=0.5, U0=0.0, cap=cap, n=n, ret=re_tau, nexp=nexp)
    dU = o["U"][-1, 0]
    return dU / 2, o["Ub"][0] - dU / 2, o


def zsf_root(fun, lo, hi):
    return brentq(fun, lo, hi, xtol=1e-9 * lo)


def caps_differ(oa, ob):
    """True if any finite-region cap of the A and B solutions differs by more than 1%."""
    for ca, cb, H in zip(oa["caps"], ob["caps"], (oa["ssp"], 2 - oa["ssp"])):
        if H <= 1e-9:
            continue
        if not (np.isfinite(ca) and np.isfinite(cb)) or abs(ca / cb - 1) > 0.01:
            return True
    return False


def fcap(c):
    return "inf" if not np.isfinite(c) else f"{c:.3f}"


def solved(o):
    """converged k iteration, and the frozen region mask at most two nodes off the final split (see cpflow)."""
    return bool(o["converged"]) and o["mask_off"] <= 2
