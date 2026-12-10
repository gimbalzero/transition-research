"""Result 80: what sets the wall principle's length factor? Data-first a-priori screen (rule committed in R80.md, d21f9ca).

Measured factor f = l_DNS / (kappa y D), l_DNS+ = sqrt(|uv+|)/|S+|, D = 1 - exp(-y+ sqrt(|tau|)/A), tau = measured total
stress / tau_w. Candidates give r = l_model / l_DNS at each point of y+ >= 30, y <= 0.5 delta.
  A   F = min(tau^p (r/R)^q, cap)                  (principle)
  B   F = min((1 - y/delta_b)^p (r/R)^q, cap)      (geometric, half domain; external flows: cap only)
  C1  tau -> max |tau| over [0, y]
  C2  tau -> layer mean (1/y) int_0^y |tau|, exponent p_C fitted on channel Re_tau 2000
  D1  nu_t+ = C v'^2+ y+                        (C on channel 2000)
  D2  nu_t+ = C v'+ y+                          (C on channel 2000)
  E   F = min(1, lambda delta_E/(kappa y))        (Escudier; lambda on channel 2000)
Pass: |median(r) - 1| <= 0.10 in every case; stride 1 vs 2 (wall jet: fit window 0.15 vs 0.10) within 0.02.

    .venv/bin/python validation/turbmom_r80_factor_screen.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
sys.path.insert(0, str(ROOT / "validation"))
sys.path.insert(0, str(ROOT / "src"))
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_r76_walljet_bridge as R76  # noqa: E402
from turbmom.data import _numeric_rows  # noqa: E402
from turbmom.principle import CONST  # noqa: E402

KAP, A_D, P, C_EDGE = CONST["kappa"], CONST["A"], CONST["p"], CONST["c"]
Q = 0.352
TOL, CONV = 0.10, 0.02
CANDS = ["A", "B", "C1", "C2", "D1", "D2", "E"]
LOG = []


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def case(name, cls, yp, S, uv, v2, tau, delta, delta_b=None, delta_E=None, edge=None, pipe=False, v2_ok=True):
    """All arrays in wall units of the analysed wall; delta, delta_b, delta_E, edge (= delta99) in y+ units."""
    o = np.argsort(yp)
    yp, S, uv, v2, tau = (np.asarray(a, float)[o] for a in (yp, S, uv, v2, tau))
    m = yp > 0
    yp, S, uv, v2, tau = yp[m], S[m], uv[m], v2[m], tau[m]
    return dict(name=name, cls=cls, yp=yp, S=S, uv=np.abs(uv), v2=v2, tau=tau, delta=delta, delta_b=delta_b,
                delta_E=delta_E if delta_E is not None else delta_b, edge=edge, pipe=pipe, v2_ok=v2_ok)


# ------------------------------------------------------------------------------------------------ loaders
def channels(st):
    out = []
    for fn in ("hoyas_jimenez_Re180.prof", "hoyas_jimenez_Re550.prof", "hoyas_jimenez_Re950.prof",
               "hoyas_jimenez_Re2000.prof", "lozano_jimenez_Re4200.prof"):
        yh, yp, dU, uv, k, v2, eps = R66.channel(fn, st)
        Re = yp[-1] / yh[-1]
        out.append(case(f"channel {Re:.0f}", "channel", yp, dU, uv, v2, dU + uv, Re, delta_b=Re))
    return out


def pipes(st):
    out = []
    for r in (500, 1140, 2000, 3000, 6000, 12000):
        fn = D / "pipe_dns" / f"Pipe_profiles_Retau{r}.dat"
        Re = float(re.search(r"Friction Reynolds number\s*=\s*([\d.Ee+-]+)", fn.read_text(errors="replace")).group(1))
        a = _numeric_rows(fn)[::st]
        yp, U, ur2, uv = a[:, 0], a[:, 1], a[:, 4], np.abs(a[:, 6])
        S = np.gradient(U, yp)
        out.append(case(f"pipe {Re:.0f}", "pipe", yp, S, uv, ur2, S + uv, Re, delta_b=Re, pipe=True))
    return out


def open_channels(st):
    out = []
    for r in (550, 1000, 2000, 6000):
        a = _numeric_rows(D / "open_channel_dns" / f"oc_Retau{r}_profiles.dat")[::st]
        line = [l for l in (D / "open_channel_dns" / f"oc_Retau{r}_flowprop.dat").read_text().splitlines()
                if l.strip() and not l.lstrip().startswith("#")][0]
        Re = float(line.split()[1])
        yp, U, vv, uv = a[:, 0], a[:, 1], a[:, 3], np.abs(a[:, 5])
        S = np.gradient(U, yp)
        out.append(case(f"open ch. {Re:.0f}", "open channel", yp, S, uv, vv, S + uv, Re, delta_b=Re))
    return out


def couettes(st):
    out = []
    for fn in ("coue507.dat", "coue986.dat", "Cou1000.16pi.avg.txt", "Cou2000.16pi.avg.txt"):
        a = _numeric_rows(D / "couette_dns" / fn)[::st]
        yh, yp, U, vp, uv = a[:, 0], a[:, 1], a[:, 2], a[:, 4], -a[:, 6]
        S = a[:, 7] if a.shape[1] >= 8 else np.gradient(U, yp)
        m = (yh > 0) & (yh <= 1.0)
        Re = float(yp[m][-1] / yh[m][-1])
        src = "HO" if fn.startswith("Cou") else "PBO"
        out.append(case(f"Couette {Re:.0f} {src}", "Couette", yp[m], S[m], uv[m], vp[m] ** 2, (S + uv)[m], Re,
                        delta_b=Re))
    return out


def cpqs(st):
    out = []
    for nm in ("C3000a", "C6000a", "C12000a"):
        fn = D / "couette_poiseuille_cpqs" / f"cpqs_{nm}.dat"
        hdr = fn.read_text().splitlines()[2]
        ut = float(re.search(r"u_tau,FPG/Uw = ([\d.]+)", hdr).group(1))
        Re = float(re.search(r"Re_tau,FPG = u_tau h/nu = ([\d.]+)", hdr).group(1))
        ReU = Re / ut
        a = _numeric_rows(fn)[::st]
        y = a[:, 0] + 1.0                       # from the FPG wall, in h
        yp = y * Re
        S = a[:, 6] / ReU / ut ** 2
        uv = a[:, 5] / ut ** 2                  # -<u'v'>+ (positive on the FPG side)
        v2 = (a[:, 3] / ut) ** 2
        m = y <= 1.0 + 1e-9                     # FPG half (range ends at 0.5 x 2h anyway)
        out.append(case(f"CPQS {nm}", "Couette-Poiseuille", yp[m], S[m], uv[m], v2[m], (S + uv)[m], 2 * Re,
                        delta_b=Re))
    return out


def kkh(st):
    out = []
    for nm, y0 in (("cp1", 1.556), ("cp2", 1.813), ("cp3", 1.974)):
        fn = D / "couette_poiseuille_kkh" / f"kkh_{nm}.dat"
        hdr = fn.read_text().splitlines()[1]
        Re = float(re.search(r"u_tau_f\*delta/nu = ([\d.]+)", hdr).group(1))
        a = _numeric_rows(fn)[::st]
        yd, U, vp, uv = a[:, 0], a[:, 1], a[:, 3], a[:, 6]
        yp = yd * Re
        S = np.gradient(U, yp)
        m = yd <= y0
        out.append(case(f"KKH {nm.upper()}", "Couette-Poiseuille", yp[m], S[m], uv[m], vp[m] ** 2, (S + uv)[m],
                        y0 * Re, delta_b=Re))
    return out


def zpgs(st):
    out = []
    for r in ("1000", "2000", "3030", "4060"):
        a = _numeric_rows(D / "bl_dns" / f"vel_{r}_dns.prof")[::st]
        yd, yp, vp, uv, S = a[:, 0], a[:, 1], a[:, 4], -a[:, 6], a[:, 12]
        m = yp > 0
        d99 = float(yp[m][1] / yd[m][1])
        out.append(case(f"ZPG Reth {r}", "ZPG BL", yp[m], S[m], uv[m], vp[m] ** 2, (S + uv)[m], d99,
                        delta_E=d99, edge=d99))
    return out


def apgs(st):
    out = []
    for c in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(D / "apg_bl_dns" / f"bobke2017_{c}.npz")
        for X in (1500, 2000, 2300):
            j = int(np.argmin(np.abs(d["x"][d["idx"]] - X)))
            i = int(d["idx"][j])
            ut, nu, d99 = float(d["ut"][i]), float(d["nu"][i]), float(d["delta99"][i])
            y = d["y"][j].astype(float)[::st]
            U = d["U"][j].astype(float)[::st] / ut
            uv = d["uv"][j].astype(float)[::st] / ut ** 2
            v2 = d["vv"][j].astype(float)[::st] / ut ** 2
            yp = y * ut / nu
            S = np.gradient(U, yp)
            Re = d99 * ut / nu
            out.append(case(f"APG {c} x{d['x'][i]:.0f} b{d['beta'][i]:.1f}", "APG BL (Bobke)", yp, S, uv, v2, S - uv,
                            Re, delta_E=Re, edge=Re, v2_ok=(c != "b2n")))
    return out


def kitsios(st):
    out = []
    nu = 0.000285714
    for fn in sorted((D / "apg_kitsios2017").glob("kitsios2017_*.dat")):
        hdr = fn.read_text().splitlines()[0]
        ut = float(re.search(r"u_tau=([\d.eE+-]+)", hdr).group(1))
        d99 = float(re.search(r"delta99=([\d.eE+-]+)", hdr).group(1))
        a = np.loadtxt(fn)[::st]
        y, U, vv, uv = a[:, 0], a[:, 1] / ut, a[:, 3] / ut ** 2, a[:, 5] / ut ** 2
        yp = y * ut / nu
        S = np.gradient(U, yp)
        Re = d99 * ut / nu
        tag = fn.stem.replace("kitsios2017_", "")
        out.append(case(f"Kitsios {tag}", "APG BL (Kitsios)", yp, S, uv, vv, S - uv, Re, delta_E=Re, edge=Re))
    return out


def walljets(w):
    out = []
    for i in (6, 7, 8, 9):                       # x/b 70, 100, 150, 200
        d = R76.load(i)
        s = R76.station(d, w, 800, ym_mode="fit")          # R76 Amendment-1 y_m, y_1/2
        y, ut, NU = d["y"], d["ut"], R76.NU
        Sk = R76.dudy(d["yU"], d["U"], y, w)
        yp = y * ut / NU
        S = Sk * NU / ut ** 2
        uv = -d["uv"] / ut ** 2
        v2 = d["v2"] / ut ** 2
        m = y < s["ym"]
        sc = ut / NU
        out.append(case(f"wall jet x/b {d['xb']:.0f}", "wall jet inner", yp[m], S[m], uv[m], v2[m], (S + uv)[m],
                        s["ym"] * sc, delta_E=s["yh"] * sc))
    return out


def all_cases(st):
    cs = channels(st) + pipes(st) + open_channels(st) + couettes(st) + cpqs(st) + kkh(st) + zpgs(st) + apgs(st) \
        + kitsios(st) + walljets(0.15 if st == 1 else 0.10)
    return cs


# ------------------------------------------------------------------------------------------------ candidates
def prep(c):
    yp, tau = c["yp"], np.abs(c["tau"])
    rng = (yp >= 30) & (yp <= 0.5 * c["delta"])
    Dm = 1 - np.exp(-yp * np.sqrt(tau) / A_D)
    l = np.sqrt(c["uv"]) / np.maximum(np.abs(c["S"]), 1e-12)
    f = l / (KAP * yp * Dm)
    # non-local stresses from the wall (include y = 0 with tau = 1)
    y0 = np.concatenate([[0.0], yp])
    t0 = np.concatenate([[1.0], tau])
    tmax = np.maximum.accumulate(t0)[1:]
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (t0[1:] + t0[:-1]) * np.diff(y0))])[1:]
    tbar = cum / yp
    rR = (1 - yp / c["delta_b"]) if c["pipe"] else np.ones_like(yp)
    cap = (1 - yp / (C_EDGE * c["edge"])) if c["edge"] else np.full_like(yp, np.inf)
    nut = c["uv"] / np.maximum(np.abs(c["S"]), 1e-12)
    return dict(rng=rng, f=f, tau=tau, tmax=tmax, tbar=tbar, rR=rR, cap=cap, nut=nut)


def factor(cand, c, g, K):
    yp = c["yp"]
    qf = np.clip(g["rR"], 1e-12, None) ** Q if c["pipe"] else 1.0
    if cand == "A":
        return np.minimum(g["tau"] ** P * qf, g["cap"])
    if cand == "B":
        if c["delta_b"] is None:
            return np.minimum(1.0, g["cap"])
        return np.minimum(np.clip(1 - yp / c["delta_b"], 1e-12, None) ** P * qf, g["cap"])
    if cand == "C1":
        return np.minimum(g["tmax"] ** P * qf, g["cap"])
    if cand == "C2":
        return np.minimum(g["tbar"] ** K["pC"] * qf, g["cap"])
    if cand == "E":
        return np.minimum(1.0, K["lam"] * c["delta_E"] / (KAP * yp))
    raise ValueError(cand)


def ratio(cand, c, g, K):
    """r = l_model / l_DNS on the range."""
    R = g["rng"]
    if cand in ("D1", "D2"):
        if not c["v2_ok"]:
            return None
        v = c["v2"] if cand == "D1" else np.sqrt(c["v2"])
        return np.sqrt(K[cand] * v[R] * c["yp"][R] / g["nut"][R])
    return factor(cand, c, g, K)[R] / g["f"][R]


def calibrate(ch):
    g = prep(ch)
    R = g["rng"]
    K = {}
    K["pC"] = brentq(lambda pc: np.median(np.log(g["tbar"][R] ** pc / g["f"][R])), 0.01, 10.0)
    K["lam"] = brentq(lambda lm: np.median(np.log(np.minimum(1.0, lm * ch["delta_E"] / (KAP * ch["yp"][R]))
                                                  / g["f"][R])), 0.01, 2.0)
    K["D1"] = 1.0 / np.median(ch["v2"][R] * ch["yp"][R] / g["nut"][R])
    K["D2"] = 1.0 / np.median(np.sqrt(ch["v2"][R]) * ch["yp"][R] / g["nut"][R])
    return K


def run(st, K=None):
    cs = all_cases(st)
    ch = next(c for c in cs if c["name"].startswith("channel 20"))
    Kst = calibrate(ch)
    K = K or Kst
    res = {}
    for c in cs:
        g = prep(c)
        R = g["rng"]
        rec = dict(cls=c["cls"], n=int(R.sum()), yp_range=[float(c["yp"][R].min()), float(c["yp"][R].max())],
                   f_med=float(np.median(g["f"][R])), tau_med=float(np.median(g["tau"][R])),
                   tau_rng=[float(g["tau"][R].min()), float(g["tau"][R].max())], med={})
        # f(y) and tau at the range quartiles (in y) for the write-up
        yq = np.quantile(c["yp"][R], [0.0, 0.5, 1.0])
        rec["f_at"] = [float(np.interp(v, c["yp"][R], g["f"][R])) for v in yq]
        rec["tau_at"] = [float(np.interp(v, c["yp"][R], g["tau"][R])) for v in yq]
        rec["y_over_delta_at"] = [float(v / c["delta"]) for v in yq]
        for cd in CANDS:
            r = ratio(cd, c, g, K)
            rec["med"][cd] = None if r is None else float(np.median(r) - 1.0)
        res[c["name"]] = rec
    return res, Kst


def main():
    emit("Result 80: a-priori screen of the wall length factor (rule committed in R80.md, d21f9ca)")
    emit(f"constants: kappa {KAP}, A {A_D}, p {P}, q {Q} (pipe), c {C_EDGE}; range y+ >= 30, y <= 0.5 delta; "
         f"pass |median(r)-1| <= {TOL}")
    r1, K1 = run(1)
    r2, K2 = run(2, K=K1)
    _, K2own = run(2)
    emit("\nChannel-2000 fits (stride 1 | stride 2 refit): " +
         "  ".join(f"{k} {K1[k]:.4f}|{K2own[k]:.4f}" for k in K1))
    emit("  (C2: exponent p_C on the layer-mean stress; E: lambda; D1: C in nu_t+ = C v'^2+ y+; D2: C in nu_t+ = C v'+ y+)")

    emit("\n== Measured factor f = l_DNS/(kappa y D) on the range (stride 1) ==")
    emit(f"{'case':>28s} {'n':>4s} {'y+ range':>13s} {'f med':>6s} {'tau med':>7s}  f / tau / (y/delta) at range start, mid, end")
    for k, v in r1.items():
        emit(f"{k:>28s} {v['n']:4d} {v['yp_range'][0]:6.0f}-{v['yp_range'][1]:<6.0f} {v['f_med']:6.3f} "
             f"{v['tau_med']:7.3f}  " + "  ".join(f"{a:.2f}/{b:.2f}/{c:.2f}" for a, b, c in
                                                zip(v['f_at'], v['tau_at'], v['y_over_delta_at'])))

    emit("\n== Candidate medians of (l_model/l_DNS - 1), % (stride 1; '*' = fails 10%; '?' = stride 1 vs 2 differ > 2%) ==")
    emit(f"{'case':>28s} " + " ".join(f"{c:>8s}" for c in CANDS))
    passes = {c: True for c in CANDS}
    unsettled = []
    for k, v in r1.items():
        cells = []
        for c in CANDS:
            a, b = v["med"][c], r2[k]["med"][c]
            if a is None:
                cells.append(f"{'n/a':>8s}")
                continue
            fail = abs(a) > TOL or abs(b) > TOL
            uns = abs(a - b) > CONV
            if uns:
                unsettled.append((k, c, a, b))
            if fail:
                passes[c] = False
            cells.append(f"{100 * a:+7.1f}{'*' if fail else ('?' if uns else ' ')}")
        emit(f"{k:>28s} " + " ".join(cells))

    emit("\n== Summary per candidate ==")
    summ = {}
    for c in CANDS:
        vals = {k: v["med"][c] for k, v in r1.items() if v["med"][c] is not None}
        n_pass = sum(abs(x) <= TOL and abs(r2[k]["med"][c]) <= TOL for k, x in vals.items())
        hi = max(vals, key=vals.get)
        lo = min(vals, key=vals.get)
        byc = {}
        for k, x in vals.items():
            byc.setdefault(r1[k]["cls"], []).append(x)
        summ[c] = dict(n_pass=n_pass, n=len(vals), hi=(hi, vals[hi]), lo=(lo, vals[lo]),
                       by_class={kk: [min(x), max(x)] for kk, x in byc.items()})
        emit(f"({c}) passes {n_pass}/{len(vals)}; all-pass: {passes[c]}; most positive {hi} {100 * vals[hi]:+.1f}%, "
             f"most negative {lo} {100 * vals[lo]:+.1f}%; spread {100 * (vals[hi] - vals[lo]):.1f} points")
        emit("      by class (min, max %): " + "; ".join(f"{kk} {100 * a:+.0f}..{100 * b:+.0f}"
                                                     for kk, (a, b) in summ[c]["by_class"].items()))
    emit(f"\nConvergence: {len(unsettled)} (case, candidate) medians differ by > 2% between stride 1 and 2"
         + (":" if unsettled else "."))
    for k, c, a, b in unsettled:
        emit(f"   {k} ({c}): {100 * a:+.1f} vs {100 * b:+.1f}")
    anyp = [c for c in CANDS if passes[c]]
    emit(f"\nDECISIVE: candidates passing every case: {anyp if anyp else 'none'}")
    out = dict(K=K1, K_stride2=K2own, stride1=r1, stride2=r2, summary=summ, passing=anyp)
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
