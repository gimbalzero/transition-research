"""Result 47: does the plane wake remember its generator?  (src/turbmom/wake.py; new options
freeshear.symmetric_maxstress, mixing_layer_rule('maxstress'), symmetric_history(stress_factor=...),
walljet outer='maxstress'.  Every default is unchanged.)

Rules and criteria were fixed in the report before any wake was solved (commit 3b83b59), and the
measured-state start was added as a disclosed amendment before it was run (commit ef222cf).

DATA  Weygandt & Mehta (1989, JIAA TR-95 / NASA-CR-185917) flat-plate wake, digitised in
      data/plane_wake_weygandt_mehta1989/: tripped boundary layers, Re_theta0 = 900, H = 1.46,
      c_f = 0.0048; mean stations x/theta = 8.4 ... 1093, peak stresses x/theta = 94 ... 1064.
      Plane jet: Gutmark & Wygnanski (1976), AGARD SHL31 (data/free_shear_agard/).
(a)   March the full thin-layer equations from the trailing edge, with the principle's own
      boundary layer at Re_theta0 = 900 (bl.march from the Schlatter-Orlu DNS at 677, constants frozen)
      as the initial condition and its stress as the initial carried intensity; Result 18's
      free-shear length after the edge; variants none / H-sigma lam = 1, 7.36 (Result 41 fit), 9.61.
      Amendment: also from the measured state at x/theta = 351 (Gaussian, measured U0 and b,
      sigma_0 = its momentum-balance stress at S = 0.079).
(b)   B1 Townsend's large-eddy equilibrium (data): C_L = nu_T / (y_1/2 sqrt(k_max)), wake vs plane jet.
      B2 nu_t = kappa H(edges) sqrt(tau_max,region) on all flows.  B3 H-sigma (lam = 7.36) with the
      stress factor (sigma / sigma_max)^p, gated on the wake/plane-jet ratio >= 0.7.
    python validation/turbmom_wake.py -> .log
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all  # noqa: E402
from turbmom import bl, wake, walljet  # noqa: E402
from turbmom.freeshear import (symmetric_maxstress, mixing_layer_rule, symmetric_history,  # noqa: E402
                               P_STRESS)

LAM_FIT, LAM_BL = 7.359, 9.61          # Result 41: plane-jet fit of H-sigma; Result 14's memory
DW = ROOT / "data" / "plane_wake_weygandt_mehta1989"
MEAN = np.loadtxt(DW / "stations_mean.dat")
TURB = np.loadtxt(DW / "stations_turb.dat")
PAIRS = [(2, 3), (3, 4), (4, 5)]       # station pairs 351-464, 464-750, 750-1093
S_PJ = 0.105
SIM = {None: 0.0695, 1.0: 0.0597, LAM_FIT: 0.0468, LAM_BL: 0.0438}   # Result 41 similarity values


def s_pairs(xt, ue2, b2):
    """S = (U_e/U_0) dy_1/2/dx between consecutive stations (y_1/2 = b/2), as from the data."""
    return [np.sqrt(0.5 * (ue2[i] + ue2[j])) * (np.sqrt(b2[j]) - np.sqrt(b2[i])) / (2 * (xt[j] - xt[i]))
            for i, j in PAIRS]


def bl_start():
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
    nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
    kw = dict(kappa=0.401, A=25.2, p=P_STRESS, cap=1.118, s=0.5)
    r = bl.march(u0, nut0, y, 900, closure="stress_length", dx_frac=0.01, record=[900], closure_kw=kw)
    pr = r["profiles"][900]
    th = np.trapezoid(pr["u"] * (1 - pr["u"]), y); H = np.trapezoid(1 - pr["u"], y) / th
    return y, pr["u"], pr["nut"] * np.abs(np.gradient(pr["u"], y)), dict(Re_theta=th, H=H, cf=pr["cf"])


def job_bl(a):
    """(history, dx_frac, n, ymax, x_end/theta, sigma0 multiplier) from the boundary-layer start."""
    hist, dxf, n, ymax, xend, smul = a
    yb, ub, sb, _ = BL
    y = np.concatenate([[0.0], np.geomspace(0.3, ymax, n - 1)])
    u0 = np.interp(y, yb, ub, right=1.0); s0 = smul * np.interp(y, yb, sb, right=0.0)
    th = 2 * np.trapezoid(u0 * (1 - u0), y)
    xr = sorted(set(list(MEAN[:, 0]) + list(TURB[:, 0]) + [2e3, 5e3, 1e4, 2e4]
                    + list(np.geomspace(1e3, xend, 40))))
    xr = [v for v in xr if v <= xend]
    out, _ = wake.march(y, u0, s0, xend * th * 1.0001, history=hist, dx_frac=dxf,
                        record=[v * th for v in xr])
    return a, dict(th=th, rec=[dict(o, xt=o["x"] / th) for o in out])


def job_meas(a):
    """Amendment: start from the measured state at x/theta = 351 (theta = 1750 nu/U_e)."""
    hist, dxf, n = a
    th = 1750.0
    U0 = 1 / np.sqrt(MEAN[2, 1]); yh = 0.5 * np.sqrt(MEAN[2, 2]) * th
    y = np.concatenate([[0.0], np.geomspace(0.3, 2e6, n - 1)])
    xi = y / yh; f = np.exp(-np.log(2) * xi**2)
    u0 = 1 - U0 * f
    s0 = 0.079 * U0**2 * xi * f                     # momentum-balance stress of the Gaussian at S = 0.079
    dx = [(v - MEAN[2, 0]) * th for v in MEAN[3:, 0]] + [(v - MEAN[2, 0]) * th for v in (2e3, 5e3, 1e4)]
    out, _ = wake.march(y, u0, s0, max(dx) * 1.0001, history=hist, dx_frac=dxf, x_first=0.02 * MEAN[2, 0] * th,
                        record=dx)
    return a, dict(th0=2 * np.trapezoid(u0 * (1 - u0), y), rec=out, U0=U0, yh=yh)


def job_sym(a):
    kind, q = a
    r = symmetric_maxstress(kind, q=q)
    return a, dict(S=r["S"], it=r["iters"], conv=r["converged"])


def job_ml(a):
    rule, r = a
    m = mixing_layer_rule(rule, r=r)
    return a, dict(S=m["S"], it=m["iters"])


def job_wj(a):
    outer, dxf = a
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
    try:
        h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80, outer=outer)
    except Exception as e:
        return a, dict(S=np.nan, ym=np.nan, ok=False, msg=str(e)[:60])
    x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
    M = np.array([b["M"] for b in h])
    ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))
    return a, dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=h[-1]["ym"] / h[-1]["yh"], ok=ok, msg="")


def job_hist(a):
    kind, q, lam, sf = a
    r = symmetric_history(kind, "sigma", lam, q=q, stress_factor=sf)
    return a, dict(S=r["S"], conv=r["converged"], it=r["iters"])


def job_selfsim(dxf):
    """Marcher check: Result 18 started from its own similarity profile must hold S ~ 0.0695."""
    from turbmom.freeshear import symmetric
    m = symmetric("plane_wake")
    th = 1750.0; U0 = 1 / np.sqrt(127.0)
    I = 2 * np.trapezoid(m["f"], m["xi"])
    yh = th / (U0 * I)
    xv = yh**2 / (2 * m["S"] / I * th)
    y = np.concatenate([[0.0], np.geomspace(0.3, 2e6, 499)])
    u0 = 1 - U0 * np.interp(y / yh, m["xi"], m["f"], right=0.0)
    rec = [xv * f for f in (0.3, 1.0, 3.0, 10.0)]
    out, _ = wake.march(y, u0, np.zeros_like(y), rec[-1] * 1.0001, None, dx_frac=dxf, x_first=xv, record=rec)
    xs = np.array([xv] + [o["x"] + xv for o in out]); yhs = np.array([yh] + [o["yh"] for o in out])
    U0s = np.array([U0] + [o["U0"] for o in out])
    S = [(yhs[i + 1] - yhs[i]) / (xs[i + 1] - xs[i]) / np.sqrt(U0s[i] * U0s[i + 1]) for i in range(len(xs) - 1)]
    return dxf, dict(S_sim=m["S"], x01=m["x01"], S=S, tau=[o["tau_max"] / o["U0"] ** 2 for o in out])


def plane_jet_data():
    blocks, cur = {}, None
    for line in open(ROOT / "data" / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]; blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    return {k: np.array(v) for k, v in blocks.items()}


BL = bl_start()

if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    emit("Result 47: the plane wake, near-wake memory and the large-eddy reading")
    emit(f"Initial boundary layer (principle, bl.march from DNS Re_theta 677): Re_theta {BL[3]['Re_theta']:.0f}, "
         f"H {BL[3]['H']:.3f}, c_f {BL[3]['cf']:.5f}   (measured at the trailing edge: 900, 1.46, 0.0048)")
    sp_meas = s_pairs(MEAN[:, 0], MEAN[:, 1], MEAN[:, 2])
    emit("Measured (Weygandt & Mehta 1989): S between stations 351-464 / 464-750 / 750-1093 = "
         + " / ".join(f"{v:.4f}" for v in sp_meas))

    variants = [None, 1.0, LAM_FIT, LAM_BL]
    hk = lambda L: None if L is None else ("sigma", L)
    jobs = [(hk(L), d, 500, 1.2e6, 2e4, 1.0) for L in variants for d in (0.01, 0.005)]
    jobs += [(hk(LAM_FIT), 0.01, 800, 1.2e6, 2e4, 1.0)]                        # grid check
    jobs += [(hk(LAM_FIT), 0.01, 500, 1.2e6, 2e4, m) for m in (0.0, 4.0)]      # sensitivity
    jobs += [(hk(L), 0.01, 700, 1.5e7, 1e6, 1.0) for L in variants]            # far consistency
    jobs += [(("sigma_sf", LAM_FIT), 0.01, 500, 1.2e6, 2e4, 1.0)]              # B3 in the march (info)
    mjobs = [(hk(L), d, 500) for L in variants for d in (0.01, 0.005)]
    with Pool(4) as pool:
        RB = dict(pool.map(job_bl, jobs))
        RM = dict(pool.map(job_meas, mjobs))
        SY = dict(pool.map(job_sym, [("plane_jet", 0.0), ("round_jet", 0.352), ("round_jet", 0.0), ("plane_wake", 0.0)]))
        ML = dict(pool.map(job_ml, [("maxstress", r) for r in (0.0, 0.6, 0.9)]))
        WJ = dict(pool.map(job_wj, [("maxstress", d) for d in (0.01, 0.005)]))
        SS = dict(pool.map(job_selfsim, [0.01, 0.005]))
        H3 = dict(pool.map(job_hist, [("plane_jet", 0.0, LAM_FIT, P_STRESS), ("plane_wake", 0.0, LAM_FIT, P_STRESS)]))

    name = {None: "Result 18 (no history)", 1.0: "H-sigma lam 1", LAM_FIT: "H-sigma lam 7.36 (designated)",
            LAM_BL: "H-sigma lam 9.61 (post hoc)"}

    def at(rec, xt, key):
        xs = np.array([o["xt"] for o in rec]); return float(np.interp(xt, xs, [o[key] for o in rec]))

    def table_bl(res):
        rec = res["rec"]
        ue2 = [1 / at(rec, v, "U0") ** 2 for v in MEAN[:, 0]]
        b2 = [(2 * at(rec, v, "yh") / res["th"]) ** 2 for v in MEAN[:, 0]]
        return ue2, b2, s_pairs(MEAN[:, 0], ue2, b2)

    emit()
    emit("(a) BOUNDARY-LAYER START. Stations: (U_e/U_0)^2 and (b/theta)^2, model vs measured")
    emit(f"{'x/theta':>9s} {'meas':>14s}" + "".join(f"{name[L][:22]:>26s}" for L in variants))
    tabs = {L: table_bl(RB[(hk(L), 0.005, 500, 1.2e6, 2e4, 1.0)]) for L in variants}
    for i, xt in enumerate(MEAN[:, 0]):
        emit(f"{xt:9.1f} {MEAN[i, 1]:6.0f} {MEAN[i, 2]:6.0f}  " + "".join(
            f"{tabs[L][0][i]:12.0f} {tabs[L][1][i]:12.0f} " for L in variants))
    emit()
    emit("Local S between the measured station pairs (351-464 / 464-750 / 750-1093), dx = 0.005 (0.01 in brackets)")
    emit(f"  {'measured':32s} " + " / ".join(f"{v:.4f}" for v in sp_meas))
    for L in variants:
        s5 = tabs[L][2]; s10 = table_bl(RB[(hk(L), 0.01, 500, 1.2e6, 2e4, 1.0)])[2]
        emit(f"  {name[L]:32s} " + " / ".join(f"{a:.4f} ({b:.4f})" for a, b in zip(s5, s10))
             + f"   similarity limit {SIM[L]:.4f}")
    g = table_bl(RB[(hk(LAM_FIT), 0.01, 800, 1.2e6, 2e4, 1.0)])[2]
    emit(f"  grid check, lam 7.36, n = 800, dx 0.01: " + " / ".join(f"{v:.4f}" for v in g))
    emit()
    emit("Peak stress tau_max/U_0^2 at the turbulence stations (measured: Fig. 14)")
    emit(f"{'x/theta':>9s} {'meas':>7s}" + "".join(f"{name[L][:14]:>16s}" for L in variants))
    for i, xt in enumerate(TURB[:, 0]):
        emit(f"{xt:9.1f} {TURB[i, 4]:7.4f}" + "".join(
            f"{at(RB[(hk(L), 0.005, 500, 1.2e6, 2e4, 1.0)]['rec'], xt, 'tau_max') / at(RB[(hk(L), 0.005, 500, 1.2e6, 2e4, 1.0)]['rec'], xt, 'U0')**2:16.4f}"
            for L in variants))
    emit()
    emit("Far-field consistency (n = 700, to x/theta = 1e6): instantaneous S = (1/U_0) dy_1/2/dx and tau_max/U_0^2")
    for L in variants:
        rec = RB[(hk(L), 0.01, 700, 1.5e7, 1e6, 1.0)]["rec"]; th = RB[(hk(L), 0.01, 700, 1.5e7, 1e6, 1.0)]["th"]
        xs = np.array([o["x"] for o in rec]); yh = np.array([o["yh"] for o in rec]); U0 = np.array([o["U0"] for o in rec])
        Sx = np.gradient(yh, xs) / U0
        row = "  ".join(f"x/th {xt:7.0f}: S {np.interp(xt * th, xs, Sx):.4f}" for xt in (1e3, 1e4, 1e5, 1e6))
        emit(f"  {name[L]:32s} {row}   (similarity {SIM[L]:.4f})")
    for d in (0.01, 0.005):
        r = SS[d]
        emit(f"  marcher check, Result 18 from its own similarity profile (S {r['S_sim']:.4f}), dx {d}: S over 0.3-1-3-10 "
             "virtual-origin distances " + " / ".join(f"{v:.4f}" for v in r["S"][1:])
             + "; tau/U0^2 " + " / ".join(f"{v:.4f}" for v in r["tau"]))
    emit(f"  edge diagnostic: model similarity profile 1% point xi = {SS[0.01]['x01']:.2f}; Gaussian (measured shape) "
         f"{np.sqrt(np.log(100) / np.log(2)):.2f} -> Result 18 length with the measured edge is "
         f"{np.sqrt(np.log(100) / np.log(2)) / SS[0.01]['x01']:.2f}x the self-consistent one")
    emit()
    emit("Sensitivity (declared, not for the verdict): lam 7.36, initial carried intensity x 0 / x 1 / x 4")
    for m in (0.0, 1.0, 4.0):
        key = (hk(LAM_FIT), 0.01, 500, 1.2e6, 2e4, m)
        ue2, b2, sp = table_bl(RB[key])
        emit(f"  sigma0 x {m:.0f}: S pairs " + " / ".join(f"{v:.4f}" for v in sp)
             + f";  (b/theta)^2 at 123 / 1093: {b2[1]:.0f} / {b2[5]:.0f}")
    ue2, b2, sp = table_bl(RB[(("sigma_sf", LAM_FIT), 0.01, 500, 1.2e6, 2e4, 1.0)])
    emit(f"  B3 rule in the march (info): S pairs " + " / ".join(f"{v:.4f}" for v in sp))

    emit()
    emit("(a') AMENDMENT: START FROM THE MEASURED STATE AT x/theta = 351 (theta = 1750 nu/U_e)")
    for L in variants:
        for d in (0.005, 0.01):
            res = RM[(hk(L), d, 500)]; rec = res["rec"]
            ue2 = [MEAN[2, 1]] + [1 / o["U0"] ** 2 for o in rec[:3]]
            b2 = [MEAN[2, 2]] + [(2 * o["yh"] / 1750.0) ** 2 for o in rec[:3]]
            sp = s_pairs(MEAN[:, 0], [0, 0] + ue2, [0, 0] + b2)
            far = rec[3:]
            Sfar = "  ".join(f"tau/U0^2 at x/th {xt:.0f}: {o['tau_max'] / o['U0']**2:.4f}" for xt, o in zip((2e3, 5e3, 1e4), far))
            if d == 0.005:
                emit(f"  {name[L]:32s} S pairs " + " / ".join(f"{v:.4f}" for v in sp)
                     + f"   (b/th)^2 at 1093 {b2[-1]:.0f} (meas {MEAN[5, 2]:.0f}), (Ue/U0)^2 {ue2[-1]:.0f} (meas {MEAN[5, 1]:.0f})")
                emit(f"  {'':32s} {Sfar}   [momentum theta/1750 = {res['th0'] / 1750:.3f}]")
            else:
                emit(f"  {'':32s} dx 0.01: S pairs " + " / ".join(f"{v:.4f}" for v in sp))
        emit(f"  {'':32s} tau/U0^2 along x/theta 464/750/1093: " + " / ".join(
            f"{o['tau_max'] / o['U0']**2:.4f}" for o in RM[(hk(L), 0.005, 500)]['rec'][:3]) + "  (measured 0.0445 at 436, 0.047 at 722, 0.044 at 1064)")

    # ---------------- (b)
    emit()
    emit("(b) B1  TOWNSEND'S LARGE-EDDY EQUILIBRIUM (data only)")
    pd = plane_jet_data()
    U, uv = pd["U"], pd["u'v'"]
    xs = np.linspace(0.02, 2.3, 600)
    Ui = np.interp(xs, U[:, 1], U[:, 2]); uvi = np.interp(xs, uv[:, 1], np.abs(uv[:, 2]))
    j = int(np.argmax(uvi)); dU = np.gradient(Ui, xs)
    nuj = uvi[j] / abs(dU[j])
    kj = 0.5 * sum(np.max(pd[c][:, 2]) ** 2 for c in ("u'", "v'", "w'"))
    S_w = np.mean(sp_meas[1:])
    nuw = S_w / (2 * np.log(2))                                   # Gaussian: nu_T / (U_0 y_1/2) = S / (2 ln 2)
    kw_ = 0.5 * float(TURB[-1, 1] + TURB[-1, 2] + TURB[-1, 3])
    tw_ = float(TURB[-1, 4]); tj = float(uvi[j])
    CLj, CLw = nuj / np.sqrt(kj), nuw / np.sqrt(kw_)
    emit(f"  plane jet (G&W):  tau_max/U_c^2 {tj:.4f} at xi {xs[j]:.2f};  nu_T/(U_c y_1/2) {nuj:.4f} (R_T {1/nuj:.1f});  "
         f"k_max/U_c^2 {kj:.4f};  tau/k {tj/kj:.2f};  C_L = nu_T/(y_1/2 sqrt k) {CLj:.3f}")
    emit(f"  flat-plate wake (W&M, x/theta 1064, S {S_w:.4f}): tau_max/U_0^2 {tw_:.4f};  nu_T/(U_0 y_1/2) {nuw:.4f} (R_T {1/nuw:.1f});  "
         f"k_max/U_0^2 {kw_:.4f};  tau/k {tw_/kw_:.2f};  C_L {CLw:.3f}")
    emit(f"  ratios wake/jet:  nu_T/(dU y_1/2) {nuw/nuj:.2f}   k_max/dU^2 {kw_/kj:.2f}   sqrt(k)/dU {np.sqrt(kw_/kj):.2f}   "
         f"C_L {CLw/CLj:.2f}   (B1 supported if C_L ratio in 0.85-1.15 with nu_T ratio > 1.5)")
    emit("  model intensity, H-sigma lam 7.36 wake march (BL start): sigma_max/U_0^2 at x/theta 1093 / 2e4 = "
         + " / ".join(f"{at(RB[(hk(LAM_FIT), 0.005, 500, 1.2e6, 2e4, 1.0)]['rec'], xt, 'sig_max') / at(RB[(hk(LAM_FIT), 0.005, 500, 1.2e6, 2e4, 1.0)]['rec'], xt, 'U0')**2:.4f}" for xt in (1093.31, 2e4)))

    emit()
    emit("(b) B2  nu_t = kappa H(edges) sqrt(tau_max,region), zero constants (Result 41 H-sigma fit in brackets)")
    r41 = {"plane jet": 0.1050, "round jet (q=0.352)": 0.1019, "round jet (q=0)": 0.1317, "plane wake": 0.0468,
           "mixing layer r=0": 0.0442, "mixing layer r=0.6": 0.0440, "mixing layer r=0.9": 0.0470, "wall jet": 0.0750}
    meas = {"plane jet": "0.100-0.110", "round jet (q=0.352)": "0.086-0.102", "round jet (q=0)": "0.086-0.102",
            "plane wake": "0.075-0.103", "mixing layer r=0": "0.06-0.11", "mixing layer r=0.6": "0.06-0.11",
            "mixing layer r=0.9": "0.06-0.11", "wall jet": "0.073-0.081"}
    b2 = {"plane jet": SY[("plane_jet", 0.0)], "round jet (q=0.352)": SY[("round_jet", 0.352)],
          "round jet (q=0)": SY[("round_jet", 0.0)], "plane wake": SY[("plane_wake", 0.0)]}
    for r in (0.0, 0.6, 0.9):
        b2[f"mixing layer r={r:g}"] = ML[("maxstress", r)]
    b2["wall jet"] = WJ[("maxstress", 0.005)]
    for k, v in b2.items():
        extra = f"  it {v['it']}" if "it" in v else f"  y_m/y_1/2 {v['ym']:.3f}, dx 0.01: {WJ[('maxstress', 0.01)]['S']:.4f}, ok {v['ok']} {v['msg']}"
        emit(f"  {k:22s} meas {meas[k]:12s} B2 {v['S']:.4f}   ({r41[k]:.4f}){extra}")
    emit(f"  ratio wake/plane jet: B2 {b2['plane wake']['S'] / b2['plane jet']['S']:.2f}   (Result 41 H-sigma fit 0.45; measured 0.71-0.98)")
    emit()
    emit("(b) B3  H-sigma lam 7.36 with the stress factor (sigma/sigma_max)^p, gated on the wake/jet ratio")
    pj, pw = H3[("plane_jet", 0.0, LAM_FIT, P_STRESS)], H3[("plane_wake", 0.0, LAM_FIT, P_STRESS)]
    emit(f"  plane jet S {pj['S']:.4f} ({pj['it']} it, conv {pj['conv']});  plane wake S {pw['S']:.4f} ({pw['it']} it, conv {pw['conv']});  "
         f"ratio {pw['S'] / pj['S']:.2f}  -> " + ("carried to the other flows" if pw['S'] / pj['S'] >= 0.7 else "below 0.7: rejected, not carried further"))
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
