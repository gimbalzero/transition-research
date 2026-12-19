"""POST HOC (after c2_origin_screen.py ran): sensitivity of Q1's R_l, R_om to the station window. Reported only;
the frozen verdict in c2_origin_screen.log is not changed by this. Screen-grade.
Run from the repository root: OMP_NUM_THREADS=1 .venv/bin/python -I reports/turbmom_ops/sketches/c2_origin/c2_origin_sensitivity.py
"""
import io, contextlib, runpy
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(HERE / "c2_origin_screen.py"))
out = []
def emit(s):
    print(s); out.append(s)
# rebuild every station (window 0..1) from the frozen script's flows by re-running add() with a wide window
import csv
station, D = g["station"], g["D"]
def recs_of(name):
    return None
full = {}
src = {"D&S alpha 0": (0.0, 6.26), "D&S alpha 6": (0.0, 8.30), "hump": (0.665, 0.445),
       "curved step": (0.812, 3.536), "Krank hill": (0.195, 4.313)}
# re-run add with a permissive window by monkeypatching flows through the script's own add()
for lo, hi in ((0.1, 0.6), (0.1, 0.75), (0.1, 0.8), (0.2, 0.75), (0.05, 0.9)):
    def add(name, kind, xs, Lb, recs, lo=lo, hi=hi):
        sel = [(x - xs, *v) for x, v in recs if lo <= (x - xs) / Lb <= hi]
        full[name] = (kind, np.array(sel))
    g2 = dict(g); g2["add"] = add
    src_text = (HERE / "c2_origin_screen.py").read_text()
    body = src_text.split("# Driver & Seegmiller")[1].split("# ---- fits")[0]
    exec("# Driver & Seegmiller" + body, g2)
    beta = {}
    for name, (kind, A) in full.items():
        xi, lpk, dom, dU, Uc = A.T; r = (dU / Uc).mean()
        if len(xi) < 2:
            beta[name] = (kind, np.nan, np.nan, len(xi)); continue
        beta[name] = (kind, np.polyfit(xi, lpk, 1)[0] / r, np.polyfit(xi, dom, 1)[0] / r, len(xi))
    med = lambda kd, j: np.nanmedian([v[j] for v in beta.values() if v[0] == kd])
    Rl = med("smooth", 1) / med("sharp", 1); Ro = med("smooth", 2) / med("sharp", 2)
    emit(f"window xi/L_b [{lo}, {hi}]: stations {[v[3] for v in beta.values()]}; R_l {Rl:.2f}; R_om {Ro:.2f}; "
         f"beta_om smooth {[float(round(v[2],4)) for v in beta.values() if v[0]=='smooth']} sharp {[float(round(v[2],4)) for v in beta.values() if v[0]=='sharp']}")
(HERE / "c2_origin_sensitivity.log").write_text("\n".join(out) + "\n")
