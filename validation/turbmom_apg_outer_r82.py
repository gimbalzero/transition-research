"""Result 82, decisive solve (rule committed in R82.md before this script was run).

Models (sigma.march, principle closure; tau_hat = momentum-balance flux / tau_w, the scorecard's sigma path):
  principle : the wall principle
  r81       : + Result 81's lagged Kays-Crawford damping (Bp_adv 20.59, Cp_lag 4000)
  r82       : r81 + Result 82's outer free-shear length, l = D min(kappa y tau^p, lam_dw d_w), d_w = U_e / max dU/dy
              over 0.2-1.0 delta99, lam_dw 0.0618 (fixed a priori on ZPG Re_theta 2000; replaces the edge cap)
(i)  APG rows x 1500-2300 (five Bobke layers), C_f error % against the LES, on dx 0.005 / 0.0025 (decisive).
(ii) Kitsios et al. (2017) beta 1 and beta 39, blind: march from the first stored station to the last with the DNS inflow
     profile and U_e(x) interpolated linearly between the three stations (U_e = U where -uv first falls below 1% of its
     maximum, as in step 1); wall-stress error % (= C_f error at the same U_e) at the 2nd and 3rd stations.
(iii) ZPG rows (Re_theta 1007-4061) at zpg_dx 0.02 / 0.01, and the parallel rows: r82 against the principle.
All three parts run in this one script (committed before solving), so no run is started after the decisive answer.
Run: python3 validation/turbmom_apg_outer_r82.py   (writes .log and .json alongside)
"""
from __future__ import annotations

import json
import re
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import bl                     # noqa: E402
from turbmom import scorecard as SC        # noqa: E402
from turbmom import sigma as SG            # noqa: E402

LOG = []
LAM = 0.0618
MODELS = {"principle": dict(closure="principle"),
          "r81": dict(closure="principle", const={"Bp_adv": 20.59, "Cp_lag": 4000.0}),
          "r82": dict(closure="principle", const={"Bp_adv": 20.59, "Cp_lag": 4000.0, "lam_dw": LAM})}
DXS = (0.005, 0.0025)
NU_K = 0.000285714


def out(s=""):
    print(s, flush=True); LOG.append(s)


def vals(r):
    return {k: (v[0] if isinstance(v, (tuple, list)) else v) for k, v in r["values"].items()}


def cfg(**kw):
    c = dict(SC.FULL, sim=(), mix=(), walljet=False, wake_march=False)
    c.update(kw)
    return c


def kitsios_case(cs):
    sts = []
    for fn in sorted((ROOT / "data" / "apg_kitsios2017").glob(f"kitsios2017_{cs}_x*.dat")):
        hdr = fn.read_text().splitlines()[0]
        ut = float(re.search(r"u_tau=([\d.eE+-]+)", hdr).group(1))
        X = float(re.search(r"x=([\d.eE+-]+)", hdr).group(1))
        a = np.loadtxt(fn)
        y, U, uv = a[:, 0], a[:, 1], a[:, 5]
        im = int(np.argmax(-uv)); jt = im + int(np.argmax(-uv[im:] < 0.01 * (-uv[im])))
        sts.append(dict(x=X, ut=ut, y=y, U=U, uv=uv, Ue=float(U[jt]), yt=float(y[jt])))
    return sorted(sts, key=lambda s: s["x"])


