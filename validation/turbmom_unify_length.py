"""Result 53: the eddy length as a carried field -- unified scorecard.

Rule fixed before solving (reports/Turbulent momentum transport plan.md, Result 53; commit 73afeaf):

    u dsigma/dx + v dsigma/dy = l sqrt(sigma) S^2 - sigma^(3/2)/l + (1/m) d/dy(m C l sqrt(sigma) dsigma/dy)
    u dl/dx + (v + v_s) dl/dy = alpha sqrt(sigma) (1 - l/l_w),   v_s = F_sigma/sigma = -2 C l d sqrt(sigma)/dy
    nu_t = l sqrt(sigma);   l_w = D kappa d_w tau^p (r/r_w)^q (owning wall; inf where no wall owns the point)

C = 0.1 (Result 50); one new constant alpha, fixed on the ZPG boundary layer at Re_theta 2001 (marched C_f
equal to the DNS), then frozen for every row.  Code: src/turbmom/sigma.py, option closure="carried".
Columns principle / Result 50 / k-omega 2006 are read from turbmom_unify_sigma.json (same solvers),
Result 52 from turbmom_unify_boundary.log.

    python validation/turbmom_unify_length.py            -> .log, .json   (cached per row in .cache.json)
    UNIFY_FRESH=1 python validation/turbmom_unify_length.py   (ignore the cache)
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
MEAS = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.070, 0.100),
        "mixing": (0.060, 0.110), "wall_jet": (0.073, 0.081)}
SIM = dict(inner=2, relax=0.2, iters=4000)       # similarity iteration for the carried length (amendment 1)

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
    h, f = SG.march(y, u0, 1e12, "wall", 1.0, closure="carried", C=C, alpha=alpha, dx_frac=dxf, sig0=s0, l0=l0,
                    stop=lambda r: r is not None and r["theta"] > 4100)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    out = dict(Re_theta=[q.meta["Re_theta"] for q in B[1:]],
               err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in B[1:]],
               picard_cap=int(sum(r["it"] >= 50 for r in h)), steps=len(h))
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
                    sig0=sa, l0=la)
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    return dict(err=[float(np.interp(xx, xm, cf) / c - 1) for xx, c in zip(XS, cf_les)],
                beta=[float(np.interp(xx, x, d["beta"])) for xx in XS])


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
    s = SG.parallel(yp, tau, 1.0, "symmetry", r, "carried", C, alpha=alpha)
    rat = s["l"] / np.maximum(s["lw"], 1e-300)
    core = (eta > 0.3) & (eta < 0.9); buf = (yp > 3) & (yp < 40)
    return dict(principle=score(s0["U"]), carried=score(s["U"]), iters=s["iters"],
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
        return SG.parallel(y, tf - a * y, 1.0 / Re, "wall", None, "carried", C, alpha=alpha)["U"][-1] - 1.0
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
    r = SG.similarity(kind, "carried", C, alpha=alpha, n=n, **SIM)
    xi = r["xi"]
    return dict(S=r["S"], conv=r["converged"], drift=r["S_drift"], iters=r["iters"], x01=r["x01"],
                Lam=[float(np.interp(v, xi, r["Lam"])) for v in (0, 0.25, 0.5, 1.0, 1.5, 2.0)],
                Sig=[float(np.interp(v, xi, r["Sig"])) for v in (0, 0.25, 0.5, 1.0, 1.5, 2.0)],
                Sig_peak=float(np.max(r["Sig"])))


def job_wake_march(args):
    cl, alpha = args
    yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    kw = dict(alpha=alpha) if cl == "carried" else {}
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
    kw = dict(alpha=alpha) if cl == "carried" else {}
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
    kw = dict(alpha=alpha) if cl == "carried" else {}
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
    # 1.3 points (nightly CI, 2026-12-12: -19.09/-16.36 on one, -18.95/-15.02 on another), so it is not printed.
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
        P(f"   iteration {it + 1}: alpha {a:.5f}: {100 * v:+.3f}%")
        if v < 0:
            lo, flo = a, v
        else:
            hi, fhi = a, v
        if abs(v) < 5e-4:
            break
    alpha = round(a, 6)
    P(f"   alpha = {alpha:.4f}  (|C_f error| at Re_theta 2001 = {100 * abs(v):.2f}%).  FROZEN for every row below.")
    return alpha


def main():
    cache = load_cache()
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    P("Result 53 -- carried eddy length, unified scorecard")
    P("constants frozen: " + ", ".join(f"{k}={v}" for k, v in SG.CONST.items() if k != "c") + f", C={C} (Result 50); c not used")
    P("")
    alpha = calibrate(cache, P)
    P("")
    R50 = json.loads((HERE.parent / "turbmom_unify_sigma.json").read_text())["rows"]
    PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
           "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
           "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
           "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
    jobs = [(f"par_{n}_{alpha}", job_parallel, (n, alpha)) for n in PAR]
    jobs += [(f"kkh_{c}_{alpha}", job_kkh, (c, alpha)) for c in KKH]
    jobs += [(f"zpg_{alpha}_0.01", job_zpg, (alpha, 0.01))]
    jobs += [(f"apg_{c}_{alpha}", job_apg, (c, alpha)) for c in ("b1n", "b2n", "m13n", "m16n", "m18n")]
    jobs += [(f"sim_{k}_{alpha}_{n}", job_sim, (k, alpha, n)) for k in ("plane_jet", "round_jet", "plane_wake")
             for n in (1001, 3001)]
    jobs += [(f"wakemarch_{cl}_{alpha}", job_wake_march, (cl, alpha)) for cl in ("carried",)]
    jobs += [(f"mix_{cl}_{alpha}_{r}_{n}_{dx}", job_mixing, (cl, alpha, r, n, dx)) for cl, r, n, dx in
             (("carried", 0.0, 801, 0.01), ("carried", 0.6, 801, 0.01), ("carried", 0.9, 801, 0.01),
              ("carried", 0.6, 1601, 0.005), ("principle", 0.0, 801, 0.01), ("principle", 0.9, 801, 0.01))]
    jobs += [(f"wj_{cl}_{alpha}_{dx}", job_walljet, (cl, alpha, dx)) for cl, dx in
             (("carried", 0.005), ("carried", 0.0025), ("principle", 0.005))]
    R = pool_map(jobs, cache)
    out = dict(alpha=alpha, rows=R)
    pct = lambda v: f"{100 * v:+6.1f}%" if isinstance(v, (float, int)) and np.isfinite(v) else "   n/a "
    rr = lambda k: R50.get(k, {})

    P(f"2. Parallel flows: drag error vs DNS.  Columns: principle | Result 50 (sigma, C = 0.1) | Result 52 (= principle,")
    P(f"   identity) | k-w 2006 | Result 53.  Diagnostics of Result 53: l/l_w in the core (eta 0.3-0.9) min/max,")
    P(f"   at eta 0.5, maximum in the buffer layer (y+ 3-40); Couette: at the centre (mid-gap kink)")
    for n in PAR:
        r = R[f"par_{n}_{alpha}"]; q = rr(f"par_{n}_0.1")
        if "error" in r:
            P(f"   {n:17s} ERROR {r['error']}"); continue
        extra = f"  centre {r['l_lw_centre']:.4f}" if np.isfinite(r["l_lw_centre"]) else ""
        P(f"   {n:17s} {pct(r['principle'])} | {pct(q.get('sigma', np.nan))} | {pct(r['principle'])} | {pct(q.get('komega', np.nan))}"
          f" | {pct(r['carried'])}   l/l_w core {r['l_lw_core_min']:.3f}-{r['l_lw_core_max']:.3f}, eta .5 {r['l_lw_eta05']:.3f},"
          f" buffer max {r['l_lw_buffer_max']:.3f}{extra}")
    dP = [100 * (R[f"par_{n}_{alpha}"]["carried"] - R[f"par_{n}_{alpha}"]["principle"]) for n in PAR]
    P(f"   Result 53 minus principle: {min(dP):+.2f} to {max(dP):+.2f} points")
    P("")
    P("3. Couette-Poiseuille, KKH (Re_tau fixed wall / moving wall / zero-stress height y0/delta)")
    for c in KKH:
        r = R[f"kkh_{c}_{alpha}"]; dn = r["dns"]; q50 = rr(f"kkh_{c}_0.1")
        cells = []
        for lab, qq in (("principle", q50.get("principle", {})), ("R50", q50.get("sigma", {})), ("k-w", q50.get("komega", {})),
                        ("R53", r["carried"])):
            cells.append(f"{lab}: " + ("ERR " + qq["err"] if "err" in qq else
                         f"{qq['Rf']:.1f} ({100 * (qq['Rf'] / dn['Rf'] - 1):+.1f}%) / {qq['Rm']:.1f} ({100 * (qq['Rm'] / dn['Rm'] - 1):+.1f}%) / {qq['y0']:.3f}"))
        P(f"   {c} DNS {dn['Rf']} / {dn['Rm']} / {dn['y0']} | " + " | ".join(cells))
    P("")
    P("4. ZPG boundary layer, marched from Re_theta 677 (DNS inflow: sigma = -uv, l = DNS mixing length); C_f error")
    z = R[f"zpg_{alpha}_0.01"]; z2 = cache[f"zpg_{alpha}_0.02"]
    P("   Re_theta        " + " ".join(f"{t:7.0f}" for t in z["Re_theta"]))
    for lab, ee in (("principle", rr("zpg_principle_0.0_0.02")["err"]), ("Result 50", rr("zpg_sigma_0.1_0.02")["err"]),
                    ("Result 52", [v / 100 for v in R52["zpg"]]), ("k-w 2006", rr("zpg_komega_0.0_0.02")["err"]),
                    ("Result 53", z2["err"]), ("R53 dx/2", z["err"])):
        P(f"   {lab:15s} " + " ".join(f"{pct(e):>7s}" for e in ee))
    P(f"   Result 53 minus principle: " + " ".join(f"{100 * (a - b):+.1f}" for a, b in zip(z2["err"], rr("zpg_principle_0.0_0.02")["err"])))
    P(f"   (Result 52's column is on bl.march with snapped delta99, its own principle column there: -5.2 -4.0 -2.0 -0.7 +0.0 +0.6 +0.8 +1.3 +1.4)")
    # the count differs between machines (7 or 5 of 3326), so only its presence is printed
    P(f"   steps at the Picard cap (50): {'some' if z2['picard_cap'] else 'none'} of {z2['steps']} (count machine-dependent)")
    P("")
    P("5. APG boundary layers (Bobke et al. 2017, held out), marched from x = 347 with the LES U_e(x); C_f error at x = 600 ... 2300")
    P("   x:              " + " ".join(f"{v:7d}" for v in XS))
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        e53 = R[f"apg_{case}_{alpha}"]
        P(f"== {case}  beta(x): " + " ".join(f"{b:5.2f}" for b in e53.get("beta", [])))
        for lab, ee in (("principle", rr(f"apg_{case}_principle_0.0").get("err")), ("Result 50", rr(f"apg_{case}_sigma_0.1").get("err")),
                        ("Result 52", [v / 100 for v in R52["apg"][case]]), ("k-w 2006", rr(f"apg_{case}_komega_0.0").get("err")),
                        ("Result 53", e53.get("err"))):
            P(f"   {lab:13s} " + (" ".join(f"{pct(e):>7s}" for e in ee) if ee else "ERR " + str(e53.get("error"))))
        if "err" in e53:
            P(f"   R53 - princ.  " + " ".join(f"{100 * (a - b):+6.1f} " for a, b in zip(e53["err"], rr(f"apg_{case}_principle_0.0")["err"])))
    P("")
    P("6. Free shear.  S = dy_1/2/dx (jets), (U_inf/U_0) dy_1/2/dx (wake), (U_c/U_s) d(y_.9 - y_.1)/dx (mixing layer)")
    P(f"   {'flow':22s} {'measured':>13s} {'principle':>9s} {'R50':>8s} {'R52':>8s} {'k-w 2006':>9s} {'R53':>8s} {'R53 fine':>9s}")
    tab = {}
    T50 = json.loads((HERE.parent / "turbmom_unify_sigma.json").read_text())["table_free"]
    for kind, lab in (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake")):
        a1 = R[f"sim_{kind}_{alpha}_1001"]; a3 = R[f"sim_{kind}_{alpha}_3001"]
        t5 = T50[kind]
        tab[kind] = dict(principle=t5["principle"], R50=t5["sigma"], R52=R52[kind], komega=t5["komega"], R53=a1.get("S", np.nan))
        lo_, hi_ = MEAS[kind]
        P(f"   {lab:22s} {lo_:.3f}-{hi_:.3f}   {t5['principle']:9.4f} {t5['sigma']:8.4f} {R52[kind]:8.4f} {t5['komega']:9.4f}"
          f" {a1.get('S', np.nan):8.4f}{'' if a1.get('conv') else '*'} {a3.get('S', np.nan):9.4f}{'' if a3.get('conv') else '*'}"
          f"   (drift {100 * a1.get('drift', np.nan):.2f}%, it {a1.get('iters')})")
        if "Lam" in a1:
            P(f"      Lambda = l/y_1/2 at xi 0, .25, .5, 1, 1.5, 2: " + " ".join(f"{v:.3f}" for v in a1["Lam"])
              + "   Sigma: " + " ".join(f"{v:.4f}" for v in a1["Sig"]))
    wm = R[f"wakemarch_carried_{alpha}"]
    P(f"   plane wake, marched in physical coordinates (cross-check): local S over y_1/2 3-7.5 / 7.5-15 / 15-30: "
      + (f"{wm['S_3-7.5']:.4f} / {wm['S_7.5-15']:.4f} / {wm['S_15-30']:.4f}" if "error" not in wm else wm["error"]))
    if "error" not in wm:
        P(f"      l/y_1/2 at xi 0, .5, 1, 1.5, 2: " + " ".join(f"{v:.3f}" for v in wm["l_over_yh"])
          + "   sigma/U_0^2: " + " ".join(f"{v:.4f}" for v in wm["sig_over_U0sq"])
          + "   deficit/U_0: " + " ".join(f"{v:.3f}" for v in wm["u_def"]))
    P(f"   (principle and Result 50 wake marches: 0.0684 and 0.0573, turbmom_unify_sigma.log)")
    g = lambda q: q.get("S_0.5", np.nan)
    for r_ in (0.0, 0.6, 0.9):
        m53 = R[f"mix_carried_{alpha}_{r_}_801_0.01"]
        if r_ == 0.6:
            mp, m50, mk = g(rr("mix_principle_0.0_801_0.01")), g(rr("mix_sigma_0.1_801_0.01")), g(rr("mix_komega_0.0_801_0.01"))
            fine = g(R[f"mix_carried_{alpha}_0.6_1601_0.005"])
        else:
            mp, m50, mk, fine = g(R[f"mix_principle_{alpha}_{r_}_801_0.01"]), np.nan, np.nan, np.nan
        tab[f"mix{r_}"] = dict(principle=mp, R50=m50, R52=R52["mix"][r_], komega=mk, R53=g(m53))
        P(f"   {'mixing layer r = %.1f' % r_:22s} {'0.06-0.11':>13s} {mp:9.4f} {m50:8.4f} {R52['mix'][r_]:8.4f} {mk:9.4f} {g(m53):8.4f} {fine:9.4f}"
          f"   (marched; R52 in similarity form, its principle there {R52['mix_principle_sim'][r_]:.4f})")
    w53 = R[f"wj_carried_{alpha}_0.005"]; w53f = R[f"wj_carried_{alpha}_0.0025"]; wp = R[f"wj_principle_{alpha}_0.005"]
    gs = lambda q, k="S": q.get(k, np.nan)
    tab["wall_jet"] = dict(principle=gs(wp), R50=gs(rr("wj_sigma_0.1_0.005")), komega=gs(rr("wj_komega_0.0_0.005")), R53=gs(w53))
    P(f"   {'wall jet':22s} {'0.073-0.081':>13s} {gs(wp):9.4f} {gs(rr('wj_sigma_0.1_0.005')):8.4f} {R52['wall_jet']:>8s} {gs(rr('wj_komega_0.0_0.005')):9.4f}"
      f" {gs(w53):8.4f} {gs(w53f):9.4f}   (marched, inertia floor 1e-2; fine = dx/2)")
    P(f"   {'  wall jet y_m/y_1/2':22s} {'0.13-0.17':>13s} {gs(wp, 'ym'):9.3f} {gs(rr('wj_sigma_0.1_0.005'), 'ym'):8.3f} {R52['wall_jet_ym']:>8s}"
      f" {gs(rr('wj_komega_0.0_0.005'), 'ym'):9.3f} {gs(w53, 'ym'):8.3f} {gs(w53f, 'ym'):9.3f}")
    # R53's wall-jet march is not converged at the Picard cap (Result 105): its edge and drift read 1.33 and -4.64%
    # on one machine, 1.75 and -4.08% on another (verification.md, 2026-12-09), so they are not printed as numbers.
    P(f"   wall-jet edge/y_1/2: principle {gs(wp, 'Yhi'):.2f}; R53 edge and momentum drift: NOT REPRODUCIBLE across machines"
      " (march not converged, Result 105), not printed")
    P("")
    P("   Ratios (measured: wake/plane jet 0.71-0.98; round/plane jet 0.82-1.0)")
    for col in ("principle", "R50", "R52", "komega", "R53"):
        P(f"   {col:9s} wake/jet {tab['plane_wake'][col] / tab['plane_jet'][col]:.2f}   round/plane {tab['round_jet'][col] / tab['plane_jet'][col]:.2f}")
    out["table_free"] = tab
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
