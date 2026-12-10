"""Result 77, step 2: blind predictions at high Reynolds number (written and committed BEFORE any comparison).

Models (all at their default constants; nothing in src/ is changed):
  principle  sigma.parallel / sigma.march with closure="principle"  (the scorecard's "principle")
  sa         Spalart-Allmaras: sa.solve (pipe), bl.march(closure="sa") (boundary layer)
  komega     Wilcox 2006: komega.solve(model="2006") (pipe, as the scorecard), sigma.march(closure="komega") (BL)

Cases (inputs only: the case definitions, never the measured friction or profiles):
  pipe  every Superpipe survey of data/superpipe_mckeon2004/friction.csv (McKeon et al. 2004), at its Re_tau
        (= the Karman number R+, set by the measured pressure drop) AND at its Re_D (bulk Reynolds number,
        set by the flow rate; Re_tau solved so that 2 U_b+ Re_tau = Re_D).
  BL    zero-pressure-gradient layer marched from the Schlatter & Orlu Re_theta 677 DNS profile (the scorecard
        inflow) to Re_theta 2.6e5; C_f(Re_theta) history and profiles at the HRTF Re_theta values
        (data/bl_hrtf_vallikivi2015/properties.csv, Vallikivi et al. 2015).
Two resolutions: pipe n 600 / 1200 wall-normal points; BL n 480, dx 0.02 W / n 960, dx 0.01 W.
Writes turbmom_r77_predict.json and prints the log.
"""
import csv
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, rans1d, sa, komega, bl, scorecard as SC   # noqa: E402
from turbmom.data import bulk_velocity                                     # noqa: E402

RES = {"r1": dict(n_pipe=600, n_bl=480, dx=0.02), "r2": dict(n_pipe=1200, n_bl=960, dx=0.01)}
YP_OUT = np.geomspace(1.0, 6e5, 241)          # model U+ stored on this y+ grid (interpolated later)
BL_END = 2.6e5


def pipe_cases():
    rows = list(csv.DictReader(open(ROOT / "data" / "superpipe_mckeon2004" / "friction.csv")))
    seen, out = set(), []
    for r in rows:
        if r["survey"] in seen:
            continue
        seen.add(r["survey"])
        out.append(dict(survey=int(r["survey"]), Re_D=float(r["Re_D"]), Re_tau=float(r["Re_tau"])))
    return out


def bl_targets():
    rows = list(csv.DictReader(open(ROOT / "data" / "bl_hrtf_vallikivi2015" / "properties.csv")))
    return sorted(float(r["Re_Theta"]) for r in rows)


# ------------------------------------------------------------------------------------------------ pipe
def pipe_solve(model, Re_tau, n):
    yp = rans1d.grid(Re_tau, n=n)
    if model == "principle":
        eta = yp / Re_tau
        s = SG.parallel(yp, 1 - eta, 1.0, "symmetry", Re_tau - yp, closure="principle")
        U, it = s["U"], int(s["iters"])
    elif model == "sa":
        s = sa.solve("pipe", Re_tau, yp=yp, iters=400000)
        U, it = s["U"], int(s["iters"])
    else:
        s = komega.solve("pipe", Re_tau, yp=yp, model="2006", iters=400000)
        U, it = s["U"], int(s["iters"])
    Ub = bulk_velocity("pipe", yp, U, Re_tau)
    return yp, U, float(Ub), it


def pipe_job(args):
    model, case, res = args
    n = RES[res]["n_pipe"]; t0 = time.time()
    yp, U, Ub, it = pipe_solve(model, case["Re_tau"], n)
    Uout = np.interp(YP_OUT, yp, U, right=np.nan)
    # matched Re_D: solve 2 Ub+ Re_tau = Re_D
    its = []

    def f(lr):
        _, _, ub, i2 = pipe_solve(model, np.exp(lr), n); its.append(i2)
        return np.log(2 * ub * np.exp(lr)) - np.log(case["Re_D"])
    lr = brentq(f, np.log(case["Re_tau"]) - 0.3, np.log(case["Re_tau"]) + 0.3, xtol=1e-9)
    _, _, UbD, _ = pipe_solve(model, np.exp(lr), n)
    return dict(kind="pipe", model=model, res=res, survey=case["survey"], Re_tau=case["Re_tau"], Re_D=case["Re_D"],
                Ub_plus=Ub, lam_at_Re_tau=8 / Ub**2, Re_D_model=2 * Ub * case["Re_tau"], iters=it,
                Re_tau_at_Re_D=float(np.exp(lr)), lam_at_Re_D=8 / UbD**2, iters_max_brent=int(max(its)),
                U_plus=[None if not np.isfinite(v) else float(v) for v in Uout], sec=time.time() - t0)


