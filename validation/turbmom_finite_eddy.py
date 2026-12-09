"""Result 57: finite eddies driven by the velocity difference across their span -- unified scorecard.

Rule fixed before solving (reports/turbmom_results/R57.md; commit 733b951):

    nu_t = C_e l^2 u_e / (2 s),   s = l/kappa,   u_e = 2 sqrt(3) sigma_U,   sigma_U = r.m.s. of U over [y - s, y + s]

l is the principle's own length (wall flows: D kappa d_w min(tau^p (r/r_w)^q, 1 - d_w/Y_e); free shear: Result 18's
kappa H(edges) (r/r_e)^q).  One new constant C_e, fixed on the channel at Re_tau 2000 (drag = DNS), then frozen.
Code: src/turbmom/finite_eddy.py and option fe= of the 'principle' closure in src/turbmom/sigma.py (parallel(),
march(), similarity()).  Principle and k-omega 2006 boundary-layer columns are read from turbmom_unify_sigma.json
(same solvers), Result 52 from turbmom_unify_boundary.log.

    python validation/turbmom_finite_eddy.py            -> .log, .json   (cached per row in .cache.json)
    UNIFY_FRESH=1 python validation/turbmom_finite_eddy.py   (ignore the cache)
"""
import json, os, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG, rans1d, bl, finite_eddy as FE  # noqa: E402
from turbmom.data import load_all, bulk_velocity  # noqa: E402

HERE = Path(__file__).resolve()
CACHE = HERE.with_suffix(".cache.json")
KAPPA = SG.CONST["kappa"]
MEAS = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.060, 0.105),
        "mixing": (0.060, 0.110), "wall_jet": (0.073, 0.081), "wall_jet_ym": (0.13, 0.17),
        "wake_jet": (0.55, 1.05), "round_plane": (0.82, 1.0)}
NSIM = (1001, 2001, 3001)
CE_LOG = 1.0 / np.sqrt(3.0)                      # analytic log-layer value (sensitivity column only)
SPAN_SCAN = (0.25, 0.5, 1.0, 1.0 / KAPPA)        # disclosed amendment: C_e = 1, span ratio a = s/l
PAR = ["channel186", "channel550", "channel934", "channel2000", "channel4179",
       "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
       "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
       "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"]
R52 = {"zpg": [-5.6, -4.0, -2.0, -0.8, -0.2, 0.3, 0.5, 1.0, 1.1],
       "apg": {"b1n": [-11.8, -5.1, -2.1, -0.9, 0.2, 0.3, 0.6], "b2n": [-13.1, -3.0, 1.2, 5.3, 5.8, 5.0, 5.1],
               "m13n": [-12.0, -2.1, 0.0, 0.4, -0.2, -0.2, -1.5], "m16n": [-12.8, 0.8, 7.7, 8.5, 7.4, 5.9, 3.6],
               "m18n": [-13.1, 3.3, 17.4, 18.6, 18.2, 16.7, 7.3]},
       "plane_jet": 0.1052, "round_jet": 0.0533, "plane_wake": 0.0663, "mix": {0.0: 0.0631, 0.6: 0.0711, 0.9: 0.0721}}


def FEd(fe):
    """job argument (Ce, span) or None -> option dict"""
    return None if fe is None else (dict(Ce=fe[0], span=fe[1]) if fe[1] else dict(Ce=fe[0]))


def load_cache():
    if os.environ.get("UNIFY_FRESH") == "1" or not CACHE.exists():
        return {}
    return json.loads(CACHE.read_text())


# ------------------------------------------------------------------------------------------------
# parallel flows
# ------------------------------------------------------------------------------------------------
def _case(name):
    if name == "channel186":
        return [q for q in load_all(channel_re_from_grid=True) if q.geometry == "channel" and q.Re_tau < 200][0]
    return {q.name: q for q in load_all()}[name]


