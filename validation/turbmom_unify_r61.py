"""Result 61: Result 52's entrainment-edge rule with both levers isolated by Result 60, no new constant
(rule, criteria and held-out targets in reports/turbmom_results/R61.md, committed before any row was solved):

    l = kappa D (r/r*)^q d_o min(min(tau_hat, 1)^p, omega),   lambda_E = beta v_E W/u_m at a front, 0 at a wall
    1. axis factor referenced to the owning region's production site r* (R60 D2; the wall in every wall flow)
    2. W = geometric width of the stress region (R52's W; R60 D3)
    3. wall factor min(tau_hat, 1)^p, tau_hat the forcing-set stress (tau_w + y dp/dx)/tau_w in marches (R60 item 3)
beta by Result 52's designated case (ZPG, Re_theta 1800-2200, principle's own march).

Held-out tests: (a) round-jet profiles vs Hussein, Capp & George 1994 LDA; (b) plane-wake stress shape vs Moser,
Rogers & Ewing 1998 and S vs Wygnanski et al. 1986; (c) mixing-layer momentum-thickness growth vs Rogers & Moser
1994; (d) the self-similar axisymmetric wake vs Johansson, George & Gourlay 2003 (new similarity kind 'round_wake').

    .venv/bin/python -I validation/turbmom_unify_r61.py -> .log and .json alongside (about 1 hour, 4 cores)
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
        "wall jet": (0.073, 0.081), "round wake": (0.27, 0.68)}
FLOWS = (("plane_jet", "plane jet"), ("round_jet", "round jet"), ("plane_wake", "plane wake"), ("round_wake", "round wake"))
GRIDS = {"g1": dict(max_step=2e-3, nxi=6000), "g2": dict(max_step=1e-3, nxi=12000)}
ML_N = {0.0: (1201, 2401, 4801), 0.6: (1201, 2401, 4801), 0.9: (1201, 2401, 4801, 9601)}
HCG = ROOT / "data" / "round_jet_hcg1994" / "profiles_lda.csv"
S_HCG = 0.094                                   # measured d r_1/2/dx (LDA), used for "matched half-width"
ETA_U = (0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.2)


def err(name, S):
    lo, hi = MEAS[name]
    return 0.0 if lo <= S <= hi else 100 * (S / hi - 1 if S > hi else S / lo - 1)


def c7(eta):
    """Johansson, George & Gourlay 2003, eq. C7: axisymmetric-wake deficit, eta = r/delta*."""
    return (1 + 0.049 * eta**2 + 0.128 * eta**4) * np.exp(-0.345 * eta**2 - 0.134 * eta**4)


def profiles(flow, r):
    xi, f, ws, lam, S = r["xi"], r["f"], r["ws"], r["lam"], r["S"]
    fp = np.gradient(f, xi)
    if flow == "round_jet":
        d = np.genfromtxt(HCG, delimiter=",", names=True)
        e = d["eta"]; m = (e >= 0.02) & (e <= 0.10) & np.isfinite(d["nut_over_Uc_x"])
        out = {}
        for tag, s in (("own", S), ("matched", S_HCG)):
            eta = s * xi
            uv = s * ws; nut = s * lam**2 * np.abs(fp)
            k = int(np.argmax(uv))
            out[tag] = dict(S_used=s, U=[float(np.interp(x, eta, f)) for x in ETA_U],
                            dU=float(np.max(np.abs(np.interp(e[e <= 0.2], eta, f) - d["U_Uc"][e <= 0.2]))),
                            uv_peak=float(uv[k]), eta_peak=float(eta[k]),
                            nut_mean=float(np.mean(np.interp(e[m], eta, nut))),
                            nut=[float(np.interp(x, eta, nut)) for x in (0.02, 0.04, 0.06, 0.08, 0.10)],
                            uv=[float(np.interp(x, eta, uv)) for x in (0.02, 0.04, 0.065, 0.08, 0.10, 0.15)])
        return out
    if flow == "plane_wake":
        g = ws / 2.0; k = int(np.argmax(g))
        return dict(peak=float(g[k]), y_b=float(xi[k] / 2.0))
    if flow == "round_wake":
        # matched half-width: data f(xi) = C7(1.375 xi) (r_1/2/delta* = 1.375 for the fit)
        q = xi <= 2.5
        return dict(dfmax=float(np.max(np.abs(f[q] - c7(1.375 * xi[q])))),
                    f=[float(np.interp(x, xi, f)) for x in (0.5, 1.0, 1.5, 2.0, 2.5)],
                    fdata=[float(c7(1.375 * x)) for x in (0.5, 1.0, 1.5, 2.0, 2.5)],
                    uv_peak=float(S * ws.max()))
    return {}


def job(a):
    kind = a[0]
    if kind == "zpg":
        _, beta, dxf, wm = a
        B, y, u0, nut0 = UB.zpg_setup()
        if wm == "principle":
            r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, dx_frac=dxf, track_entrainment=True)
        else:
            r = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, dx_frac=dxf, r60_beta=beta,
                         r60_geometric=True)
        return a, dict(Re=r["Re_theta"].tolist(), cf=r["cf"].tolist(), c_eff=r["c_eff"].tolist())
    if kind == "apg":
        _, case, beta = a
        d, nu, x, x0, ue_s, y, u0, nut0 = UB.apg_setup(case)
        kw = dict(closure="stress_length", ue=ue_s, x_end=(2300 - x0) / nu, dx_frac=0.02)
        r = bl.march(u0, nut0, y, None, closure_kw=KW, r60_beta=beta, r60_geometric=True, **kw)
        xm = x0 + r["x"] * nu
        return a, dict(cf=[float(np.interp(xx, xm, r["cf"])) for xx in XS],
                       cf_les=[float(np.interp(xx, x, d["Cf"])) for xx in XS],
                       c_eff=[float(np.interp(xx, xm, r["c_eff"])) for xx in XS],
                       vE_um=[float(np.interp(xx, xm, r["vE_um"])) for xx in XS])
    if kind == "sym":
        _, flow, g, beta = a
        r = unify.symmetric(flow, beta, r60=True, W_measure="geometric", axis="production",
                            relax=(0.5 if flow == "plane_jet" else 0.2), iters=900, **GRIDS[g])
        return a, dict(S=r["S"], x01=r["x01"], lamE=r["lamE"], W=r["W"], vE_um=r["vE_um"], w_o=r["w_o"], w_max=r["w_max"],
                       xi_star=r["xi_star"], iters=r["iters"], converged=r["converged"],
                       spread=float(np.ptp(r["S_last"]) / r["S"]), r_o=r["r_o"], prof=profiles(flow, r))
    if kind == "ml":
        _, rr, n, beta = a
        m = unify.mixing_layer(beta, rr, n=n, r60=False)
        g = (m["u"] - rr) / (1 - rr); eta = m["eta"]
        dm = float(np.trapezoid(g * (1 - g), eta))
        D = float(np.interp(0.9, g, eta) - np.interp(0.1, g, eta))
        dw = 1.0 / float(np.max(np.gradient(g, eta)))
        return a, dict(S=m["S"], dm_D=dm / D, dw_dm=dw / dm, rm=m["S"] * dm / D, lamE_hi=m["lamE_hi"], lamE_lo=m["lamE_lo"],
                       vE_um_hi=m["vE_um_hi"], vE_um_lo=m["vE_um_lo"], iters=m["iters"], converged=m["converged"])
    if kind == "wj":
        _, dxf, beta = a
        y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
        yh0, ym0 = 5e3, 800.0
        u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
        try:
            h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80, r52_beta=beta, ufloor=1e-2, r60=True, r60_geometric=True)
        except Exception as e:  # noqa: BLE001
            return a, dict(S=np.nan, ym=np.nan, ok=False, msg=repr(e))
        x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
        M = np.array([b["M"] for b in h]); q = x > x[-1] / 4
        return a, dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=h[-1]["ym"] / h[-1]["yh"],
                       ym_mid=float(np.mean([b["ym"] / b["yh"] for b in h if b["x"] > x[-1] / 2])),
                       drift=float(M[q][-1] / M[q][0] - 1), de=h[-1]["de"] / h[-1]["yh"],
                       lamE_W=h[-1]["lamE"] / h[-1]["W"], vE_um=h[-1]["vE_um"])
    raise ValueError(kind)


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    # ---- designated case: beta = 0.118 / <v_E/u_m> on the principle's own ZPG march, Re_theta 1800-2200
    B, y, u0, nut0 = UB.zpg_setup()
    r0 = bl.march(u0, nut0, y, 4100, closure="stress_length", closure_kw=KW, track_entrainment=True)
    m = (r0["Re_theta"] > 1800) & (r0["Re_theta"] < 2200)
    e = float(np.mean(r0["vE_um"][m])); beta = 0.118 / e
    emit("constants: " + ", ".join(f"{k}={v:.4g}" for k, v in C.items() if k != "c") + f", beta={beta:.4f} (no new constant)")
    emit(f"designated case: ZPG layer, principle's own march, Re_theta 1800-2200: v_E/u_m = {e:.4f}; beta = 0.118/that = "
         f"{beta:.6f} (Result 52: 0.390604; scorecard model 'r61' uses 0.3906038890506286)")

    jobs = [("zpg", beta, 0.02, "rule"), ("zpg", beta, 0.01, "rule"), ("zpg", None, 0.01, "principle")]
    jobs += [("apg", c, beta) for c in APG]
    jobs += [("sym", f, g, beta) for f, _ in FLOWS for g in GRIDS]
    jobs += [("ml", rr, n, beta) for rr, ns in ML_N.items() for n in ns]
    jobs += [("wj", d, beta) for d in (0.005, 0.0025)]
    cost = lambda j: -j[2] if j[0] == "ml" else {"wj": -3000, "apg": -2000, "zpg": -1500, "sym": -1000}[j[0]]
    with Pool(4) as pool:
        R = dict(pool.imap_unordered(job, sorted(jobs, key=cost)))

    # ---- parallel wall flows
    emit(); emit("PARALLEL WALL FLOWS (no front: omega = 1, tau_o = tau_w, r* = wall, min(tau_hat, 1) = tau_hat): drag error vs DNS")
    emit(f"{'flow':17s} {'principle':>10s} {'Result 61':>10s} {'R61/P - 1':>11s}")
    geom = lambda p: "channel" if p.geometry == "open_channel" else p.geometry
    maxd = 0.0; par = {}
    for p in load_all():
        sa = rans1d.solve(principle.closure(C), geom(p), p.Re_tau); sb = rans1d.solve(unify.closure_parallel_r60(C), geom(p), p.Re_tau)
        a_, b_ = rans1d.compare(p, sa), rans1d.compare(p, sb)
        dd = rans1d.drag(geom(p), sb) / rans1d.drag(geom(p), sa) - 1; maxd = max(maxd, abs(dd))
        par[p.name] = (a_["Cf_err"], b_["Cf_err"], dd)
        emit(f"{p.name:17s} {100*a_['Cf_err']:+9.1f}% {100*b_['Cf_err']:+9.1f}% {dd:+11.1e}")
    emit(f"max |R61/P - 1| = {maxd:.1e} (criterion 1: <= 1e-12)")

    # ---- boundary layers
    emit(); emit("ZPG BOUNDARY LAYER (marched from Re_theta 677): C_f error vs DNS")
    z1, z2, zp = R[("zpg", beta, 0.02, "rule")], R[("zpg", beta, 0.01, "rule")], R[("zpg", None, 0.01, "principle")]
    emit(f"{'Re_theta':>8s} {'principle':>10s} {'R61 dx.02':>10s} {'R61-P pts':>9s} {'R61 dx.01':>10s} {'R61-P(.01)':>10s} {'c_eff':>6s}")
    zrows = []; zmax = 0.0
    for q in B[1:]:
        t, cfd = q.meta["Re_theta"], q.meta["cf"]
        ee = lambda r: 100 * (np.interp(t, r["Re"], r["cf"]) / cfd - 1)
        ep = 100 * (np.interp(t, r0["Re_theta"], r0["cf"]) / cfd - 1)
        zrows.append((t, ep, ee(z1), ee(z2), ee(zp))); zmax = max(zmax, abs(ee(z1) - ep), abs(ee(z2) - ee(zp)))
        emit(f"{t:8.0f} {ep:+9.1f}% {ee(z1):+9.1f}% {ee(z1)-ep:+9.2f} {ee(z2):+9.1f}% {ee(z2)-ee(zp):+10.2f} "
             f"{np.interp(t, z1['Re'], z1['c_eff']):6.3f}")
    emit(f"max |R61 - principle| = {zmax:.2f} pts (criterion 2: <= 2)")
    emit(); emit("APG BOUNDARY LAYERS (Bobke et al. 2017; NOT blind, see R61.md; marched from x = 347): C_f error vs LES")
    apg = {}; napg = 0
    for c in APG:
        a2 = R[("apg", c, beta)]
        apg[c] = [100 * (mm / ll - 1) for mm, ll in zip(a2["cf"], a2["cf_les"])]
        ok = all(abs(v) <= 5 for xx, v in zip(XS, apg[c]) if xx >= 1500); napg += ok
        emit(f"== {c}  x:      " + " ".join(f"{xx:7d}" for xx in XS) + f"   x 1500-2300 within 5%: {ok}")
        emit("   Result 61  " + " ".join(f"{v:+6.1f}%" for v in apg[c]))
        emit("   c_eff      " + " ".join(f"{v:7.3f}" for v in a2["c_eff"]))
        emit("   v_E/u_m    " + " ".join(f"{v:7.3f}" for v in a2["vE_um"]))
    emit(f"APG layers within +-5% at x 1500-2300: {napg}/5 (criterion 3)")

    # ---- free shear
    emit(); emit("FREE SHEAR (similarity form, infinite Re): S (error outside the measured range); g1 = ODE max step 2e-3 / 6000"
                 " samples, g2 = 1e-3 / 12000. Round wake: S = (U_inf/u0) dr_1/2/dx, target 0.27-0.68 (held out, test d)")
    emit(f"{'flow':12s} {'S g1':>8s} {'S g2':>8s} {'g2/g1-1':>8s} {'err':>6s}  {'lamE/x01':>8s} {'x01':>5s} {'vE/um':>6s}"
         f" {'tau_o/tmax':>10s} {'xi*':>5s} {'r*':>5s}  conv(g1,g2) iters(g1,g2) spread(g2)")
    S61 = {}; P = {}
    for f, lab in FLOWS:
        g1, g2 = R[("sym", f, "g1", beta)], R[("sym", f, "g2", beta)]
        S61[lab] = g2["S"]; P[lab] = g2["prof"]
        emit(f"{lab:12s} {g1['S']:8.4f} {g2['S']:8.4f} {g2['S']/g1['S']-1:+8.1e} {err(lab, g2['S']):+5.0f}%  "
             f"{g2['lamE']/g2['x01']:8.3f} {g2['x01']:5.2f} {g2['vE_um']:6.3f} {g2['w_o']/g2['w_max']:10.3f} "
             f"{g2['xi_star']:5.2f} {(g2['r_o'] or np.nan):5.2f}  {g1['converged']},{g2['converged']} "
             f"{g1['iters']},{g2['iters']} {g2['spread']:.1e}")
    ML = {}
    for rr, ns in ML_N.items():
        lab = f"mixing layer r={rr:g}"
        parts = []
        for n in ns:
            q = R[("ml", rr, n, beta)]; ML[(rr, n)] = q
            parts.append(f"n{n} {q['S']:.4f}{'' if q['converged'] else '*'}")
        qf, qp = ML[(rr, ns[-1])], ML[(rr, ns[-2])]
        S61[lab] = qf["S"]
        emit(f"{lab:20s} " + "  ".join(parts) + f"  (finest two {qf['S']/qp['S']-1:+.1e}; err finest {err(lab, qf['S']):+.0f}%)"
             f"  lamE/W hi/lo {qf['lamE_hi']:.3f}/{qf['lamE_lo']:.3f}  vE/um hi/lo {qf['vE_um_hi']:.3f}/{qf['vE_um_lo']:.3f}")
    emit("  (* = pseudo-time residual cap; Result 60's r = 0.6 study of this layer: n 9601 0.0535, n 19201 0.0522)")

    emit(); emit("WALL JET (shelf-free march, inertia floor 1e-2 U_m; measured S 0.073-0.081, y_m/y_1/2 0.13-0.17;"
                 " drift = momentum change over the last three quarters)")
    wj = {}
    for d in (0.005, 0.0025):
        w = R[("wj", d, beta)]; wj[d] = w
        if not np.isfinite(w["S"]):
            emit(f"  dx={d:<7g} FAILED {w.get('msg', '')}"); continue
        emit(f"  dx={d:<7g} S {w['S']:.4f} ({err('wall jet', w['S']):+5.0f}%)  y_m/y_1/2 end {w['ym']:.3f} (mean 2nd half {w['ym_mid']:.3f})"
             f"  drift {100*w['drift']:+.1f}%  de/y_1/2 {w['de']:.2f}  lam_E/W {w['lamE_W']:.3f}  v_E/u_m {w['vE_um']:.3f}")
    S61["wall jet"] = wj[0.0025]["S"]

    emit(); emit("RATIOS (measured wake/plane jet 0.55-1.05; round/plane jet 0.82-1.0; round/plane wake 2.6-9.4); finest grid")
    emit(f"  wake/plane jet {S61['plane wake']/S61['plane jet']:.3f}   round/plane jet {S61['round jet']/S61['plane jet']:.3f}"
         f"   round/plane wake {S61['round wake']/S61['plane wake']:.3f}")

    # ---- held-out tests
    emit(); emit("HELD-OUT (a): ROUND JET PROFILES vs Hussein, Capp & George 1994 LDA (eta = r/(x - x0))")
    d = np.genfromtxt(HCG, delimiter=",", names=True)
    emit("  eta          " + " ".join(f"{x:7.3f}" for x in ETA_U))
    emit("  U/Uc data    " + " ".join(f"{float(np.interp(x, d['eta'], d['U_Uc'])):7.3f}" for x in ETA_U))
    pj = P["round jet"]
    for tag in ("own", "matched"):
        q = pj[tag]
        emit(f"  U/Uc {tag:7s} " + " ".join(f"{v:7.3f}" for v in q["U"]) + f"   (S used {q['S_used']:.4f}; max |dU/Uc| eta<=0.2: {q['dU']:.3f})")
    emit("  -uv/Uc^2 at eta 0.02/0.04/0.065/0.08/0.10/0.15:  data " +
         " ".join(f"{float(np.interp(x, d['eta'], d['uv_Uc2'])):.4f}" for x in (0.02, 0.04, 0.065, 0.08, 0.10, 0.15)))
    for tag in ("own", "matched"):
        q = pj[tag]
        emit(f"     {tag:7s} " + " ".join(f"{v:.4f}" for v in q["uv"]) + f"   peak {q['uv_peak']:.4f} at eta {q['eta_peak']:.3f}"
             f" (data 0.0209 at 0.065; {100*(q['uv_peak']/0.0209-1):+.0f}%, eta {100*(q['eta_peak']/0.065-1):+.0f}%)")
    emit("  nu_t/(Uc(x-x0)) at eta 0.02/0.04/0.06/0.08/0.10:  data " +
         " ".join(f"{float(np.interp(x, d['eta'], d['nut_over_Uc_x'])):.5f}" for x in (0.02, 0.04, 0.06, 0.08, 0.10)))
    for tag in ("own", "matched"):
        q = pj[tag]
        emit(f"     {tag:7s} " + " ".join(f"{v:.5f}" for v in q["nut"]) + f"   mean eta 0.02-0.10 {q['nut_mean']:.5f}"
             f" (data 0.00292; {100*(q['nut_mean']/0.00292-1):+.0f}%)")
    a1 = pj["matched"]["dU"] <= 0.05
    a2 = abs(pj["own"]["uv_peak"] / 0.0209 - 1) <= 0.15 and abs(pj["own"]["eta_peak"] / 0.065 - 1) <= 0.20
    a3 = abs(pj["own"]["nut_mean"] / 0.0029 - 1) <= 0.20
    emit(f"  a1 (U/Uc within 0.05, matched): {a1}   a2 (peak within 15%, eta within 20%, own S): {a2}   a3 (nu_t mean within 20%, own S): {a3}")

    emit(); emit("HELD-OUT (b): PLANE WAKE vs Moser, Rogers & Ewing 1998 and Wygnanski et al. 1986")
    pw = P["plane wake"]
    b1 = 0.23 <= pw["peak"] <= 0.27 and 0.40 <= pw["y_b"] <= 0.50
    b2 = 0.072 <= S61["plane wake"] <= 0.103
    emit(f"  peak -uv/(U0^2 beta) = {pw['peak']:.3f} at y/b = {pw['y_b']:.3f} (data 0.24-0.26 at ~0.45): b1 {b1}")
    emit(f"  S = {S61['plane wake']:.4f}; Wygnanski unforced generators 0.072-0.103 (strip 0.072 ... airfoil 0.103); "
         f"Moser DNS 0.060 unforced / 0.105 weakly forced: b2 {b2}")

    emit(); emit("HELD-OUT (c): MIXING LAYER momentum-thickness growth r_m = (Uc/dU) d delta_m/dx = S delta_m/(y09 - y01)"
                 " vs Rogers & Moser 1994 (0.014 DNS; 0.014-0.022 experiments)")
    for rr, ns in ML_N.items():
        emit(f"  r={rr:<3g} " + "  ".join(f"n{n}: r_m {ML[(rr, n)]['rm']:.4f}" for n in ns) +
             f"   delta_m/(y09-y01) {ML[(rr, ns[-1])]['dm_D']:.3f}  delta_w/delta_m {ML[(rr, ns[-1])]['dw_dm']:.2f} (DNS 4.8, erf 4.44)")
    rm9 = ML[(0.9, ML_N[0.9][-1])]["rm"]; c1 = bool(0.014 <= rm9 <= 0.022)
    emit(f"  c1 (r = 0.9, finest n {ML_N[0.9][-1]}: r_m {rm9:.4f} in 0.014-0.022): {c1}")

    emit(); emit("HELD-OUT (d): AXISYMMETRIC WAKE vs Johansson, George & Gourlay 2003 (disk S 0.68, DNS S 0.27)")
    rw = P["round wake"]
    d1 = 0.27 <= S61["round wake"] <= 0.68
    rat = S61["round wake"] / S61["plane wake"]; d2 = 2.6 <= rat <= 9.4
    emit(f"  S = {S61['round wake']:.4f} ({err('round wake', S61['round wake']):+.0f}% outside 0.27-0.68): d1 {d1}")
    emit(f"  round/plane wake = {rat:.3f} (measured ranges 2.6-9.4): d2 {d2}")
    emit("  deficit f at xi 0.5/1/1.5/2/2.5: model " + " ".join(f"{v:.3f}" for v in rw["f"]) +
         "   data (C7) " + " ".join(f"{v:.3f}" for v in rw["fdata"]) + f"   max |df| xi<=2.5: {rw['dfmax']:.3f}")
    emit(f"  peak -uv/u0^2 = {rw['uv_peak']:.4f}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(dict(
        beta=beta, parallel=par, zpg=zrows, apg=apg, S=S61, prof=P, ml={f"{k[0]}|{k[1]}": v for k, v in ML.items()},
        wj={str(k): v for k, v in wj.items()}, held_out=dict(a1=a1, a2=a2, a3=a3, b1=b1, b2=b2, c1=c1, d1=d1, d2=d2)),
        indent=1, default=float))
