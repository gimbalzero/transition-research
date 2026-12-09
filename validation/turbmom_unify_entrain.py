"""Result 60: Result 52's entrainment boundary rule with the fixes isolated by Results 56 and 59, no new
constant (rule and criteria in reports/turbmom_results/R60.md, committed before any held-out row was solved):

    l = kappa D (r/r_o)^q d_o min(min(tau_hat, 1)^p, omega),   lambda_E = beta v_E W/u_m at a front, 0 at a wall
    1. W = stress-weighted size of the stress region (planar int|tau|dy/tau_R; axisymmetric equivalent-disc
       radius sqrt(2 int|tau| r dr/tau_R)); tau_o at the largest work-rate density with the same weighting
    2. axis factor as in Result 52 (owning boundary's virtual radius; the wall in pipes)
    3. wall factor min(tau_hat, 1)^p, tau_hat the forcing-set stress (tau_w + y dp/dx)/tau_w in marches
beta re-fixed on the ZPG layer at Re_theta 2001 by Result 52's procedure (lambda_E = 0.118 delta99 on the
principle's own march, Re_theta 1800-2200). Declared diagnostics D1 (q = 0 in front-owned regions),
D2 (axis factor referenced to the production site r*), D3 (geometric W, items 2-3 unchanged).

    .venv/bin/python validation/turbmom_unify_entrain.py -> .log and .json alongside (about 40 min, 4 cores)
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
from turbmom.data import load_all  # noqa: E402
from turbmom import rans1d, principle, bl, unify, walljet  # noqa: E402
import turbmom_unify_boundary as UB  # noqa: E402  (Result 52's setups, unchanged)

C, KW, APG, XS = UB.C, UB.KW, UB.APG, UB.XS
MEAS = {"plane jet": (0.10, 0.11), "round jet": (0.086, 0.102), "plane wake": (0.060, 0.105),
        "mixing layer r=0": (0.06, 0.11), "mixing layer r=0.6": (0.06, 0.11), "mixing layer r=0.9": (0.06, 0.11),
        "wall jet": (0.073, 0.081)}
FLOWS = (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake"))
GRIDS = {"g1": dict(max_step=2e-3, nxi=6000), "g2": dict(max_step=1e-3, nxi=12000)}


def err(name, S):
    lo, hi = MEAS[name]
    return 0.0 if lo <= S <= hi else 100 * (S / hi - 1 if S > hi else S / lo - 1)


def job(a):
    kind = a[0]
    if kind == "zpg":
        _, beta, dxf, wm = a
        B, y, u0, nut0 = UB.zpg_setup()
        if wm == "principle":
            r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, dx_frac=dxf, track_entrainment=True)
        elif wm == "stress":
            r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, dx_frac=dxf, r60_beta=beta)
        else:   # D3: geometric W (= delta99): c_eff = 1 + beta_g v_E/u_m with the forcing-set wall factor
            r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, dx_frac=dxf, r60_beta=beta,
                         r60_geometric=True)
        return a, dict(Re=r["Re_theta"].tolist(), cf=r["cf"].tolist(), c_eff=r["c_eff"].tolist(), Ws=r["Ws"].tolist(),
                       vE_um=r["vE_um"].tolist())
    if kind == "apg":
        _, case, beta, wm = a
        d, nu, x, x0, ue_s, y, u0, nut0 = UB.apg_setup(case)
        kw = dict(closure="stress_length", ue=ue_s, x_end=(2300 - x0) / nu, dx_frac=0.02)
        r = bl.march(u0, nut0, y, None, closure_kw=KW, r60_beta=beta, r60_geometric=(wm != "stress"), **kw)
        xm = x0 + r["x"] * nu
        return a, dict(cf=[float(np.interp(xx, xm, r["cf"])) for xx in XS],
                       cf_les=[float(np.interp(xx, x, d["Cf"])) for xx in XS],
                       c_eff=[float(np.interp(xx, xm, r["c_eff"])) for xx in XS],
                       Ws=[float(np.interp(xx, xm, r["Ws"])) for xx in XS],
                       vE_um=[float(np.interp(xx, xm, r["vE_um"])) for xx in XS])
    if kind == "sym":
        _, flow, var, g, beta = a
        kw = dict(r60=True, relax=(0.5 if flow == "plane_jet" else 0.2), iters=900, **GRIDS[g])
        if var == "D1":
            kw["axis"] = "none"
        elif var == "D2":
            kw["axis"] = "production"
        elif var == "D3":
            kw["W_measure"] = "geometric"
        r = unify.symmetric(flow, beta, **kw)
        return a, dict(S=r["S"], x01=r["x01"], lamE=r["lamE"], W=r["W"], vE_um=r["vE_um"], w_o=r["w_o"], w_max=r["w_max"],
                       xi_star=r["xi_star"], iters=r["iters"], converged=r["converged"], spread=float(np.ptp(r["S_last"]) / r["S"]),
                       r_o=r["r_o"])
    if kind == "ml":
        _, rr, n, var, beta = a
        m = unify.mixing_layer(beta, rr, n=n, r60=(var != "D3"))
        return a, dict(S=m["S"], W=m["W"], Wg=m["Wg"], lamE_hi=m["lamE_hi"], lamE_lo=m["lamE_lo"], vE_um_hi=m["vE_um_hi"],
                       vE_um_lo=m["vE_um_lo"], iters=m["iters"], converged=m["converged"])
    if kind == "wj":
        _, dxf, beta = a
        y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
        yh0, ym0 = 5e3, 800.0
        u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
        try:
            h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80, r52_beta=beta, ufloor=1e-2, r60=True)
        except Exception as e:  # noqa: BLE001
            return a, dict(S=np.nan, ym=np.nan, ok=False, msg=repr(e))
        x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
        M = np.array([b["M"] for b in h]); q = x > x[-1] / 4
        return a, dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=h[-1]["ym"] / h[-1]["yh"],
                       ym_mid=float(np.mean([b["ym"] / b["yh"] for b in h if b["x"] > x[-1] / 2])),
                       drift=float(M[q][-1] / M[q][0] - 1), de=h[-1]["de"] / h[-1]["yh"],
                       lamE_W=h[-1]["lamE"] / h[-1]["W"], vE_um=h[-1]["vE_um"], W_yh=h[-1]["W"] / h[-1]["yh"],
                       guard=any(b["guard"] for b in h[len(h) // 2:]))
    raise ValueError(kind)


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    # ---- designated case (Result 52's procedure): beta = 0.118 / <(v_E/u_m)(W/delta99)> on the principle's own
    #      ZPG march over Re_theta 1800-2200 (in ZPG the peak stress is at the wall, so u_m is the same with the
    #      region max or the global max)
    B, y, u0, nut0 = UB.zpg_setup()
    r0 = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, track_entrainment=True)
    m = (r0["Re_theta"] > 1800) & (r0["Re_theta"] < 2200)
    e60 = float(np.mean(r0["vE_um"][m] * r0["Ws"][m])); beta = 0.118 / e60
    e52 = float(np.mean(r0["vE_um"][m])); beta_g = 0.118 / e52
    emit("constants: " + ", ".join(f"{k}={v:.4g}" for k, v in C.items() if k != "c") + f", beta={beta:.4f} (no new constant)")
    emit(f"designated case: ZPG layer, principle's own march, Re_theta 1800-2200: v_E/u_m = {e52:.4f}, W_s/delta99 = "
         f"{np.mean(r0['Ws'][m]):.4f} (DNS 0.596-0.612), <(v_E/u_m)(W_s/delta99)> = {e60:.4f}; beta = 0.118/that = {beta:.4f}")
    emit(f"  D3 (geometric W = delta99, Result 52's beta): beta_g = {beta_g:.4f}")

    jobs = [("zpg", beta, 0.02, "stress"), ("zpg", beta, 0.01, "stress"), ("zpg", None, 0.01, "principle"),
            ("zpg", beta_g, 0.02, "geometric")]
    jobs += [("apg", c, beta, "stress") for c in APG] + [("apg", c, beta_g, "geometric") for c in APG]
    jobs += [("sym", f, "rule", g, beta) for f, _ in FLOWS for g in GRIDS]
    jobs += [("sym", "round_jet", v, g, beta) for v in ("D1", "D2") for g in GRIDS]
    jobs += [("sym", f, "D3", "g1", beta_g) for f, _ in FLOWS]
    jobs += [("ml", rr, n, "rule", beta) for rr in (0.0, 0.6, 0.9) for n in (1201, 2401)]
    jobs += [("ml", rr, 1201, "D3", beta_g) for rr in (0.0, 0.6, 0.9)]
    jobs += [("wj", d, beta) for d in (0.005, 0.0025)]
    order = {"wj": 0, "apg": 1, "zpg": 2, "sym": 3, "ml": 4}
    with Pool(4) as pool:
        R = dict(pool.imap_unordered(job, sorted(jobs, key=lambda j: order[j[0]])))

    # ---- parallel wall flows
    emit(); emit("PARALLEL WALL FLOWS (no front: omega = 1, tau_o = tau_w, min(tau_hat, 1) = tau_hat): drag error vs DNS")
    emit(f"{'flow':17s} {'principle':>10s} {'Result 60':>10s} {'R60/P - 1':>11s}")
    geom = lambda p: "channel" if p.geometry == "open_channel" else p.geometry
    maxd = 0.0; par = {}
    for p in load_all():
        sa = rans1d.solve(principle.closure(C), geom(p), p.Re_tau); sb = rans1d.solve(unify.closure_parallel_r60(C), geom(p), p.Re_tau)
        a, b = rans1d.compare(p, sa), rans1d.compare(p, sb)
        dd = rans1d.drag(geom(p), sb) / rans1d.drag(geom(p), sa) - 1; maxd = max(maxd, abs(dd))
        par[p.name] = (a["Cf_err"], b["Cf_err"], dd)
        emit(f"{p.name:17s} {100*a['Cf_err']:+9.1f}% {100*b['Cf_err']:+9.1f}% {dd:+11.1e}")
    emit(f"max |R60/P - 1| = {maxd:.1e} (criterion 1: <= 1e-12)")

    # ---- boundary layers
    emit(); emit("ZPG BOUNDARY LAYER (marched from Re_theta 677): C_f error vs DNS; principle at dx 0.02 and 0.01")
    z1, z2, zp, z3 = R[("zpg", beta, 0.02, "stress")], R[("zpg", beta, 0.01, "stress")], R[("zpg", None, 0.01, "principle")], R[("zpg", beta_g, 0.02, "geometric")]
    emit(f"{'Re_theta':>8s} {'principle':>10s} {'R60 dx.02':>10s} {'R60-P pts':>9s} {'R60 dx.01':>10s} {'R60-P(.01)':>10s} {'c_eff':>6s} {'Ws/d99':>7s} {'D3':>7s}")
    zrows = []
    for q in B[1:]:
        t, cfd = q.meta["Re_theta"], q.meta["cf"]
        e = lambda r: 100 * (np.interp(t, r["Re"], r["cf"]) / cfd - 1)
        ep = 100 * (np.interp(t, r0["Re_theta"], r0["cf"]) / cfd - 1)
        zrows.append((t, ep, e(z1), e(z2), e(zp), e(z3)))
        emit(f"{t:8.0f} {ep:+9.1f}% {e(z1):+9.1f}% {e(z1)-ep:+9.2f} {e(z2):+9.1f}% {e(z2)-e(zp):+10.2f} "
             f"{np.interp(t, z1['Re'], z1['c_eff']):6.3f} {np.interp(t, z1['Re'], z1['Ws']):7.3f} {e(z3):+6.1f}%")
    emit(); emit("APG BOUNDARY LAYERS (Bobke et al. 2017, held out; marched from x = 347): C_f error vs LES")
    apg = {}
    for c in APG:
        a2, a3 = R[("apg", c, beta, "stress")], R[("apg", c, beta_g, "geometric")]
        apg[c] = [100 * (mm / ll - 1) for mm, ll in zip(a2["cf"], a2["cf_les"])]
        emit(f"== {c}  x:      " + " ".join(f"{xx:7d}" for xx in XS))
        emit("   Result 60  " + " ".join(f"{v:+6.1f}%" for v in apg[c]))
        emit("   D3 (geo W) " + " ".join(f"{100*(mm/ll-1):+6.1f}%" for mm, ll in zip(a3["cf"], a3["cf_les"])))
        emit("   c_eff      " + " ".join(f"{v:7.3f}" for v in a2["c_eff"]))
        emit("   W_s/d99    " + " ".join(f"{v:7.3f}" for v in a2["Ws"]))
        emit("   v_E/u_m    " + " ".join(f"{v:7.3f}" for v in a2["vE_um"]))
        emit("   D3 c_eff   " + " ".join(f"{v:7.3f}" for v in a3["c_eff"]))

    # ---- free shear
    emit(); emit("FREE SHEAR (similarity form, infinite Re): S (error outside the measured range); g1 = ODE max step 2e-3 / 6000 samples,"
                 " g2 = 1e-3 / 12000")
    emit(f"{'flow':12s} {'variant':7s} {'S g1':>8s} {'S g2':>8s} {'g2/g1-1':>8s} {'err':>6s}  {'lamE/x01':>8s} {'W/x01':>6s} {'vE/um':>6s}"
         f" {'tau_o/tmax':>10s} {'xi*':>5s} {'r_o':>5s}  conv(g1,g2) iters spread")
    S60 = {}; sym = {}
    for f, lab in FLOWS:
        for var in (("rule", "D1", "D2", "D3") if f == "round_jet" else ("rule", "D3")):
            g1 = R[("sym", f, var, "g1", beta if var != "D3" else beta_g)]
            g2 = R.get(("sym", f, var, "g2", beta))
            s2 = g2["S"] if g2 else np.nan
            if var == "rule":
                S60[lab] = g2["S"]
            sym[(lab, var)] = (g1["S"], s2)
            emit(f"{lab:12s} {var:7s} {g1['S']:8.4f} {s2:8.4f} {s2/g1['S']-1:+8.1e} {err(lab, s2 if g2 else g1['S']):+5.0f}%  "
                 f"{g1['lamE']/g1['x01']:8.3f} {g1['W']/g1['x01']:6.3f} {g1['vE_um']:6.3f} {g1['w_o']/g1['w_max']:10.3f} "
                 f"{g1['xi_star']:5.2f} {(g1['r_o'] or np.nan):5.2f}  {g1['converged']},{g2['converged'] if g2 else '-'} "
                 f"{g1['iters']} {g1['spread']:.1e}")
    for rr in (0.0, 0.6, 0.9):
        lab = f"mixing layer r={rr:g}"
        a1, a2, a3 = R[("ml", rr, 1201, "rule", beta)], R[("ml", rr, 2401, "rule", beta)], R[("ml", rr, 1201, "D3", beta_g)]
        S60[lab] = a2["S"]; sym[(lab, "rule")] = (a1["S"], a2["S"]); sym[(lab, "D3")] = (a3["S"], np.nan)
        emit(f"{lab:20s} n1201 {a1['S']:.4f}  n2401 {a2['S']:.4f} ({a2['S']/a1['S']-1:+.1e}; err {err(lab, a2['S']):+.0f}%)  "
             f"W/Wgeo {a1['W']/a1['Wg']:.3f}  lamE/W hi/lo {a1['lamE_hi']:.3f}/{a1['lamE_lo']:.3f}  vE/um hi/lo "
             f"{a1['vE_um_hi']:.3f}/{a1['vE_um_lo']:.3f}  conv {a1['converged']},{a2['converged']}  D3 {a3['S']:.4f}")

    emit(); emit("WALL JET (shelf-free march, inertia floor 1e-2 U_m; measured S 0.073-0.081, y_m/y_1/2 0.13-0.17;"
                 " drift = momentum change over the last three quarters)")
    wj = {}
    for d in (0.005, 0.0025):
        w = R[("wj", d, beta)]; wj[d] = w
        if not np.isfinite(w["S"]):
            emit(f"  dx={d:<7g} FAILED {w.get('msg', '')}"); continue
        emit(f"  dx={d:<7g} S {w['S']:.4f} ({err('wall jet', w['S']):+5.0f}%)  y_m/y_1/2 end {w['ym']:.3f} (mean 2nd half {w['ym_mid']:.3f})"
             f"  drift {100*w['drift']:+.1f}%  de/y_1/2 {w['de']:.2f}  W/y_1/2 {w['W_yh']:.3f}  lam_E/W {w['lamE_W']:.3f}"
             f"  v_E/u_m {w['vE_um']:.3f}  guard {w['guard']}")
    S60["wall jet"] = wj[0.0025]["S"]

    emit(); emit("RATIOS (measured wake/plane jet 0.55-1.05; round/plane 0.82-1.0); finest grid")
    emit(f"  Result 60       wake/plane jet {S60['plane wake']/S60['plane jet']:.3f}   round/plane {S60['round jet']/S60['plane jet']:.3f}")
    for v in ("D1", "D2"):
        emit(f"  {v} (diagnostic) round/plane {sym[('round jet', v)][1]/S60['plane jet']:.3f}")
    emit(f"  D3 (diagnostic) wake/plane jet {sym[('plane wake', 'D3')][0]/sym[('plane jet', 'D3')][0]:.3f}"
         f"   round/plane {sym[('round jet', 'D3')][0]/sym[('plane jet', 'D3')][0]:.3f}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(dict(
        beta=beta, beta_g=beta_g, parallel=par, zpg=zrows, apg=apg, S=S60,
        sym={f"{k[0]}|{k[1]}": v for k, v in sym.items()}, wj={str(k): v for k, v in wj.items()}), indent=1, default=float))