def _par_solve(p, fe):
    g = "channel" if p.geometry == "open_channel" else p.geometry
    yp = rans1d.grid(p.Re_tau); eta = yp / p.Re_tau
    tau = np.ones_like(eta) if g == "couette" else 1 - eta
    r = (p.Re_tau - yp) if g == "pipe" else None
    s = SG.parallel(yp, tau, 1.0, "symmetry", r, "principle", fe=FEd(fe))
    err = rans1d.compare(p, dict(yp=yp, U=s["U"], Ub=bulk_velocity(g, yp, s["U"], p.Re_tau), Uc=s["U"][-1]))["Cf_err"]
    return err, s, yp, eta


def job_parallel(args):
    name, fe = args
    p = _case(name)
    e0, s0, yp, eta = _par_solve(p, None)
    e1, s1, _, _ = _par_solve(p, fe)
    rat = s1["nut"] / np.maximum(s0["nut"], 1e-300)
    pts_p = [5, 10, 20, 30, 50, 100, 300]
    pts_e = [0.3, 0.5, 0.8, 0.95]
    return dict(principle=e0, fe=e1, iters=s1["iters"],
                nut_ratio_yp=[float(np.interp(v, yp, rat)) if v < 0.5 * p.Re_tau else np.nan for v in pts_p],
                nut_ratio_eta=[float(np.interp(v, eta, rat)) for v in pts_e],
                dUc=float(s1["U"][-1] - s0["U"][-1]))


KKH = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813),
       "CP3": (3000, 1.33e-3, 154, 17.7, 1.974)}


def job_kkh(args):
    case, fe = args
    Re, a, Rf, Rm, y0 = KKH[case]
    s = np.linspace(0, 1, 1201); y = 1 - np.cos(np.pi * s)
    out = dict(dns=dict(Rf=Rf, Rm=Rm, y0=y0))
    for lab, f in (("principle", None), ("fe", fe)):
        def top(tf):
            return SG.parallel(y, tf - a * y, 1.0 / Re, "wall", None, "principle", fe=FEd(f))["U"][-1] - 1.0
        try:
            tf = brentq(top, a * 1.001, 0.05, xtol=1e-9)
            out[lab] = dict(Rf=float(np.sqrt(tf) * Re), Rm=float(np.sqrt(abs(tf - 2 * a)) * Re), y0=float(tf / a))
        except Exception as e:                                   # report, do not hide
            out[lab] = dict(err=repr(e)[:80])
    return out


# ------------------------------------------------------------------------------------------------
# boundary layers
# ------------------------------------------------------------------------------------------------
def _zpg_inflow():
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    return B, y, u0


def job_zpg(args):
    fe, dxf = args
    B, y, u0 = _zpg_inflow()
    h, f = SG.march(y, u0, 1e12, "wall", 1.0, closure="principle", dx_frac=dxf, fe=FEd(fe),
                    stop=lambda r: r is not None and r["theta"] > 4100)
    Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
    return dict(Re_theta=[q.meta["Re_theta"] for q in B[1:]],
                err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in B[1:]],
                picard_cap=int(sum(r["it"] >= 50 for r in h)), steps=len(h))


XS = [600, 900, 1200, 1500, 1800, 2100, 2300]


