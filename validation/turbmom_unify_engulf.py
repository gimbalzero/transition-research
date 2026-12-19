"""Result 54: engulfment in the carried eddy length -- unified scorecard.

Rule fixed before solving (reports/Turbulent momentum transport plan.md, Result 54; commit 8b8ca1e):
Result 53's sigma and l equations, plus one engulfment term in the l equation,

    u dl/dx + (v + v_s) dl/dy = alpha sqrt(sigma) (1 - l/l_w) + E,
    E = (sqrt(sigma_e)/l_e) (l_e - l) in non-turbulent fluid (sigma = 0) inside the span l/kappa of a turbulent eddy,
    l_e = the largest such eddy's l (sigma_e its sigma); E = 0 elsewhere.

No new constant: C = 0.1 (Result 50) and kappa, A, p, q frozen; alpha re-fixed on the same designated case
(ZPG boundary layer at Re_theta 2001, marched C_f equal to the DNS), then frozen for every row.
Code: src/turbmom/sigma.py, closure="carried", engulf=True.  Columns principle / k-omega 2006 are read
from turbmom_unify_sigma.json, Result 52 from turbmom_unify_boundary.log, Result 53 from
turbmom_unify_length.json (same solvers).

    python validation/turbmom_unify_engulf.py            -> .log, .json   (cached per row in .cache.json)
    UNIFY_FRESH=1 python validation/turbmom_unify_engulf.py   (ignore the cache)
"""
import json, os, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG, rans1d, bl  # noqa: E402
from turbmom.data import load_all, bulk_velocity  # noqa: E402

HERE = Path(__file__).resolve()
CACHE = HERE.with_suffix(".cache.json")
C = 0.1                                   # Result 50, frozen
A_SCAN = [0.01, 0.03, 0.1, 0.2, 0.3, 0.5, 1.0]
# Result 54's alpha, frozen on 2026-12 (the calibration's output on the AVX-512 machine, turbmom_unify_engulf.json).
# The rows use it; the calibration below is re-run as a check (nightly_drift.md, P10).
ALPHA_R54 = 0.286551
MEAS = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.070, 0.100),
        "mixing": (0.060, 0.110), "wall_jet": (0.073, 0.081)}
SIM = dict(inner=2, relax=0.2, iters=4000)       # Result 53 amendment 1 (carried-length similarity iteration)
ENG = True                                       # Result 54: engulfment on in every carried row
NSIM = (1001, 2001, 3001)

# Result 52 column (validation/turbmom_unify_boundary.log); identical to the principle in every parallel flow
R52 = {"zpg": [-5.6, -4.0, -2.0, -0.8, -0.2, 0.3, 0.5, 1.0, 1.1],
       "apg": {"b1n": [-11.8, -5.1, -2.1, -0.9, 0.2, 0.3, 0.6], "b2n": [-13.1, -3.0, 1.2, 5.3, 5.8, 5.0, 5.1],
               "m13n": [-12.0, -2.1, 0.0, 0.4, -0.2, -0.2, -1.5], "m16n": [-12.8, 0.8, 7.7, 8.5, 7.4, 5.9, 3.6],
               "m18n": [-13.1, 3.3, 17.4, 18.6, 18.2, 16.7, 7.3]},
       "plane_jet": 0.1052, "round_jet": 0.0533, "plane_wake": 0.0663,
       "mix": {0.0: 0.0631, 0.6: 0.0711, 0.9: 0.0721}, "mix_principle_sim": {0.0: 0.0713, 0.6: 0.0655, 0.9: 0.0657},
       "wall_jet": "0.065-0.075", "wall_jet_ym": "0.111-0.127"}


def load_cache():
    if os.environ.get("UNIFY_FRESH") == "1" or not CACHE.exists():
        return {}
    return json.loads(CACHE.read_text())


# ------------------------------------------------------------------------------------------------
# boundary layers
# ------------------------------------------------------------------------------------------------
def _mixing_length(U, uv, yy):
    S = np.gradient(U, yy)
    up = np.maximum(-uv, 0.0)
    return np.where((up > 0) & (S > 1e-12), np.sqrt(up) / np.maximum(S, 1e-12), 0.0), up


