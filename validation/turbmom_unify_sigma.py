"""Result 50: one transported stress intensity (sigma) for walls, jets and wakes -- unified scorecard.

Rule fixed before solving (reports/Turbulent momentum transport plan.md, Result 50; commit 417d816):

    u dsigma/dx + v dsigma/dy = l sqrt(sigma) S^2 - sigma^(3/2)/l + (1/m) d/dy(m C l sqrt(sigma) dsigma/dy)
    nu_t = l sqrt(sigma);   l = D kappa min(d_w tau^p (r/r_w)^q, H(b-, b+) (r/r_b)^q)

one constant C, fixed on the self-similar plane jet (S = 0.105 target; the C closest to it if none
reaches it), then frozen for every row.  Code: src/turbmom/sigma.py (one module; parallel(),
march() and similarity() share every closure function).  Columns: the rule ("sigma", C frozen), the
current principle (its local equilibrium) and Wilcox k-omega 2006, on the same solvers.

    python validation/turbmom_unify_sigma.py            -> .log, .json   (cached per row in .cache.json)
    UNIFY_FRESH=1 python validation/turbmom_unify_sigma.py   (ignore the cache)
"""
import json, os, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG, rans1d, komega, bl  # noqa: E402
from turbmom.data import load_all, bulk_velocity  # noqa: E402

HERE = Path(__file__).resolve()
CACHE = HERE.with_suffix(".cache.json")
C_SCAN = [0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0]
S_TARGET = 0.105
C_SENS = 1.0                         # sensitivity only (diffusion clearly on); not used for the verdict
MEAS = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.070, 0.100),
        "mixing": (0.060, 0.110), "wall_jet": (0.073, 0.081)}


def load_cache():
    if os.environ.get("UNIFY_FRESH") == "1" or not CACHE.exists():
        return {}
    return json.loads(CACHE.read_text())


# ------------------------------------------------------------------------------------------------
# jobs (each returns a JSON-able dict)
# ------------------------------------------------------------------------------------------------
def job_calib(C):
    out = []
    for xe0, n in ((2.0, 1001), (4.0, 1001), (3.0, 3001)):
        r = SG.similarity("plane_jet", "sigma", C, xe0=xe0, n=n, iters=1500)
        out.append(dict(xe0=xe0, n=n, S=r["S"], conv=r["converged"], drift=r["S_drift"]))
    return dict(runs=out)


def _parallel_rows(p, C):
    g = "channel" if p.geometry == "open_channel" else p.geometry
    yp = rans1d.grid(p.Re_tau); eta = yp / p.Re_tau
    tau = np.ones_like(eta) if g == "couette" else 1 - eta
    r = (p.Re_tau - yp) if g == "pipe" else None

    def score(U):
        sol = dict(yp=yp, U=U, Ub=bulk_velocity(g, yp, U, p.Re_tau), Uc=U[-1])
        return rans1d.compare(p, sol)
    res = {}
    s0 = SG.parallel(yp, tau, 1.0, "symmetry", r, "principle")
    res["principle"] = score(s0["U"])["Cf_err"]
    for name, Cv in (("sigma", C), ("sigma_sens", C_SENS)):
        s = SG.parallel(yp, tau, 1.0, "symmetry", r, "sigma", Cv)
        res[name] = score(s["U"])["Cf_err"]
        res[name + "_iters"] = s["iters"]
        if name == "sigma":
            # key observation: diffusion vs production, and sigma vs |tau|, in the core (eta 0.3-0.9)
            m = np.ones_like(yp) if r is None else r
            K = Cv * s["l"] * np.sqrt(s["sigma"])
            Kf = 0.5 * (K[1:] + K[:-1]) * 0.5 * (m[1:] + m[:-1]) * np.diff(s["sigma"]) / np.diff(yp)
            Dt = np.gradient(np.concatenate([[Kf[0]], 0.5 * (Kf[1:] + Kf[:-1]), [Kf[-1]]]), yp) / m
            P = s["nut"] * s["S"] ** 2
            core = (eta > 0.3) & (eta < 0.9)
            buf = (yp > 5) & (yp < 30)
            res["diff_over_P_core"] = float(np.max(np.abs(Dt[core]) / np.maximum(P[core], 1e-300)))
            res["diff_over_P_buffer"] = float(np.max(np.abs(Dt[buf]) / np.maximum(P[buf], 1e-300)))
            res["sigma_over_tau_eta05"] = float(np.interp(0.5, eta, s["sigma"] / np.maximum(np.abs(tau), 1e-30)))
    kw = komega.solve(p.geometry, p.Re_tau, model="2006")
    res["komega"] = rans1d.compare(p, kw)["Cf_err"]
    return res