# ------------------------------------------------------------------------------------------------ BL
def bl_job(args):
    model, res = args
    t0 = time.time()
    n, dxf = RES[res]["n_bl"], RES[res]["dx"]
    B, y0, u00, s0, l0, nut00 = SC._zpg_inflow()
    y = np.concatenate([[0.0], np.geomspace(0.3, 6e6, n - 1)])
    u0 = np.interp(y, y0, u00, right=1.0)
    nut0 = np.interp(y, y0, nut00, right=0.0)
    targets = bl_targets()
    prof = {}
    if model == "sa":
        r = bl.march(u0, nut0, y, BL_END, closure="sa", dx_frac=dxf, record=targets)
        Rt, cf = np.asarray(r["Re_theta"]), np.asarray(r["cf"])
        for t, p in r["profiles"].items():
            ut = np.sqrt(p["cf"] / 2)
            prof[t] = (p["theta"], p["cf"], p["y"] * ut, p["u"] / ut)
        steps = len(Rt)
    else:
        # capture the state at the target Re_theta values: dx_fn sees u at the start of each step (= the
        # state at the end of the previous one); it reproduces march()'s default step dx_frac * W.
        want = list(targets); state = dict(flag=None, last=None)

        def dx_fn(yy, uu):
            if state["flag"] is not None:
                th, tw = state["flag"]
                ut = np.sqrt(tw)
                prof[want.pop(0)] = (th, 2 * tw, yy * ut, uu / ut)
                state["flag"] = None
            dd = np.abs(uu - 1.0)
            return dxf * 10.0 * float(np.trapezoid(dd, yy)) / max(float(dd.max()), 1e-300)

        def stop(rec):
            if rec is None:
                return False
            if want and rec["theta"] >= want[0] and state["flag"] is None:
                state["flag"] = (rec["theta"], rec["tw"])
            return rec["theta"] > BL_END and not want

        kw = dict(closure="komega") if model == "komega" else dict(closure="principle")
        h, _ = SG.march(y, u0, 1e15, "wall", 1.0, dx_fn=dx_fn, stop=stop, **kw)
        Rt = np.array([q["theta"] for q in h]); cf = np.array([2 * q["tw"] for q in h])
        steps = len(h)
    grid_rt = np.geomspace(700, BL_END, 400)
    profs = {}
    for t, (th, c, ypm, Up) in prof.items():
        profs[f"{t:.6g}"] = dict(theta=float(th), cf=float(c),
                                 U_plus=[None if not np.isfinite(v) else float(v)
                                         for v in np.interp(YP_OUT, ypm, Up, right=np.nan)])
    return dict(kind="bl", model=model, res=res, Re_theta=grid_rt.tolist(),
                cf=np.interp(grid_rt, Rt, cf).tolist(), Re_theta_max=float(Rt[-1]), steps=steps,
                profiles=profs, sec=time.time() - t0)


def main():
    t0 = time.time()
    cases = pipe_cases()
    jobs = [("bl", m, r) for m in ("principle", "komega", "sa") for r in RES]
    jobs += [("pipe", m, c, r) for m in ("principle", "sa", "komega") for c in cases for r in RES]
    with Pool(4) as P:
        bl_res = P.map_async(bl_job, [(j[1], j[2]) for j in jobs if j[0] == "bl"])
        pipe_res = P.map(pipe_job, [(j[1], j[2], j[3]) for j in jobs if j[0] == "pipe"], chunksize=1)
        bl_res = bl_res.get()
    out = dict(YP_OUT=YP_OUT.tolist(), pipe=pipe_res, bl=bl_res)
    (ROOT / "validation" / "turbmom_r77_predict.json").write_text(json.dumps(out))

    print("Result 77 predictions (blind; written before comparison). Models at default constants.")
    print("PIPE (Superpipe surveys, McKeon et al. 2004 case definitions): lambda = 8/Ub+^2")
    print(" model      survey   Re_D       Re_tau   | lam@Re_tau r1  r2     d%   | lam@Re_D r1  r2      d%  | iters")
    for m in ("principle", "sa", "komega"):
        for c in cases:
            a = {q["res"]: q for q in pipe_res if q["model"] == m and q["survey"] == c["survey"]}
            l1, l2 = a["r1"]["lam_at_Re_tau"], a["r2"]["lam_at_Re_tau"]
            d1, d2 = a["r1"]["lam_at_Re_D"], a["r2"]["lam_at_Re_D"]
            print(f" {m:10s} {c['survey']:3d}  {c['Re_D']:10.4e} {c['Re_tau']:9.4g} | {l1:.6f} {l2:.6f} {100*(l1/l2-1):+6.3f} |"
                  f" {d1:.6f} {d2:.6f} {100*(d1/d2-1):+6.3f} | {a['r1']['iters']} {a['r2']['iters']} (brent max {a['r2']['iters_max_brent']})")
    print("BOUNDARY LAYER (ZPG, march from Re_theta 677 DNS inflow): C_f at the HRTF Re_theta values")
    tg = bl_targets()
    for m in ("principle", "komega", "sa"):
        a = {q["res"]: q for q in bl_res if q["model"] == m}
        for t in tg:
            c1 = np.interp(t, a["r1"]["Re_theta"], a["r1"]["cf"]); c2 = np.interp(t, a["r2"]["Re_theta"], a["r2"]["cf"])
            print(f" {m:10s} Re_theta {t:9.4g}  Cf r1 {c1:.6f}  r2 {c2:.6f}  d% {100*(c1/c2-1):+6.3f}")
        print(f" {m:10s} reached Re_theta {a['r1']['Re_theta_max']:.4g} / {a['r2']['Re_theta_max']:.4g}, "
              f"steps {a['r1']['steps']} / {a['r2']['steps']}, profiles {len(a['r1']['profiles'])} / {len(a['r2']['profiles'])}")
    print(f"run time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
