"""D40 check script and assumption test (data only; no march, no solver, no law scored).

Question (reports/turbmom_derivations.md D40): does Result 61's own entrainment construction,
    l_outer = kappa y (1 - y/Y),  Y = delta99 + lambda_E,  lambda_E = beta v_E W / u_m   (c_eff = Y/delta99),
read consistently when the stress peak leaves the wall, give a different lambda_E in APG with no new constant and
the same ZPG value? Assumption tested: A15 (ledger #15), and its sub-assumption A23 (the eddy-limiting surface lies
at or beyond delta99, Y >= delta99). This is NOT evidence for any law.

Part 1  E1, the exact kinematics of the delta99 contour (sympy): along u(x, y99(x)) = a U_e(x), with the steady
        boundary-layer equations, Q = int_0^y99 u dy obeys
            dQ/dx = [ -(1 - a^2) U_e U_e' - d tau/dy ] / (du/dy)   at y99     (a = 0.99 for delta99).
        Pressure-driven part v_P = -(1 - a^2) U_e U_e' / u_y; stress-driven part v_T = -tau_y / u_y.
Part 2  ZPG baseline (Schlatter & Orlu 2010, ten profiles): l/delta99, R61's ratio l_DNS/l_R61 at eta 0.5, 0.7
        (the reference r_Z), v_E/u_tau from Q+(Re_theta) with d theta/dx = C_f/2, W_s/delta99, U_e delta*/delta99/u_tau.
Part 3  Bobke et al. 2017 APG LES at the scored stations: v_E (dQ/dx), v_P, v_T, the identity residual, u_m,
        y_R/delta99, l/delta99, v_E/u_m, and c_eff for each reading of R61's construction against c_req, the c_eff at
        which R61's outer length would err on the LES profile by the same ratio as in ZPG at the same Re_tau.
Part 4  Kitsios et al. 2017 self-similar layers (beta 1, 39; held out from every D40 choice): the same quantities.
Part 5  Spread of c_req and of the readings over the processing choices (fit window, v_E smoothing).

Readings of lambda_E (all with R61's beta = 0.3906 fixed on the ZPG march, unless refit is stated):
  R61  v_E = dQ/dx, W = delta99, u_m = sqrt(tau_R)                 (as committed)
  C1   v_E -> v_E - v_P (stress-driven advance only)                 ZPG identical (U_e' = 0)
  C2   u_m -> u_tau (the owning wall's stress)                       ZPG identical (tau_R = tau_w)
  C3   W -> W_s = int tau dy / tau_R (R60's width), beta refit on ZPG DNS at Re_theta 2000
  C4   W -> delta99 - y_R (production site to front)                 ZPG identical (y_R = 0); free flows change
  C5   u_m -> U_e delta*/delta99 (Zagarola-Smits), beta refit on ZPG DNS at Re_theta 2000

    python validation/turbmom_d40_outer_cap.py > validation/turbmom_d40_outer_cap.log
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import _bl  # noqa: E402
from turbmom.principle import CONST as K  # noqa: E402

BETA = 0.3906038890506286           # R61's designated value (ZPG march, Re_theta 1800-2200)
KAP, A_VD, C_ZPG = K["kappa"], K["A"], K["c"]
XS = (600, 1500, 1800, 2100, 2300)
ETAS = (0.5, 0.7)
np.set_printoptions(precision=4)


# ---------------------------------------------------------------- Part 1: E1 (sympy)
def part1():
    x = sp.symbols("x")
    a = sp.symbols("a", positive=True)
    Ue, Uep = sp.Function("U_e")(x), sp.symbols("Uep")
    u, ux, uy, v, ty = sp.symbols("u u_x u_y v tau_y")
    yp = (a * Uep - ux) / uy                         # contour slope from d/dx[u(x, y99)] = a U_e'
    dQ = u * yp - v                                  # d psi(x, y99(x))/dx = psi_x + psi_y y99' = -v + u y99'
    mom = sp.Eq(u * ux + v * uy, Ue * Uep + ty)      # steady BL momentum, -p_x = U_e U_e'
    dQ = sp.simplify(dQ.subs(ux, sp.solve(mom, ux)[0]).subs(u, a * Ue))
    target = (-(1 - a**2) * Ue * Uep - ty) / uy
    print("Part 1. E1 (contour kinematics + BL momentum): dQ/dx - [-(1-a^2) U_e U_e' - tau_y]/u_y =",
          sp.simplify(dQ - target))


# ---------------------------------------------------------------- Part 2: ZPG
def lratio_R61(yp, eta, l, c):
    return l / (KAP * yp * (1 - np.exp(-yp / A_VD)) * np.maximum(1 - eta / c, 1e-12))


def part2():
    rows = []
    for f in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
        q = _bl(f); yp, Up, uvp, Sp = q.yp, q.U, q.uv, q.meta["dUdy"]
        Re = q.Re_tau; tau = Sp - uvp
        m = (yp > 0) & (yp <= Re * 1.0000001)
        Ue = float(np.interp(Re, yp, Up)) / 0.99 if Up[-1] < 0 else float(Up[-1])
        Q = float(np.trapezoid(Up[m], yp[m]))
        ds = float(np.trapezoid(1 - Up[m] / Ue, yp[m]))
        with np.errstate(all="ignore"):
            l = np.sqrt(np.clip(-uvp, 0, None)) / np.maximum(Sp, 1e-12)
        eta = yp / Re
        r = [float(np.interp(e, eta[m], lratio_R61(yp[m], eta[m], l[m], C_ZPG))) for e in ETAS]
        lod = [float(np.interp(e, eta[m], l[m])) / Re for e in (0.3,) + ETAS]
        Ws = float(np.trapezoid(tau[m], yp[m])) / float(tau[m].max()) / Re
        rows.append(dict(Ret=Re, Reth=q.meta["Re_theta"], Ue=Ue, Q=Q, ds=ds / Re, r=r, lod=lod, Ws=Ws))
    Reth = np.array([r["Reth"] for r in rows]); Qp = np.array([r["Q"] for r in rows])
    b, lna = np.polyfit(np.log(Reth), np.log(Qp), 1)
    print("Part 2. ZPG DNS (Schlatter & Orlu 2010). Q+ = int_0^delta99 U+ dy+ fitted as a Re_theta^b:"
          f" b = {b:.4f} (max |fit/data - 1| = {np.max(np.abs(np.exp(lna) * Reth**b / Qp - 1)):.4f})")
    print("  v_E/u_tau = (u_tau/U_e) dQ+/dRe_theta  (from d theta/dx = C_f/2; ZPG momentum integral)")
    print("  Re_theta Re_tau  l/d99 @eta .3 .5 .7    r_Z=l_DNS/l_R61 @.5 .7   v_E/u_tau  c_eff(DNS)  W_s/d99  UeD*/(d99 u_tau)")
    for r in rows:
        dQ = np.exp(lna) * b * r["Reth"] ** (b - 1)
        r["vE_ut"] = dQ / r["Ue"]
        r["zs"] = r["Ue"] * r["ds"]
        print(f"  {r['Reth']:7.0f} {r['Ret']:6.0f}  {r['lod'][0]:.3f} {r['lod'][1]:.3f} {r['lod'][2]:.3f}"
              f"            {r['r'][0]:.3f} {r['r'][1]:.3f}        {r['vE_ut']:.3f}     {1 + BETA * r['vE_ut']:.3f}"
              f"      {r['Ws']:.3f}    {r['zs']:.3f}")
    print(f"  R61 march at Re_theta 1800-2200 (designated case): <v_E/u_m> = 0.118/beta = {0.118 / BETA:.3f},"
          f" c_eff = {C_ZPG:.3f}")
    return rows


def rZ_at(rows, Ret, k):
    lr = np.log([r["Ret"] for r in rows]); v = [r["r"][k] for r in rows]
    o = np.argsort(lr)
    return float(np.interp(np.log(Ret), lr[o], np.array(v)[o]))


def zpg_ref(rows):
    o = sorted(rows, key=lambda r: abs(r["Reth"] - 2000))[0]
    return o["Ws"], o["zs"], o["Reth"]


# ---------------------------------------------------------------- station analysis (APG and Kitsios)
def fitd(y, f, D, w):
    sel = (y > (1 - w) * D) & (y < (1 + w) * D)
    p = np.polyfit(y[sel] - D, f[sel], 2)
    return float(np.polyval(p, 0.0)), float(p[1])


def station(y, U, uv, nu, ut, D, Ue, Uep, vE, rows, beta3, beta5, w=0.15):
    S = np.gradient(U, y); tau = nu * S - uv
    m = (y > 0) & (y <= D)
    uD, uy = fitd(y, U, D, w); _, ty = fitd(y, tau, D, w)
    a = uD / Ue
    vP = -(1 - a * a) * Ue * Uep / uy
    vT = -ty / uy
    iR = int(np.argmax(np.where(m, tau, -np.inf)))
    tR = float(tau[iR]); yR = float(y[iR]) / D; um = np.sqrt(tR)
    Ws = float(np.trapezoid(np.append(tau[m], np.interp(D, y, tau)), np.append(y[m], D))) / tR / D
    ds = float(np.trapezoid(np.append(1 - U[m] / Ue, 1 - uD / Ue), np.append(y[m], D))) / D
    with np.errstate(all="ignore"):
        l = np.sqrt(np.clip(-uv, 0, None)) / np.maximum(S, 1e-12)
    Ret = D * ut / nu; yp = y * ut / nu; eta = y / D
    lod = [float(np.interp(e, eta, l)) / D for e in (0.3,) + ETAS]
    creq, g0 = [], []
    mm = y > 0
    for k, e in enumerate(ETAS):
        g0.append(float(np.interp(e, eta[mm], l[mm] / (KAP * y[mm] * (1 - np.exp(-yp[mm] / A_VD))))))
        g = g0[-1] / rZ_at(rows, Ret, k)
        creq.append(e / (1 - g) if g < 1 else np.inf)
    creq1 = [e / (1 - g) if g < 1 else np.inf for e, g in zip(ETAS, g0)]     # r = 1: no ZPG normalisation
    c = dict(R61=1 + BETA * vE / um, C1=1 + BETA * (vE - vP) / um, C2=1 + BETA * vE / ut,
             C3=1 + beta3 * vE * Ws / um, C4=1 + BETA * vE * (1 - yR) / um, C5=1 + beta5 * vE / (Ue * ds))
    c["C4+C5"] = 1 + beta5 * vE * (1 - yR) / (Ue * ds)
    c["C1+C4+C5"] = 1 + beta5 * (vE - vP) * (1 - yR) / (Ue * ds)
    # E3 branch check: (tau/tau_R)^p (front-owned region, tau_o = tau_R) against R61's cap at eta 0.7
    tp7 = max(float(np.interp(0.7, eta, tau)) / tR, 0.0) ** K["p"]
    cap7 = max(1 - 0.7 / max(c["R61"], 1.0), 0.0)
    return dict(a=a, vE=vE, vP=vP, vT=vT, res=(vE - vP - vT) / vE, um=um, tRw=tR / ut**2, yR=yR, Ws=Ws, ds=ds,
                lod=lod, creq=creq, creq1=creq1, g0=g0, c=c, Ret=Ret, vEum=vE / um, tp7=tp7, cap7=cap7)


def sm(a, w):
    if w <= 1:
        return a
    return np.convolve(np.pad(a, w // 2, mode="edge"), np.ones(w) / w, mode="valid")


def bobke_case(c, rows, beta3, beta5, w=0.15, smooth=3):
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{c}.npz")
    x = d["x"].astype(float); nu = float(d["nu"][0]); Ue = d["Ue"].astype(float); ut = d["ut"].astype(float)
    Uep = np.gradient(sm(Ue, 21), x)
    idx = d["idx"]; xs = x[idx]
    Q = []
    for j, i in enumerate(idx):
        y = d["y"][j].astype(float); u = d["U"][j].astype(float); D = float(d["delta99"][i])
        mm = y < D
        Q.append(np.trapezoid(np.append(u[mm], np.interp(D, y, u)), np.append(y[mm], D)))
    vE = sm(np.gradient(np.array(Q), xs), smooth)
    out = []
    for X in XS:
        j = int(np.argmin(np.abs(xs - X))); i = int(idx[j])
        s = station(d["y"][j].astype(float), d["U"][j].astype(float), d["uv"][j].astype(float), nu, float(ut[i]),
                    float(d["delta99"][i]), float(Ue[i]), float(Uep[i]), float(vE[j]), rows, beta3, beta5, w)
        s["x"] = float(xs[j]); s["beta"] = float(d["beta"][i])
        out.append(s)
    return out


def kitsios(rows, beta3, beta5, w=0.15):
    st = {}
    for line in (ROOT / "data/apg_kitsios2017/stations.dat").read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        p = line.split(); st.setdefault(p[0], []).append([float(v) for v in p[1:]])
    nu = 0.000285714
    out = {}
    for case, xs_tag in (("beta1", ("268.9", "280.0", "291.1")), ("beta39", ("310.7", "329.8", "348.9"))):
        S = np.array(st[case]); X, ut, D, Ue = S[:, 0], S[:, 1], S[:, 2], S[:, 7]
        prof = [np.loadtxt(ROOT / f"data/apg_kitsios2017/kitsios2017_{case}_x{t}.dat") for t in xs_tag]
        Q = []
        for k, P in enumerate(prof):
            y, u = P[:, 0], P[:, 1]; mm = y < D[k]
            Q.append(np.trapezoid(np.append(u[mm], np.interp(D[k], y, u)), np.append(y[mm], D[k])))
        k = 1
        vE = (Q[2] - Q[0]) / (X[2] - X[0]); Uep = (Ue[2] - Ue[0]) / (X[2] - X[0])
        P = prof[k]
        s = station(P[:, 0], P[:, 1], P[:, 5], nu, ut[k], D[k], Ue[k], Uep, vE, rows, beta3, beta5, w)
        s["x"] = X[k]; s["beta"] = S[k, 6]
        out[case] = s
    return out


CANDS = ("R61", "C1", "C2", "C3", "C4", "C5", "C4+C5", "C1+C4+C5")


def show(s, label):
    cr = " ".join(f"{v:5.3f}" if np.isfinite(v) else "  inf" for v in s["creq"])
    print(f"  {label} beta={s['beta']:5.2f} Ret={s['Ret']:5.0f} tau_R/tau_w={s['tRw']:5.2f} y_R/d99={s['yR']:.2f}"
          f" W_s/d99={s['Ws']:.3f} d*/d99={s['ds']:.3f}")
    print(f"      l/d99 @eta .3 .5 .7: {s['lod'][0]:.3f} {s['lod'][1]:.3f} {s['lod'][2]:.3f} | v_E/u_m={s['vEum']:.3f}"
          f" v_P/v_E={s['vP'] / s['vE']:+.3f} v_T/v_E={s['vT'] / s['vE']:.3f} residual={s['res']:+.3f} (a={s['a']:.4f})")
    print("      c_req @eta .5 .7: " + cr + " | c_eff: " + " ".join(f"{k} {s['c'][k]:.3f}" for k in CANDS))


def main():
    part1()
    rows = part2()
    Ws_Z, zs_Z, Rz = zpg_ref(rows)
    beta3, beta5 = BETA / Ws_Z, BETA * zs_Z
    print(f"  refits on the ZPG DNS profile at Re_theta {Rz:.0f}: beta3 = beta/(W_s/d99) = {beta3:.4f},"
          f" beta5 = beta U_e d*/(d99 u_tau) = {beta5:.4f}")
    print("\nPart 3. Bobke et al. 2017 APG LES, scored stations (v_E = dQ/dx, 3-station smoothing; fits on 0.85-1.15 d99)")
    allst = {}
    for c in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        print(c + ":")
        allst[c] = bobke_case(c, rows, beta3, beta5)
        for s in allst[c]:
            show(s, f"x={s['x']:6.0f}")
    print("\nPart 4. Kitsios et al. 2017 self-similar layers (middle station; v_E and U_e' by central difference over the"
          " three stations); held out from every D40 choice")
    ks = kitsios(rows, beta3, beta5)
    for case, s in ks.items():
        show(s, f"{case:6s} x={s['x']:6.1f}")
    print(f"  (the code clips c_eff at 1: Kitsios beta39 R61 c_eff as marched would be"
          f" {max(ks['beta39']['c']['R61'], 1.0):.3f}; delta99 lies in the rotational free stream there)")
    print("\nPart 5. Summary over the 25 scored Bobke stations")
    flat = [s for c in allst for s in allst[c]]
    for k, e in enumerate(ETAS):
        cr = np.array([s["creq"][k] for s in flat])
        print(f"  eta {e}: c_req min {cr.min():.3f} median {np.median(cr):.3f} max {cr.max():.3f};"
              f" stations with c_req < 1 (out of reach of lambda_E >= 0 IF fixed profiles, r_Z transfer, matched Re_tau): {int(np.sum(cr < 1))}/25;"
              f" c_req < {C_ZPG}: {int(np.sum(cr < C_ZPG))}/25")
    d57 = [abs(s["creq"][0] - s["creq"][1]) for s in flat]
    print(f"  |c_req(eta .5) - c_req(eta .7)| at one station: max {max(d57):.3f} (no single Y fits both where large)")
    for f_l in (0.97, 1.03):
        n5 = sum(1 for s in flat if s["g0"][0] * f_l / rZ_at(rows, s["Ret"], 0) > 1 - 0.5 / 1.0)
        n7 = sum(1 for s in flat if s["g0"][1] * f_l / rZ_at(rows, s["Ret"], 1) > 1 - 0.7 / 1.0)
        print(f"  l_LES scaled by {f_l:.2f}: stations with c_req < 1 at eta .5 {25 - n5}/25, at eta .7 {25 - n7}/25")
    c1 = np.array([s["creq1"][0] for s in flat])
    rz = [r for r in rows if abs(r["Reth"] - 2000) < 5][0]
    cz = 0.5 / (1 - rz["r"][0] * (1 - 0.5 / C_ZPG))
    print(f"  c_req with r = 1 (no ZPG normalisation), eta .5: APG {c1.min():.3f}-{c1.max():.3f};"
          f" ZPG DNS at Re_theta 2001 {cz:.3f}. So c_req < 1 does not by itself place a front inside d99.")
    tp = np.array([s["tp7"] for s in flat]); cp = np.array([s["cap7"] for s in flat])
    print(f"  E3 branch check at eta 0.7: (tau/tau_R)^p {tp.min():.3f}-{tp.max():.3f} against R61 cap"
          f" {cp.min():.3f}-{cp.max():.3f}; branch active at {int(np.sum(tp < cp))}/25 stations")
    print("  reading:  c_eff min  median  max | median (c_eff - c_req) @eta .5 .7 | stations |c_eff - c_req| <= 0.03 @.5")
    for kname in CANDS:
        ce = np.array([s["c"][kname] for s in flat])
        dd = [np.median(ce - np.array([s["creq"][k] for s in flat])) for k in range(2)]
        hit = int(np.sum(np.abs(ce - np.array([s["creq"][0] for s in flat])) <= 0.03))
        ex = np.median([(1 - 0.5 / s["c"][kname]) / (1 - 0.5 / s["creq"][0]) for s in flat])
        print(f"  {kname:8s}  {ce.min():.3f}  {np.median(ce):.3f}  {ce.max():.3f} |  {dd[0]:+.3f} {dd[1]:+.3f}"
              f"                     | {hit}/25 ; median l_reading/l_needed @eta .5 = {ex:.3f};"
              f" min (c_eff - c_req) @eta .5 {np.min(ce - np.array([s['creq'][0] for s in flat])):+.3f}")
    vp = np.array([s["vP"] / s["vE"] for s in flat]); rs = np.array([s["res"] for s in flat])
    print(f"  v_P/v_E range {vp.min():+.3f} to {vp.max():+.3f}; E1 residual (v_E - v_P - v_T)/v_E {rs.min():+.3f} to"
          f" {rs.max():+.3f} (normal stresses, p(y), x-smoothing; E1 is exact only for the BL equations)")
    print("  processing spread (fit window 0.10/0.15/0.20 d99; v_E smoothing 1/3/5 stations), max |change| over stations:")
    base = {(c, k): s for c in allst for k, s in enumerate(allst[c])}
    dmax = {n: 0.0 for n in ("creq.5", "creq.7") + CANDS}
    for w, smo in ((0.10, 3), (0.20, 3), (0.15, 1), (0.15, 5)):
        for c in allst:
            for k, s in enumerate(bobke_case(c, rows, beta3, beta5, w=w, smooth=smo)):
                b0 = base[(c, k)]
                for j, n in enumerate(("creq.5", "creq.7")):
                    if np.isfinite(s["creq"][j]) and np.isfinite(b0["creq"][j]):
                        dmax[n] = max(dmax[n], abs(s["creq"][j] - b0["creq"][j]))
                for n in CANDS:
                    dmax[n] = max(dmax[n], abs(s["c"][n] - b0["c"][n]))
    print("   " + " ".join(f"{n} {v:.3f}" for n, v in dmax.items()))
    # c_req with the ZPG reference taken at the designated case (Re_theta 2001) instead of matched Re_tau
    r2001 = [r for r in rows if abs(r["Reth"] - 2000) < 5][0]["r"]
    alt, c5 = [], []
    for s in flat:
        for k in range(2):
            g = (1 - ETAS[k] / s["creq"][k]) * rZ_at(rows, s["Ret"], k) / r2001[k]
            alt.append(abs(ETAS[k] / (1 - g) - s["creq"][k]))
            if k == 0:
                c5.append(ETAS[k] / (1 - g))
    c5 = np.array(c5)
    print(f"  c_req with r_Z from the Re_theta 2001 profile instead of matched Re_tau: max |change| {max(alt):.3f};"
          f" eta .5: min {c5.min():.3f} median {np.median(c5):.3f} max {c5.max():.3f}, < 1 at {int(np.sum(c5 < 1))}/25;"
          " min over stations of (c_eff - c_req): " + " ".join(
              f"{n} {min(s['c'][n] - c for s, c in zip(flat, c5)):+.3f}" for n in CANDS))
    part6(rows, allst)


def edge_eta(eta, tau, eps):
    """first eta above the stress peak where tau/tau_R falls below eps (linear interpolation)"""
    iR = int(np.argmax(tau)); t = tau / tau[iR]
    for k in range(iR + 1, len(t)):
        if t[k] < eps:
            return float(np.interp(eps, [t[k], t[k - 1]], [eta[k], eta[k - 1]]))
    return np.nan


def part6(rows, allst):
    print("\nPart 6. Where is the stress front? eta_eps = y/d99 at which tau/tau_R falls to eps above the peak")
    print("  (tests the reading 'the eddy-limiting surface moves inside d99 in APG'; eps 0.02 0.05 0.10)")
    for f in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
        q = _bl(f); eta = q.yp / q.Re_tau; tau = q.meta["dUdy"] - q.uv
        if abs(q.meta["Re_theta"] - 1000) < 20 or abs(q.meta["Re_theta"] - 2000) < 20:
            print(f"  ZPG Re_tau {q.Re_tau:5.0f}: eps .02 .05 .10 " + " ".join(f"{edge_eta(eta, tau, e):.3f}" for e in (0.02, 0.05, 0.1)))
    for c in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{c}.npz"); nu = float(d["nu"][0]); xs = d["x"][d["idx"]]
        vals = []
        for X in XS:
            j = int(np.argmin(np.abs(xs - X))); i = int(d["idx"][j]); D = float(d["delta99"][i])
            y = d["y"][j].astype(float); U = d["U"][j].astype(float)
            tau = nu * np.gradient(U, y) - d["uv"][j].astype(float)
            vals.append([edge_eta(y / D, tau, e) for e in (0.02, 0.05, 0.1)])
        v = np.array(vals)
        print(f"  {c:5s} x 600-2300: eps .02 {v[:, 0].min():.3f}-{v[:, 0].max():.3f}  .05 {v[:, 1].min():.3f}-"
              f"{v[:, 1].max():.3f}  .10 {v[:, 2].min():.3f}-{v[:, 2].max():.3f}")


if __name__ == "__main__":
    main()
