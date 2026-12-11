"""Shared helpers for the Result 61 grid check (reports/turbmom_ops/r61_gridcheck.md). Not a script.

Wall jet: the scorecard's 'r52'-path job (src/turbmom/scorecard.py, kind 'walljet') for model 'r61', i.e.
walljet.march(..., r52_beta=beta, r60=True, r60_geometric=True, ufloor=1e-2, nrec=80) from the same inflow, with the
streamwise step (dx_frac), the wall-normal grid and the march length as the only free inputs. Nothing in the rule or
its constants is changed; the default grid (geomspace(0.2, 4e6, 499) plus the wall) is the scorecard's.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard, walljet  # noqa: E402

M61 = scorecard.MODELS["r61"]
BETA = M61["beta"]
YTOP, Y1 = 4e6, 2000.0


def grid(n_in=None, n_out=None, n_whole=499):
    """n_in None: the scorecard grid (wall plus geomspace(0.2, 4e6, n_whole); n_whole 499 = 500 points, ratio 1.0343). Otherwise geometric 0.2..2000 with n_in points and
    2000..4e6 with n_out points (n_in 274, n_out 226 reproduce the scorecard spacing to 0.1%)."""
    if n_in is None:
        return np.concatenate([[0.0], np.geomspace(0.2, YTOP, n_whole)])
    return np.concatenate([[0.0], np.geomspace(0.2, Y1, n_in), np.geomspace(Y1, YTOP, n_out)[1:]])


def inflow(y):
    return np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.exp(-np.log(2) * ((y - 800.0) / (5e3 - 800.0)) ** 2))


def wj(dx, n_in=None, n_out=None, x_end=6e5, n_whole=499):
    """One march. Returns the scorecard's numbers (S fitted over the records with x > x_end/2, y_m/y_1/2 at the end,
    the momentum-monotonicity flag) plus diagnostics: the 1% edge de/y_1/2, the outer tail u/U_m at 2.4 y_1/2, and
    the record history (x, y_1/2, Re_m, de/y_1/2, y_m/y_1/2)."""
    y = grid(n_in, n_out, n_whole)
    h, fin = walljet.march(y, inflow(y), x_end, dx_frac=dx, nrec=80, r52_beta=BETA, ufloor=1e-2,
                           r60=bool(M61.get("r60")), r60_geometric=bool(M61.get("geometric")))
    x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
    M = np.array([b["M"] for b in h]); ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))
    u = fin["u"]; yh1, _, um = walljet.edge(y, u, 0.5)
    return dict(dx=dx, n_in=n_in, n_out=n_out, n_whole=n_whole, N=len(y), x_end=x_end,
                S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]), ok=ok,
                de=float(h[-1]["de"] / h[-1]["yh"]), tail=float(np.interp(2.4 * yh1, y, u) / um),
                lamW=float(h[-1]["lamE"] / h[-1]["W"]),
                x=x.tolist(), yh=yh.tolist(), Rem=[float(b["Rem"]) for b in h],
                deh=[float(b["de"] / b["yh"]) for b in h], ymh=[float(b["ym"] / b["yh"]) for b in h])


def window_S(r, lo, hi):
    """Least-squares slope of y_1/2(x) over the records with lo <= x <= hi (the scorecard uses (x_end/2, x_end])."""
    x, yh = np.array(r["x"]), np.array(r["yh"]); k = (x >= lo) & (x <= hi)
    return float(np.polyfit(x[k], yh[k], 1)[0])


def pool_map(fn, jobs, procs=3):
    """Run jobs (argument tuples) in a process pool; results in job order (TURBMOM_PROCS overrides the pool size; the
    output does not depend on it). Progress goes to stderr only."""
    procs = int(os.environ.get("TURBMOM_PROCS", procs))
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    from multiprocessing import Pool
    with Pool(min(procs, len(jobs))) as p:
        out = p.starmap(fn, jobs)
    print("done", len(jobs), "jobs", file=sys.stderr)
    return out


def richardson(f_coarse, f_mid, f_fine, ratio=2.0):
    """Observed order p and extrapolated value from three solutions at a constant refinement ratio; None if the
    differences change sign (not monotone)."""
    d1, d2 = f_mid - f_coarse, f_fine - f_mid
    if d1 == 0 or d2 == 0 or np.sign(d1) != np.sign(d2):
        return None
    p = float(np.log(abs(d1 / d2)) / np.log(ratio))
    return dict(p=p, f_inf=float(f_fine + d2 / (ratio ** p - 1)))


# ---- similarity rows (scorecard kind 'sim', path 'r52', model 'r61') ----
def sym(kind, max_step, nxi, iters, relax):
    """unify.symmetric exactly as the scorecard calls it for model 'r61' (tau_ref 'work', r60, geometric W, axis
    'production'; the scorecard's relax is 0.2 for the round jet and plane wake), with the ODE step limit max_step,
    the sampling density nxi, the iteration cap and relax free. verbose=True prints one line per Picard iterate
    (it, S, x01, lam_E/x01, w_o_new/w_max); it is captured here and returned as arrays. w_o_new/w_max tells which stress
    peak holds the production site (the point of largest r tau |dU/dr|) at that iterate."""
    import contextlib
    import io
    from turbmom import unify
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = unify.symmetric(kind, BETA, tau_ref="work", relax=relax, iters=iters, r60=bool(M61.get("r60")),
                            W_measure="geometric" if M61.get("geometric") else "stress", axis=M61.get("axis", "owner"),
                            nut=M61.get("nut", "local"), max_step=max_step, nxi=nxi, verbose=True)
    a = np.array([[float(v) for v in ln.split()] for ln in buf.getvalue().splitlines() if ln.strip()])
    return dict(kind=kind, max_step=max_step, nxi=nxi, iters=iters, relax=relax, S=float(r["S"]),
                converged=bool(r["converged"]), n_it=int(r["iters"]), S_hist=a[:, 1].tolist(),
                x01_hist=a[:, 2].tolist(), wo_hist=a[:, 4].tolist(), xi_star=float(r["xi_star"]),
                r_o=None if r["r_o"] is None else float(r["r_o"]))


def period(v, tol):
    """Smallest period p (1..40) with |v[i] - v[i - p]| < tol over the last 3p values; 0 if none."""
    v = np.asarray(v)
    for p in range(1, 41):
        if len(v) > 4 * p and np.all(np.abs(v[-3 * p:] - v[-4 * p:-p]) < tol):
            return p
    return 0