def _zpg_inflow():
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    lm, up = _mixing_length(p0.U, p0.uv, p0.yp)
    s0 = np.interp(yp, p0.yp, up, right=0) * ut**2
    l0 = np.interp(yp, p0.yp, lm, right=0) / ut
    cut = y > 1.3 * p0.Re_tau / ut
    s0[cut] = 0.0; l0[cut] = 0.0
    return B, y, u0, s0, l0


def job_zpg(args):
    alpha, dxf = args
    B, y, u0, s0, l0 = _zpg_inflow()
    h, f = SG.march(y, u0, 1e12, "wall", 1.0, closure="carried", C=C, alpha=alpha, dx_frac=dxf, sig0=s0, l0=l0, engulf=ENG,
                    stop=lambda r: r is not None and r["theta"] > 4100)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    out = dict(Re_theta=[q.meta["Re_theta"] for q in B[1:]],
               err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in B[1:]],
               picard_cap=int(sum(r["it"] >= 50 for r in h)), steps=len(h),
               outer=_outer_diag(f["y"], f["u"], f["l"], f["sig"], 1.0), Re_theta_end=float(Rt[-1]))
    # outer length at Re_theta ~ 2001: l/delta99 against the principle's capped length
    return out


XS = [600, 900, 1200, 1500, 1800, 2100, 2300]


