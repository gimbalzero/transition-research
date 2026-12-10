"""Result 84, decisive solve (rule committed in R84.md before this script was run).

Models (sigma.march, principle closure; tau_hat = momentum-balance flux / tau_w, the scorecard's sigma path):
  principle : the wall principle
  r81       : + Result 81's lagged Kays-Crawford damping (Bp_adv 20.59, Cp_lag 4000)
  r84       : r81 + Result 84's selected outer form (const outer84 = SEL, lam84 = LAM; step 1 screen)
  r84b      : r81 + candidate (b) (cap limited by lam_b d_om), screened INELIGIBLE; APG and ZPG rows reported only
(i)   decisive: Bobke APG rows x 1500-2300 (five layers), C_f error % vs the LES, on dx 0.005 / 0.0025.
(ii)  ZPG rows (Re_theta 1007-4061) at dx 0.005 / 0.0025: r84 within 1 point of the principle; parallel rows
      bit-identical (r84 vs principle).
(iii) blind, reported: Kitsios et al. (2017) beta 1 and beta 39, march from the first stored station with the DNS
      profile (Result 82's set-up, imported unchanged), and an inflow-sensitivity variant (U_e := max U of the
      file instead of U where -uv first falls below 1% of its maximum); the HRTF high-Re ZPG layer (Result 77's march
      to Re_theta 2.6e5 at its two resolutions; criterion: |C_f error| <= 1% at every NSTAP station, as the principle).
All parts in this one script (committed before solving).
Run: python3 validation/turbmom_apg_outer_r84.py   (writes .log and .json alongside)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
from turbmom import bl                     # noqa: E402
from turbmom import scorecard as SC        # noqa: E402
from turbmom import sigma as SG            # noqa: E402

SEL = "a"
LAM = 0.23909       # step-1 screen: fixed on ZPG Re_theta 2001 (turbmom_outer_screen_r84.log)
LAM_B = 0.06889     # (b), screened ineligible (ZPG Re_theta 1007 -1.45 points); reported, not decisive
LOG = []
NW = {"Bp_adv": 20.59, "Cp_lag": 4000.0}
MODELS = {"principle": dict(closure="principle"),
          "r81": dict(closure="principle", const=dict(NW)),
          "r84": dict(closure="principle", const=dict(NW, outer84=SEL, lam84=LAM)),
          "r84b": dict(closure="principle", const=dict(NW, outer84="b", lam84=LAM_B))}
CORE = ("principle", "r81", "r84")
DXS = (0.005, 0.0025)
NU_K = 0.000285714
BL_END = 2.6e5


def out(s=""):
    print(s, flush=True); LOG.append(s)


def vals(r):
    return {k: (v[0] if isinstance(v, (tuple, list)) else v) for k, v in r["values"].items()}


def cfg(**kw):
    c = dict(SC.FULL, sim=(), mix=(), walljet=False, wake_march=False)
    c.update(kw)
    return c


def kitsios_case(cs, edge):
    sts = []
    for fn in sorted((ROOT / "data" / "apg_kitsios2017").glob(f"kitsios2017_{cs}_x*.dat")):
        hdr = fn.read_text().splitlines()[0]
        ut = float(re.search(r"u_tau=([\d.eE+-]+)", hdr).group(1))
        X = float(re.search(r"x=([\d.eE+-]+)", hdr).group(1))
        a = np.loadtxt(fn)
        y, U, uv = a[:, 0], a[:, 1], a[:, 5]
        im = int(np.argmax(-uv)); jt = im + int(np.argmax(-uv[im:] < 0.01 * (-uv[im])))
        if edge == "turb":
            Ue, yt = float(U[jt]), float(y[jt])
        else:                                   # sensitivity: U_e = max U of the file, reached where U first attains it
            Ue = float(np.max(U)); yt = float(y[int(np.argmax(U >= Ue))])
        sts.append(dict(x=X, ut=ut, y=y, U=U, uv=uv, Ue=Ue, yt=yt))
    return sorted(sts, key=lambda s: s["x"])


def kitsios_job(args):
    cs, name, dx, edge = args
    sts = kitsios_case(cs, edge)
    s0 = sts[0]
    xs = np.array([s["x"] for s in sts]); ues = np.array([s["Ue"] for s in sts])
    slope0 = (ues[1] - ues[0]) / (xs[1] - xs[0]); slope1 = (ues[2] - ues[1]) / (xs[2] - xs[1])

    def ue(xx):
        X = s0["x"] + xx * NU_K
        if X <= xs[1]:
            return float(ues[0] + slope0 * (X - xs[0]))
        return float(ues[1] + slope1 * (X - xs[1]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = s0["y"] / NU_K
    ua = np.interp(ya, yd, np.minimum(s0["U"], s0["Ue"]), right=s0["Ue"])
    ua[ya >= s0["yt"] / NU_K] = s0["Ue"]
    ua[-1] = ue(0.0)
    try:
        h, _ = SG.march(ya, ua, (xs[-1] - xs[0]) / NU_K + 1.0, "wall", ue, dx_frac=dx, **MODELS[name])
        xm = xs[0] + np.array([r["x"] for r in h]) * NU_K
        tw = np.array([r["tw"] for r in h])
        return (cs, name, dx, edge, [float(np.interp(s["x"], xm, tw) / s["ut"] ** 2 - 1) * 100 for s in sts[1:]], None)
    except Exception as e:
        return (cs, name, dx, edge, None, repr(e))


RES = {"r1": dict(n_bl=480, dx=0.02), "r2": dict(n_bl=960, dx=0.01)}     # Result 77's two resolutions


def hrtf_targets():
    rows = [r for r in csv.DictReader(open(ROOT / "data" / "bl_hrtf_vallikivi2015" / "properties.csv"))
            if r["probe"] == "NSTAP"]
    return [(float(r["Re_Theta"]), float(r["Cf"])) for r in rows]


def hrtf_job(args):
    name, res = args
    n, dxf = RES[res]["n_bl"], RES[res]["dx"]
    B, y0, u00, s0, l0, nut00 = SC._zpg_inflow()
    y = np.concatenate([[0.0], np.geomspace(0.3, 6e6, n - 1)])
    u0 = np.interp(y, y0, u00, right=1.0)
    h, _ = SG.march(y, u0, 1e15, "wall", 1.0, dx_frac=dxf,
                    stop=lambda r: r is not None and r["theta"] > BL_END, **MODELS[name])
    Rt = np.array([q["theta"] for q in h]); cf = np.array([2 * q["tw"] for q in h])
    return (name, res, [float(np.interp(t, Rt, cf) / c - 1) * 100 for t, c in hrtf_targets()], float(Rt[-1]))


def main():
    t0 = time.time()
    res = {"SEL": SEL, "LAM": LAM}
    out(f"Result 84 decisive solve: r84 = R81 near-wall + outer form {SEL!r}, lam {LAM}")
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
        p, r = res[f"principle_dx{DXS[1]}"][k], res[f"r84_dx{DXS[1]}"][k]
        if not k.endswith(":600") and abs(r) - abs(p) > 2.0:
            worse.append(f"{k} ({p:+.2f} -> {r:+.2f})")
        out(row)
    out()
    out("x 1500-2300 rows passing (20): " + ", ".join(f"{nm} {cnt[nm]}/20" for nm in MODELS))
    out(f"rows where r84 |err| exceeds the principle's by > 2 points (dx 0.0025): {worse if worse else 'none'}")
    ok_i = cnt["r84"] >= 17 and not worse
    out(f"DECISIVE (i): {'PASS' if ok_i else 'FAIL'} (need >= 17/20 and no row worse than the principle by > 2 points)")
    out(f"elapsed {time.time() - t0:.0f} s")
    # ---------------- (ii) ZPG and parallel rows ----------------
    zm = {k: MODELS[k] for k in ("principle", "r84", "r84b")}
    for zdx in DXS:
        R = SC.score_many(zm, mode="full", processes=2, cfg=cfg(par=(), kkh=(), apg=(), zpg_dx=zdx))
        for nm in zm:
            res[f"zpg_{nm}_dx{zdx}"] = {k: v for k, v in vals(R[nm]).items() if k.startswith("zpg:")}
    R = SC.score_many(zm, mode="full", processes=4, cfg=cfg(apg=(), zpg=False))
    for nm in zm:
        res[f"par_{nm}"] = {k: v for k, v in vals(R[nm]).items() if k.startswith(("par:", "kkh:"))}
    out()
    out("(ii) ZPG C_f error %: principle / r84 at dx 0.005 | 0.0025; difference r84 - principle (points)")
    dmax = 0.0; pmax = 0.0
    for k in res[f"zpg_principle_dx{DXS[0]}"]:
        a, b = res[f"zpg_principle_dx{DXS[0]}"][k], res[f"zpg_r84_dx{DXS[0]}"][k]
        c, d = res[f"zpg_principle_dx{DXS[1]}"][k], res[f"zpg_r84_dx{DXS[1]}"][k]
        dmax = max(dmax, abs(b - a), abs(d - c)); pmax = max(pmax, abs((1 + d / 100) / (1 + b / 100) - 1) * 100)
        e, f = res[f"zpg_r84b_dx{DXS[0]}"][k], res[f"zpg_r84b_dx{DXS[1]}"][k]
        out(f"  {k:<10s} {a:+6.2f} / {b:+6.2f} | {c:+6.2f} / {d:+6.2f}   diff {b - a:+.2f} | {d - c:+.2f}"
            f"   (r84b {e:+6.2f} | {f:+6.2f})")
    pd = max(abs(res[f"par_{m}"][k] - res["par_principle"][k]) for k in res["par_principle"] for m in ("r84", "r84b"))
    out(f"  max |ZPG difference| {dmax:.2f} points (criterion <= 1); r84 step pair max {pmax:.2f}%; "
        f"parallel + KKH rows max |difference| {pd:.3g} points (criterion: 0, bit-identical)")
    out(f"(ii): {'PASS' if dmax <= 1.0 and pmax <= 2.0 and pd == 0 else 'FAIL'}")
    out(f"elapsed {time.time() - t0:.0f} s")
    # ---------------- (iii) blind: Kitsios and HRTF ----------------
    jobs = [(cs, nm, dx, "turb") for cs in ("beta1", "beta39") for nm in CORE for dx in DXS]
    jobs += [(cs, nm, DXS[1], "maxU") for cs in ("beta1", "beta39") for nm in CORE]
    with Pool(4) as P:
        KR = P.map(kitsios_job, jobs)
        HR = P.map(hrtf_job, [(nm, r) for nm in ("principle", "r84") for r in RES])
    out()
    out("(iii-a) Kitsios et al. 2017, blind: wall-stress error % at the 2nd / 3rd stations (edge 'turb' = Result 82's "
        "inflow; 'maxU' = sensitivity variant)")
    for cs, nm, dx, edge, err, exc in KR:
        res[f"kitsios_{cs}_{nm}_dx{dx}_{edge}"] = err if err is not None else exc
        out(f"  {cs:<7s} {nm:<10s} dx {dx} {edge:<5s}: " + ("/".join(f"{e:+.2f}" for e in err) if err is not None
                                                           else f"march failed: {exc}"))
    out()
    out("(iii-b) HRTF (Vallikivi et al. 2015) NSTAP C_f error % at the measured Re_theta, r1 / r2 (Result 77 resolutions)")
    H = {(nm, r): (e, rt) for nm, r, e, rt in HR}
    tg = hrtf_targets()
    hmax = 0.0; hdiff = 0.0
    for i, (t, c) in enumerate(tg):
        line = f"  Re_theta {t:9.0f} Cf {c:.6f}"
        for nm in ("principle", "r84"):
            a, b = H[(nm, "r1")][0][i], H[(nm, "r2")][0][i]
            line += f" | {nm} {a:+.2f} / {b:+.2f}"
            if nm == "r84":
                hmax = max(hmax, abs(a), abs(b))
                hdiff = max(hdiff, abs(a - H[("principle", "r1")][0][i]), abs(b - H[("principle", "r2")][0][i]))
        out(line)
    res["hrtf"] = {f"{nm}_{r}": v[0] for (nm, r), v in H.items()}
    out(f"  r84 max |C_f error| {hmax:.2f}% (criterion <= 1%); max |r84 - principle| {hdiff:.2f} points; "
        f"Re_theta reached " + ", ".join(f"{nm} {r} {v[1]:.3g}" for (nm, r), v in H.items()))
    out(f"(iii-b) HRTF: {'PASS' if hmax <= 1.0 else 'FAIL'}")
    out(f"elapsed {time.time() - t0:.0f} s")
    Path(__file__).with_suffix(".json").write_text(json.dumps(res, indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