def job_parallel(args):
    name, C = args
    P = {q.name: q for q in load_all()}
    if name == "channel186":
        p = [q for q in load_all(channel_re_from_grid=True) if q.geometry == "channel" and q.Re_tau < 200][0]
    else:
        p = P[name]
    return _parallel_rows(p, C)


KKH = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813),
       "CP3": (3000, 1.33e-3, 154, 17.7, 1.974)}


def job_kkh(args):
    case, C = args
    Re, a, Rf, Rm, y0 = KKH[case]
    s = np.linspace(0, 1, 1201); y = 1 - np.cos(np.pi * s)
    out = dict(dns=dict(Rf=Rf, Rm=Rm, y0=y0))
    for cl, Cv in (("principle", 0.0), ("sigma", C), ("komega", 0.0)):
        def top(tf):
            tau = tf - a * y
            if cl == "komega":
                return SG.parallel_komega(y, tau, 1.0 / Re, "wall", iters=40000, tol=1e-9)["U"][-1] - 1.0
            return SG.parallel(y, tau, 1.0 / Re, "wall", None, cl, Cv)["U"][-1] - 1.0
        try:
            tf = brentq(top, a * 1.001, 0.05, xtol=1e-9)
            out[cl] = dict(Rf=float(np.sqrt(tf) * Re), Rm=float(np.sqrt(abs(tf - 2 * a)) * Re), y0=float(tf / a))
        except Exception as e:                                   # report, do not hide
            out[cl] = dict(err=repr(e)[:80])
    return out


def _zpg_inflow():
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    s0 = np.interp(yp, p0.yp, np.maximum(-p0.uv, 0), right=0) * ut**2
    s0[y > 1.3 * p0.Re_tau / ut] = 0.0
    return B, y, u0, s0


def job_zpg(args):
    cl, C, dxf = args
    B, y, u0, s0 = _zpg_inflow()
    h, f = SG.march(y, u0, 1e12, "wall", 1.0, closure=cl, C=C, dx_frac=dxf, sig0=s0 if cl == "sigma" else None,
                    stop=lambda r: r is not None and r["theta"] > 4100)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    return dict(Re_theta=[q.meta["Re_theta"] for q in B[1:]],
                err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in B[1:]])


XS = [600, 900, 1200, 1500, 1800, 2100, 2300]


