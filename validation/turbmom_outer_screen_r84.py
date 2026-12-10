"""Result 84, step 1 (screen; written and committed in R84.md's plan BEFORE it was first run).

Outer-length candidates for the wall principle that KEEP an edge fall-off (Result 82: the cap's fall to zero at the
edge is load-bearing). d_om = U_e / max dU/dy over 0.2-1.0 delta99 (outer vorticity thickness, Result 82); Y = c delta99
the principle's edge (c = 1.118, unchanged in every candidate); eta = y/delta99; g_K = 1/(1 + 5.5 eta^6) (Klebanoff
1955 intermittency, as used in Cebeci-Smith); every form is 0 beyond Y. l = D min(kappa y tau^p, L_out):
  P    principle                      L_out = kappa y (1 - eta/c)                       (the edge cap)
  a    plateau x edge factor          L_out = min(kappa y, lam d_om) (1 - eta/c)
  b    cap with a plateau limiter     L_out = min(kappa y (1 - eta/c), lam d_om)
  c    plateau x Klebanoff            L_out = min(kappa y, lam d_om) g_K(eta)
  esc  Escudier (1966), literature    L_out = min(kappa y, 0.09 delta99)                 (no fall-off but the edge)
  cs   Cebeci-Smith outer, literature L_out = sqrt(0.0168 U_e delta* g_K / |dU/dy|)     (nu_t,out = alpha U_e delta* g_K)
The near-wall damping is Result 81's lagged Kays-Crawford form (Bp_adv 20.59, Cp_lag 4000) in every candidate and in P.
Code: sigma.march option const["outer84"] in {"a","b","c","esc","cs"}, const["lam84"] = lam.

PART 1, the ONE constant lam of a, b, c, fixed on ZPG Re_theta 2001 only: the smallest lam in [0.03, 0.30] for which
the marched ZPG C_f at Re_theta 2001 (sigma.march, principle closure, scorecard inflow at Re_theta 677, dx_frac 0.0025)
is at least 0.999 times the principle's at the same step (bisection, 11 halvings; C_f rises with lam). So the ZPG drag
the principle gets right is kept at the calibration point, and a limiter (b) is set at its onset. If 0.30 does not reach
it, lam = 0.30 and the candidate is flagged.
PART 2, a priori (data only; training set: ZPG Schlatter & Orlu Re_theta 1000, 3030, 4060 and Bobke x < 1500, five
layers; ZPG 2000 is the reference). Measured l_DNS = sqrt(-uv)/|dU/dy|, tau = dU+/dy+ - uv+ (Result 82 step 1 station
code is imported unchanged). Metrics, r = l_M/l_DNS:
  E_in   = mean |ln r| on y+ 10-100 (25 log points)                       near-wall
  E_out  = mean |ln r| on eta 0.2-0.8; E_edge on eta 0.8-1.0               outer band, edge band
  E_rel  = mean |ln r - ln r_ZPG2000| on eta 0.2-1.0 (33 points; the candidate's own ZPG 2000 profile as reference)
  B_rel  = signed mean of the same
PART 3, ZPG march stability screen: every candidate and P marched from Re_theta 677 to 4100 at dx_frac 0.005 and 0.0025.
A candidate passes if at every scorecard ZPG station (Re_theta 1007-4061): the two steps agree within 2% (relative C_f)
AND |err_cand - err_P| <= 1 point at each step.
SELECTION (committed): among a, b, c, esc, cs those passing PART 3 with train E_in <= P's + 0.01; the smallest train mean
E_rel wins. None eligible: no rule is committed (screened negative).
Run: python3 validation/turbmom_outer_screen_r84.py   (writes .log and .json alongside)
"""
from __future__ import annotations

import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
from turbmom import scorecard as SC                              # noqa: E402
from turbmom import sigma as SG                                  # noqa: E402
from turbmom.principle import CONST                              # noqa: E402
import turbmom_outer_length_apriori_r82 as R82                   # noqa: E402

K = dict(CONST)
LOG = []
NW = {"Bp_adv": 20.59, "Cp_lag": 4000.0}
CANDS = ("a", "b", "c", "esc", "cs")
FIT = ("a", "b", "c")
DXS = (0.005, 0.0025)
DXFIT = 0.0025
LAM = {}
ETA_O = np.linspace(0.2, 0.8, 25)
ETA_E = np.linspace(0.8, 1.0, 9)
ETA_F = np.linspace(0.2, 1.0, 33)
YQ = np.geomspace(10, 100, 25)


def out(s=""):
    print(s, flush=True); LOG.append(s)


def const(cn, lam=None):
    c = dict(NW)
    if cn != "P":
        c["outer84"] = cn
        if cn in FIT:
            c["lam84"] = lam if lam is not None else LAM[cn]
    return c


