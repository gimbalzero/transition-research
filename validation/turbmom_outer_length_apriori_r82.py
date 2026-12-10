"""Result 82, step 1 (a priori, data only): the OUTER-layer length of the wall principle in adverse pressure gradients.

Candidates are fixed here BEFORE this script was first run (committed with R82.md's step-1 plan).
Measured: l_DNS = sqrt(-uv)/|dU/dy| (wall units), total stress tau = dU+/dy+ - uv+ (Result 73 step 1).
eta = y/delta99. Principle (P): l = kappa y D min(tau^p, 1 - eta/c), D = 1 - exp(-y+ sqrt(tau)/A_eff).
Near-wall damping held at Result 81's choice (Kays-Crawford with the Kays-Moffat lag, F5) in every candidate.
  P   principle                              l = kappa y D min(tau^p, 1 - eta/c)
  a   cap alone (no tau^p in the BL)          l = kappa y D (1 - eta/c)
  b   wall-side stress capped at 1            l = kappa y D min(min(tau,1)^p, 1 - eta/c)   (== P: the cap is <= 1)
  c   free-shear width: vorticity thickness   l = D min(kappa y tau^p, lam_c d_w), d_w = U_e / max dU/dy over
                                              0.2 delta <= y <= delta (mean-shear thickness of the outer layer)
  d   Clauser / Zagarola-Smits outer          nu_t,out = alpha U_e delta* (= alpha U_ZS delta, U_ZS = U_e delta*/delta),
                                              l = D min(kappa y tau^p, sqrt(alpha U_e delta* / |dU/dy|))
  e   Escudier (1966) outer limit             l = D min(kappa y tau^p, lam_e delta99)
c, d, e replace the cap (the edge truncation l = 0 beyond the edge Y = c delta99 is kept; it lies outside the band).
Their ONE constant is fixed on ZPG Re_theta 2000 only (the principle's own designated case for c): the median of
l_M/l_DNS over the outer band equals the principle's median there (so the ZPG outer level, and with it the ZPG drag the
principle gets right, is kept). Literature values (alpha 0.0168 Cebeci-Smith, lam_e 0.09 Escudier) are printed alongside.
delta* = int_0^delta99 (1 - U/U_e) dy.  Kitsios edge: the file's delta99 (U = 0.99 max U) lies in an irrotational outer
shear (beta 39: U still rises 6% beyond the turbulence), so for Kitsios U_e := U where -uv first falls below 1% of its
maximum (outward), delta99 := first y with U >= 0.99 U_e.  ZPG and Bobke use their files' delta99 and U(delta99).
Metrics per station:
  E_out = mean |ln(l_M/l_DNS)| on eta 0.2-0.8 (25 points);  B_out = mean ln(l_M/l_DNS) (signed, + = model too long)
  E_rel = mean |ln r(eta) - ln r_ZPG2000(eta)| (same candidate): does the candidate carry ZPG's outer length to APG?
  E_in  = mean |ln r| on y+ 10-100 (25 log points), damping F5 (Bobke), local KC p+ (Kitsios), none (ZPG).
SELECTION (committed): among a, c, d, e the smallest mean E_rel over the training set (Bobke stations x < 1500, all five
layers, and ZPG Re_theta 1000, 3030, 4060), provided its training E_in is within 0.01 of P's. Stations x >= 1500 and
Kitsios are reported, held out of the choice.
Run: python3 validation/turbmom_outer_length_apriori_r82.py   (writes .log and .json alongside; seconds)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import _numeric_rows             # noqa: E402
from turbmom.principle import CONST                  # noqa: E402

K = dict(CONST)
LOG = []
CANDS = ("P", "a", "b", "c", "d", "e")
NAMES = dict(P="principle cap", a="cap alone", b="min(tau,1)^p", c="lam_c x vorticity thickness",
             d="Clauser alpha U_e delta*", e="Escudier lam_e delta99")
ETA = np.linspace(0.2, 0.8, 25)
YQ = np.geomspace(10, 100, 25)
CONSTS = {}


def out(s=""):
    print(s, flush=True); LOG.append(s)


def stations(stride=1):
    """yield dict(tag, kind, x, yp, U(+), S(+), uv(+), Re (delta99+), Ue(+), pp, ppeff)"""
    for r in ("1000", "2000", "3030", "4060"):
        a = _numeric_rows(ROOT / "data" / "bl_dns" / f"vel_{r}_dns.prof")
        m = a[:, 1] > 0
        a = a[m][::stride]
        yd, yp, U, uv, S = a[:, 0], a[:, 1], a[:, 2], a[:, 6], a[:, 12]
        Re = float(yp[1] / yd[1])
        yield dict(tag=f"ZPG {r}", kind="zpg", x=float(r), yp=yp, U=U, S=S, uv=uv, Re=Re,
                   Ue=float(np.interp(Re, yp, U)), pp=0.0, ppeff=0.0)
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
        x = d["x"].astype(float); nu = float(d["nu"][0]); ut = d["ut"].astype(float); Ue = d["Ue"].astype(float)
        pp_all = -nu * Ue * np.gradient(Ue, x) / ut**3
        i0 = int(np.argmin(np.abs(x - 347.0)))
        pe = np.full_like(x, np.nan); pe[i0] = pp_all[i0]
        for i in range(i0 + 1, len(x)):
            dxp = (x[i] - x[i - 1]) * 0.5 * (ut[i] + ut[i - 1]) / nu
            pe[i] = pe[i - 1] + (1 - np.exp(-dxp / 4000.0)) * (pp_all[i] - pe[i - 1])
        for j, i in enumerate(d["idx"]):
            X = x[i]
            if X < 690 or X > 2310:
                continue
            y = d["y"][j].astype(float)[::stride]
            yp = y * ut[i] / nu; U = d["U"][j].astype(float)[::stride] / ut[i]
            uv = d["uv"][j].astype(float)[::stride] / ut[i]**2
            Re = d["delta99"][i] * ut[i] / nu
            yield dict(tag=f"{case} {X:.0f}", kind="bobke", case=case, x=float(X), beta=float(d["beta"][i]),
                       yp=yp, U=U, S=np.gradient(U, yp), uv=uv, Re=Re, Ue=float(np.interp(Re, yp, U)),
                       pp=float(pp_all[i]), ppeff=float(pe[i]))
    st = {}
    for ln in (ROOT / "data" / "apg_kitsios2017" / "stations.dat").read_text().splitlines():
        if ln.startswith("#"):
            continue
        f = ln.split()
        st[(f[0], round(float(f[1]), 1))] = dict(beta=float(f[7]), ds=float(f[4]))
    nu = 0.000285714
    for fn in sorted((ROOT / "data" / "apg_kitsios2017").glob("kitsios2017_*.dat")):
        hdr = fn.read_text().splitlines()[0]
        ut = float(re.search(r"u_tau=([\d.eE+-]+)", hdr).group(1))
        X = float(re.search(r"x=([\d.eE+-]+)", hdr).group(1))
        cs = "beta1" if "beta1_" in fn.name else "beta39"
        a = np.loadtxt(fn)[1:][::stride]
        y, U, uv = a[:, 0], a[:, 1], a[:, 5]
        im = int(np.argmax(-uv)); jt = im + int(np.argmax(-uv[im:] < 0.01 * (-uv[im])))
        Ue = U[jt]; d99 = float(y[int(np.argmax(U >= 0.99 * Ue))])
        yp = y * ut / nu; Up = U / ut
        meta = st[(cs, round(X, 1))]
        dsp = meta["ds"] * ut / nu
        yield dict(tag=f"Kitsios {cs} x{X:.1f}", kind="kitsios", case=cs, x=X, beta=meta["beta"], yp=yp, U=Up,
                   S=np.gradient(Up, yp), uv=uv / ut**2, Re=d99 * ut / nu, Ue=Ue / ut,
                   pp=meta["beta"] / dsp, ppeff=meta["beta"] / dsp)


def prep(s):
    yp, U, S, uv, Re, Ue = s["yp"], s["U"], s["S"], s["uv"], s["Re"], s["Ue"]
    tau = S - uv
    eta = yp / Re
    w = (eta >= 0.2) & (eta <= 1.0)
    s["dw"] = Ue / float(np.max(S[w]))                                   # vorticity thickness (+)
    m = yp <= Re
    s["ds"] = float(np.trapezoid(1 - U[m] / Ue, yp[m]))                   # delta* (+)
    s["tau"] = tau; s["eta"] = eta
    with np.errstate(divide="ignore", invalid="ignore"):
        s["lD"] = np.sqrt(np.maximum(-uv, 0.0)) / np.abs(S)
    return s


def l_cand(cn, s, cst=None):
    yp, tau, eta, S = s["yp"], np.maximum(s["tau"], 1e-12), s["eta"], s["S"]
    A = K["A"] / (1 + 20.59 * max(s["ppeff"], 0.0))
    D = 1 - np.exp(-yp * np.sqrt(tau) / A)
    cap = np.maximum(1 - eta / K["c"], 0.0)
    inner = K["kappa"] * yp * tau ** K["p"]
    if cn == "P":
        return D * K["kappa"] * yp * np.minimum(tau ** K["p"], cap)
    if cn == "a":
        return D * K["kappa"] * yp * cap
    if cn == "b":
        return D * K["kappa"] * yp * np.minimum(np.minimum(tau, 1.0) ** K["p"], cap)
    c = CONSTS[cn] if cst is None else cst
    if cn == "c":
        lo = c * s["dw"]
    elif cn == "d":
        with np.errstate(divide="ignore"):
            lo = np.sqrt(c * s["Ue"] * s["ds"] / np.abs(S))
    elif cn == "e":
        lo = c * s["Re"]
    return D * np.minimum(inner, lo)


def ratios(cn, s, cst=None):
    r = l_cand(cn, s, cst) / s["lD"]
    ro = np.interp(ETA, s["eta"], r)
    ri = np.interp(YQ, s["yp"], r)
    return ro, ri


def main():
    S_ALL = [prep(s) for s in stations()]
    z2 = [s for s in S_ALL if s["tag"] == "ZPG 2000"][0]
    medP = float(np.median(ratios("P", z2)[0]))
    out("Result 82 step 1: a-priori outer-layer length (eta 0.2-0.8) on ZPG (Schlatter & Orlu), Bobke et al. 2017 APG,")
    out("Kitsios et al. 2017 beta 1 / 39. Near-wall damping: Result 81's lagged Kays-Crawford (F5) in every candidate.")
    out(f"ZPG Re_theta 2000: principle's median l_M/l_DNS over eta 0.2-0.8 = {medP:.4f} (the level c, d, e are fixed to)")
    for cn, lo, hi, lit in (("c", 0.01, 0.5, None), ("d", 1e-4, 0.2, 0.0168), ("e", 0.01, 0.5, 0.09)):
        CONSTS[cn] = brentq(lambda v: float(np.median(ratios(cn, z2, v)[0])) - medP, lo, hi, xtol=1e-10)
        out(f"  constant of {cn} ({NAMES[cn]}): {CONSTS[cn]:.5f}" + (f"  (literature {lit})" if lit else ""))
    refZ = {cn: np.log(ratios(cn, z2)[0]) for cn in CANDS}
    res = {}
    out()
    out("per station: d_w/delta, delta*/delta, tau_max, y(tau_max)/delta | per candidate: E_out B_out E_rel E_in")
    for s in S_ALL:
        im = int(np.argmax(np.where(s["eta"] < 1, s["tau"], -1)))
        rec = dict(tag=s["tag"], kind=s["kind"], case=s.get("case", "zpg"), x=s["x"], beta=s.get("beta", 0.0),
                   dw=s["dw"] / s["Re"], ds=s["ds"] / s["Re"], taumax=float(s["tau"][im]), ym=float(s["eta"][im]),
                   train=bool((s["kind"] == "bobke" and s["x"] < 1500) or (s["kind"] == "zpg" and s["tag"] != "ZPG 2000")))
        line = (f"{s['tag']:<22s} dw {rec['dw']:.3f} ds {rec['ds']:.3f} tmax {rec['taumax']:5.2f} ym {rec['ym']:.2f} "
                f"lD/d(0.5) {np.interp(0.5, s['eta'], s['lD']) / s['Re']:.4f} |")
        for cn in CANDS:
            ro, ri = ratios(cn, s)
            lr = np.log(ro)
            rec[cn] = dict(E_out=float(np.mean(np.abs(lr))), B_out=float(np.mean(lr)),
                           E_rel=float(np.mean(np.abs(lr - refZ[cn]))), B_rel=float(np.mean(lr - refZ[cn])),
                           E_in=float(np.mean(np.abs(np.log(ri)))),
                           r_eta=[float(v) for v in ro[::4]])
            line += f" {cn} {rec[cn]['E_out']:.3f} {rec[cn]['B_out']:+.3f} {rec[cn]['E_rel']:.3f} {rec[cn]['E_in']:.3f}"
        out(line)
        res[s["tag"]] = rec
    out()
    out("SUMMARY (means).  train = Bobke x < 1500 (5 layers) + ZPG 1000/3030/4060; held = Bobke x >= 1500; Kitsios blind")
    groups = dict(train=lambda r: r["train"], held=lambda r: r["kind"] == "bobke" and r["x"] >= 1500,
                  m18n_train=lambda r: r["case"] == "m18n" and r["x"] < 1500,
                  m18n_held=lambda r: r["case"] == "m18n" and r["x"] >= 1500,
                  zpg=lambda r: r["kind"] == "zpg",
                  kits_b1=lambda r: r["case"] == "beta1", kits_b39=lambda r: r["case"] == "beta39")
    summ = {}
    for cn in CANDS:
        summ[cn] = {}
        line = f"  {cn} {NAMES[cn]:<28s}"
        for g, f in groups.items():
            rr = [r[cn] for r in res.values() if f(r)]
            summ[cn][g] = {k: float(np.mean([q[k] for q in rr])) for k in ("E_out", "B_out", "E_rel", "B_rel", "E_in")}
            q = summ[cn][g]
            line += f" | {g} Eo {q['E_out']:.3f} Bo {q['B_out']:+.3f} Er {q['E_rel']:.3f} Br {q['B_rel']:+.3f} Ei {q['E_in']:.3f}"
        out(line)
    out()
    Pin = summ["P"]["train"]["E_in"]
    ok = [cn for cn in ("a", "c", "d", "e") if summ[cn]["train"]["E_in"] <= Pin + 0.01]
    best = min(ok, key=lambda cn: summ[cn]["train"]["E_rel"])
    out(f"E_in guard (train E_in <= P's {Pin:.4f} + 0.01): eligible {ok}")
    out(f"SELECTED (smallest train E_rel): {best} {NAMES[best]} (E_rel {summ[best]['train']['E_rel']:.4f}; "
        f"P {summ['P']['train']['E_rel']:.4f}); constant {CONSTS.get(best, 'none')}")
    out()
    out("signed outer ratio l_M/l_DNS at eta 0.2/0.4/0.6/0.8, selected stations:")
    for t in ("ZPG 2000", "b1n 1200", "m16n 1200", "m18n 1200", "m18n 1504", "Kitsios beta1 x280.0", "Kitsios beta39 x329.8"):
        tt = [k for k in res if k.startswith(t)]
        if tt:
            r = res[tt[0]]
            out(f"  {tt[0]:<24s} " + " ".join(f"{cn} " + "/".join(f"{v:.2f}" for v in r[cn]['r_eta']) for cn in CANDS))
    Path(__file__).with_suffix(".json").write_text(json.dumps(dict(consts=CONSTS, medP=medP, summary=summ, stations=res,
                                                                   selected=best), indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
