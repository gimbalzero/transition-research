"""Result 52: walls and turbulent/non-turbulent interfaces as one kind of boundary (src/turbmom/unify.py;
options r52_beta of bl.march and walljet.march). One length function, one constant set, every row:

    l = kappa D (r/r_o)^q d_o min(tau_hat^p, omega),   lambda_E = beta v_E W / u_m at a TNTI, 0 at a wall

Constants: kappa 0.401, A 25.2, p 0.639 (channel), q 0.352 (pipe 1132), beta (replaces c) fixed here on
the ZPG boundary layer at Re_theta 2001 (the designated case, declared in the rule before solving).
Compared with the current principle (Results 2-4, 15, 18) on the same code paths.

    python validation/turbmom_unify_boundary.py -> .log   (about 30-40 minutes on 4 cores)
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import rans1d, principle, bl, unify, walljet, freeshear

C = dict(principle.CONST); C["q"] = 0.3524
KW = dict(cap=C["c"], kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5)
APG = ("b1n", "b2n", "m13n", "m16n", "m18n")
XS = [600, 900, 1200, 1500, 1800, 2100, 2300]
MEAS = {"plane jet": (0.10, 0.11), "round jet": (0.086, 0.102), "plane wake": (0.07, 0.10),
        "mixing layer r=0": (0.06, 0.11), "mixing layer r=0.6": (0.06, 0.11), "mixing layer r=0.9": (0.06, 0.11),
        "wall jet": (0.073, 0.081)}


def err(name, S):
    lo, hi = MEAS[name]
    return 0.0 if lo <= S <= hi else 100 * (S / hi - 1 if S > hi else S / lo - 1)


def zpg_setup():
    P = load_all(include_bl=True); B = [p for p in P if p.geometry == "bl"]; p0 = B[0]
    ut = np.sqrt(p0.meta["cf"] / 2); y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
    nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
    return B, y, u0, nut0


def apg_setup(case):
    DATA = Path(__file__).resolve().parents[1] / "data" / "apg_bl_dns"
    d = np.load(DATA / f"bobke2017_{case}.npz"); nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - 347))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue_s = lambda xs, x=x, x0=x0, nu=nu, Ue=d["Ue"]: float(np.interp(x0 + xs * nu, x, Ue))
    y = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    u0 = np.interp(y, yd, Ud, right=Ud[-1]); u0[-1] = ue_s(0.0)
    S = np.gradient(Ud, yd); nutd = np.where(S > 1e-9, -uvd / np.maximum(S, 1e-9), 0.0)
    nutd[yd > 1.3 * d["delta99"][i0] / nu] = 0.0
    nut0 = np.interp(y, yd, np.maximum(nutd, 0.0), right=0.0)
    return d, nu, x, x0, ue_s, y, u0, nut0


def job(a):
    kind = a[0]
    if kind == "zpg":
        _, beta = a
        B, y, u0, nut0 = zpg_setup()
        r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, r52_beta=beta)
        return a, dict(Re=r["Re_theta"], cf=r["cf"], c_eff=r["c_eff"])
    if kind == "apg":
        _, case, beta = a
        d, nu, x, x0, ue_s, y, u0, nut0 = apg_setup(case)
        r = bl.march(u0, nut0, y, None, closure="stress_length", closure_kw=KW, ue=ue_s, x_end=(2300 - x0) / nu,
                     dx_frac=0.02, r52_beta=beta, track_entrainment=True)
        xm = x0 + r["x"] * nu
        return a, dict(cf=[float(np.interp(xx, xm, r["cf"])) for xx in XS],
                       cf_les=[float(np.interp(xx, x, d["Cf"])) for xx in XS],
                       c_eff=[float(np.interp(xx, xm, r["c_eff"])) for xx in XS])
    if kind == "sym":
        _, flow, model, beta = a
        if model == "r18":
            return a, dict(S=freeshear.symmetric(flow, q=(0.352 if flow == "round_jet" else 0.0))["S"])
        r = unify.symmetric(flow, beta, tau_ref=model, relax=(0.5 if flow == "plane_jet" else 0.2), iters=900)
        return a, {k: r[k] for k in ("S", "x01", "lamE", "vE_um", "w_o", "w_max", "xi_star", "iters", "converged",
                                     "S_last", "xi", "lam", "lam_r18", "f")}
    if kind == "ml":
        _, rr, model, beta = a
        if model == "r18":
            return a, dict(S=freeshear.mixing_layer(rr)["S"])
        m = unify.mixing_layer(beta, rr, tau_ref=model)
        return a, {k: m[k] for k in ("S", "lamE_hi", "lamE_lo", "vE_um_hi", "vE_um_lo", "iters", "converged")}
    if kind == "wj":
        _, model, dxf, fl, beta = a
        y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
        yh0, ym0 = 5e3, 800.0
        u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
        try:
            h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80, r52_beta=(beta if model == "r52" else None), ufloor=fl)
        except Exception as e:
            return a, dict(S=np.nan, ym=np.nan, ok=False, msg=repr(e))
        x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
        M = np.array([b["M"] for b in h]); ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))
        out = dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=h[-1]["ym"] / h[-1]["yh"], ok=ok, de=h[-1]["de"] / h[-1]["yh"])
        if model == "r52":
            out.update(lamE_W=h[-1]["lamE"] / h[-1]["W"], vE_um=h[-1]["vE_um"], guard=any(b["guard"] for b in h[len(h) // 2:]))
        return a, out
    raise ValueError(kind)


if __name__ == "__main__":
    lines = []
    def emit(s=""):
        lines.append(s); print(s, flush=True)

    # ---- designated case: beta from the principle's own ZPG march at Re_theta 1800-2200
    B, y, u0, nut0 = zpg_setup()
    r0 = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, track_entrainment=True)
    m = (r0["Re_theta"] > 1800) & (r0["Re_theta"] < 2200)
    e0 = float(r0["vE_um"][m].mean()); beta = (C["c"] - 1.0) / e0
    emit("constants: " + ", ".join(f"{k}={v:.4g}" for k, v in C.items() if k != "c") + f", beta={beta:.4f}")
    emit(f"designated case: ZPG boundary layer, principle's own march, mean v_E/u_m over Re_theta 1800-2200 = {e0:.4f}"
         f" (range {r0['vE_um'][m].min():.3f}-{r0['vE_um'][m].max():.3f}); beta = (c - 1)/that = {beta:.4f}")
    k = (r0["Re_theta"] > 950) & (r0["Re_theta"] < 4000)
    emit(f"  v_E/u_m over Re_theta 950-4000 (step-to-step noise from delta99 on the grid): mean {r0['vE_um'][k].mean():.3f}, "
         f"5-95% {np.percentile(r0['vE_um'][k], 5):.3f}-{np.percentile(r0['vE_um'][k], 95):.3f}")

    jobs = [("zpg", beta)] + [("apg", c, beta) for c in APG] + [("apg", c, None) for c in APG]
    jobs += [("sym", f, mo, beta) for f in ("plane_jet", "round_jet", "plane_wake") for mo in ("work", "shear", "r18")]
    jobs += [("ml", rr, "work", beta) for rr in (0.0, 0.6, 0.9)] + [("ml", rr, "r18", beta) for rr in (0.0, 0.6, 0.9)]
    jobs += [("ml", 0.6, "shear", beta)]
    jobs += [("wj", mo, d, fl, beta) for mo in ("r52", "principle") for d in (0.01, 0.005) for fl in (1e-6, 1e-2)]
    with Pool(4) as pool:
        R = dict(pool.imap_unordered(job, sorted(jobs, key=lambda j: {"wj": 0, "apg": 1, "sym": 2, "ml": 3, "zpg": 4}[j[0]])))

    # ---- parallel wall flows
    emit(); emit("PARALLEL WALL FLOWS (no TNTI: omega = 1, tau_o = tau_w, d_o = y): drag error vs DNS")
    emit(f"{'flow':17s} {'principle':>10s} {'Result 52':>10s} {'R52/P - 1':>11s}")
    P = load_all()
    geom = lambda p: "channel" if p.geometry == "open_channel" else p.geometry
    maxd = 0.0
    for p in P:
        a = rans1d.compare(p, rans1d.solve(principle.closure(C), geom(p), p.Re_tau))
        sb = rans1d.solve(unify.closure_parallel(C), geom(p), p.Re_tau); b = rans1d.compare(p, sb)
        sa = rans1d.solve(principle.closure(C), geom(p), p.Re_tau)
        dd = rans1d.drag(geom(p), sb) / rans1d.drag(geom(p), sa) - 1; maxd = max(maxd, abs(dd))
        emit(f"{p.name:17s} {100*a['Cf_err']:+9.1f}% {100*b['Cf_err']:+9.1f}% {dd:+11.1e}")
    emit(f"max |R52/P - 1| = {maxd:.1e} (identical by construction). Channel Re_tau 5200 (Lee & Moser) is not in data/ "
         "(host blocked); the rule is the principle there too, by the same identity.")

    # ---- boundary layers
    z = R[("zpg", beta)]
    emit(); emit("ZPG BOUNDARY LAYER (marched from Re_theta 677): C_f error vs DNS")
    emit(f"{'Re_theta':>8s} {'principle':>10s} {'Result 52':>10s} {'R52/P-1':>8s} {'c_eff':>6s}")
    for q in B[1:]:
        t = q.meta["Re_theta"]; c1 = np.interp(t, r0["Re_theta"], r0["cf"]); c2 = np.interp(t, z["Re"], z["cf"])
        emit(f"{t:8.0f} {100*(c1/q.meta['cf']-1):+9.1f}% {100*(c2/q.meta['cf']-1):+9.1f}% {100*(c2/c1-1):+7.2f}% "
             f"{np.interp(t, z['Re'], z['c_eff']):6.3f}")
    emit(); emit("APG BOUNDARY LAYERS (Bobke et al. 2017, held out; marched from x = 347): C_f error vs LES")
    for c in APG:
        a1, a2 = R[("apg", c, None)], R[("apg", c, beta)]
        emit(f"== {c}  x:      " + " ".join(f"{xx:7d}" for xx in XS))
        emit("   principle  " + " ".join(f"{100*(m/l-1):+6.1f}%" for m, l in zip(a1["cf"], a1["cf_les"])))
        emit("   Result 52  " + " ".join(f"{100*(m/l-1):+6.1f}%" for m, l in zip(a2["cf"], a2["cf_les"])))
        emit("   R52/P - 1  " + " ".join(f"{100*(m/n-1):+6.2f}%" for m, n in zip(a2["cf"], a1["cf"])))
        emit("   c_eff      " + " ".join(f"{v:7.3f}" for v in a2["c_eff"]))

    # ---- free shear
    emit(); emit("FREE SHEAR (similarity form): spreading rate S (error outside the measured range)")
    emit(f"{'flow':20s} {'measured':>11s} {'principle (R18)':>17s} {'Result 52':>17s} {'R52 as declared':>17s}"
         f"  {'lam_E/W':>8s} {'v_E/u_m':>8s} {'tau_o/tau_max':>13s} {'xi*':>5s} conv/iters")
    S52 = {}
    for f, lab in (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake")):
        r18, w, sh = R[("sym", f, "r18", beta)], R[("sym", f, "work", beta)], R[("sym", f, "shear", beta)]
        S52[lab] = w["S"]
        emit(f"{lab:20s} {MEAS[lab][0]:.3f}-{MEAS[lab][1]:.3f} {r18['S']:8.4f} ({err(lab, r18['S']):+5.0f}%) "
             f"{w['S']:8.4f} ({err(lab, w['S']):+5.0f}%) {sh['S']:8.4f} ({err(lab, sh['S']):+5.0f}%)"
             f"  {w['lamE']/w['x01']:8.3f} {w['vE_um']:8.3f} {w['w_o']/w['w_max']:13.3f} {w['xi_star']:5.2f} "
             f"{w['converged']}/{w['iters']} (last S spread {np.ptp(w['S_last'])/w['S']:.1e}; declared form: "
             f"{sh['converged']}/{sh['iters']}, spread {np.ptp(sh['S_last'])/sh['S']:.1e})")
    for rr in (0.0, 0.6, 0.9):
        lab = f"mixing layer r={rr:g}"
        r18, w = R[("ml", rr, "r18", beta)], R[("ml", rr, "work", beta)]
        S52[lab] = w["S"]
        sh = R.get(("ml", rr, "shear", beta))
        shs = f"{sh['S']:8.4f} ({err(lab, sh['S']):+5.0f}%)" if sh else f"{'':17s}"
        emit(f"{lab:20s} {MEAS[lab][0]:.3f}-{MEAS[lab][1]:.3f} {r18['S']:8.4f} ({err(lab, r18['S']):+5.0f}%) "
             f"{w['S']:8.4f} ({err(lab, w['S']):+5.0f}%) {shs}  hi/lo {w['lamE_hi']:.3f}/{w['lamE_lo']:.3f}"
             f"  {w['vE_um_hi']:.3f}/{w['vE_um_lo']:.3f}  conv {w['converged']} ({w['iters']} steps)")
    emit(); emit("WALL JET (marched; S = dy_1/2/dx, measured 0.073-0.081; y_m/y_1/2 measured 0.13-0.17; ok = momentum not growing;")
    emit("  de = 1% front / y_1/2 at the end; ufloor = inertia floor u >= ufloor U_m in the march: 1e-6 is the march of")
    emit("  Results 18/36/41, whose start-up leaves a 2% velocity shelf out to y ~ 2e6 so that the 1% front runs off; 1e-2 removes it)")
    for fl in (1e-6, 1e-2):
        for mo in ("principle", "r52"):
            for d in (0.01, 0.005):
                w = R[("wj", mo, d, fl, beta)]
                ex = (f"  lam_E/W {w['lamE_W']:.3f}  v_E/u_m {w['vE_um']:.3f}  guard active {w['guard']}"
                      if mo == "r52" and np.isfinite(w["S"]) else "")
                emit(f"  ufloor {fl:g} {mo:9s} dx={d:<6g} S {w['S']:.4f} ({err('wall jet', w['S']):+5.0f}%)  y_m/y_1/2 {w['ym']:.3f}"
                     f"  de {w.get('de', np.nan):.1f}  ok {w['ok']}{ex}" + (f"  {w.get('msg', '')}" if not np.isfinite(w["S"]) else ""))
    wj = R[("wj", "r52", 0.005, 1e-2, beta)]; S52["wall jet"] = wj["S"] if wj["ok"] else np.nan

    emit(); emit("RATIOS (measured: wake/plane jet 0.71-0.98; round/plane jet 0.82-1.0)")
    S18 = {lab: R[("sym", f, "r18", beta)]["S"] for f, lab in (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake"))}
    for nm, S in (("principle (R18)", S18), ("Result 52", S52)):
        emit(f"  {nm:16s} wake/plane jet {S['plane wake']/S['plane jet']:.2f}   round/plane jet {S['round jet']/S['plane jet']:.2f}")

    emit(); emit("EDDY LENGTH SHAPE, plane jet and wake (lam = l/y_1/2): Result 52 / Result 18's form at the same front, xi = 0.05, 0.1, 0.25, 0.5, 1, 1.5"
                 " (Result 24 measured / Result 18 in the plane jet: 0.43-0.53 core, 0.9-1.1 near the edges)")
    for f in ("plane_jet", "plane_wake", "round_jet"):
        w = R[("sym", f, "work", beta)]; xi = w["xi"]
        rat = [float(np.interp(v, xi, w["lam"]) / max(np.interp(v, xi, w["lam_r18"]), 1e-12)) for v in (0.05, 0.1, 0.25, 0.5, 1.0, 1.5)]
        emit(f"  {f:11s} " + "  ".join(f"{v:.2f}" for v in rat) + f"   (front x01 = {w['x01']:.2f} y_1/2)")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