def zpg_march(args):
    cn, lam, dx, rt_end = args
    B, y, u0, s0, l0, nut0 = SC._zpg_inflow()
    h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=dx, closure="principle", const=const(cn, lam),
                    stop=lambda r: r is not None and r["theta"] > rt_end)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    st = [q for q in B[1:] if q.meta["Re_theta"] < 4100]
    return dict(Rt=[q.meta["Re_theta"] for q in st], cf=[float(np.interp(q.meta["Re_theta"], Rt, cf)) for q in st],
                cf_dns=[q.meta["cf"] for q in st], cf2001=float(np.interp(2001.0, Rt, cf)), steps=len(h))


def fit_lams(P):
    """bisection for a, b, c in parallel (one march per candidate per halving)"""
    cP = zpg_march(("P", None, DXFIT, 2050.0))["cf2001"]
    out(f"PART 1: principle C_f(Re_theta 2001) at dx {DXFIT}: {cP:.6e}; target >= {0.999 * cP:.6e}")
    lo = {cn: 0.03 for cn in FIT}; hi = {cn: 0.30 for cn in FIT}
    top = P.map(zpg_march, [(cn, 0.30, DXFIT, 2050.0) for cn in FIT])
    flag = {}
    for cn, r in zip(FIT, top):
        flag[cn] = r["cf2001"] < 0.999 * cP
        out(f"  {cn}: C_f at lam 0.30 = {r['cf2001']:.6e} ({100 * (r['cf2001'] / cP - 1):+.3f}% vs P)"
            + ("  FLAG: target not reached, lam = 0.30" if flag[cn] else ""))
    for it in range(11):
        mids = {cn: 0.5 * (lo[cn] + hi[cn]) for cn in FIT if not flag[cn]}
        rr = P.map(zpg_march, [(cn, mids[cn], DXFIT, 2050.0) for cn in mids])
        for (cn, m), r in zip(mids.items(), rr):
            if r["cf2001"] >= 0.999 * cP:
                hi[cn] = m
            else:
                lo[cn] = m
        out(f"  halving {it + 1}: " + ", ".join(f"{cn} [{lo[cn]:.5f}, {hi[cn]:.5f}]" for cn in mids))
    for cn in FIT:
        LAM[cn] = hi[cn]
        out(f"  lam_{cn} = {LAM[cn]:.5f}" + ("  (flagged)" if flag[cn] else ""))
    return cP, flag


def l_apriori(cn, s):
    yp, eta, S = s["yp"], s["eta"], s["S"]
    tau = np.maximum(s["tau"], 1e-12)
    A = K["A"] / (1 + 20.59 * max(s["ppeff"], 0.0))
    D = 1 - np.exp(-yp * np.sqrt(tau) / A)
    ky = K["kappa"] * yp
    edge = np.maximum(1 - eta / K["c"], 0.0)
    gk = 1.0 / (1.0 + 5.5 * eta**6)
    inside = eta < K["c"]
    if cn == "P":
        Lo = ky * edge
    elif cn == "a":
        Lo = np.minimum(ky, LAM["a"] * s["dw"]) * edge
    elif cn == "b":
        Lo = np.minimum(ky * edge, LAM["b"] * s["dw"])
    elif cn == "c":
        Lo = np.minimum(ky, LAM["c"] * s["dw"]) * gk
    elif cn == "esc":
        Lo = np.minimum(ky, 0.09 * s["Re"])
    elif cn == "cs":
        with np.errstate(divide="ignore"):
            Lo = np.sqrt(0.0168 * s["Ue"] * s["ds"] * gk / np.maximum(np.abs(S), 1e-300))
    Lo = np.where(inside, Lo, 0.0)
    return D * np.minimum(ky * tau ** K["p"], Lo)


def ratios(cn, s):
    with np.errstate(divide="ignore", invalid="ignore"):
        r = l_apriori(cn, s) / s["lD"]
    f = lambda e: np.interp(e, s["eta"], r)
    return f(ETA_O), f(ETA_E), f(ETA_F), np.interp(YQ, s["yp"], r)


