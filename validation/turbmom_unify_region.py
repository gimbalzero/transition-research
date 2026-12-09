"""Result 56: an explicit region-size limit on the eddy viscosity -- unified scorecard.

Rule fixed before solving (reports/turbmom_results/R56.md, commit d322fcd):

    nu_t = min( l_w^2 |dU/dy| ,  Lambda W sqrt(tau_R) )

l_w the principle's uncapped wall length of the owning wall (inf where no wall owns the point); tau_R the
peak |tau| of the turbulent region and W its stress-weighted size (planar int|tau|dy/tau_R, mirrored at
symmetry planes and free-slip surfaces; axisymmetric sqrt(2 int|tau| r dr / tau_R)); tau the forcing-set /
momentum-balance stress. One new constant Lambda (replaces c), fixed on the ZPG boundary layer at
Re_theta 2001 (marched C_f equal to the DNS), then frozen for every row. kappa, A, p, q frozen.
Code: src/turbmom/sigma.py, closure="region" (lam=Lambda).  Columns principle / k-omega 2006 are read
from turbmom_unify_sigma.json and turbmom_unify_engulf.json, Results 52-54 from the Result 54 json and log.

    python validation/turbmom_unify_region.py            -> .log, .json   (cached per row in .cache.json)
    UNIFY_FRESH=1 python validation/turbmom_unify_region.py   (ignore the cache)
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
L_SCAN = [0.06, 0.08, 0.10, 0.12, 0.15, 0.20]
MEAS = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.060, 0.105),
        "mixing": (0.060, 0.110), "wall_jet": (0.073, 0.081)}
NSIM = (1001, 2001, 3001)
LSIM = {"plane_jet": 8.0, "round_jet": 20.0, "plane_wake": 8.0}      # similarity domain (xi = y/y_1/2)
R52 = {"zpg": [-5.6, -4.0, -2.0, -0.8, -0.2, 0.3, 0.5, 1.0, 1.1],
       "apg": {"b1n": [-11.8, -5.1, -2.1, -0.9, 0.2, 0.3, 0.6], "b2n": [-13.1, -3.0, 1.2, 5.3, 5.8, 5.0, 5.1],
               "m13n": [-12.0, -2.1, 0.0, 0.4, -0.2, -0.2, -1.5], "m16n": [-12.8, 0.8, 7.7, 8.5, 7.4, 5.9, 3.6],
               "m18n": [-13.1, 3.3, 17.4, 18.6, 18.2, 16.7, 7.3]}}


def load_cache():
    if os.environ.get("UNIFY_FRESH") == "1" or not CACHE.exists():
        return {}
    return json.loads(CACHE.read_text())


# ------------------------------------------------------------------------------------------------
# boundary layers
# ------------------------------------------------------------------------------------------------
def _zpg_inflow():
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    return B, y, u0


def _outer_diag(y, u, nut, ue, cap):
    """delta99, and at eta = 0.3, 0.5, 0.7, 0.9, 1.0 of the final station: nu_t/cap (1 = region-limited)
    and the mixing length l = sqrt(nu_t/|du/dy|) over kappa y."""
    k = int(np.argmax(u >= 0.99 * ue)); d99 = float(np.interp(0.99 * ue, [u[k - 1], u[k]], [y[k - 1], y[k]]))
    S = np.abs(np.gradient(u, y))
    lm = np.sqrt(nut / np.maximum(S, 1e-300))
    f = lambda e, a: float(np.interp(e * d99, y, a))
    es = (0.3, 0.5, 0.7, 0.9, 1.0)
    return dict(d99=d99, nut_cap=[f(e, nut) / cap for e in es],
                l_kappa_y=[f(e, lm) / (SG.CONST["kappa"] * e * d99) for e in es])


def job_zpg(args):
    lam, dxf = args
    B, y, u0 = _zpg_inflow()
    h, f = SG.march(y, u0, 1e12, "wall", 1.0, closure="region", lam=lam, dx_frac=dxf,
                    stop=lambda r: r is not None and r["theta"] > 4100)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    d = _outer_diag(f["y"], f["u"], f["nut"], 1.0, h[-1]["cap"])
    return dict(Re_theta=[q.meta["Re_theta"] for q in B[1:]],
                err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in B[1:]],
                picard_cap=int(sum(r["it"] >= 50 for r in h)), steps=len(h), Re_theta_end=float(Rt[-1]),
                W_d99=h[-1]["W"] / d["d99"], uR_ut=float(np.sqrt(h[-1]["tR"] / h[-1]["tw"])), outer=d)


XS = [600, 900, 1200, 1500, 1800, 2100, 2300]


def job_apg(args):
    case, lam = args
    d = np.load(HERE.parents[1] / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]; X0, X1 = 347.0, 2300.0
    j = int(np.argmin(np.abs(x[d["idx"]] - X0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue = lambda xs: float(np.interp(x0 + xs * nu, x, d["Ue"]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    h, f = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, closure="region", lam=lam, dx_frac=0.02)
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    dg = _outer_diag(f["y"], f["u"], f["nut"], ue((X1 - x0) / nu), h[-1]["cap"])
    return dict(err=[float(np.interp(xx, xm, cf) / c - 1) for xx, c in zip(XS, cf_les)],
                beta=[float(np.interp(xx, x, d["beta"])) for xx in XS],
                W_d99=h[-1]["W"] / dg["d99"], uR_ut=float(np.sqrt(h[-1]["tR"] / h[-1]["tw"])), outer=dg)


# ------------------------------------------------------------------------------------------------
# parallel flows
# ------------------------------------------------------------------------------------------------
def job_parallel(args):
    name, lam = args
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
    s = SG.parallel(yp, tau, 1.0, "symmetry", r, "region", lam=lam)
    peak = float(np.max(s0["nut"]) / (s["W"] * np.sqrt(s["tau_R"])))
    return dict(principle=score(s0["U"]), region=score(s["U"]), maxdiff_U=float(np.max(np.abs(s["U"] - s0["U"]))),
                frac_capped=s["frac_capped"], margin=peak)


KKH = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813),
       "CP3": (3000, 1.33e-3, 154, 17.7, 1.974)}


def job_kkh(args):
    case, lam = args
    Re, a, Rf, Rm, y0 = KKH[case]
    s = np.linspace(0, 1, 1201); y = 1 - np.cos(np.pi * s)
    out = dict(dns=dict(Rf=Rf, Rm=Rm, y0=y0))
    for cl in ("principle", "region"):
        def top(tf):
            return SG.parallel(y, tf - a * y, 1.0 / Re, "wall", None, cl, lam=lam)["U"][-1] - 1.0
        try:
            tf = brentq(top, a * 1.001, 0.05, xtol=1e-9)
            out[cl] = dict(Rf=float(np.sqrt(tf) * Re), Rm=float(np.sqrt(abs(tf - 2 * a)) * Re), y0=float(tf / a))
            if cl == "region":
                rr = SG.parallel(y, tf - a * y, 1.0 / Re, "wall", None, cl, lam=lam)
                out[cl]["frac_capped"] = rr["frac_capped"]
        except Exception as e:                                   # report, do not hide
            out[cl] = dict(err=repr(e)[:80])
    return out


# ------------------------------------------------------------------------------------------------
# free shear
# ------------------------------------------------------------------------------------------------
def job_sim(args):
    kind, lam, n, L = args
    r = SG.similarity(kind, "region", lam=lam, n=n, L=L, iters=400)
    return dict(S=r["S"], conv=r["converged"], iters=r["iters"], x01=r["x01"], W=r["W"],
                N=float(r["N"][0]), uR=float(np.sqrt(r["tau_R"])))


def job_wake_march(args):
    lam, = args
    yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    h, fin = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, closure="region", lam=lam, dx_frac=0.01,
                      umin_rel=1e-2, stop=lambda r: r is not None and r["yh"] > 30)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
    Sloc = np.gradient(yh, x) / U0
    out = {}
    for lo_, hi_ in ((3, 7.5), (7.5, 15), (15, 30)):
        k = (yh >= lo_) & (yh <= hi_); out[f"S_{lo_:g}-{hi_:g}"] = float(np.mean(Sloc[k]))
    yy = fin["y"] / yh[-1]
    out["u_def"] = [float(np.interp(v, yy, (1 - fin["u"]) / U0[-1])) for v in (0, 0.5, 1.0, 1.5, 2.0)]
    return out


def job_mixing(args):
    lam, r, n, dxf = args
    L0 = 0.6
    y = np.linspace(-1, 1, n) * L0; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    h, f = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, closure="region", lam=lam, dx_frac=dxf, remesh=True,
                    umin_rel=1e-2, stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659)
    x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
    Uc, Us = 0.5 * (1 + r), 1 - r
    out = {}
    for a in (0.25, 0.5):
        k = (dd >= a * dd[-1]) & (dd <= 2 * a * dd[-1]); out[f"S_{a}"] = float(Uc / Us * np.polyfit(x[k], dd[k], 1)[0])
    return out


def job_walljet(args):
    lam, dxf = args
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    xi = (y - ym0) / (yh0 - ym0)
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    h, f = SG.march(y, u0, 6e5, "wall", 0.0, closure="region", lam=lam, dx_frac=dxf, umin_rel=1e-2)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h])
    k = x > x[-1] / 2
    M = np.array([r["M"] for r in h])
    u = f["u"]; im = int(np.argmax(u)); j = im + int(np.argmax(u[im:] < 0.01 * u[im]))
    return dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]),
                Y01=float(f["y"][j] / h[-1]["yh"]), cf=float(2 * h[-1]["tw"] / h[-1]["um"] ** 2),
                M_drift=float(M[-1] / M[len(M) // 4] - 1), maxit=int(max(r["it"] for r in h[len(h) // 2:])),
                W_yh=float(h[-1]["W"] / h[-1]["yh"]), uR_um=float(np.sqrt(h[-1]["tR"]) / h[-1]["um"]),
                N=float(h[-1]["cap"] / (h[-1]["um"] * h[-1]["yh"])))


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
    """Lambda such that the marched ZPG C_f at Re_theta 2001 equals the DNS (designated case)."""
    scan = pool_map([(f"zpg_{a}_0.02", job_zpg, (a, 0.02)) for a in L_SCAN], cache)
    i01 = 2                                                   # Re_theta 2001 is the third scored station
    e = [scan[f"zpg_{a}_0.02"]["err"][i01] for a in L_SCAN]
    P("1. Calibration of Lambda on the designated case: ZPG boundary layer, marched C_f error at Re_theta 2001")
    P("   " + "  ".join(f"Lambda {a:g}: {100 * v:+.2f}%" for a, v in zip(L_SCAN, e)))
    k = next(i for i in range(len(L_SCAN) - 1) if e[i] < 0 <= e[i + 1])
    lo, hi, flo, fhi = L_SCAN[k], L_SCAN[k + 1], e[k], e[k + 1]
    for it in range(12):
        a = lo + (hi - lo) * (-flo) / (fhi - flo) if it % 2 == 0 else 0.5 * (lo + hi)   # regula falsi / bisection
        key = f"zpg_{round(a, 6)}_0.02"
        if key not in cache:
            cache[key] = _call(job_zpg, (round(a, 6), 0.02)); CACHE.write_text(json.dumps(cache))
        v = cache[key]["err"][i01]
        P(f"   iteration {it + 1}: Lambda {a:.5f}: {100 * v:+.3f}%")
        if v < 0:
            lo, flo = a, v
        else:
            hi, fhi = a, v
        if abs(v) < 5e-4:
            break
    lam = round(a, 6)
    P(f"   Lambda = {lam:.4f}  (|C_f error| at Re_theta 2001 = {100 * abs(v):.2f}%).  FROZEN for every row below.")
    return lam


def main():
    cache = load_cache()
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    P("Result 56 -- region-size limit on the eddy viscosity, unified scorecard")
    P("nu_t = min(l_w^2 |dU/dy|, Lambda W sqrt(tau_R));  constants frozen: "
      + ", ".join(f"{k}={v}" for k, v in SG.CONST.items() if k != "c") + "; c not used (no edge anywhere)")
    P("")
    lam = calibrate(cache, P)
    P("")
    J50 = json.loads((HERE.parent / "turbmom_unify_sigma.json").read_text())
    R50 = J50["rows"]; T50 = J50["table_free"]
    J54 = json.loads((HERE.parent / "turbmom_unify_engulf.json").read_text())
    R54r = J54["rows"]; a54 = J54["alpha"]; T54 = J54["table_free"]; A54 = J54["apg"]
    J53 = json.loads((HERE.parent / "turbmom_unify_length.json").read_text())
    R53 = J53["rows"]; a53 = J53["alpha"]
    PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
           "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
           "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
           "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
    jobs = [(f"par_{n}_{lam}", job_parallel, (n, lam)) for n in PAR]
    jobs += [(f"kkh_{c}_{lam}", job_kkh, (c, lam)) for c in KKH]
    jobs += [(f"zpg_{lam}_0.01", job_zpg, (lam, 0.01))]
    jobs += [(f"apg_{c}_{lam}", job_apg, (c, lam)) for c in ("b1n", "b2n", "m13n", "m16n", "m18n")]
    jobs += [(f"sim_{k}_{lam}_{n}_{LSIM[k]}", job_sim, (k, lam, n, LSIM[k])) for k in LSIM for n in NSIM]
    jobs += [(f"sim_{k}_{lam}_2001_{2 * LSIM[k]}", job_sim, (k, lam, 2001, 2 * LSIM[k])) for k in LSIM]
    jobs += [(f"wakemarch_{lam}", job_wake_march, (lam,))]
    jobs += [(f"mix_{lam}_{r}_{n}_{dx}", job_mixing, (lam, r, n, dx)) for r, n, dx in
             ((0.0, 801, 0.01), (0.6, 801, 0.01), (0.9, 801, 0.01), (0.0, 1601, 0.005), (0.6, 1601, 0.005), (0.9, 1601, 0.005))]
    jobs += [(f"wj_{lam}_{dx}", job_walljet, (lam, dx)) for dx in (0.005, 0.0025)]
    R = pool_map(jobs, cache)
    out = dict(lam=lam, rows=R)
    pct = lambda v: f"{100 * v:+6.1f}%" if isinstance(v, (float, int)) and np.isfinite(v) else "   n/a "
    r50 = lambda k: R50.get(k, {})
    r54 = lambda k: R54r.get(k.replace("ALPHA", str(a54)), {})

    P("2. Parallel flows: drag error vs DNS.  Columns: principle (= Result 52) | k-w 2006 | Result 54 | Result 56.")
    P("   margin = peak principle nu_t / (W sqrt(tau_R)): the limit is silent where margin < Lambda")
    for nme in PAR:
        r = R[f"par_{nme}_{lam}"]; q = r50(f"par_{nme}_0.1"); q54 = r54(f"par_{nme}_ALPHA")
        if "error" in r:
            P(f"   {nme:17s} ERROR {r['error']}"); continue
        P(f"   {nme:17s} {pct(r['principle'])} | {pct(q.get('komega', np.nan))} | {pct(q54.get('carried', np.nan))} | {pct(r['region'])}"
          f"   (R56 - principle {100 * (r['region'] - r['principle']):+5.2f} pt; margin {r['margin']:.4f}; capped fraction {r['frac_capped']:.2f};"
          f" max |dU+| {r['maxdiff_U']:.1e})")
    dP = {nme: 100 * (R[f"par_{nme}_{lam}"]["region"] - R[f"par_{nme}_{lam}"]["principle"]) for nme in PAR}
    for grp in ("channel", "pipe", "open_channel", "couette"):
        v = [d for k_, d in dP.items() if k_.startswith(grp) and not (grp == "channel" and k_.startswith("open"))]
        P(f"   {grp:13s} Result 56 minus principle: {min(v):+.2f} to {max(v):+.2f} points")
    P("")
    P("3. Couette-Poiseuille, KKH (Re_tau fixed wall / moving wall / zero-stress height y0/delta)")
    for c in KKH:
        r = R[f"kkh_{c}_{lam}"]; dn = r["dns"]; q50 = r50(f"kkh_{c}_0.1"); q54 = r54(f"kkh_{c}_ALPHA")
        cells = []
        for lab, qq in (("principle", r["principle"]), ("k-w", q50.get("komega", {})), ("R54", q54.get("carried", {})),
                        ("R56", r["region"])):
            cells.append(f"{lab}: " + ("ERR " + qq["err"] if "err" in qq else
                         f"{qq['Rf']:.1f} ({100 * (qq['Rf'] / dn['Rf'] - 1):+.1f}%) / {qq['Rm']:.1f} ({100 * (qq['Rm'] / dn['Rm'] - 1):+.1f}%) / {qq['y0']:.3f}"))
        P(f"   {c} DNS {dn['Rf']} / {dn['Rm']} / {dn['y0']} | " + " | ".join(cells)
          + (f"   (R56 capped fraction {r['region']['frac_capped']:.2f})" if "frac_capped" in r["region"] else ""))
    P("")
    P("4. ZPG boundary layer, marched from Re_theta 677 (DNS inflow); C_f error")
    z2 = cache[f"zpg_{lam}_0.02"]; z = R[f"zpg_{lam}_0.01"]
    zp = r50("zpg_principle_0.0_0.02")["err"]
    P("   Re_theta        " + " ".join(f"{t:7.0f}" for t in z2["Re_theta"]))
    for lab, ee in (("principle", zp), ("Result 52", [v / 100 for v in R52["zpg"]]),
                    ("k-w 2006", r50("zpg_komega_0.0_0.02")["err"]), ("Result 54", r54(f"zpg_ALPHA_0.02").get("err")),
                    ("Result 56", z2["err"]), ("R56 dx/2", z["err"])):
        P(f"   {lab:15s} " + (" ".join(f"{pct(e):>7s}" for e in ee) if ee else "n/a"))
    P(f"   Result 56 minus principle: " + " ".join(f"{100 * (a - b):+.1f}" for a, b in zip(z2["err"], zp)))
    P(f"   steps at the Picard cap (50): {z2['picard_cap']} of {z2['steps']};  final station Re_theta {z2['Re_theta_end']:.0f}:"
      f" W/delta99 {z2['W_d99']:.3f}, sqrt(tau_R)/u_tau {z2['uR_ut']:.3f}")
    o = z2["outer"]
    P("   final station, eta .3/.5/.7/.9/1.0: nu_t/(Lambda W sqrt(tau_R)) " + " ".join(f"{v:.2f}" for v in o["nut_cap"])
      + ";  l/(kappa y) " + " ".join(f"{v:.2f}" for v in o["l_kappa_y"]) + "   (principle's cap 1 - eta/1.118: 0.73 0.55 0.37 0.19 0.11)")
    P("")
    P("5. APG boundary layers (Bobke et al. 2017, held out), marched from x = 347 with the LES U_e(x); C_f error at x = 600 ... 2300")
    P("   x:              " + " ".join(f"{v:7d}" for v in XS))
    apg_tab = {}
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        e56 = R[f"apg_{case}_{lam}"]
        P(f"== {case}  beta(x): " + " ".join(f"{b:5.2f}" for b in e56.get("beta", [])))
        pr = r50(f"apg_{case}_principle_0.0").get("err")
        for lab, ee in (("principle", pr), ("Result 52", [v / 100 for v in R52["apg"][case]]),
                        ("k-w 2006", r50(f"apg_{case}_komega_0.0").get("err")), ("Result 54", A54.get(case)),
                        ("Result 56", e56.get("err"))):
            P(f"   {lab:13s} " + (" ".join(f"{pct(e):>7s}" for e in ee) if ee else "ERR " + str(e56.get("error"))))
        if "err" in e56:
            apg_tab[case] = e56["err"]
            P(f"   R56 - princ.  " + " ".join(f"{100 * (a - b):+6.1f} " for a, b in zip(e56["err"], pr)))
            o = e56["outer"]
            P(f"   x = 2300: W/delta99 {e56['W_d99']:.3f}, sqrt(tau_R)/u_tau {e56['uR_ut']:.2f}; eta .3/.5/.7/.9/1.0: nu_t/cap "
              + " ".join(f"{v:.2f}" for v in o["nut_cap"]) + ";  l/(kappa y) " + " ".join(f"{v:.2f}" for v in o["l_kappa_y"]))
    P("")
    P("6. Free shear.  S = dy_1/2/dx (jets), (U_inf/U_0) dy_1/2/dx (wake), (U_c/U_s) d(y_.9 - y_.1)/dx (mixing layer)")
    P(f"   {'flow':22s} {'measured':>13s} {'principle':>9s} {'R52':>8s} {'R53':>8s} {'k-w 2006':>9s} {'R54':>8s} "
      + " ".join(f"{'R56 n' + str(n):>9s}" for n in NSIM) + f" {'R56 2L':>8s}")
    tab = {}
    for kind, lab in (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake")):
        A = [R[f"sim_{kind}_{lam}_{n}_{LSIM[kind]}"] for n in NSIM]; A2 = R[f"sim_{kind}_{lam}_2001_{2 * LSIM[kind]}"]
        t4 = T54[kind]
        tab[kind] = dict(principle=t4["principle"], R52=t4["R52"], R53=t4["R53"], komega=t4["komega"], R54=t4["R54"],
                         R56=A[-1]["S"], R56_n=[a["S"] for a in A])
        lo_, hi_ = MEAS[kind]
        P(f"   {lab:22s} {lo_:.3f}-{hi_:.3f}   {t4['principle']:9.4f} {t4['R52']:8.4f} {t4['R53']:8.4f} {t4['komega']:9.4f} "
          f"{'n.c.':>8s} " + " ".join(f"{a['S']:8.4f}{'' if a['conv'] else '*'}" for a in A) + f" {A2['S']:8.4f}"
          + f"   (W/y_1/2 {A[-1]['W']:.3f}, sqrt(tau_R)/U_s {A[-1]['uR']:.4f}, N = nu_t/(U_s y_1/2) {A[-1]['N']:.4f}, 1% point {A[-1]['x01']:.2f})")
    wm = R[f"wakemarch_{lam}"]
    P(f"   plane wake, marched in physical coordinates (cross-check): local S over y_1/2 3-7.5 / 7.5-15 / 15-30: "
      + (f"{wm['S_3-7.5']:.4f} / {wm['S_7.5-15']:.4f} / {wm['S_15-30']:.4f}" if "error" not in wm else wm["error"])
      + (f";  deficit/U_0 at xi 0,.5,1,1.5,2: " + " ".join(f"{v:.3f}" for v in wm["u_def"]) + "  (Gaussian: 1 0.841 0.5 0.210 0.063)"
         if "error" not in wm else ""))
    g = lambda q: q.get("S_0.5", np.nan)
    for r_ in (0.0, 0.6, 0.9):
        m56 = R[f"mix_{lam}_{r_}_801_0.01"]; m56f = R[f"mix_{lam}_{r_}_1601_0.005"]
        t4 = T54[f"mix{r_}"]
        tab[f"mix{r_}"] = dict(principle=t4["principle"], R52=t4["R52"], R53=t4["R53"], komega=t4["komega"], R54=t4["R54"],
                               R56=g(m56f), R56_coarse=g(m56))
        P(f"   {'mixing layer r = %.1f' % r_:22s} {'0.06-0.11':>13s} {t4['principle']:9.4f} {t4['R52']:8.4f} {t4['R53']:8.4f} "
          f"{t4['komega']:9.4f} {t4['R54']:8.4f} {g(m56):8.4f} (n 801, dx .01)  {g(m56f):8.4f} (n 1601, dx .005)"
          f"   [S over the first half of the march: {m56f.get('S_0.25', np.nan):.4f}]")
    w56 = R[f"wj_{lam}_0.005"]; w56f = R[f"wj_{lam}_0.0025"]
    t4 = T54["wall_jet"]
    gs = lambda q, k="S": q.get(k, np.nan)
    tab["wall_jet"] = dict(principle=t4["principle"], R53=t4["R53"], komega=t4["komega"], R54=t4["R54"], R56=gs(w56f), R56_coarse=gs(w56),
                           ym=gs(w56f, "ym"), ym_coarse=gs(w56, "ym"))
    P(f"   {'wall jet':22s} {'0.073-0.081':>13s} {t4['principle']:9.4f} {'.065-.075':>8s} {t4['R53']:8.4f} {t4['komega']:9.4f} {t4['R54']:8.4f}"
      f" {gs(w56):8.4f} (dx .005)  {gs(w56f):8.4f} (dx .0025)")
    wp53 = R53.get(f"wj_principle_{a53}_0.005", {}); w53 = R53.get(f"wj_carried_{a53}_0.005", {})
    wk = r50("wj_komega_0.0_0.005"); w54r = r54("wj_carried_ALPHA_0.0025")
    P(f"   {'  wall jet y_m/y_1/2':22s} {'0.13-0.17':>13s} {gs(wp53, 'ym'):9.3f} {'.111-.127':>8s} {gs(w53, 'ym'):8.3f} {gs(wk, 'ym'):9.3f}"
      f" {gs(w54r, 'ym'):8.3f} {gs(w56, 'ym'):8.3f} (dx .005)  {gs(w56f, 'ym'):8.3f} (dx .0025)")
    if "error" not in w56f:
        P(f"   wall jet (dx .0025): 1% point/y_1/2 {w56f['Y01']:.2f}, W/y_1/2 {w56f['W_yh']:.3f}, sqrt(tau_R)/U_m {w56f['uR_um']:.4f},"
          f" outer N = nu_t/(U_m y_1/2) {w56f['N']:.4f}, C_f {w56f['cf']:.5f}, momentum drift (last 3/4) {100 * w56f['M_drift']:+.2f}%")
    P("")
    P("   Ratios (measured: wake/plane jet 0.55-1.05 with the Result 55 wake range; round/plane jet 0.82-1.0)")
    for col in ("principle", "R52", "R53", "komega", "R56"):
        P(f"   {col:9s} wake/jet {tab['plane_wake'][col] / tab['plane_jet'][col]:.2f}   round/plane {tab['round_jet'][col] / tab['plane_jet'][col]:.2f}")
    P("   R54: undefined (no jet solution)")
    out["table_free"] = tab; out["apg"] = apg_tab
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