def job_apg(args):
    case, alpha = args
    d = np.load(HERE.parents[1] / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]; X0, X1 = 347.0, 2300.0
    j = int(np.argmin(np.abs(x[d["idx"]] - X0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue = lambda xs: float(np.interp(x0 + xs * nu, x, d["Ue"]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    lm, up = _mixing_length(Ud, uvd, yd)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    sa = np.interp(ya, yd, up, right=0.0); la = np.interp(ya, yd, lm, right=0.0)
    cut = ya > 1.3 * d["delta99"][i0] / nu
    sa[cut] = 0.0; la[cut] = 0.0
    h, f = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, closure="carried", C=C, alpha=alpha, dx_frac=0.02,
                    sig0=sa, l0=la, engulf=ENG)
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    return dict(err=[float(np.interp(xx, xm, cf) / c - 1) for xx, c in zip(XS, cf_les)],
                beta=[float(np.interp(xx, x, d["beta"])) for xx in XS],
                outer=_outer_diag(f["y"], f["u"], f["l"], f["sig"], ue((X1 - x0) / nu)))


# ------------------------------------------------------------------------------------------------
# parallel flows
# ------------------------------------------------------------------------------------------------
def job_parallel(args):
    name, alpha = args
    if name == "channel186":
        p = [q for q in load_all(channel_re_from_grid=True) if q.geometry == "channel" and q.Re_tau < 200][0]
    else:
        p = {q.name: q for q in load_all()}[name]
    g = "channel" if p.geometry == "open_channel" else p.geometry
    yp = rans1d.grid(p.Re_tau); eta = yp / p.Re_tau
    tau = np.ones_like(eta) if g == "couette" else 1 - eta
    r = (p.Re_tau - yp) if g == "pipe" else None

    def score(U):
        return rans1d.compare(p, dict(yp=yp, U=U, Ub=bulk_velocity(g, yp, U, p.Re_tau), Uc=U[-1]))["Cf_err"]
    s0 = SG.parallel(yp, tau, 1.0, "symmetry", r, "principle")
    s53 = SG.parallel(yp, tau, 1.0, "symmetry", r, "carried", C, alpha=alpha)
    s = SG.parallel(yp, tau, 1.0, "symmetry", r, "carried", C, alpha=alpha, engulf=ENG)
    rat = s["l"] / np.maximum(s["lw"], 1e-300)
    core = (eta > 0.3) & (eta < 0.9); buf = (yp > 3) & (yp < 40)
    return dict(principle=score(s0["U"]), carried=score(s["U"]), r53_same_alpha=score(s53["U"]), iters=s["iters"],
                maxdiff_U=float(np.max(np.abs(s["U"] - s53["U"]))), maxdiff_l=float(np.max(np.abs(s["l"] - s53["l"]))),
                l_lw_core_min=float(rat[core].min()), l_lw_core_max=float(rat[core].max()),
                l_lw_eta05=float(np.interp(0.5, eta, rat)), l_lw_buffer_max=float(rat[buf].max()),
                l_lw_centre=float(np.interp(0.99, eta, rat)) if g == "couette" else np.nan)


KKH = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813),
       "CP3": (3000, 1.33e-3, 154, 17.7, 1.974)}


def job_kkh(args):
    case, alpha = args
    Re, a, Rf, Rm, y0 = KKH[case]
    s = np.linspace(0, 1, 1201); y = 1 - np.cos(np.pi * s)
    out = dict(dns=dict(Rf=Rf, Rm=Rm, y0=y0))

    def top(tf):
        return SG.parallel(y, tf - a * y, 1.0 / Re, "wall", None, "carried", C, alpha=alpha, engulf=ENG)["U"][-1] - 1.0
    try:
        tf = brentq(top, a * 1.001, 0.05, xtol=1e-9)
        out["carried"] = dict(Rf=float(np.sqrt(tf) * Re), Rm=float(np.sqrt(abs(tf - 2 * a)) * Re), y0=float(tf / a))
    except Exception as e:                                       # report, do not hide
        out["carried"] = dict(err=repr(e)[:80])
    return out


# ------------------------------------------------------------------------------------------------
# free shear
# ------------------------------------------------------------------------------------------------
def job_sim(args):
    kind, alpha, n = args
    r = SG.similarity(kind, "carried", C, alpha=alpha, n=n, engulf=ENG, **SIM)
    xi = r["xi"]
    turb = r["Sig"] > 1e-12 * r["Sig"].max()
    return dict(S=r["S"], conv=r["converged"], drift=r["S_drift"], iters=r["iters"], x01=r["x01"],
                xi_front=float(xi[np.where(turb)[0].max()]), Lam_max=float(r["Lam"].max()),
                Lam_x01=float(np.interp(r["x01"], xi, r["Lam"])),
                N=[float(np.interp(v, xi, r["Lam"] * np.sqrt(r["Sig"]))) for v in (0, 0.25, 0.5, 1.0, 1.5, 2.0)],
                Lam=[float(np.interp(v, xi, r["Lam"])) for v in (0, 0.25, 0.5, 1.0, 1.5, 2.0)],
                Sig=[float(np.interp(v, xi, r["Sig"])) for v in (0, 0.25, 0.5, 1.0, 1.5, 2.0)],
                Sig_peak=float(np.max(r["Sig"])))


def job_wake_march(args):
    cl, alpha = args
    yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    kw = dict(alpha=alpha, engulf=ENG) if cl == "carried" else {}
    h, fin = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, closure=cl, C=C, dx_frac=0.01,
                      umin_rel=1e-2, stop=lambda r: r is not None and r["yh"] > 30, **kw)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
    Sloc = np.gradient(yh, x) / U0
    out = {}
    for lo_, hi_ in ((3, 7.5), (7.5, 15), (15, 30)):
        k = (yh >= lo_) & (yh <= hi_); out[f"S_{lo_:g}-{hi_:g}"] = float(np.mean(Sloc[k]))
    yy = fin["y"] / yh[-1]
    out["l_over_yh"] = [float(np.interp(v, yy, fin["l"] / yh[-1])) for v in (0, 0.5, 1.0, 1.5, 2.0)]
    out["sig_over_U0sq"] = [float(np.interp(v, yy, fin["sig"] / U0[-1] ** 2)) for v in (0, 0.5, 1.0, 1.5, 2.0)]
    out["u_def"] = [float(np.interp(v, yy, (1 - fin["u"]) / U0[-1])) for v in (0, 0.5, 1.0, 1.5, 2.0)]
    return out


def job_mixing(args):
    cl, alpha, r, n, dxf = args
    L0 = 0.6
    y = np.linspace(-1, 1, n) * L0; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    kw = dict(alpha=alpha, engulf=ENG) if cl == "carried" else {}
    h, f = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, closure=cl, C=C, dx_frac=dxf, remesh=True,
                    umin_rel=1e-2, stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659, **kw)
    x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
    Uc, Us = 0.5 * (1 + r), 1 - r
    out = {}
    for a in (0.25, 0.5):
        k = (dd >= a * dd[-1]) & (dd <= 2 * a * dd[-1]); out[f"S_{a}"] = float(Uc / Us * np.polyfit(x[k], dd[k], 1)[0])
    return out


