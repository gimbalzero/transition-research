"""Scorecard of the working principle (src/turbmom/principle.py) with ONE set of constants on
every flow in the data set. q is fitted here on pipe Re_tau 1132 only; everything else frozen.
Boundary layers: marched (ZPG from Re_theta 677; APG from x = 347), see turbmom_bl_march /
turbmom_apg_bl for the setup.

    python validation/turbmom_scorecard.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import rans1d, principle, bl

C = dict(principle.CONST)
P = load_all(include_bl=True)
geom = lambda p: "channel" if p.geometry == "open_channel" else p.geometry
pipe1 = [p for p in P if p.name == "pipe1132"][0]
C["q"] = minimize_scalar(lambda q: rans1d.compare(pipe1, rans1d.solve(principle.closure({**C, "q": q}), "pipe", pipe1.Re_tau))["U_rms"],
                         bounds=(0, 1.5), method="bounded").x
lines = ["constants: " + ", ".join(f"{k}={v:.4g}" for k, v in C.items()),
         "roles: kappa, A, p <- channel Re_tau 550-4179; q <- pipe 1132; c <- ZPG BL Re_theta 2001 (a-priori)", ""]
f = principle.closure(C)
lines.append(f"{'flow':17s} {'drag err':>9s} {'U_rms':>6s}")
for p in P:
    if p.geometry == "bl":
        continue
    e = rans1d.compare(p, rans1d.solve(f, geom(p), p.Re_tau))
    lines.append(f"{p.name:17s} {100*e['Cf_err']:+8.1f}% {e['U_rms']:6.2f}")
# ZPG boundary layer, marched
B = [p for p in P if p.geometry == "bl"]; p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
y = bl.make_grid(); yp = y * ut
u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
kw = dict(cap=C["c"], kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5)
r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=kw)
lines.append("ZPG boundary layer (marched from Re_theta 677): " + " ".join(
    f"{q.meta['Re_theta']:.0f}:{100*(np.interp(q.meta['Re_theta'], r['Re_theta'], r['cf'])/q.meta['cf']-1):+.1f}%" for q in B[1:]))
lines.append("APG boundary layers: see validation/turbmom_apg_bl_localdamp.log (same constants)")
txt = "\n".join(lines); print(txt); Path(__file__).with_suffix(".log").write_text(txt + "\n")
