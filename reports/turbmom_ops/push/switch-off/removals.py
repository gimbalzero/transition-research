"""Removal curves with the error bars of both runs (plan.md, limit L3).  python removals.py OUTDIR
ln(U' without the class / U' of the base) on grid A; blocks of 5 units, widened and redrawn as in E1 (read_switch.widen), 2000 redraws.  No word, no ranking."""
import os, sys, tempfile
from pathlib import Path
import numpy as np
import read_switch as s

A = Path(sys.argv[1]) / "A"; clear = {q.split()[1].rstrip(":") for q in (s.HERE / "blowup.log").read_text().splitlines() if q.endswith("may be read")}
R = {n: s.load(A / f"{n}.npz") for n in ["base"] + [f"{c}_{e}" for c in s.MARKED for e in ("0.7", "1.3")]}; r = s.correlation([q["sh"] for q in R.values()]); base = R["base"]; g = np.random.default_rng(0)
AT = list(range(0, 25, 4))


def ratio(sh, ref):
    a, b = s.widen(sh, r), s.widen(ref, r); d = np.array([np.log(a[g.integers(0, len(a), len(a))].mean(0) / b[g.integers(0, len(b), len(b))].mean(0)) for _ in range(s.NBOOT)])
    return np.log(sh.mean(0) / ref.mean(0)), np.percentile(d, [2.5, 97.5], axis=0)


def show(n, q, ref=base):
    m, (lo, hi) = ratio(q["sh"], ref["sh"]); print(f"{n:22s}" + " ".join(f"{m[i]:+.2f}[{lo[i]:+.2f},{hi[i]:+.2f}]" for i in AT) + ("" if q["ok"] else "  NOT STEADY"))


print(f"In the flow in this box (565 x 339 wall units, Re_tau 150); not a true flow; no word.  r = {r:.2f}\n" + " " * 22 + " ".join(f"y+ {s.YP[i]:<14.0f}" for i in AT))
for n in ("SS_0", "SWc_0", "like_long_0", "like_fine_0", "far_x_0", "far_c_0", "noWWW_0", "far_both_0", "cut_fine"):
    if n in clear: show(n, s.load(A / f"{n}.npz"))
f = s.HERE / "blocks/A_SWx_0_long.npz"
if f.exists():
    z = np.load(f); t = Path(tempfile.mkdtemp()) / "q.npz"; np.savez(t, B=np.repeat(z["B"], 5, 0), skip=0, state=z["state"], y=z["y"]); show("SWx_0, long run (*)", s.load(t)); os.remove(t); os.rmdir(t.parent)
    print("(*) smaller step and more heights than the plan, after the planned run blew up; not a true flow; no word; energy unaccounted for -0.03% in all, worst unit +0.16%.\n    Its base has the plan's step and heights, so its ratio also holds that difference.")
print("\nThe undisturbed flow in the box twice as long, against the short one:"); show("long_base", s.load(A / "long_base.npz"))