def apriori():
    out()
    out("PART 2: a priori (training stations only: ZPG 1000/3030/4060, Bobke x < 1500; ZPG 2000 the reference)")
    S_ALL = []
    for s in R82.stations():
        if s["kind"] == "kitsios" or (s["kind"] == "bobke" and s["x"] >= 1500):
            continue                                   # held out: not computed here
        S_ALL.append(R82.prep(s))
    z2 = [s for s in S_ALL if s["tag"] == "ZPG 2000"][0]
    names = ("P",) + CANDS
    ref = {cn: np.log(ratios(cn, z2)[2]) for cn in names}
    res = {}
    for s in S_ALL:
        rec = dict(tag=s["tag"], kind=s["kind"], case=s.get("case", "zpg"), x=s["x"])
        for cn in names:
            ro, re_, rf, ri = ratios(cn, s)
            with np.errstate(divide="ignore", invalid="ignore"):
                lf = np.log(rf)
                rec[cn] = dict(E_in=float(np.mean(np.abs(np.log(ri)))), E_out=float(np.mean(np.abs(np.log(ro)))),
                               E_edge=float(np.mean(np.abs(np.log(np.maximum(re_, 1e-6))))),
                               E_rel=float(np.mean(np.abs(lf - ref[cn]))), B_rel=float(np.mean(lf - ref[cn])),
                               r_eta=[float(v) for v in rf[::8]])
        res[s["tag"]] = rec
    groups = dict(train=lambda r: r["tag"] != "ZPG 2000",
                  zpg=lambda r: r["kind"] == "zpg" and r["tag"] != "ZPG 2000",
                  **{c: (lambda r, c=c: r["case"] == c) for c in ("b1n", "b2n", "m13n", "m16n", "m18n")})
    summ = {}
    out("  means: E_in (y+ 10-100) | E_out (eta 0.2-0.8) | E_edge (0.8-1.0) | E_rel, B_rel (0.2-1.0, vs own ZPG 2000)")
    for cn in names:
        summ[cn] = {}
        for g, f in groups.items():
            rr = [r[cn] for r in res.values() if f(r)]
            summ[cn][g] = {k: float(np.nanmean([q[k] for q in rr])) for k in ("E_in", "E_out", "E_edge", "E_rel", "B_rel")}
        q = summ[cn]["train"]
        out(f"  {cn:<4s} train E_in {q['E_in']:.3f} E_out {q['E_out']:.3f} E_edge {q['E_edge']:.3f} "
            f"E_rel {q['E_rel']:.3f} B_rel {q['B_rel']:+.3f} | B_rel per layer "
            + " ".join(f"{g} {summ[cn][g]['B_rel']:+.3f}" for g in ("zpg", "b1n", "b2n", "m13n", "m16n", "m18n")))
    out("  l_M/l_DNS at eta 0.2/0.45/0.7/0.95, ZPG 2000 and m18n (last training station):")
    m18 = [k for k in res if k.startswith("m18n")][-1]
    for t in ("ZPG 2000", m18):
        out(f"    {t:<10s} " + " ".join(f"{cn} " + "/".join(f"{v:.2f}" for v in res[t][cn]["r_eta"]) for cn in names))
    return res, summ


def stability(P):
    out()
    out("PART 3: ZPG march stability, Re_theta 677 -> 4100, dx 0.005 / 0.0025; C_f error % vs DNS")
    names = ("P",) + CANDS
    jobs = [(cn, LAM.get(cn), dx, 4100.0) for cn in names for dx in DXS]
    rr = P.map(zpg_march, jobs)
    Z = {(j[0], j[2]): r for j, r in zip(jobs, rr)}
    ok = {}
    for cn in names:
        errs = {dx: [100 * (c / d - 1) for c, d in zip(Z[(cn, dx)]["cf"], Z[(cn, dx)]["cf_dns"])] for dx in DXS}
        pair = [abs(b / a - 1) * 100 for a, b in zip(Z[(cn, DXS[0])]["cf"], Z[(cn, DXS[1])]["cf"])]
        dP = [max(abs(errs[dx][i] - 100 * (Z[("P", dx)]["cf"][i] / Z[("P", dx)]["cf_dns"][i] - 1)) for dx in DXS)
              for i in range(len(pair))]
        ok[cn] = max(pair) <= 2.0 and max(dP) <= 1.0
        out(f"  {cn:<4s} " + " ".join(f"{rt:.0f}:{a:+.2f}/{b:+.2f}" for rt, a, b in
                                       zip(Z[(cn, DXS[0])]["Rt"], errs[DXS[0]], errs[DXS[1]]))
            + f" | max pair diff {max(pair):.2f}% max |d vs P| {max(dP):.2f} pt -> {'PASS' if ok[cn] else 'FAIL'}")
    return Z, ok


def main():
    t0 = time.time()
    out("Result 84 step 1: outer-length candidates with an edge fall-off (screen). Near-wall: R81 lagged KC damping.")
    with Pool(4) as P:
        cP, flag = fit_lams(P)
        out(f"  elapsed {time.time() - t0:.0f} s")
        res, summ = apriori()
        Z, ok = stability(P)
    out(f"  elapsed {time.time() - t0:.0f} s")
    out()
    Pin = summ["P"]["train"]["E_in"]
    elig = [cn for cn in CANDS if ok[cn] and summ[cn]["train"]["E_in"] <= Pin + 0.01]
    out(f"eligible (stable ZPG march AND train E_in <= P's {Pin:.4f} + 0.01): {elig}")
    best = min(elig, key=lambda cn: summ[cn]["train"]["E_rel"]) if elig else None
    rank = sorted(CANDS, key=lambda cn: summ[cn]["train"]["E_rel"])
    out("ranking by train E_rel: " + ", ".join(f"{cn} {summ[cn]['train']['E_rel']:.4f}"
                                              + ("" if cn in elig else " (ineligible)") for cn in rank)
        + f"; P {summ['P']['train']['E_rel']:.4f}")
    out(f"SELECTED: {best}" + (f" (lam {LAM[best]:.5f})" if best in LAM else ""))
    Path(__file__).with_suffix(".json").write_text(json.dumps(dict(
        lam=LAM, flag=flag, cfP2001=cP, summary=summ, stations=res, selected=best, stable=ok,
        zpg={f"{k[0]}_dx{k[1]}": v for k, v in Z.items()}), indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