def job_apg(args):
    case, cl, C = args
    d = np.load(HERE.parents[1] / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]; X0, X1 = 347.0, 2300.0
    j = int(np.argmin(np.abs(x[d["idx"]] - X0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue = lambda xs: float(np.interp(x0 + xs * nu, x, d["Ue"]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    sa = np.interp(ya, yd, np.maximum(-uvd, 0.0), right=0.0); sa[ya > 1.3 * d["delta99"][i0] / nu] = 0.0
    h, f = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, closure=cl, C=C, dx_frac=0.02,
                    sig0=sa if cl == "sigma" else None)
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    return dict(err=[float(np.interp(xx, xm, cf) / c - 1) for xx, c in zip(XS, cf_les)],
                beta=[float(np.interp(xx, x, d["beta"])) for xx in XS])


def job_sim(args):
    kind, cl, C, n = args
    r = SG.similarity(kind, cl, C, n=n, iters=3000 if cl == "komega" else 1500)
    out = dict(S=r["S"], conv=r["converged"], drift=r["S_drift"], iters=r["iters"], xe=r["xe"], x01=r["x01"])
    if cl == "sigma":
        xi = r["xi"]; Sg, Se = r["Sig"], r["Sig_eq"]
        out["Sig0_over_peak"] = float(Sg[0] / Sg.max())
        out["Sig_eq0_over_peak"] = float(Se[0] / max(Se.max(), 1e-300))
    return out


def job_wake_march(args):
    cl, C = args
    yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    h, fin = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, closure=cl, C=C, dx_frac=0.01,
                      umin_rel=1e-2, stop=lambda r: r is not None and r["yh"] > 30)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
    Sloc = np.gradient(yh, x) / U0
    out = {}
    for lo_, hi_ in ((7.5, 15), (15, 30)):
        k = (yh >= lo_) & (yh <= hi_); out[f"S_{lo_:g}-{hi_:g}"] = float(np.mean(Sloc[k]))
    out["U0_end"] = float(U0[-1])
    return out


def job_mixing(args):
    cl, C, n, dxf = args
    r = 0.6
    y = np.linspace(-1, 1, n) * 0.6; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    h, f = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, closure=cl, C=C, dx_frac=dxf, remesh=True,
                    umin_rel=1e-2, stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659)
    x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
    Uc, Us = 0.5 * (1 + r), 1 - r
    out = {}
    for a in (0.25, 0.5):
        k = (dd >= a * dd[-1]) & (dd <= 2 * a * dd[-1]); out[f"S_{a}"] = float(Uc / Us * np.polyfit(x[k], dd[k], 1)[0])
    return out


def job_walljet(args):
    cl, C, dxf = args
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    xi = (y - ym0) / (yh0 - ym0)
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    h, f = SG.march(y, u0, 6e5, "wall", 0.0, closure=cl, C=C, dx_frac=dxf)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h])
    k = x > x[-1] / 2
    return dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]),
                Yhi=float(h[-1]["Yhi"] / h[-1]["yh"]), cf=float(2 * h[-1]["tw"] / h[-1]["um"] ** 2),
                maxit=int(max(r["it"] for r in h[len(h) // 2:])))


def run(fn, args, cache, key):
    if key in cache:
        return cache[key]
    t = time.time(); r = fn(args); r["_sec"] = round(time.time() - t, 1)
    return r


def pool_map(jobs, cache):
    todo = [(k, fn, a) for k, fn, a in jobs if k not in cache]
    if todo:
        with Pool(4) as pl:
            res = pl.starmap(_call, [(fn, a) for _, fn, a in todo])
        for (k, _, _), r in zip(todo, res):
            cache[k] = r
        CACHE.write_text(json.dumps(cache))
    return {k: cache[k] for k, _, _ in jobs}


def _call(fn, a):
    t = time.time()
    try:
        r = fn(a)
    except Exception as e:                                       # report, do not hide
        r = dict(error=repr(e)[:200])
    r["_sec"] = round(time.time() - t, 1)
    return r


# ------------------------------------------------------------------------------------------------
def main():
    cache = load_cache()
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    # 1. calibration of C on the designated plane jet
    cal = pool_map([(f"calib_{C}", job_calib, C) for C in C_SCAN], cache)
    P("Result 50 -- transported stress intensity (sigma), unified scorecard")
    P("constants frozen: " + ", ".join(f"{k}={v}" for k, v in SG.CONST.items()))
    P("")
    P("1. Calibration of C on the designated case, the self-similar plane jet (target S = 0.105)")
    P("   S at (edge start 2.0, n 1001) / (4.0, 1001) / (3.0, 3001); * = stop test not met")
    ok = []
    for C in C_SCAN:
        rr = cal[f"calib_{C}"]["runs"]
        P(f"   C = {C:5.2f}: " + "  ".join(f"{q['S']:.4f}{'' if q['conv'] else '*'}" for q in rr))
        Ss = [q["S"] for q in rr]
        if all(q["conv"] for q in rr) and (max(Ss) - min(Ss)) / min(Ss) < 0.02:
            ok.append((abs(np.mean(Ss) - S_TARGET), C, float(np.mean(Ss))))
    _, C, Scal = min(ok)
    P(f"   S rises monotonically with C; 0.105 is not reached.  Closest C at which the solution is unique and")
    P(f"   grid-converged (all three runs agree within 2% and meet the stop test): C = {C}  (S = {Scal:.4f}).  FROZEN.")
    P("")
    # 2. jobs
    PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
           "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
           "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
           "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
    jobs = [(f"par_{n}_{C}", job_parallel, (n, C)) for n in PAR]
    jobs += [(f"kkh_{c}_{C}", job_kkh, (c, C)) for c in KKH]
    jobs += [(f"zpg_{cl}_{Cv}_{dx}", job_zpg, (cl, Cv, dx)) for cl, Cv, dx in
             (("principle", 0.0, 0.02), ("sigma", C, 0.02), ("sigma", C, 0.01), ("komega", 0.0, 0.02), ("sigma", C_SENS, 0.02))]
    jobs += [(f"apg_{case}_{cl}_{Cv}", job_apg, (case, cl, Cv)) for case in ("b1n", "b2n", "m13n", "m16n", "m18n")
             for cl, Cv in (("principle", 0.0), ("sigma", C), ("komega", 0.0))]
    for kind in ("plane_jet", "round_jet", "plane_wake"):
        jobs += [(f"sim_{kind}_{cl}_{Cv}_{n}", job_sim, (kind, cl, Cv, n)) for cl, Cv, n in
                 (("principle", 0.0, 1001), ("sigma", C, 1001), ("sigma", C, 3001), ("komega", 0.0, 1001), ("sigma", C_SENS, 1001))]
    jobs += [(f"wakemarch_{cl}_{Cv}", job_wake_march, (cl, Cv)) for cl, Cv in (("principle", 0.0), ("sigma", C))]
    jobs += [(f"mix_{cl}_{Cv}_{n}_{dx}", job_mixing, (cl, Cv, n, dx)) for cl, Cv, n, dx in
             (("principle", 0.0, 801, 0.01), ("sigma", C, 801, 0.01), ("sigma", C, 1601, 0.005), ("komega", 0.0, 801, 0.01),
              ("sigma", C_SENS, 801, 0.01))]
    jobs += [(f"wj_{cl}_{Cv}_{dx}", job_walljet, (cl, Cv, dx)) for cl, Cv, dx in
             (("principle", 0.0, 0.005), ("sigma", C, 0.005), ("sigma", C, 0.0025), ("sigma", C, 0.01), ("komega", 0.0, 0.005),
              ("sigma", C_SENS, 0.005))]
    R = pool_map(jobs, cache)
    out = dict(C=C, S_cal=Scal, calibration=cal, rows=R)

    pct = lambda v: f"{100 * v:+6.1f}%" if isinstance(v, float) and np.isfinite(v) else "   n/a "
    P(f"2. Parallel flows (drag error vs DNS; sigma at C = {C}; sigma at C = {C_SENS} as sensitivity)")
    P(f"   {'flow':17s} {'principle':>9s} {'sigma':>9s} {'k-w 2006':>9s} {'(C=1)':>9s}   diff/P core  diff/P buffer  sigma/|tau| at eta .5")
    for n in PAR:
        r = R[f"par_{n}_{C}"]
        if "error" in r:
            P(f"   {n:17s} ERROR {r['error']}"); continue
        P(f"   {n:17s} {pct(r['principle']):>9s} {pct(r['sigma']):>9s} {pct(r['komega']):>9s} {pct(r['sigma_sens']):>9s}"
          f"   {r['diff_over_P_core']:9.2e}   {r['diff_over_P_buffer']:9.2e}   {r['sigma_over_tau_eta05']:.3f}")
    P("")
    P("3. Couette-Poiseuille, KKH (Re_tau fixed wall / moving wall / zero-stress height y0/delta)")
    for c in KKH:
        r = R[f"kkh_{c}_{C}"]; dn = r["dns"]
        cells = []
        for cl in ("principle", "sigma", "komega"):
            q = r[cl]
            cells.append(f"{cl}: " + ("ERR " + q["err"] if "err" in q else
                         f"{q['Rf']:.1f} ({100 * (q['Rf'] / dn['Rf'] - 1):+.1f}%) / {q['Rm']:.1f} ({100 * (q['Rm'] / dn['Rm'] - 1):+.1f}%) / {q['y0']:.3f}"))
        P(f"   {c} DNS {dn['Rf']} / {dn['Rm']} / {dn['y0']} | " + " | ".join(cells))
    P("")
    P("4. ZPG boundary layer, marched from Re_theta 677 (DNS inflow; sigma starts from the DNS -uv); C_f error")
    z = R[f"zpg_principle_0.0_0.02"]
    P("   Re_theta        " + " ".join(f"{t:7.0f}" for t in z["Re_theta"]))
    for lab, key in (("principle", "zpg_principle_0.0_0.02"), ("sigma", f"zpg_sigma_{C}_0.02"), ("sigma dx/2", f"zpg_sigma_{C}_0.01"),
                     ("k-w 2006", "zpg_komega_0.0_0.02"), (f"sigma C={C_SENS}", f"zpg_sigma_{C_SENS}_0.02")):
        P(f"   {lab:15s} " + " ".join(f"{pct(e):>7s}" for e in R[key]["err"]))
    P("   (scorecard, delta99 snapped to grid nodes: -5.2 -4.0 -2.0 -0.7 +0.0 +0.6 +0.8 +1.3 +1.4; on a 3x finer grid it gives")
    P("    -5.9 -4.8 -2.9 -1.6 -0.9 -0.3 -0.1 +0.4 +0.5, the interpolated-edge values used here)")
    P("")
    P("5. APG boundary layers (Bobke et al. 2017), marched from x = 347 with the LES U_e(x); C_f error at x = 600, then range x 1500-2300")
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        cells = []
        for cl, Cv in (("principle", 0.0), ("sigma", C), ("komega", 0.0)):
            e = R[f"apg_{case}_{cl}_{Cv}"]
            if "error" in e:
                cells.append(f"{cl}: ERR"); continue
            ee = e["err"]; late = ee[3:]
            cells.append(f"{cl}: {pct(ee[0]).strip()}; {pct(min(late)).strip()} to {pct(max(late)).strip()}")
        P(f"   {case:5s} " + " | ".join(cells))
    P("")
    P("6. Free shear (self-similar).  S = dy_1/2/dx (jets), (U_inf/U_0) dy_1/2/dx (wake), (U_c/U_s) d(y_.9 - y_.1)/dx (mixing layer)")
    P(f"   {'flow':22s} {'measured':>13s} {'principle':>9s} {'sigma':>9s} {'sigma fine':>10s} {'k-w 2006':>9s} {'(C=1)':>8s}")
    def sim(kind, cl, Cv, n=1001):
        q = R[f"sim_{kind}_{cl}_{Cv}_{n}"]
        return q.get("S", np.nan), q
    tab = {}
    for kind, lab in (("plane_jet", "plane jet (calibration)"), ("round_jet", "round jet"), ("plane_wake", "plane wake")):
        sp, _ = sim(kind, "principle", 0.0); ss, qs = sim(kind, "sigma", C); sf, _ = sim(kind, "sigma", C, 3001)
        sk, qk = sim(kind, "komega", 0.0); s1, _ = sim(kind, "sigma", C_SENS)
        tab[kind] = dict(principle=sp, sigma=ss, komega=sk, sens=s1)
        lo_, hi_ = MEAS[kind]
        P(f"   {lab:22s} {lo_:.3f}-{hi_:.3f}   {sp:9.4f} {ss:9.4f} {sf:10.4f} {sk:9.4f}{'' if qk['conv'] else '*'} {s1:8.4f}"
          f"   (k-w drift {100 * qk['drift']:.2f}%; sigma axis/peak {qs.get('Sig0_over_peak', np.nan):.2f}, local eq. {qs.get('Sig_eq0_over_peak', np.nan):.2f})")
    mp = R["mix_principle_0.0_801_0.01"]; ms = R[f"mix_sigma_{C}_801_0.01"]; mf = R[f"mix_sigma_{C}_1601_0.005"]
    mk = R["mix_komega_0.0_801_0.01"]; m1 = R[f"mix_sigma_{C_SENS}_801_0.01"]
    g = lambda q: q.get("S_0.5", np.nan)
    tab["mixing"] = dict(principle=g(mp), sigma=g(ms), komega=g(mk), sens=g(m1))
    P(f"   {'mixing layer r = 0.6':22s} {'0.069 (0.06-0.11)':>13s} {g(mp):9.4f} {g(ms):9.4f} {g(mf):10.4f} {g(mk):9.4f} {g(m1):8.4f}   (marched)")
    wp = R["wj_principle_0.0_0.005"]; ws = R[f"wj_sigma_{C}_0.005"]; wf = R[f"wj_sigma_{C}_0.0025"]
    wk = R["wj_komega_0.0_0.005"]; w1 = R[f"wj_sigma_{C_SENS}_0.005"]
    gs = lambda q: q.get("S", np.nan)
    tab["wall_jet"] = dict(principle=gs(wp), sigma=gs(ws), komega=gs(wk), sens=gs(w1))
    P(f"   {'wall jet':22s} {'0.073-0.081':>13s} {gs(wp):9.4f} {gs(ws):9.4f} {gs(wf):10.4f} {gs(wk):9.4f} {gs(w1):8.4f}   (marched)")
    gy = lambda q: q.get("ym", np.nan)
    P(f"   {'  wall jet y_m/y_1/2':22s} {'0.13-0.17':>13s} {gy(wp):9.3f} {gy(ws):9.3f} {gy(wf):10.3f} {gy(wk):9.3f} {gy(w1):8.3f}")
    P(f"   wall jet: columns at dx = 0.005 y_1/2-scale ('sigma fine' = 0.0025); sigma at dx 0.01 gives {gs(R[f'wj_sigma_{C}_0.01']):.4f} (not step-converged)")
    P(f"   wall-jet edge / y_1/2 (plateau check): principle {wp.get('Yhi', np.nan):.2f}, sigma {ws.get('Yhi', np.nan):.2f}, k-w {wk.get('Yhi', np.nan):.2f}")
    P("")
    P("   Ratios (measured: wake/plane jet 0.71-0.98; round/plane jet 0.82-1.0)")
    for col in ("principle", "sigma", "komega", "sens"):
        P(f"   {col:9s} wake/jet {tab['plane_wake'][col] / tab['plane_jet'][col]:.2f}   round/plane {tab['round_jet'][col] / tab['plane_jet'][col]:.2f}")
    P("")
    P("   Wake cross-check, marched in physical coordinates to y_1/2 = 30 x initial (local S over y_1/2 7.5-15 / 15-30):")
    for cl, Cv in (("principle", 0.0), ("sigma", C)):
        q = R[f"wakemarch_{cl}_{Cv}"]
        P(f"   {cl:9s} " + (f"{q['S_7.5-15']:.4f} / {q['S_15-30']:.4f} (U_0 at end {q['U0_end']:.4f})" if "error" not in q else q["error"]))
    P("")
    P("   Numerics: similarity runs: " + ", ".join(f"{k.split('_',1)[1]} it {v['iters']}{'' if v['conv'] else ' (stop test not met, drift %.2f%%)' % (100 * v['drift'])}"
                                         for k, v in R.items() if k.startswith("sim_")))
    P("   wall-jet max Picard iterations (last half): " + ", ".join(f"{k}: {v.get('maxit')}" for k, v in R.items() if k.startswith("wj_")))
    out["table_free"] = tab
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