def kitsios_job(args):
    cs, name, dx = args
    sts = kitsios_case(cs)
    s0 = sts[0]
    xs = np.array([s["x"] for s in sts]); ues = np.array([s["Ue"] for s in sts])
    slope0 = (ues[1] - ues[0]) / (xs[1] - xs[0]); slope1 = (ues[2] - ues[1]) / (xs[2] - xs[1])

    def ue(xx):                       # xx in x/nu units from the first station; linear, extended with the end slopes
        X = s0["x"] + xx * NU_K
        if X <= xs[1]:
            return float(ues[0] + slope0 * (X - xs[0]))
        return float(ues[1] + slope1 * (X - xs[1]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = s0["y"] / NU_K
    ua = np.interp(ya, yd, np.minimum(s0["U"], s0["Ue"]), right=s0["Ue"])
    ua[ya >= s0["yt"] / NU_K] = s0["Ue"]
    ua[-1] = ue(0.0)
    m = MODELS[name]
    try:
        h, _ = SG.march(ya, ua, (xs[-1] - xs[0]) / NU_K + 1.0, "wall", ue, dx_frac=dx, **m)
        xm = xs[0] + np.array([r["x"] for r in h]) * NU_K
        tw = np.array([r["tw"] for r in h])
        err = [float(np.interp(s["x"], xm, tw) / s["ut"] ** 2 - 1) * 100 for s in sts[1:]]
        return (cs, name, dx, err, None)
    except Exception as e:                       # report honestly if the march cannot reach the station
        return (cs, name, dx, None, repr(e))


def main():
    t0 = time.time()
    res = {}
    # ---------------- (i) decisive: APG rows ----------------
    for dx in DXS:
        R = SC.score_many(MODELS, mode="full", processes=4, cfg=cfg(par=(), kkh=(), zpg=False, apg_dx=dx))
        for nm in MODELS:
            res[f"{nm}_dx{dx}"] = vals(R[nm])
        out(f"APG rows at dx {dx} done ({time.time() - t0:.0f} s)")
    keys = [k for k in res[f"principle_dx{DXS[0]}"] if k.startswith("apg:")]
    out()
    out("(i) C_f error % (LES +-5%). Per model: dx 0.005, dx 0.0025, pass (both within 5% and pair within 2%)")
    cnt = {nm: 0 for nm in MODELS}
    worse = []
    for k in keys:
        row = f"  {k:<16s}"
        for nm in MODELS:
            a, b = res[f"{nm}_dx{DXS[0]}"][k], res[f"{nm}_dx{DXS[1]}"][k]
            conv = abs((1 + b / 100) / (1 + a / 100) - 1) < 0.02
            ok = abs(a) <= 5 and abs(b) <= 5 and conv
            if not k.endswith(":600"):
                cnt[nm] += ok
            row += f" | {nm} {a:+7.2f} {b:+7.2f} {'Y' if ok else 'N'}"
        p, r = res[f"principle_dx{DXS[1]}"][k], res[f"r82_dx{DXS[1]}"][k]
        if not k.endswith(":600") and abs(r) - abs(p) > 2.0:
            worse.append(f"{k} ({p:+.2f} -> {r:+.2f})")
        out(row)
    out()
    out("x 1500-2300 rows passing (20): " + ", ".join(f"{nm} {cnt[nm]}/20" for nm in MODELS))
    out(f"rows where R82 |err| exceeds the principle's by > 2 points (dx 0.0025): {worse if worse else 'none'}")
    ok = cnt["r82"] >= 17 and not worse
    out(f"DECISIVE (i): {'PASS' if ok else 'FAIL'} (need >= 17/20 and no row worse than the principle by > 2 points)")
    out(f"elapsed {time.time() - t0:.0f} s")
    # ---------------- (ii) Kitsios, blind ----------------
    jobs = [(cs, nm, dx) for cs in ("beta1", "beta39") for nm in MODELS for dx in DXS]
    with Pool(4) as P:
        KR = P.map(kitsios_job, jobs)
    out()
    out("(ii) Kitsios et al. 2017, blind: wall-stress (= C_f at the same U_e) error % at the 2nd / 3rd stations")
    for cs, nm, dx, err, exc in KR:
        res[f"kitsios_{cs}_{nm}_dx{dx}"] = err if err is not None else exc
        out(f"  {cs:<7s} {nm:<10s} dx {dx}: " + ("/".join(f"{e:+.2f}" for e in err) if err is not None
                                                  else f"march failed: {exc}"))
    out(f"elapsed {time.time() - t0:.0f} s")
    # ---------------- (iii) ZPG and parallel rows ----------------
    zm = {k: MODELS[k] for k in ("principle", "r82")}
    for zdx in (0.02, 0.01):
        R = SC.score_many(zm, mode="full", processes=2, cfg=cfg(par=(), kkh=(), apg=(), zpg_dx=zdx))
        for nm in zm:
            res[f"zpg_{nm}_dx{zdx}"] = {k: v for k, v in vals(R[nm]).items() if k.startswith("zpg:")}
    R = SC.score_many(zm, mode="full", processes=4, cfg=cfg(kkh=(), apg=(), zpg=False))
    for nm in zm:
        res[f"par_{nm}"] = {k: v for k, v in vals(R[nm]).items() if k.startswith("par:")}
    out()
    out("(iii) ZPG C_f error %: principle / r82 at zpg_dx 0.02 | 0.01; difference r82 - principle (points)")
    dmax = 0.0
    for k in res["zpg_principle_dx0.02"]:
        a, b = res["zpg_principle_dx0.02"][k], res["zpg_r82_dx0.02"][k]
        c, d = res["zpg_principle_dx0.01"][k], res["zpg_r82_dx0.01"][k]
        dmax = max(dmax, abs(b - a), abs(d - c))
        out(f"  {k:<10s} {a:+6.2f} / {b:+6.2f} | {c:+6.2f} / {d:+6.2f}   diff {b - a:+.2f} | {d - c:+.2f}")
    pd = max(abs(res["par_r82"][k] - res["par_principle"][k]) for k in res["par_principle"])
    out(f"  max |ZPG difference| {dmax:.2f} points (criterion <= 0.1); parallel rows max |difference| {pd:.3g} points")
    out(f"(iii): {'PASS' if dmax <= 0.1 and pd <= 0.1 else 'FAIL'}")
    out(f"elapsed {time.time() - t0:.0f} s")
    Path(__file__).with_suffix(".json").write_text(json.dumps(res, indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
