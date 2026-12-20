"""In-house reference values for the v8 SU2 wall-row cross-check (reports/turbmom_ops/v8/plan.md, section 5).

    python tools/v8_inhouse_wall.py [--rows ROW ...] [--models sa kw06] [--out reports/turbmom_ops/v8/su2_wall/inhouse.csv]
    python tools/v8_inhouse_wall.py --couette-matched    # Couette at the Re_tau each SU2 run reached (after the runs)
    python tools/v8_inhouse_wall.py --zpg                # ZPG boundary layer C_f(Re_theta) of both in-house marchers

The calls are the scorecard's own (src/turbmom/scorecard.py, _job / _job_ext): S-A `sa.solve(geometry, Re_tau,
yp=rans1d.grid(Re_tau, n), iters=400000)`, k-omega 2006 `komega.solve(geometry, Re_tau, model="2006", yp=...)`,
KKH k-omega `sigma.parallel_komega` with the brentq on the wall shear (kkh_n = 1201 primary).  Grids: "primary" =
the scorecard's (n = 400, y1+ = 0.05; kkh_n 1201) and "fine" = R106's refined pair (n = 799, y1+ = 0.025; kkh_n 2401).
Writes one line per (model, row, grid): Re_tau, U_b+, U_c+, C_f error % against DNS (rans1d.compare, the scorer's
number) or R_f, R_m (KKH).  S-A has no two-wall (KKH) solver in-house: those lines are absent.
"""
import argparse
import csv
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
os.environ.setdefault("OMP_NUM_THREADS", "1")
from scipy.optimize import brentq  # noqa: E402

from turbmom import bl, komega, rans1d, sa, scorecard as SC, sigma as SG  # noqa: E402

OUT = os.path.join(ROOT, "reports/turbmom_ops/v8/su2_wall")
GRIDS = {"primary": dict(n=400, yp_first=0.05, kkh_n=1201), "fine": dict(n=799, yp_first=0.025, kkh_n=2401)}


def parallel(model, row, grid, re_tau=None):
    p = SC._parallel_profile(row)
    rt = p.Re_tau if re_tau is None else re_tau
    gg = GRIDS[grid]
    yp = rans1d.grid(rt, n=gg["n"], yp_first=gg["yp_first"])
    if model == "sa":
        s = sa.solve(p.geometry, rt, yp=yp, iters=400000)
    else:
        s = komega.solve(p.geometry, rt, model="2006", yp=yp)
    err = rans1d.compare(p, s)["Cf_err"] if re_tau is None else float("nan")
    return dict(Re_tau=float(rt), Ub=float(s["Ub"]), Uc=float(s["Uc"]), Cf_err_pct=100 * err, iters=int(s["iters"]))


def kkh(row, grid):
    Re, a, _, _, _ = SC.KKH[row]
    s = np.linspace(0, 1, GRIDS[grid]["kkh_n"]); y = 1 - np.cos(np.pi * s)

    def top(tf):
        return SG.parallel_komega(y, tf - a * y, 1.0 / Re, "wall", iters=40000, tol=1e-9)["U"][-1] - 1.0
    tf = brentq(top, a * 1.001, 0.05, xtol=1e-9, maxiter=100)
    return dict(Rf=float(np.sqrt(tf) * Re), Rm=float(np.sqrt(abs(tf - 2 * a)) * Re), tau_fixed=float(tf),
                tau_moving=float(tf - 2 * a))


def zpg_inflow():
    """The shared ZPG inflow at Re_theta 677 (units nu = 1, U_e = 1): the scorecard's _zpg_inflow (DNS u, -uv, nu_t),
    S-A nu~ exactly as bl.march inverts nu_t = nu~ fv1(nu~) (nu~ = nu_inf = 3 at the top node), and the k-omega state
    k = -uv/0.3 + k_inf, omega = k/nu_t (DNS nu_t; omega_inf = k_inf/(1e-3 nu) where nu_t = 0), the relation
    sigma.march uses on its own start-up nu_t (plan section 3: the k-omega in-house march is re-run from this same
    state, "matched", beside the scorecard's default start, "scorecard")."""
    B, y, u0, s0, l0, nut0 = SC._zpg_inflow()
    nt = np.maximum(nut0, 0.0); nu_t = nt.copy()
    for _ in range(60):
        fv1 = sa._fv1(np.maximum(nu_t, 1e-12))
        nu_t = np.where(nt > 0, nt / np.maximum(fv1, 1e-6), 0.0)
        nu_t = np.minimum(nu_t, nt + 50)
    nutil = np.maximum(nu_t, 0.0); nutil[-1] = 3.0
    kinf = 1e-8; winf = kinf / 1e-3
    k0 = s0 / 0.3 + kinf
    w0 = np.maximum(np.where(nut0 > 1e-12 * nut0.max(), k0 / np.maximum(nut0, 1e-300), winf), winf)
    k0[0] = 0.0
    return B, y, u0, nut0, nutil, k0, w0


