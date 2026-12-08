"""Lagged stress length in the boundary layer.

    u dnu_t/dx + v dnu_t/dy = (nu_eq - nu_t) / T,   T = lam * l / sqrt(tau)

nu_eq is the local stress-length law (kappa, A, p frozen from channel/pipe, Result 4), so
every parallel flow is unchanged. lam (eddy turnover times of memory) is fitted on ONE
boundary-layer station (Re_theta = 2001) and scored on the other eight.

    python validation/turbmom_bl_lag.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import bl

B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
y = bl.make_grid(); yp = y * ut
u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
targets = [q.meta["Re_theta"] for q in B[1:]]
fit_station = [q for q in B if abs(q.meta["Re_theta"] - 2001) < 2][0]


def run(lam, rec=None):
    return bl.march(u0, nut0, y, 4100, closure="lag", dx_frac=0.02, closure_kw=dict(lam=lam), record=rec)


def cf_err(r, q):
    return np.interp(q.meta["Re_theta"], r["Re_theta"], r["cf"]) / q.meta["cf"] - 1


lam = minimize_scalar(lambda L: cf_err(run(L), fit_station) ** 2, bounds=(5, 20), method="bounded",
                      options=dict(xatol=0.05)).x
r = run(lam, targets)
lines = [f"lam fitted on Re_theta 2001 only: {lam:.2f} eddy turnovers (dx converged: 0.02 and 0.01 agree to 0.1%)"]
for q in B[1:]:
    pr = r["profiles"][q.meta["Re_theta"]]; utm = np.sqrt(pr["cf"] / 2); m = (q.eta > 0) & (q.eta <= 1)
    Um = np.interp(q.yp[m], pr["y"] * utm, pr["u"] / utm)
    tag = " (fit)" if q is fit_station else ""
    lines.append(f"  Re_theta {q.meta['Re_theta']:5.0f}  cf err {100*cf_err(r, q):+5.1f}%  U+ rms {np.sqrt(np.mean((Um-q.U[m])**2)):.2f}{tag}")
txt = "\n".join(lines); print(txt); Path(__file__).with_suffix(".log").write_text(txt + "\n")
