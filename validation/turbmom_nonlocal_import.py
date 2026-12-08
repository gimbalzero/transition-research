"""Result 35: imported stress, a minimal non-local ingredient (src/turbmom/nonlocal_stress.py).

RULE (fixed before any held-out case was solved; see the module docstring):
    sigma - (1/m) d/dy(m C l_g^2 dsigma/dy) = |tau|  over the whole flow; sigma_self the same in
    each wall's own region with zero flux at its zero-stress surface;
    tau_eff = max(|tau| + sigma - sigma_self, 0) / tau_w,own replaces tau in the principle.
    l_g = the principle's length without the stress factor (kappa d D (r/r_w)^q x edge cap).
ONE new constant C, fixed on ONE designated case: the wall-jet inner layer at x/b = 100 only
(ERCOFTAC 055 LDV), matching U+(y0) with the measured stress profile. Then frozen for:
    (1) channel, pipe, Couette, open channel (scorecard set), (2) the other five wall-jet stations,
    (3) the 16 held-out Orlandi 2025 annuli (+ the 4 Zhao annuli), (4) Couette-Poiseuille CP0.
Comparison variant (also one constant, same calibration): plain smoothing, tau_eff = sigma/tau_w
(no mirror subtraction), to show what the subtraction is for.

Wall jet: GIVEN the measured total stress (as Result 33, row (m)): the source |tau| is the measured
stress over the whole measured profile (inner layer and outer jet layer, up to the last LDV point);
the inner region is [0, y0]; the momentum balance is integrated from the wall to y0 with the measured
stress. delta_e = 1%-of-U_max height of the measured profile (as in the principle's wall jet).

    python validation/turbmom_nonlocal_import.py [calib|all] -> turbmom_nonlocal_import.log
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST  # noqa: E402
from turbmom import nonlocal_stress as NL  # noqa: E402
from turbmom.walljet import edge  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data" / "wall_jet_ercoftac"
NU = 1.041e-6
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
CAL_STATION = 100


def load(i):
    txt = (D / f"table{i}.dat").read_text().splitlines()
    hdr = " ".join(txt[:12])
    get = lambda key: float(hdr.split(key)[1].split("=")[1].split()[0])
    rows = [list(map(float, l.split())) for l in txt if l.strip() and not l.startswith("#")]
    rows = np.array([r for r in rows if len(r) == 6])
    rows = rows[np.argsort(rows[:, 0])]
    return dict(xb=get("x/b"), ut=get("utau"), ymax=get("Ymax") * 1e-3, y=rows[:, 0] * 1e-3,
                U=rows[:, 1], uv=rows[:, 5])


def walljet_setup(i):
    """Measured stress and geometry of one station, in wall units (same reduction as
    validation/turbmom_wall_jet_inner.py)."""
    d = load(i)
    ut = d["ut"]; yp = d["y"] * ut / NU; Up = d["U"] / ut; uvp = d["uv"] / ut**2
    _, ui = np.unique(yp, return_index=True); yp, Up, uvp = yp[ui], Up[ui], uvp[ui]
    dU = np.gradient(Up, yp)
    k = np.where((uvp[:-1] < 0) & (uvp[1:] >= 0) & (yp[:-1] > 20))[0][0]
    y0 = yp[k] - uvp[k] * (yp[k + 1] - yp[k]) / (uvp[k + 1] - uvp[k])
    U0 = np.interp(y0, yp, Up)
    ym = np.concatenate([[0.0], yp])
    tm = np.where(ym < 3, 1.0, np.concatenate([[1.0], -uvp + np.where(yp < 30, dU, 0)]))
    de, _, _ = edge(yp, Up, 0.01)
    im = int(np.argmax(Up))
    if Up[-1] > 0.01 * Up[im]:                       # profile ends before the 1% point (x/b = 200):
        sel = (np.arange(len(yp)) > im) & (Up < 0.3 * Up[im])     # extrapolate the outer tail linearly
        a, b = np.polyfit(yp[sel], Up[sel], 1)
        de = (0.01 * Up[im] - b) / a
    # grid: uniform to y0 (as Result 33), then stretched to the last measured point
    yi = np.linspace(0, y0, 20001)
    yo = y0 + (yp[-1] - y0) * np.linspace(0, 1, 4001)[1:] ** 1.5
    y = np.concatenate([yi, yo]); j0 = len(yi) - 1
    t = np.interp(y, ym, tm)                         # signed total stress / tau_w
    cap = np.maximum(1 - y / (CONST["c"] * de), 0.0)
    lg = NL.geometric_length(y, y, 1.0, cap)
    return dict(xb=d["xb"], y=y, t=t, lg=lg, j0=j0, y0=y0, U0=U0, de=de)


def walljet_U0(s, C, mode="import"):
    y, t, j0 = s["y"], s["t"], s["j0"]
    src = np.abs(t)
    if mode == "local":
        te = np.maximum(t[: j0 + 1], 0)
    else:
        ex, sig = NL.excess(y, src, s["lg"], C, [(0, j0), (j0, len(y) - 1)])
        te = np.maximum(np.maximum(t[: j0 + 1], 0) + ex[: j0 + 1], 0) if mode == "import" else sig[: j0 + 1]
    yy = y[: j0 + 1]; tt = np.maximum(t[: j0 + 1], 0)
    l = NL.length(yy, yy, te)
    S = 2 * tt / (1 + np.sqrt(1 + 4 * l**2 * tt))
    return float(np.trapezoid(S, yy)), te


STATIONS = {20: 4, 40: 5, 70: 6, 100: 7, 150: 8, 200: 9}
out = []


def log(s=""):
    out.append(s); print(s, flush=True)
    (Path(__file__).with_suffix(".log")).write_text("\n".join(out) + "\n")


what = sys.argv[1] if len(sys.argv) > 1 else "all"
log("Result 35: imported stress (src/turbmom/nonlocal_stress.py). Constants frozen: "
    + ", ".join(f"{k}={v}" for k, v in CONST.items() if v is not None) + f", q={NL.Q}")
log("")
log(f"== CALIBRATION (the only case used to fix C): wall-jet inner layer, x/b = {CAL_STATION}, measured stress ==")
sc = walljet_setup(STATIONS[CAL_STATION])
Cs = {}
for mode in ("import", "smooth"):
    f = lambda C: walljet_U0(sc, C, mode)[0] - sc["U0"]
    Cgrid = [0.0, 0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30]
    vals = [f(C) for C in Cgrid]
    log(f"  {mode:6s}: U+(y0) - LDV vs C: " + "  ".join(f"{C:g}:{v:+.2f}" for C, v in zip(Cgrid, vals)))
    br = [(a, b) for a, b, va, vb in zip(Cgrid[:-1], Cgrid[1:], vals[:-1], vals[1:]) if va * vb < 0]
    Cs[mode] = brentq(f, *br[0], xtol=1e-6) if br else np.nan
    log(f"  {mode:6s}: C = {Cs[mode]:.4g}  (U+(y0) LDV {sc['U0']:.2f})")
C_IMP, C_SM = Cs["import"], Cs["smooth"]
log(f"FROZEN: C = {C_IMP:.4g} (imported-stress rule); comparison variant C_smooth = {C_SM:.4g}")
if what == "calib":
    sys.exit()

# ---------------------------------------------------------------- (2) wall jet, all six stations
log("")
log("== (2) wall-jet inner layer, U+(y0) given the measured stress (C frozen) ==")
log("x/b | y0+ | LDV | local principle (Result 33 m) | imported stress | plain smoothing | tau_eff at y0/2, y0 (import)")
for xb, i in STATIONS.items():
    s = walljet_setup(i)
    u_loc, _ = walljet_U0(s, 0.0, "local")
    u_imp, te = walljet_U0(s, C_IMP, "import")
    u_sm, _ = walljet_U0(s, C_SM, "smooth")
    e = lambda u: f"{u:.2f} ({100*(u/s['U0']-1):+.1f}%)"
    jh = s["j0"] // 2
    log(f"{xb:3d}{' (cal)' if xb == CAL_STATION else ''} | {s['y0']:.0f} | {s['U0']:.2f} | {e(u_loc)} | {e(u_imp)} | {e(u_sm)} | "
        f"{te[jh]:.2f} (tau {s['t'][jh]:.2f}), {te[-1]:.2f}")

# ---------------------------------------------------------------- (1) scorecard parallel flows
from turbmom.data import load_all  # noqa: E402
from turbmom.rans1d import grid  # noqa: E402


def parallel(geom, Re_tau, C, mode="import"):
    h = grid(Re_tau)                                   # wall .. centre, geometric near the wall
    if geom in ("channel", "couette"):
        y = np.concatenate([h, 2 * Re_tau - h[::-1][1:]])
        tau = 1 - y / Re_tau if geom == "channel" else np.ones_like(y)
        r = NL.two_wall(y, tau, 1.0, C, mode=mode)
        if geom == "couette":
            return 2 / (r["U"][-1] / 2) ** 2, r
        return 2 / (np.trapezoid(r["U"], y) / y[-1]) ** 2, r
    if geom == "open_channel":
        r = NL.two_wall(h, 1 - h / Re_tau, 1.0, C, upper="none", mode=mode)
        return 2 / (np.trapezoid(r["U"], h) / h[-1]) ** 2, r
    rr = Re_tau - h                                    # pipe
    r = NL.two_wall(h, rr / Re_tau, 1.0, C, r=rr, upper="none", mode=mode)
    ub = 2 * np.trapezoid(r["U"] * rr, h) / Re_tau**2
    return 8 / ub**2, r


log("")
log("== (1) parallel flows of the scorecard: drag error vs DNS (channel and Couette solved wall to wall) ==")
log(f"flow             | local   | imported stress (max |excess|) | plain smoothing")
for p in load_all():
    if p.geometry == "couette":
        cfd = 2 / p.U[-1] ** 2
    else:
        cfd = (8.0 if p.geometry == "pipe" else 2.0) / p.bulk() ** 2
    c0, _ = parallel(p.geometry, p.Re_tau, 0.0)
    c1, r1 = parallel(p.geometry, p.Re_tau, C_IMP)
    c2, _ = parallel(p.geometry, p.Re_tau, C_SM, "smooth")
    log(f"{p.name:16s} | {100*(c0/cfd-1):+5.1f}% | {100*(c1/cfd-1):+5.1f}% ({np.max(np.abs(r1['ex'])):.1e}) | {100*(c2/cfd-1):+5.1f}%")

# ---------------------------------------------------------------- (4) Couette-Poiseuille, frictionless upper wall
log("")
log("== (4) Couette-Poiseuille with a frictionless upper wall (CP0): P = -(dP/dx) h/(rho U_w^2) ==")
DNS_CP = {3000: 0.00440, 6000: np.mean([0.0037836, 0.0038240 + (0.0039440 - 0.0038240) * 3.4e-3 / (3.4e-3 + 1.5e-3)]),
          12000: 0.0034514 + (0.0034514 - 0.0032894) * 1.6e-3 / (6.5e-3 - 1.6e-3)}


def cp0_dU(Rt, C, mode):
    s = np.linspace(0, 1, 8001); y = Rt * (1 - np.cos(np.pi * s))
    r = NL.two_wall(y, 1 - y / (2 * Rt), 1.0, C, mode=mode)
    return r["U"][-1]


log("Re | DNS | local | imported stress | plain smoothing")
for Re, Pd in DNS_CP.items():
    row = []
    for C, mode in ((0.0, "import"), (C_IMP, "import"), (C_SM, "smooth")):
        Rt = brentq(lambda R: R * cp0_dU(R, C, mode) / 2 - Re, 20, Re, xtol=1e-6)
        pm = 0.5 * (Rt / Re) ** 2
        row.append(f"{pm:.5f} ({100*(pm/Pd-1):+.1f}%)")
    log(f"{Re} | {Pd:.5f} | " + " | ".join(row))

# ---------------------------------------------------------------- (3) annuli
from scipy.optimize import fsolve  # noqa: E402
from turbmom.data import _numeric_rows  # noqa: E402


def annulus_c(eps, Re_b, C, mode="import", n=2000, steps=8):
    """Continuation from the local solution in C (robust root finding)."""
    m = annulus(eps, Re_b, 0.0, n=n)
    for Ck in np.linspace(0, C, steps + 1)[1:]:
        m = annulus(eps, Re_b, Ck, mode, n=n, x0=m["x"])
    return m


def annulus(eps, Re_b, C, mode="import", n=2000, x0=None):
    """Grid built so that the zero-stress radius r0 = sqrt(2 Cc/G) is a node (keeps the residual
    smooth in (G, Cc) when the regions move); n cosine-clustered nodes on each side."""
    nu = 1.0 / Re_b
    ri = eps if np.isfinite(eps) else 1e6
    ro = ri + 2.0
    s = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n)))

    def geo(G, Cc):
        r0 = np.sqrt(max(2 * Cc / G, 0.0))
        r0 = min(max(r0, ri + 1e-3), ro - 1e-3)
        r = np.concatenate([ri + (r0 - ri) * s, r0 + (ro - r0) * s[1:]])
        return r, n - 1

    def prof(G, Cc):
        r, j0 = geo(G, Cc)
        return NL.two_wall(r - ri, -0.5 * G * r + Cc / r, nu, C, r=r, mode=mode, split=j0), r

    def res(x):
        pr, r = prof(*x)
        U = pr["U"]
        return [U[-1] * 100, np.trapezoid(U * r, r) / np.trapezoid(r, r) - 1.0]

    tw0 = (188 / Re_b) ** 2; G0 = 2 * tw0; rm0 = ri + 1.0
    if x0 is None:
        x0 = [G0, 0.5 * G0 * rm0**2]
    sol, info, ier, msg = fsolve(res, x0, full_output=True, xtol=1e-12)
    G, Cc = sol
    pr, r = prof(G, Cc)
    y = r - ri
    tau = -0.5 * G * r + Cc / r
    nn = len(r)
    return dict(Ri=np.sqrt(abs(tau[0])) * Re_b, Ro=np.sqrt(abs(tau[-1])) * Re_b, ok=max(np.abs(res(sol))) < 1e-6, res=max(np.abs(res(sol))), x=sol,
                y0=y[pr["j0"]], ex_max=float(np.max(np.abs(pr["ex"] / np.where(np.arange(nn) <= pr["j0"], abs(tau[0]), abs(tau[-1]))))))


log("")
log("== (3a) Zhao et al. annuli, Re_b = 3000 (seen before: used to choose the circumference factor) ==")
log("eps | Re_tau,i DNS: local import smooth | Re_tau,o DNS: local import smooth | tau_i/tau_o DNS: local import smooth")
ZH = {2.0: (193, 183), 1.0: (198, 183), 0.2: (230, 182)}
for eps, (Di, Do) in ZH.items():
    ms = [annulus_c(eps, 3000.0, C, mode) for C, mode in ((0.0, "import"), (C_IMP, "import"), (C_SM, "smooth"))]
    log(f"{eps:3.1f} | {Di} " + " ".join(f"{m['Ri']:.1f}({100*(m['Ri']/Di-1):+.1f}%)" for m in ms)
        + f" | {Do} " + " ".join(f"{m['Ro']:.1f}({100*(m['Ro']/Do-1):+.1f}%)" for m in ms)
        + f" | {(Di/Do)**2:.3f} " + " ".join(f"{(m['Ri']/m['Ro'])**2:.3f}" for m in ms))

log("")
log("== (3b) HELD-OUT: Orlandi, Soldati & Pirozzoli 2025, 16 axial annuli (C frozen) ==")
T = _numeric_rows(ROOT / "data" / "annulus_dns" / "orlandi2025_axial.dat")
for C, mode, lab in ((0.0, "import", "local principle"), (C_IMP, "import", f"imported stress, C = {C_IMP:.3g}"),
                     (C_SM, "smooth", f"plain smoothing, C = {C_SM:.3g}")):
    log(f"-- {lab}")
    log("r_i/gap | Cf_i err | Cf_o err | ratio DNS model err | y(tau=0)/gap | max|excess|/tau_w")
    errs = []
    for ri, al, Rb, Ci, Co in T:
        m = annulus_c(2 * ri, Rb / 2, C, mode)
        ci = 2 * (m["Ri"] / (Rb / 2)) ** 2; co = 2 * (m["Ro"] / (Rb / 2)) ** 2
        e = (ci / Ci - 1, co / Co - 1, (ci / co) / (Ci / Co) - 1); errs.append(e)
        log(f"{ri:7.3f} | {100*e[0]:+6.1f}% | {100*e[1]:+6.1f}% | {Ci/Co:.3f} {ci/co:.3f} {100*e[2]:+6.1f}% | {m['y0']/2:.3f} | {m['ex_max']:.3f}"
            + ("" if m["ok"] else " (nc)"))
    e = np.array(errs) * 100
    log(f"   range: Cf_i {e[:,0].min():+.1f}..{e[:,0].max():+.1f}%  Cf_o {e[:,1].min():+.1f}..{e[:,1].max():+.1f}%  "
        f"ratio {e[:,2].min():+.1f}..{e[:,2].max():+.1f}% (mean|.| {np.abs(e[:,2]).mean():.1f}%)   mean|Cf_i| {np.abs(e[:,0]).mean():.1f}%  mean|Cf_o| {np.abs(e[:,1]).mean():.1f}%")

# ---------------------------------------------------------------- sensitivity (reported only; no choice made from it)
log("")
log("== sensitivity to the constant (C/2 and 2C; reported after the frozen run, not used for any choice) ==")
for Cx in (C_IMP / 2, 2 * C_IMP):
    wj = [100 * (walljet_U0(walljet_setup(i), Cx, "import")[0] / walljet_setup(i)["U0"] - 1) for i in STATIONS.values()]
    an = []
    for ri, al, Rb, Ci, Co in T:
        if ri in (0.025, 0.125, 0.5):
            m = annulus_c(2 * ri, Rb / 2, Cx)
            ci = 2 * (m["Ri"] / (Rb / 2)) ** 2; co = 2 * (m["Ro"] / (Rb / 2)) ** 2
            an.append(f"r_i/gap {ri}: Cf_i {100*(ci/Ci-1):+.1f}% ratio {100*((ci/co)/(Ci/Co)-1):+.1f}%")
    log(f"C = {Cx:.3g}: wall jet U+(y0) {min(wj):+.1f}..{max(wj):+.1f}% | " + " | ".join(an))