def job_walljet(args):
    cl, alpha, dxf = args
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    xi = (y - ym0) / (yh0 - ym0)
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    kw = dict(alpha=alpha, engulf=ENG) if cl == "carried" else {}
    h, f = SG.march(y, u0, 6e5, "wall", 0.0, closure=cl, C=C, dx_frac=dxf, umin_rel=1e-2, **kw)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h])
    k = x > x[-1] / 2
    M = np.array([r["M"] for r in h])
    return dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]),
                Yhi=float(h[-1]["Yhi"] / h[-1]["yh"]), cf=float(2 * h[-1]["tw"] / h[-1]["um"] ** 2),
                M_drift=float(M[-1] / M[len(M) // 4] - 1),
                maxit=int(max(r["it"] for r in h[len(h) // 2:])))


# ------------------------------------------------------------------------------------------------
def _call(fn, a):
    t = time.time()
    try:
        r = fn(a)
    except Exception as e:                                       # report, do not hide
        r = dict(error=repr(e)[:200])
    r["_sec"] = round(time.time() - t, 1)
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


def calibrate(cache, P):
    """alpha such that the marched ZPG C_f at Re_theta 2001 equals the DNS (designated case)."""
    scan = pool_map([(f"zpg_{a}_0.02", job_zpg, (a, 0.02)) for a in A_SCAN], cache)
    i01 = 2                                                   # Re_theta 2001 is the third scored station
    e = [scan[f"zpg_{a}_0.02"]["err"][i01] for a in A_SCAN]
    P("1. Calibration of alpha on the designated case: ZPG boundary layer, marched C_f error at Re_theta 2001")
    # alpha below 0.1 is far from the calibrated value and its marched error differs between machines by up to
    # 0.4 point (nightly_drift.md, P6; the unify_length precedent), so it is not printed.
    P("   " + "  ".join(f"alpha {a:g}: {100 * v:+.2f}%" for a, v in zip(A_SCAN, e) if a >= 0.1)
      + "   (alpha 0.01 and 0.03: computed, machine-dependent, not printed)")
    k = next(i for i in range(len(A_SCAN) - 1) if e[i] < 0 <= e[i + 1])
    lo, hi, flo, fhi = A_SCAN[k], A_SCAN[k + 1], e[k], e[k + 1]
    for it in range(12):
        a = lo + (hi - lo) * (-flo) / (fhi - flo) if it % 2 == 0 else 0.5 * (lo + hi)   # regula falsi / bisection
        key = f"zpg_{round(a, 6)}_0.02"
        if key not in cache:
            cache[key] = _call(job_zpg, (round(a, 6), 0.02)); CACHE.write_text(json.dumps(cache))
        v = cache[key]["err"][i01]
        # the iterations are not printed: their number depends on the machine (the stop test |error| < 5e-4 sits
        # inside the objective's rounding noise; nightly_drift.md, P10)
        if v < 0:
            lo, flo = a, v
        else:
            hi, fhi = a, v
        if abs(v) < 5e-4:
            break
    alpha = round(a, 6)
    P(f"   calibration on this machine: alpha = {alpha:.4f}  (|C_f error| at Re_theta 2001 = {100 * abs(v):.2f}%)")
    P(f"   frozen alpha (Result 54) = {ALPHA_R54:.6f}, used for every row below (its fourth digit is machine-dependent:"
      f" the same calibration gives 0.2860 on an AVX2 machine)")
    key = f"zpg_{ALPHA_R54}_0.02"       # the rows read this march; the calibration computes it only on some machines
    if key not in cache:
        cache[key] = _call(job_zpg, (ALPHA_R54, 0.02)); CACHE.write_text(json.dumps(cache))
    return ALPHA_R54



def _outer_diag(y, u, l, sig, ue):
    """delta99, sigma-front height / delta99 and l/(kappa y) at eta = 0.3, 0.5, 0.7, 0.9, 1.0 (final station)."""
    k = int(np.argmax(u >= 0.99 * ue)); d99 = float(np.interp(0.99 * ue, [u[k - 1], u[k]], [y[k - 1], y[k]]))
    turb = sig > 1e-12 * sig.max()
    lk = lambda e: float(np.interp(e * d99, y, l) / (SG.CONST["kappa"] * e * d99))
    return dict(front=float(y[np.where(turb)[0].max()] / d99), l_kappa_y=[lk(e) for e in (0.3, 0.5, 0.7, 0.9, 1.0)])


def main():
    cache = load_cache()
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    P("Result 54 -- engulfment in the carried eddy length, unified scorecard")
    P("constants frozen: " + ", ".join(f"{k}={v}" for k, v in SG.CONST.items() if k != "c") + f", C={C} (Result 50); c not used;"
      " engulfment: span l/kappa, rate sqrt(sigma)/l (no new constant)")
    P("")
    alpha = calibrate(cache, P)
    P("")
    J50 = json.loads((HERE.parent / "turbmom_unify_sigma.json").read_text())
    R50 = J50["rows"]; T50 = J50["table_free"]
    J53 = json.loads((HERE.parent / "turbmom_unify_length.json").read_text())
    R53 = J53["rows"]; a53 = J53["alpha"]; T53 = J53["table_free"]
    PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
           "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
           "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
           "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
    jobs = [(f"par_{n}_{alpha}", job_parallel, (n, alpha)) for n in PAR]
    jobs += [(f"kkh_{c}_{alpha}", job_kkh, (c, alpha)) for c in KKH]
    jobs += [(f"zpg_{alpha}_0.01", job_zpg, (alpha, 0.01))]
    jobs += [(f"apg_{c}_{alpha}", job_apg, (c, alpha)) for c in ("b1n", "b2n", "m13n", "m16n", "m18n")]
    jobs += [(f"sim_{k}_{alpha}_{n}", job_sim, (k, alpha, n)) for k in ("plane_jet", "round_jet", "plane_wake") for n in NSIM]
    jobs += [(f"wakemarch_carried_{alpha}", job_wake_march, ("carried", alpha))]
    jobs += [(f"mix_carried_{alpha}_{r}_{n}_{dx}", job_mixing, ("carried", alpha, r, n, dx)) for r, n, dx in
             ((0.0, 801, 0.01), (0.6, 801, 0.01), (0.9, 801, 0.01), (0.0, 1601, 0.005), (0.6, 1601, 0.005), (0.9, 1601, 0.005))]
    jobs += [(f"wj_carried_{alpha}_{dx}", job_walljet, ("carried", alpha, dx)) for dx in (0.005, 0.0025)]
    R = pool_map(jobs, cache)
    out = dict(alpha=alpha, rows=R)
    pct = lambda v: f"{100 * v:+6.1f}%" if isinstance(v, (float, int)) and np.isfinite(v) else "   n/a "
    r50 = lambda k: R50.get(k, {})
    r53 = lambda k: R53.get(k.replace("ALPHA", str(a53)), {})

    P("2. Parallel flows: drag error vs DNS.  Columns: principle | Result 52 (= principle) | k-w 2006 | Result 53 | Result 54.")
    P(f"   Requirement (1): Result 54 identical to Result 53 at the same alpha (max |U+ difference|, max |l+ difference|)")
    dmax = 0.0
    for n in PAR:
        r = R[f"par_{n}_{alpha}"]; q = r50(f"par_{n}_0.1"); q53 = r53(f"par_{n}_ALPHA")
        if "error" in r:
            P(f"   {n:17s} ERROR {r['error']}"); continue
        dmax = max(dmax, r["maxdiff_U"], r["maxdiff_l"])
        P(f"   {n:17s} {pct(r['principle'])} | {pct(r['principle'])} | {pct(q.get('komega', np.nan))} | {pct(q53.get('carried', np.nan))}"
          f" | {pct(r['carried'])}   (R53 at this alpha {pct(r['r53_same_alpha'])}; |dU| {r['maxdiff_U']:.1e}, |dl| {r['maxdiff_l']:.1e})")
    dP = [100 * (R[f"par_{n}_{alpha}"]["carried"] - R[f"par_{n}_{alpha}"]["principle"]) for n in PAR]
    P(f"   Result 54 minus principle: {min(dP):+.2f} to {max(dP):+.2f} points;  max difference from Result 53 at the same alpha: {dmax:.1e}")
    P("")
    P("3. Couette-Poiseuille, KKH (Re_tau fixed wall / moving wall / zero-stress height y0/delta)")
    for c in KKH:
        r = R[f"kkh_{c}_{alpha}"]; dn = r["dns"]; q50 = r50(f"kkh_{c}_0.1"); q53 = r53(f"kkh_{c}_ALPHA")
        cells = []
        for lab, qq in (("principle", q50.get("principle", {})), ("k-w", q50.get("komega", {})), ("R53", q53.get("carried", {})),
                        ("R54", r["carried"])):
            cells.append(f"{lab}: " + ("ERR " + qq["err"] if "err" in qq else
                         f"{qq['Rf']:.1f} ({100 * (qq['Rf'] / dn['Rf'] - 1):+.1f}%) / {qq['Rm']:.1f} ({100 * (qq['Rm'] / dn['Rm'] - 1):+.1f}%) / {qq['y0']:.3f}"))
        P(f"   {c} DNS {dn['Rf']} / {dn['Rm']} / {dn['y0']} | " + " | ".join(cells))
    P("")
    P("4. ZPG boundary layer, marched from Re_theta 677 (DNS inflow: sigma = -uv, l = DNS mixing length); C_f error")
    z = R[f"zpg_{alpha}_0.01"]; z2 = cache[f"zpg_{alpha}_0.02"]; z53 = r53("zpg_ALPHA_0.01")   # R53 json holds its dx/2 march (its dx 0.02 row differs by <= 0.1 point)
    P("   Re_theta        " + " ".join(f"{t:7.0f}" for t in z["Re_theta"]))
    for lab, ee in (("principle", r50("zpg_principle_0.0_0.02")["err"]), ("Result 52", [v / 100 for v in R52["zpg"]]),
                    ("k-w 2006", r50("zpg_komega_0.0_0.02")["err"]), ("Result 53", z53.get("err")),
                    ("Result 54", z2["err"]), ("R54 dx/2", z["err"])):
        P(f"   {lab:15s} " + " ".join(f"{pct(e):>7s}" for e in ee))
    P(f"   Result 54 minus principle: " + " ".join(f"{100 * (a - b):+.1f}" for a, b in zip(z2["err"], r50("zpg_principle_0.0_0.02")["err"])))
    P(f"   steps at the Picard cap (50): {'some' if z2['picard_cap'] else 'none'} (count machine-dependent)")
    o = z2.get("outer")
    if o:
        P(f"   final station (Re_theta {z2.get('Re_theta_end', np.nan):.0f}): sigma front at {o['front']:.2f} delta99;"
          f" l/(kappa y) at eta .3/.5/.7/.9/1.0: " + " ".join(f"{v:.2f}" for v in o["l_kappa_y"])
          + "   (principle's cap 1 - eta/1.118: 0.73 0.55 0.37 0.19 0.11)")
    P("")
    P("5. APG boundary layers (Bobke et al. 2017, held out), marched from x = 347 with the LES U_e(x); C_f error at x = 600 ... 2300")
    P("   x:              " + " ".join(f"{v:7d}" for v in XS))
    apg_tab = {}
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        e54 = R[f"apg_{case}_{alpha}"]
        P(f"== {case}  beta(x): " + " ".join(f"{b:5.2f}" for b in e54.get("beta", [])))
        for lab, ee in (("principle", r50(f"apg_{case}_principle_0.0").get("err")),
                        ("Result 52", [v / 100 for v in R52["apg"][case]]), ("k-w 2006", r50(f"apg_{case}_komega_0.0").get("err")),
                        ("Result 53", r53(f"apg_{case}_ALPHA").get("err")), ("Result 54", e54.get("err"))):
            P(f"   {lab:13s} " + (" ".join(f"{pct(e):>7s}" for e in ee) if ee else "ERR " + str(e54.get("error"))))
        if "err" in e54:
            apg_tab[case] = e54["err"]
            P(f"   R54 - princ.  " + " ".join(f"{100 * (a - b):+6.1f} " for a, b in zip(e54["err"], r50(f"apg_{case}_principle_0.0")["err"])))
            o = e54.get("outer")
            if o:
                P(f"   x = 2300: sigma front {o['front']:.2f} delta99; l/(kappa y) at eta .3/.5/.7/.9/1.0: " + " ".join(f"{v:.2f}" for v in o["l_kappa_y"]))
    P("")
    P("6. Free shear.  S = dy_1/2/dx (jets), (U_inf/U_0) dy_1/2/dx (wake), (U_c/U_s) d(y_.9 - y_.1)/dx (mixing layer)")
    P(f"   {'flow':22s} {'measured':>13s} {'principle':>9s} {'R52':>8s} {'R53 fine':>9s} {'k-w 2006':>9s} " + " ".join(f"{'R54 n' + str(n):>10s}" for n in NSIM))
    tab = {}
    for kind, lab in (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake")):
        A = [R[f"sim_{kind}_{alpha}_{n}"] for n in NSIM]
        t5 = T50[kind]; s53f = r53(f"sim_{kind}_ALPHA_3001").get("S", np.nan)
        tab[kind] = dict(principle=t5["principle"], R52=R52[kind], R53=s53f, komega=t5["komega"], R54=A[-1].get("S", np.nan),
                         R54_n=[a.get("S", np.nan) for a in A])
        lo_, hi_ = MEAS[kind]
        P(f"   {lab:22s} {lo_:.3f}-{hi_:.3f}   {t5['principle']:9.4f} {R52[kind]:8.4f} {s53f:9.4f} {t5['komega']:9.4f} "
          + " ".join(f"{a.get('S', np.nan):9.4f}{'' if a.get('conv') else '*'}" for a in A)
          + f"   (drift {', '.join(f'{100 * a.get('drift', np.nan):.2f}%' for a in A)})")
        for n, a in zip(NSIM, A):
            if "Lam" in a:
                P(f"      n {n}: 1% point xi {a['x01']:.2f}, sigma front xi {a['xi_front']:.2f}; Lambda at 1% point {a['Lam_x01']:.3f} = "
                  f"{a['Lam_x01'] / a['Lam_max']:.2f} of max {a['Lam_max']:.3f}; Lambda at xi 0,.25,.5,1,1.5,2: " + " ".join(f"{v:.3f}" for v in a["Lam"])
                  + "; N = nu_t/(U_s y_1/2): " + " ".join(f"{v:.4f}" for v in a["N"]))
    wm = R[f"wakemarch_carried_{alpha}"]
    P(f"   plane wake, marched in physical coordinates (cross-check): local S over y_1/2 3-7.5 / 7.5-15 / 15-30: "
      + (f"{wm['S_3-7.5']:.4f} / {wm['S_7.5-15']:.4f} / {wm['S_15-30']:.4f}" if "error" not in wm else wm["error"]))
    if "error" not in wm:
        P(f"      l/y_1/2 at xi 0, .5, 1, 1.5, 2: " + " ".join(f"{v:.3f}" for v in wm["l_over_yh"])
          + "   sigma/U_0^2: " + " ".join(f"{v:.4f}" for v in wm["sig_over_U0sq"])
          + "   deficit/U_0: " + " ".join(f"{v:.3f}" for v in wm["u_def"]))
    g = lambda q: q.get("S_0.5", np.nan)
    for r_ in (0.0, 0.6, 0.9):
        m54 = R[f"mix_carried_{alpha}_{r_}_801_0.01"]; m54f = R[f"mix_carried_{alpha}_{r_}_1601_0.005"]
        mp = g(r50("mix_principle_0.0_801_0.01")) if r_ == 0.6 else g(R53.get(f"mix_principle_{a53}_{r_}_801_0.01", {}))
        mk = g(r50("mix_komega_0.0_801_0.01")) if r_ == 0.6 else np.nan
        m53 = g(R53.get(f"mix_carried_{a53}_{r_}_801_0.01", {}))
        tab[f"mix{r_}"] = dict(principle=mp, R52=R52["mix"][r_], R53=m53, komega=mk, R54=g(m54f), R54_coarse=g(m54))
        P(f"   {'mixing layer r = %.1f' % r_:22s} {'0.06-0.11':>13s} {mp:9.4f} {R52['mix'][r_]:8.4f} {m53:9.4f} {mk:9.4f} "
          f"{g(m54):9.4f} (n 801, dx .01)  {g(m54f):9.4f} (n 1601, dx .005)   [R53 column: n 801]")
    w54 = R[f"wj_carried_{alpha}_0.005"]; w54f = R[f"wj_carried_{alpha}_0.0025"]
    w53 = R53.get(f"wj_carried_{a53}_0.005", {}); wp = R53.get(f"wj_principle_{a53}_0.005", {})
    gs = lambda q, k="S": q.get(k, np.nan)
    tab["wall_jet"] = dict(principle=gs(wp), R53=gs(w53), komega=gs(r50("wj_komega_0.0_0.005")), R54=gs(w54f), R54_coarse=gs(w54))
    P(f"   {'wall jet':22s} {'0.073-0.081':>13s} {gs(wp):9.4f} {R52['wall_jet']:>8s} {gs(w53):9.4f} {gs(r50('wj_komega_0.0_0.005')):9.4f}"
      f" {gs(w54):9.4f} (dx .005)  {gs(w54f):9.4f} (dx .0025)")
    P(f"   {'  wall jet y_m/y_1/2':22s} {'0.13-0.17':>13s} {gs(wp, 'ym'):9.3f} {R52['wall_jet_ym']:>8s} {gs(w53, 'ym'):9.3f}"
      f" {gs(r50('wj_komega_0.0_0.005'), 'ym'):9.3f} {gs(w54, 'ym'):9.3f} (dx .005)  {gs(w54f, 'ym'):9.3f} (dx .0025)")
    P(f"   wall-jet edge (1% point)/y_1/2: principle {gs(wp, 'Yhi'):.2f}, R53 not printed (machine-dependent, march not converged, Result 105), R54 {gs(w54f, 'Yhi'):.2f};"
      f" momentum drift (last 3/4) R54 {100 * gs(w54f, 'M_drift'):+.2f}%")
    P("")
    P("   Ratios (measured: wake/plane jet 0.71-0.98; round/plane jet 0.82-1.0)")
    for col in ("principle", "R52", "R53", "komega", "R54"):
        P(f"   {col:9s} wake/jet {tab['plane_wake'][col] / tab['plane_jet'][col]:.2f}   round/plane {tab['round_jet'][col] / tab['plane_jet'][col]:.2f}"
          + (f"   (R54 per grid n {', '.join(map(str, NSIM))}: wake/jet " + ", ".join(f"{w / p:.2f}" for w, p in zip(tab['plane_wake']['R54_n'], tab['plane_jet']['R54_n']))
             + "; round/plane " + ", ".join(f"{w / p:.2f}" for w, p in zip(tab['round_jet']['R54_n'], tab['plane_jet']['R54_n'])) + ")" if col == "R54" else ""))
    out["table_free"] = tab; out["apg"] = apg_tab
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