def job_apg(args):
    case, fe = args
    d = np.load(HERE.parents[1] / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]; X0, X1 = 347.0, 2300.0
    j = int(np.argmin(np.abs(x[d["idx"]] - X0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue = lambda xs: float(np.interp(x0 + xs * nu, x, d["Ue"]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    h, f = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, closure="principle", dx_frac=0.02, fe=FEd(fe))
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    return dict(err=[float(np.interp(xx, xm, cf) / c - 1) for xx, c in zip(XS, cf_les)],
                beta=[float(np.interp(xx, x, d["beta"])) for xx in XS])


# ------------------------------------------------------------------------------------------------
# free shear
# ------------------------------------------------------------------------------------------------
def job_sim(args):
    kind, fe, n = args
    r = SG.similarity(kind, "principle", n=n, iters=1500, fe=FEd(fe))
    xi = r["xi"]; N = r["N"]
    pts = (0.0, 0.25, 0.5, 1.0, 1.5, 2.0)
    return dict(S=r["S"], conv=r["converged"], iters=r["iters"], x01=r["x01"], xe=r["xe"],
                N=[float(np.interp(v, xi, N)) for v in pts], N_max=float(N[r["f"] > 0.01].max()),
                xi_Nmax=float(xi[int(np.argmax(N * (r["f"] > 0.01)))]))


def job_wake_march(args):
    fe, = args
    yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    h, fin = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, closure="principle", dx_frac=0.01,
                      umin_rel=1e-2, stop=lambda r: r is not None and r["yh"] > 30, fe=FEd(fe))
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
    Sloc = np.gradient(yh, x) / U0
    out = {}
    for lo_, hi_ in ((3, 7.5), (7.5, 15), (15, 30)):
        k = (yh >= lo_) & (yh <= hi_); out[f"S_{lo_:g}-{hi_:g}"] = float(np.mean(Sloc[k]))
    return out


def job_mixing(args):
    fe, r, n, dxf = args
    L0 = 0.6
    y = np.linspace(-1, 1, n) * L0; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    h, f = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, closure="principle", dx_frac=dxf, remesh=True,
                    umin_rel=1e-2, stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659, fe=FEd(fe))
    x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
    Uc, Us = 0.5 * (1 + r), 1 - r
    out = {}
    for a in (0.25, 0.5):
        k = (dd >= a * dd[-1]) & (dd <= 2 * a * dd[-1]); out[f"S_{a}"] = float(Uc / Us * np.polyfit(x[k], dd[k], 1)[0])
    return out


def job_walljet(args):
    fe, dxf = args
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    xi = (y - ym0) / (yh0 - ym0)
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    h, f = SG.march(y, u0, 6e5, "wall", 0.0, closure="principle", dx_frac=dxf, umin_rel=1e-2, fe=FEd(fe))
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h])
    k = x > x[-1] / 2
    M = np.array([r["M"] for r in h])
    return dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=float(h[-1]["ym"] / h[-1]["yh"]),
                Yhi=float(h[-1]["Yhi"] / h[-1]["yh"]), M_drift=float(M[-1] / M[len(M) // 4] - 1),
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


def main():
    cache = load_cache()
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    pct = lambda v: f"{100 * v:+6.1f}%" if isinstance(v, (float, int)) and np.isfinite(v) else "   n/a "
    P("Result 57 -- finite eddies driven by the r.m.s. velocity difference across their span, unified scorecard")
    P("nu_t = C_e l^2 u_e/(2s), s = l/kappa, u_e = 2 sqrt(3) rms(U over [y-s, y+s]); l = the principle's length, unchanged")
    P("constants frozen: " + ", ".join(f"{k}={v}" for k, v in SG.CONST.items()) + "; one new constant C_e")
    P("")
    P("0. Curvature of a log profile over the span (y +- eps y): nu_t/nu_principle = C_e R(eps)")
    P("   eps " + " ".join(f"{e:6.2f}" for e in (0.1, 0.2, 0.3, 0.5, 0.64, 0.8, 0.9, 0.99, 1.0)))
    P("   R   " + " ".join(f"{FE.ratio_log(e):6.3f}" for e in (0.1, 0.2, 0.3, 0.5, 0.64, 0.8, 0.9, 0.99, 1.0))
      + f"   (eps = 1: std of ln t on [0, 2] = 1 exactly, R = sqrt 3; C_e = 1/sqrt 3 = {CE_LOG:.4f} is the log law)")
    P("")
    # 1. calibration (designated case: channel Re_tau 2000, drag = DNS)
    p2000 = _case("channel2000")
    scan = [0.5, 0.6, 0.7, 0.8, 1.0]
    es = [_par_solve(p2000, (c, None))[0] for c in scan]
    P("1. Calibration of C_e on the designated case, channel Re_tau 2000 (drag error vs DNS; principle "
      f"{100 * _par_solve(p2000, None)[0]:+.2f}%)")
    P("   " + "  ".join(f"C_e {c:g}: {100 * e:+.2f}%" for c, e in zip(scan, es)))
    Ce = round(brentq(lambda c: _par_solve(p2000, (c, None))[0], 0.5, 1.0, xtol=1e-7), 5)
    P(f"   C_e = {Ce:.5f}  (drag error {100 * _par_solve(p2000, (Ce, None))[0]:+.3f}%); 1/sqrt 3 = {CE_LOG:.5f}.  FROZEN for every row below.")
    P("")
    FEr = (Ce, None); FEl = (round(CE_LOG, 6), None)
    J50 = json.loads((HERE.parent / "turbmom_unify_sigma.json").read_text()); R50 = J50["rows"]; T50 = J50["table_free"]
    jobs = [(f"par_{n}_{FEr}", job_parallel, (n, FEr)) for n in PAR]
    jobs += [(f"kkh_{c}_{FEr}", job_kkh, (c, FEr)) for c in KKH]
    jobs += [(f"zpg_{FEr}_{dx}", job_zpg, (FEr, dx)) for dx in (0.02, 0.01)]
    jobs += [(f"apg_{c}_{FEr}", job_apg, (c, FEr)) for c in ("b1n", "b2n", "m13n", "m16n", "m18n")]
    for kind in ("plane_jet", "round_jet", "plane_wake"):
        jobs += [(f"sim_{kind}_{FEr}_{n}", job_sim, (kind, FEr, n)) for n in NSIM]
        jobs += [(f"sim_{kind}_None_1001", job_sim, (kind, None, 1001)), (f"sim_{kind}_{FEl}_1001", job_sim, (kind, FEl, 1001))]
        jobs += [(f"sim_{kind}_{(1.0, a)}_1001", job_sim, (kind, (1.0, a), 1001)) for a in SPAN_SCAN]
    jobs += [(f"wakemarch_{FEr}", job_wake_march, (FEr,))]
    jobs += [(f"mix_{fe}_{r}_{n}_{dx}", job_mixing, (fe, r, n, dx)) for fe, r, n, dx in
             [(None, r, 801, 0.01) for r in (0.0, 0.6, 0.9)] + [(FEr, r, 801, 0.01) for r in (0.0, 0.6, 0.9)]
             + [(FEr, 0.6, 1601, 0.005)]]
    jobs += [(f"wj_{fe}_{dx}", job_walljet, (fe, dx)) for fe, dx in ((None, 0.005), (FEr, 0.005), (FEr, 0.0025))]
    jobs += [(f"par_channel2000_{(1.0, a)}", job_parallel, ("channel2000", (1.0, a))) for a in SPAN_SCAN]
    jobs += [(f"par_couette989_{(1.0, a)}", job_parallel, ("couette989", (1.0, a))) for a in SPAN_SCAN]
    R = pool_map(jobs, cache)
    out = dict(Ce=Ce, calib=dict(zip(map(str, scan), es)), rows=R)

    # 2. parallel flows
    P("2. Parallel flows: drag error vs DNS.  principle (= Result 52) | k-w 2006 | Result 57 | R57 - principle;"
      "  nu_t(R57)/nu_t(principle) at y+ 5,10,20,30,50,100,300 and eta .3,.5,.8,.95")
    dP = []
    for n in PAR:
        r = R[f"par_{n}_{FEr}"]; q = R50.get(f"par_{n}_0.1", {})
        if "error" in r:
            P(f"   {n:17s} ERROR {r['error']}"); continue
        dP.append((100 * (r["fe"] - r["principle"]), n))
        P(f"   {n:17s} {pct(r['principle'])} | {pct(q.get('komega', np.nan))} | {pct(r['fe'])} | {100 * (r['fe'] - r['principle']):+5.1f}"
          f"   ratio " + " ".join("  -  " if not np.isfinite(v) else f"{v:5.2f}" for v in r["nut_ratio_yp"])
          + " | " + " ".join(f"{v:5.2f}" for v in r["nut_ratio_eta"]))
    P(f"   Result 57 minus principle: {min(dP)[0]:+.1f} ({min(dP)[1]}) to {max(dP)[0]:+.1f} ({max(dP)[1]}) points;"
      f" rows within 1 point: {sum(abs(v) <= 1 for v, _ in dP)} of {len(dP)}")
    P("")
    P("3. Couette-Poiseuille, KKH (Re_tau fixed wall / moving wall / zero-stress height y0/delta)")
    kkh_d = []
    for c in KKH:
        r = R[f"kkh_{c}_{FEr}"]; dn = r["dns"]; q50 = R50.get(f"kkh_{c}_0.1", {})
        cells = []
        for lab, qq in (("principle", r["principle"]), ("k-w", q50.get("komega", {})), ("R57", r["fe"])):
            cells.append(f"{lab}: " + ("ERR " + qq["err"] if "err" in qq else
                         f"{qq['Rf']:.1f} ({100 * (qq['Rf'] / dn['Rf'] - 1):+.1f}%) / {qq['Rm']:.1f} ({100 * (qq['Rm'] / dn['Rm'] - 1):+.1f}%) / {qq['y0']:.3f}"))
        if "err" not in r["fe"] and "err" not in r["principle"]:
            kkh_d.append((100 * (r["fe"]["Rf"] - r["principle"]["Rf"]) / dn["Rf"], 100 * (r["fe"]["Rm"] - r["principle"]["Rm"]) / dn["Rm"]))
        P(f"   {c} DNS {dn['Rf']} / {dn['Rm']} / {dn['y0']} | " + " | ".join(cells))
    P("   R57 - principle (points of DNS): fixed wall " + ", ".join(f"{a:+.1f}" for a, _ in kkh_d)
      + "; moving wall " + ", ".join(f"{b:+.1f}" for _, b in kkh_d))
    P("")
    # 4. ZPG
    P("4. ZPG boundary layer, marched from Re_theta 677 (DNS inflow); C_f error")
    z = R[f"zpg_{FEr}_0.02"]; zf = R[f"zpg_{FEr}_0.01"]; zp = R50["zpg_principle_0.0_0.02"]["err"]
    P("   Re_theta        " + " ".join(f"{t:7.0f}" for t in z["Re_theta"]))
    for lab, ee in (("principle", zp), ("Result 52", [v / 100 for v in R52["zpg"]]),
                    ("k-w 2006", R50["zpg_komega_0.0_0.02"]["err"]), ("Result 57", z["err"]), ("R57 dx/2", zf["err"])):
        P(f"   {lab:15s} " + " ".join(f"{pct(e):>7s}" for e in ee))
    P("   R57 - principle " + " ".join(f"{100 * (a - b):+7.1f}" for a, b in zip(z["err"], zp)))
    P(f"   steps at the Picard cap (50): {z['picard_cap']} of {z['steps']}")
    P("")
    P("5. APG boundary layers (Bobke et al. 2017, held out), marched from x = 347 with the LES U_e(x); C_f error at x = 600 ... 2300")
    P("   x:              " + " ".join(f"{v:7d}" for v in XS))
    apg = {}
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        e = R[f"apg_{case}_{FEr}"]; ep = R50[f"apg_{case}_principle_0.0"]["err"]
        P(f"== {case}  beta(x): " + " ".join(f"{b:5.2f}" for b in e.get("beta", [])))
        for lab, ee in (("principle", ep), ("Result 52", [v / 100 for v in R52["apg"][case]]),
                        ("k-w 2006", R50[f"apg_{case}_komega_0.0"]["err"]), ("Result 57", e.get("err"))):
            P(f"   {lab:13s} " + (" ".join(f"{pct(v):>7s}" for v in ee) if ee else "ERR " + str(e.get("error"))))
        if "err" in e:
            rel = [(1 + a) / (1 + b) - 1 for a, b in zip(e["err"], ep)]
            apg[case] = rel
            P(f"   R57/principle " + " ".join(f"{pct(v):>7s}" for v in rel))
    late = [v for c in apg for v in apg[c][3:]]
    if late:
        P(f"   R57 C_f relative to the principle at x 1500-2300: {100 * min(late):+.1f}% to {100 * max(late):+.1f}%")
    P("")
    # 6. free shear
    P("6. Free shear.  S = dy_1/2/dx (jets), (U_inf/U_0) dy_1/2/dx (wake), (U_c/U_s) d(y_.9 - y_.1)/dx (mixing layer)")
    P(f"   {'flow':22s} {'measured':>11s} {'principle':>9s} {'R52':>7s} {'k-w 2006':>8s} " + " ".join(f"{'R57 n' + str(n):>9s}" for n in NSIM)
      + f" {'C_e=1/sqrt3':>11s}")
    tab = {}
    for kind, lab in (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake")):
        A = [R[f"sim_{kind}_{FEr}_{n}"] for n in NSIM]; p0 = R[f"sim_{kind}_None_1001"]; pl = R[f"sim_{kind}_{FEl}_1001"]
        Sn = [a.get("S", np.nan) for a in A]
        tab[kind] = dict(principle=p0["S"], R52=R52[kind], komega=T50[kind]["komega"], R57=Sn[-1], R57_n=Sn, Ce_log=pl["S"],
                         grid=float(abs(Sn[-1] / Sn[-2] - 1)))
        lo_, hi_ = MEAS[kind]
        P(f"   {lab:22s} {lo_:.3f}-{hi_:.3f} {p0['S']:9.4f} {R52[kind]:7.4f} {T50[kind]['komega']:8.4f} "
          + " ".join(f"{s_:8.4f}{'' if a.get('conv') else '*'}" for s_, a in zip(Sn, A)) + f" {pl['S']:11.4f}")
    for kind in ("plane_jet", "round_jet", "plane_wake"):
        a = R[f"sim_{kind}_{FEr}_3001"]; p0 = R[f"sim_{kind}_None_1001"]
        P(f"      {kind}: N = nu_t/(U_s y_1/2) at xi 0,.25,.5,1,1.5,2: R57 " + " ".join(f"{v:.4f}" for v in a["N"])
          + " | principle " + " ".join(f"{v:.4f}" for v in p0["N"])
          + f";  N(0)/N_max R57 {a['N'][0] / a['N_max']:.2f} (principle {p0['N'][0] / p0['N_max']:.2f}); 1% point xi {a['x01']:.2f} ({p0['x01']:.2f})")
    wm = R[f"wakemarch_{FEr}"]
    P(f"   plane wake, marched in physical coordinates (cross-check): local S over y_1/2 3-7.5 / 7.5-15 / 15-30: "
      + (f"{wm['S_3-7.5']:.4f} / {wm['S_7.5-15']:.4f} / {wm['S_15-30']:.4f}" if "error" not in wm else wm["error"]))
    g = lambda q: q.get("S_0.5", np.nan)
    for r_ in (0.0, 0.6, 0.9):
        mp = R[f"mix_None_{r_}_801_0.01"]; m = R[f"mix_{FEr}_{r_}_801_0.01"]
        fine = R.get(f"mix_{FEr}_{r_}_1601_0.005") if r_ == 0.6 else None
        tab[f"mix{r_}"] = dict(principle=g(mp), R52=R52["mix"][r_], R57=g(m), R57_fine=(g(fine) if fine else np.nan))
        P(f"   {'mixing layer r = %.1f' % r_:22s} {'0.06-0.11':>11s} {g(mp):9.4f} {R52['mix'][r_]:7.4f} {'':8s} {g(m):8.4f} (n 801, dx .01)"
          + (f"  {g(fine):8.4f} (n 1601, dx .005)" if fine else "") + "   [R52: similarity form]")
    wp = R["wj_None_0.005"]; w = R[f"wj_{FEr}_0.005"]; wf = R[f"wj_{FEr}_0.0025"]; wk = R50.get("wj_komega_0.0_0.005", {})
    gs = lambda q, k="S": q.get(k, np.nan)
    tab["wall_jet"] = dict(principle=gs(wp), komega=gs(wk), R57=gs(wf), R57_coarse=gs(w), ym=gs(wf, "ym"), ym_coarse=gs(w, "ym"))
    P(f"   {'wall jet':22s} {'0.073-0.081':>11s} {gs(wp):9.4f} {'':7s} {gs(wk):8.4f} {gs(w):8.4f} (dx .005)  {gs(wf):8.4f} (dx .0025)")
    P(f"   {'  wall jet y_m/y_1/2':22s} {'0.13-0.17':>11s} {gs(wp, 'ym'):9.3f} {'':7s} {gs(wk, 'ym'):8.3f} {gs(w, 'ym'):8.3f} (dx .005)  {gs(wf, 'ym'):8.3f} (dx .0025)")
    P(f"   wall-jet edge (1% point)/y_1/2: principle {gs(wp, 'Yhi'):.2f}, R57 {gs(wf, 'Yhi'):.2f}; momentum drift (last 3/4) R57 {100 * gs(wf, 'M_drift'):+.2f}%")
    P("")
    P("   Ratios (measured: wake/plane jet 0.55-1.05; round/plane jet 0.82-1.0)")
    for col in ("principle", "R52", "komega", "R57", "Ce_log"):
        P(f"   {col:9s} wake/jet {tab['plane_wake'][col] / tab['plane_jet'][col]:.2f}   round/plane {tab['round_jet'][col] / tab['plane_jet'][col]:.2f}"
          + (f"   (per grid n {', '.join(map(str, NSIM))}: wake/jet " + ", ".join(f"{a / b:.2f}" for a, b in zip(tab['plane_wake']['R57_n'], tab['plane_jet']['R57_n']))
             + "; round/plane " + ", ".join(f"{a / b:.2f}" for a, b in zip(tab['round_jet']['R57_n'], tab['plane_jet']['R57_n'])) + ")" if col == "R57" else ""))
    P("   grid change of every similarity rate, n 2001 -> 3001: " + ", ".join(f"{k} {100 * tab[k]['grid']:.2f}%" for k in ("plane_jet", "round_jet", "plane_wake")))
    P("")
    # 7. amendment scan: linear-exact (C_e = 1), span ratio a = s/l
    P("7. Disclosed amendment: the linear-exact form (C_e = 1) with the span ratio a = s/l as the constant, same designated case")
    P(f"   {'a':>6s} {'chan 2000':>9s} {'Couette 989':>11s} {'plane jet':>9s} {'round jet':>9s} {'wake':>7s} {'wake/jet':>8s}")
    p2 = R[f"par_channel2000_{FEr}"]["principle"]; pc = R[f"par_couette989_{FEr}"]["principle"]
    P(f"   {0.0:6.3f} {pct(p2):>9s} {pct(pc):>11s} {tab['plane_jet']['principle']:9.4f} {tab['round_jet']['principle']:9.4f} {tab['plane_wake']['principle']:7.4f}"
      f" {tab['plane_wake']['principle'] / tab['plane_jet']['principle']:8.2f}   (= the principle)")
    amend = {}
    for a in SPAN_SCAN:
        fe = (1.0, a)
        c2 = R[f"par_channel2000_{fe}"]["fe"]; cc = R[f"par_couette989_{fe}"]["fe"]
        sj, sr, sw = (R[f"sim_{k}_{fe}_1001"]["S"] for k in ("plane_jet", "round_jet", "plane_wake"))
        amend[str(a)] = dict(channel2000=c2, couette989=cc, plane_jet=sj, round_jet=sr, plane_wake=sw)
        P(f"   {a:6.3f} {pct(c2):>9s} {pct(cc):>11s} {sj:9.4f} {sr:9.4f} {sw:7.4f} {sw / sj:8.2f}")
    P("   Every a > 0 raises the designated channel drag above the principle's (already above the DNS), so the closest")
    P("   admissible span ratio is a = 0: the amendment reduces to the principle on every row.")
    out["table_free"] = tab; out["apg_rel"] = apg; out["amendment"] = amend
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
