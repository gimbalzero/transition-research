"""Result 112 (copy of validation/turbmom_r106_classify_common.py, reading turbmom_r112_<config>.json; R112.md
condition 7).  Result 106: the frozen classification (R106.md, 'Frozen classification'), shared by the R5 and R2xy scripts (which
run only where it triggers them) and the verdict script.  Reads the configuration JSONs; computes nothing new.

    d(a, b)  error rows: (1 + a)/(1 + b) - 1 on the stored fractional error; otherwise a/b - 1
    B        R1 (R0 where the economy rule took R1 as R0: the R1 JSON then holds the R0 result)
    Vf       R2xy where run; marched rows B + (R2y - B) + (R2x - B); otherwise R2y
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402

SC = C.SC
RATIO = {"ratio:wake_jet": ("S:plane_wake", "S:plane_jet"), "ratio:round_plane": ("S:round_jet", "S:plane_jet")}
TOL = 0.02


def is_err(key):
    return "error %" in SC.ROW[key].quantity


def d(key, a, b):
    if a is None or b is None or not (math.isfinite(a) and math.isfinite(b)):
        return float("nan")
    if is_err(key):
        return (1 + a / 100) / (1 + b / 100) - 1
    return a / b - 1


class Data:
    def __init__(self):
        self.J = {n: C.load(n) for n in ("R0", "R1", "R2y", "R2x", "R2xy", "Rn", "Rw", "R5")}

    def v(self, cfg, col, key):
        J = self.J.get(cfg)
        if not J or key not in J["values"][col]:
            return None
        return J["values"][col][key][0]

    def note(self, cfg, col, key):
        J = self.J.get(cfg)
        if not J or key not in J["values"][col]:
            return None
        return J["values"][col][key][1]

    def job(self, cfg, col, key):
        """(job key, job dict) of a row in a configuration (aliases followed), or (job key, None)."""
        j = C.job_of(key)
        jk = f"{col}|{j[0]}|{j[1]}"
        J = self.J.get(cfg)
        if not J:
            return jk, None
        o = J["jobs"].get(jk)
        if o and "alias_of" in o:
            o = J["jobs"].get(o["alias_of"], o)
        return jk, o

    def marched(self, col, key):
        j = C.job_of(key)
        return j is not None and C.is_marched(col, j[0])

    def B(self, col, key):
        return self.v("R1", col, key)

    def r2xy_row(self, col, key):
        """R2xy is run for marched rows where |d(R2y, B)| + |d(R2x, B)| > 1%."""
        if not self.marched(col, key):
            return False
        b = self.B(col, key)
        return abs(d(key, self.v("R2y", col, key), b)) + abs(d(key, self.v("R2x", col, key), b)) > 0.01

    def Vf(self, col, key):
        b = self.B(col, key)
        if self.r2xy_row(col, key) and self.v("R2xy", col, key) is not None:
            return self.v("R2xy", col, key), "R2xy"
        if self.marched(col, key):
            y, x = self.v("R2y", col, key), self.v("R2x", col, key)
            if None in (y, x, b):
                return None, "missing"
            return b + (y - b) + (x - b), "B + (R2y - B) + (R2x - B)"
        return self.v("R2y", col, key), "R2y"

    def dx(self, col, key):
        """d(R2x, B), taken as 0 for rows with no step knob [gate4 1]."""
        if not self.marched(col, key):
            return 0.0
        return d(key, self.v("R2x", col, key), self.B(col, key))

    def r5_trigger(self, col, key):
        """Iterative non-marched rows (not ratio rows): |d(R1,R0)| > 2%, |d(R2y,B)| > 2%, |d(R2x,B)| > 2%, or a *
        persisting in R1."""
        if key in RATIO or self.marched(col, key) or self.v("R0", col, key) is None:
            return []
        why = []
        if abs(d(key, self.v("R1", col, key), self.v("R0", col, key))) > TOL:
            why.append("|d(R1,R0)| > 2%")
        if abs(d(key, self.v("R2y", col, key), self.B(col, key))) > TOL:
            why.append("|d(R2y,B)| > 2%")
        if abs(self.dx(col, key)) > TOL:
            why.append("|d(R2x,B)| > 2%")
        if self.note("R1", col, key):
            why.append("* persists in R1")
        return why