def zpg():
    """In-house C_f(Re_theta) of the ZPG rows: S-A bl.march (scorecard call), k-omega sigma.march (scorecard call) and
    k-omega from the matched inflow; writes inhouse_zpg.csv (stations) and inhouse_zpg_curve.csv (x, Re_theta, C_f)
    and zpg_inflow.csv (the SU2 inlet state)."""
    B, y, u0, nut0, nutil, k0, w0 = zpg_inflow()
    st = [q for q in B[1:] if q.meta["Re_theta"] < 4100]
    with open(os.path.join(OUT, "zpg_inflow.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["y", "u", "nu_t_dns", "nu_tilde", "k", "omega"])
        for row in zip(y, u0, nut0, nutil, k0, w0):
            w.writerow([repr(float(v)) for v in row])
    curves = {}
    r = bl.march(u0, nut0, y, 4100, closure="sa", dx_frac=0.02, nu_inf=3.0)
    curves[("sa", "scorecard")] = (np.array(r["x"]), np.array(r["Re_theta"]), np.array(r["cf"]))
    for var, kw in (("scorecard", {}), ("matched", dict(k0=k0, w0=w0))):
        h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=0.02, closure="komega",
                        stop=lambda q: q is not None and q["theta"] > 4100, **kw)
        curves[("kw06", var)] = (np.array([q["x"] for q in h]), np.array([q["theta"] for q in h]),
                                 np.array([2 * q["tw"] for q in h]))
    with open(os.path.join(OUT, "inhouse_zpg.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "variant", "Re_theta", "cf", "cf_dns", "err_pct"])
        for (m, var), (x, rt, cf) in curves.items():
            for q in st:
                c = float(np.interp(q.meta["Re_theta"], rt, cf))
                w.writerow([m, var, q.meta["Re_theta"], repr(c), repr(float(q.meta["cf"])),
                            repr(100 * (c / q.meta["cf"] - 1))])
    with open(os.path.join(OUT, "inhouse_zpg_curve.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "variant", "x", "Re_theta", "cf"])
        for (m, var), (x, rt, cf) in curves.items():
            for i in range(0, len(x), max(1, len(x) // 400)):
                w.writerow([m, var, repr(float(x[i])), repr(float(rt[i])), repr(float(cf[i]))])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rows", nargs="*", default=SC.PAR + list(SC.KKH))
    ap.add_argument("--models", nargs="*", default=["sa", "kw06"])
    ap.add_argument("--out", default=os.path.join(OUT, "inhouse.csv"))
    ap.add_argument("--couette-matched", action="store_true")
    ap.add_argument("--zpg", action="store_true")
    a = ap.parse_args()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    if a.zpg:
        return zpg()
    if a.couette_matched:
        out = os.path.join(OUT, "inhouse_couette_matched.csv")
        with open(out, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["model", "row", "dim", "grid", "Re_tau_su2", "Uc_inhouse_fine"])
            for fn in sorted(os.listdir(OUT)):
                if not (fn.endswith(".csv") and "_couette" in fn) or fn.endswith(("_track.csv", "_prof.csv")) or fn.startswith("inhouse"):
                    continue
                r = next(csv.DictReader(open(os.path.join(OUT, fn))))
                rt = float(r["tau_lower"]) ** 0.5 / float(r["nu"])
                q = parallel(r["model"], r["row"], "fine", re_tau=rt)
                w.writerow([r["model"], r["row"], r["dim"], r["grid"], repr(rt), repr(q["Uc"])])
                print(r["model"], r["row"], r["dim"], r["grid"], rt, q["Uc"], flush=True)
        return
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "row", "grid", "Re_tau", "Ub", "Uc", "Cf_err_pct", "iters", "Rf", "Rm", "tau_fixed",
                    "tau_moving"])
        for model in a.models:
            for row in a.rows:
                for grid in GRIDS:
                    if row in SC.KKH:
                        if model == "sa":
                            continue
                        q = kkh(row, grid)
                        w.writerow([model, row, grid, "", "", "", "", "", repr(q["Rf"]), repr(q["Rm"]),
                                    repr(q["tau_fixed"]), repr(q["tau_moving"])])
                    else:
                        q = parallel(model, row, grid)
                        w.writerow([model, row, grid, repr(q["Re_tau"]), repr(q["Ub"]), repr(q["Uc"]),
                                    repr(q["Cf_err_pct"]), q["iters"], "", "", "", ""])
                    f.flush()
                    print(model, row, grid, q, flush=True)


if __name__ == "__main__":
    main()
