"""Result 75: turbulent-zone (conditional) L_nu/width across free-shear classes.

Rule (committed in R75.md, c60f8e9): k_t = k/gamma, nu_t,t = nu_t/gamma, L_t = nu_t/sqrt(gamma k); width y_I = the
gamma = 0.5 front; Lc = core median (|uv| >= 0.15 max) of L_t over y_I. One constant: the plane wake (MRE unforced
gamma). Pass: round jet and mixing layer within 15% of the plane wake. Profiles: R71's loaders (R64/R65/R66).
gamma: Gaussian interface pdf (Bisset et al. 2002; Westerweel et al. 2009) or W&F 1970 digitised (mixing layer).
Two resolutions: wake n 4001/2001; jets and mixing layer 800/400.

    python3 validation/turbmom_r75_intermittency.py   -> .log and .json alongside
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import curve_fit
from scipy.special import erf, erfc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r65_cmu_state as R65  # noqa: E402
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_round_wake_budget as R64  # noqa: E402

D = ROOT / "data" / "intermittency_free_shear"
LOG, OUT = [], {}
TOL = 0.15


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def interface_stats():
    with open(D / "interface_stats.csv") as f:
        return {r["case"]: (float(r["mean_yI_over_halfwidth"]), float(r["sigma_over_halfwidth"]))
                for r in csv.DictReader(f)}


def gamma_gauss(eta, mu, sig):
    return 0.5 * erfc((eta - mu) / (np.sqrt(2) * sig))


def wf1970():
    """W&F 1970 curves (Pope fig. 5.43); returns gamma(zeta) with zeta = (xi - xi_c)/delta_omega, and the fronts."""
    rows = list(csv.DictReader(open(D / "gamma_ml_wf1970.csv")))
    cur = lambda n: np.array(sorted((float(r["xi"]), float(r["value"])) for r in rows if r["curve"] == n))
    U, g = cur("U"), cur("gamma")
    f = lambda x, a, b: 0.5 * (1 + erf((x - a) / b))
    (xc, bw), _ = curve_fit(f, U[:, 0], U[:, 1], p0=(0.1, 1.0))
    dw = bw * np.sqrt(np.pi)                                     # erf profile: max slope 1/(b sqrt(pi))
    z = (g[:, 0] - xc) / dw
    ip = int(np.argmax(g[:, 1]))
    lo = float(np.interp(0.5, g[:ip + 1, 1], z[:ip + 1]))
    hi = float(np.interp(-0.5, -g[ip:, 1], z[ip:]))
    return dict(z=z, g=g[:, 1], xc=float(xc), dw=float(dw), lo=lo, hi=hi, gmax=float(g[:, 1].max()))


def core(nut, k, uv, gam):
    m = uv >= R64.MASK * uv.max()
    L0 = float(np.median((nut / np.sqrt(np.maximum(k, 1e-12)))[m]))
    Lt = float(np.median((nut / np.sqrt(np.maximum(gam * k, 1e-12)))[m]))
    gc = float(np.median(gam[m]))
    return L0, Lt, gc


def wakes_jets(nw, nj, IS):
    rows = {}
    eta = np.linspace(0, 4.0, nw)
    kpk = float(np.mean([0.5 * (r[1] + r[2] + r[3]) for r in
                         np.loadtxt(R64.D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat") if r[0] > 400]))
    f, df, uv, k = R64.plane_wake(0.085, eta, kpk, "A")
    nut = uv / np.maximum(-df, 1e-12)
    for case, tag in (("MRE unforced DNS", "plane wake (MRE unforced gamma) [primary]"),
                      ("MRE forced DNS", "plane wake (MRE forced gamma)")):
        mu, sg = IS[case]
        L0, Lt, gc = core(nut, k, uv, gamma_gauss(eta, mu, sg))
        rows[tag] = dict(L0=L0, Lt=Lt, gcore=gc, yI=mu, sigma=sg)
    e, U, dU, uv, k = R65.round_jet(nj)
    nut = uv / np.maximum(-dU, 1e-12)
    mu, sg = IS["Re 2000 water jet PIV/LIF"]
    L0, Lt, gc = core(nut, k, uv, gamma_gauss(e, mu, sg))
    rows["round jet"] = dict(L0=L0, Lt=Lt, gcore=gc, yI=mu, sigma=sg)
    e, U, dU, uv, k = R65.plane_jet(nj)
    nut = uv / np.maximum(-dU, 1e-12)
    m = uv >= R64.MASK * uv.max()
    rows["plane jet (no gamma source; not counted)"] = dict(L0=float(np.median((nut / np.sqrt(k))[m])), Lt=np.nan,
                                                            gcore=np.nan, yI=np.nan, sigma=np.nan)
    return rows


def mixing_layer(n, W):
    z, U, dU, uv, k, v2 = R66.mixing_layer(n)
    ad = np.abs(dU)
    nut = uv / np.maximum(ad, 1e-12)
    Uc = np.clip(U, 0, 1)
    i = np.argsort(Uc)
    zc = float(np.interp(0.5, Uc[i], z[i]))
    dw = 1.0 / ad.max()
    sgn = 1.0 if U[-1] > U[0] else -1.0                         # W&F high-speed side at +zeta
    zeta = sgn * (z - zc) / dw
    gam = np.clip(np.interp(zeta, W["z"], W["g"], left=W["g"][0], right=W["g"][-1]), 0.02, 1.0)
    L0, Lt, gc = core(nut, k, uv, gam)
    yI = 0.5 * (W["hi"] - W["lo"]) * dw
    return dict(L0=L0, Lt=Lt, gcore=gc, yI=yI, dw=dw, yI_over_half_dw=yI / (0.5 * dw), sgn=sgn,
                L0_over_half_dw=L0 / (0.5 * dw))


def run(nw, nj):
    IS = interface_stats()
    W = wf1970()
    rows = wakes_jets(nw, nj, IS)
    rows["mixing layer"] = mixing_layer(nj, W)
    for r in rows.values():
        r["Lc"] = r["Lt"] / r["yI"]                              # conditional, over the gamma = 0.5 front
        r["Lw"] = r["L0"] / r["yI"]                              # width change alone (unconditional L_nu)
    return rows, W


def main():
    emit("Result 75: turbulent-zone L_nu/width across free-shear classes (rule committed in R75.md, c60f8e9)")
    R = {res: run(nw, nj) for res, nw, nj in (("hi", 4001, 800), ("lo", 2001, 400))}
    rows, W = R["hi"]
    lo = R["lo"][0]
    worst = max(abs(rows[f][q] / lo[f][q] - 1) for f in rows for q in ("L0", "Lt", "Lc", "Lw")
                if np.isfinite(rows[f][q]))
    emit(f"\nW&F 1970 (Pope fig. 5.43): <U> erf fit centre xi {W['xc']:.3f}, delta_omega {W['dw']:.3f} xi units; "
         f"gamma = 0.5 at zeta = {W['lo']:+.3f}, {W['hi']:+.3f} delta_omega; gamma_max {W['gmax']:.3f}")
    ml = rows["mixing layer"]
    emit(f"mixing layer: turbulent-zone half-thickness y_I = {ml['yI_over_half_dw']:.3f} (delta_omega/2); "
         f"loader orientation sign {ml['sgn']:+.0f}; L_nu/(delta_omega/2) = {ml['L0_over_half_dw']:.4f} (R71: 0.130)")
    emit("\nflow                                          L_nu/half  y_I/half  gamma_core  L_nu/y_I   L_t/y_I   "
         "err vs pw (S_pred/S_meas-1)")
    pw = rows["plane wake (MRE unforced gamma) [primary]"]
    for fl, r in rows.items():
        half = r["L0"] if fl != "mixing layer" else r["L0_over_half_dw"]
        yh = r["yI"] if fl != "mixing layer" else r["yI_over_half_dw"]
        r["err"] = pw["Lc"] / r["Lc"] - 1 if np.isfinite(r["Lc"]) else np.nan
        r["err_Lw"] = pw["Lw"] / r["Lw"] - 1 if np.isfinite(r["Lw"]) else np.nan
        emit(f"{fl:45s} {half:9.4f} {yh:9.3f} {r['gcore']:11.3f} {r['Lw']:9.4f} {r['Lc']:9.4f} {r['err']:+9.1%}")
    counted = ("round jet", "mixing layer")
    allc = ("plane wake (MRE unforced gamma) [primary]",) + counted
    spread = lambda q, fl: max(rows[f][q] for f in fl) / min(rows[f][q] for f in fl)
    pas = all(abs(rows[f]["err"]) <= TOL for f in counted)
    emit(f"\nspread max/min over plane wake (unforced), round jet, mixing layer: conditional L_t/y_I "
         f"{spread('Lc', allc):.3f}; unconditional L_nu/y_I {spread('Lw', allc):.3f}; "
         f"L_nu/half-width (R71) {pw['L0'] and max(pw['L0'], rows['round jet']['L0'], ml['L0_over_half_dw']) / min(pw['L0'], rows['round jet']['L0'], ml['L0_over_half_dw']):.3f}")
    alt = ("plane wake (MRE forced gamma)",) + counted
    emit(f"with the forced-wake gamma instead: conditional spread {spread('Lc', alt):.3f}; errors "
         + ", ".join(f"{f} {rows['plane wake (MRE forced gamma)']['Lc'] / rows[f]['Lc'] - 1:+.1%}" for f in counted))
    emit(f"\nLaRue & Libby check: gamma = 0.5 at y/y_phi = "
         f"{np.interp(-0.5, -np.array([float(r['value']) for r in csv.DictReader(open(D / 'gamma_pw_larue_libby.csv')) if r['curve'] == 'gamma']), np.array([float(r['y_over_yphi']) for r in csv.DictReader(open(D / 'gamma_pw_larue_libby.csv')) if r['curve'] == 'gamma'])):.3f}"
         " (scalar half-width; velocity half-width is smaller, so >= this many velocity half-widths)")
    emit(f"\nresolution check (wake n 4001/2001; jets and mixing layer 800/400): worst relative change {worst:.2e} "
         f"(criterion 2%) -> {'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")
    emit(f"DECISIVE (round jet and mixing layer within 15% of the plane wake, conditional L_t/y_I): "
         f"{'PASS' if pas else 'FAIL'}")
    OUT.update(rows={k: {q: v for q, v in r.items()} for k, r in rows.items()},
               rows_lo={k: {q: v for q, v in r.items()} for k, r in lo.items()},
               wf={k: v for k, v in W.items() if k not in ("z", "g")}, worst=worst, decisive=bool(pas))
    p = Path(__file__).with_suffix("")
    p.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    p.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
