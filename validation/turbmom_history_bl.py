"""Result 43: does Result 41's transported stress intensity (H-sigma) with Result 14's lam = 9.61
keep the boundary-layer agreement?

Rule fixed before solving (nothing below is tuned; lam = 9.61 is Result 14's value, frozen):

  Equilibrium = the working principle in the boundary layer, exactly as in the scorecard and
  Result 15/16: capped stress length, kappa 0.401, A 25.2, p 0.639, damping in local-stress units
  (s = 1/2), edge cap c = 1.118 delta99 (src/turbmom/principle.py CONST).

  H-sigma (primary):  u dsigma/dx + v dsigma/dy = (sigma_eq - sigma)/T,  sigma_eq = nu_eq |du/dy|,
                      T = lam l_eq / sqrt(sigma + nu |du/dy|),  nu_t = l_eq sqrt(sigma),  lam = 9.61
                      (Result 41's form, bl.history_update == walljet._history_update; checked below).
                      Initial sigma = the inflow's own shear stress -uv = nu_t,DNS |dU/dy|.

  Compared with, on the same inflow, grid and steps:
    P     the local principle (no history)                              -- the default
    L14   Result 14's nu_t lag (closure 'lag', lam 9.61, its own uncapped law, kappa .4066, A 26.03, p 2/3)
    HS    H-sigma, lam 9.61, on P                                        -- the test
    HS14  H-sigma, lam 9.61, on Result 14's uncapped law                 (diagnostic: sigma vs nu_t on R14's law)
    HN    H-nu, lam 9.61, on P                                           (diagnostic: Result 15 said lag+cap is worse)

  Cases: (a) ZPG, Schlatter-Orlu DNS, marched from Re_theta 677 to 4100, scored at the nine DNS
  stations Re_theta 1007-4061 (dx_frac 0.01 and 0.02; reported at 0.01 with the dx change);
  (b) the five Bobke et al. (2017) APG layers, marched from x = 347 with the LES U_e(x), scored at
  x = 600-2300 as in Result 15 (dx_frac 0.02; HS also at 0.01).

  Pass (HS):  ZPG |C_f err| <= 5% at every station Re_theta 1007-4061, AND for each APG case
  |C_f err| <= 8% over x = 1500-2300 and max |err| there no more than 3 points worse than P.
  Otherwise report where it fails.  Sensitivity, disclosed, not used for the verdict: HS started
  from sigma_eq of the inflow profile instead of the inflow -uv.

    python validation/turbmom_history_bl.py -> .log, .json
"""
import json, os, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import bl, principle, walljet

LAM = 9.61
C = principle.CONST
KW_P = dict(cap=C["c"], kappa=C["kappa"], A=C["A"], p=C["p"], s=0.5)
VARIANTS = {
    "P": dict(closure="stress_length", closure_kw=KW_P),
    "L14": dict(closure="lag", closure_kw=dict(lam=LAM)),
    "HS": dict(closure="stress_length", closure_kw=KW_P, history=("sigma", LAM)),
    "HS14": dict(closure="stress_length", closure_kw={}, history=("sigma", LAM)),
    "HN": dict(closure="stress_length", closure_kw=KW_P, history=("nu", LAM)),
}
lines, out = [], {}
P = lambda s: (print(s, flush=True), lines.append(s))
DIAG = os.environ.get("HBL_DIAG", "0") == "1"

# --- the BL update is Result 41's update -------------------------------------------------------
rng = np.random.default_rng(0); yy = bl.make_grid(); uu = np.tanh(yy / 3e3); uo = np.tanh(yy / 2.9e3)
vv = rng.normal(0, 1e-3, len(yy)); ne = rng.uniform(0, 50, len(yy)); qo = rng.uniform(0, 1e-3, len(yy))
for k in ("sigma", "nu"):
    a = bl.history_update(yy, uu, uo, vv, 300.0, ne, qo, ne, (k, LAM))
    b = walljet._history_update(yy, uu, uo, vv, 300.0, ne, qo, ne, (k, LAM))
    P(f"check: bl.history_update == walljet._history_update ({k}): max diff {max(np.abs(a[0]-b[0]).max(), np.abs(a[1]-b[1]).max()):.1e}")

B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
p0 = B[0]; ut = np.sqrt(p0.meta["cf"] / 2)
y = bl.make_grid(); yp = y * ut
u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
nutd = -p0.uv / np.maximum(p0.meta["dUdy"], 1e-9); nutd[p0.eta > 1.3] = 0
nut0 = np.interp(yp, p0.yp, np.maximum(nutd, 0), right=0)
targets = [q.meta["Re_theta"] for q in B[1:]]

if DIAG:
    from scipy.optimize import brentq
    q2 = [q for q in B if abs(q.meta["Re_theta"] - 2001) < 2][0]
    err = lambda r, q: float(np.interp(q.meta["Re_theta"], r["Re_theta"], r["cf"]) / q.meta["cf"] - 1)
    P("post-hoc diagnostics (ZPG, Result 14's station Re_theta 2001 only; not used for the verdict)")
    P("(1) H-sigma on the principle P, C_f error at Re_theta 2001 / 4061 against lam:")
    for lam in (0.0, 0.5, 1.0, 2.0, 4.0, 9.61):
        v = dict(VARIANTS["P"]) if lam == 0 else dict(VARIANTS["HS"], history=("sigma", lam))
        r = bl.march(u0, nut0, y, 4100, dx_frac=0.02, **v)
        P(f"    lam {lam:5.2f}: {100*err(r, q2):+5.1f}% / {100*err(r, B[-1]):+5.1f}%")
    P("(2) sigma-lam on Result 14's uncapped law that gives C_f error 0 at Re_theta 2001 (Result 14's nu_t lam = 9.61):")
    f = lambda lam: err(bl.march(u0, nut0, y, 4100, dx_frac=0.02, closure="stress_length", closure_kw={},
                                 history=("sigma", lam)), q2)
    for lam in (9.61, 20.0, 40.0):
        P(f"    lam {lam:5.2f}: {100*f(lam):+5.1f}%")
    try:
        ls = brentq(f, 9.61, 200.0, xtol=0.05)
        r = bl.march(u0, nut0, y, 4100, dx_frac=0.02, closure="stress_length", closure_kw={}, history=("sigma", ls))
        P(f"    -> lam_sigma = {ls:.1f} turnovers; then Re_theta 1007-4061: "
          + " ".join(f"{100*err(r, q):+.1f}%" for q in B[1:]))
    except ValueError as e:
        P(f"    no root in [9.61, 200]: {e}")
    P("(3) step check, HS (lam 9.61 on P): C_f error at Re_theta 1007 / 2001 / 4061")
    for dxf in (0.04, 0.01):
        r = bl.march(u0, nut0, y, 4100, dx_frac=dxf, **VARIANTS["HS"])
        P(f"    dx_frac {dxf}: steps {len(r['x'])}, " + " / ".join(f"{100*err(r, q):+.2f}%" for q in (B[1], q2, B[-1])))
    Path(__file__).with_name(Path(__file__).stem + "_diag.log").write_text("\n".join(lines) + "\n")
    sys.exit(0)

# --- (a) ZPG -----------------------------------------------------------------------------------


def ratio_at(pr, d99, etas=(0.1, 0.3, 0.5, 0.7, 0.9)):
    if pr.get("nut_eq") is None:
        return None
    R = pr["nut"] / np.maximum(pr["nut_eq"], 1e-12)
    return [float(np.interp(e * d99, pr["y"], R)) for e in etas]


P(f"\n(a) ZPG boundary layer, DNS inflow Re_theta {p0.meta['Re_theta']:.0f}; C_f error at dx_frac 0.01 (change from 0.02 in brackets); U+ rms y+ to delta99")
P("    Re_theta: " + " ".join(f"{t:7.0f}" for t in targets))
zpg = {}
for name, v in VARIANTS.items():
    r1 = bl.march(u0, nut0, y, 4100, dx_frac=0.01, record=targets, **v)
    r2 = bl.march(u0, nut0, y, 4100, dx_frac=0.02, **v)
    e1 = [np.interp(t, r1["Re_theta"], r1["cf"]) / q.meta["cf"] - 1 for t, q in zip(targets, B[1:])]
    e2 = [np.interp(t, r2["Re_theta"], r2["cf"]) / q.meta["cf"] - 1 for t, q in zip(targets, B[1:])]
    rms = []
    for q in B[1:]:
        pr = r1["profiles"][q.meta["Re_theta"]]; utm = np.sqrt(pr["cf"] / 2); m = (q.eta > 0) & (q.eta <= 1)
        Um = np.interp(q.yp[m], pr["y"] * utm, pr["u"] / utm); rms.append(float(np.sqrt(np.mean((Um - q.U[m])**2))))
    zpg[name] = dict(err=[float(e) for e in e1], err_dx02=[float(e) for e in e2], Uplus_rms=rms)
    P(f"  {name:5s} cf  " + " ".join(f"{100*e:+6.1f}%" for e in e1))
    P(f"        dx  " + " ".join(f"({100*(a-b):+4.1f})" for a, b in zip(e1, e2)))
    P(f"        U+  " + " ".join(f"{x:7.2f}" for x in rms))
    for t in (2001, 4061):
        q = [q for q in B if abs(q.meta["Re_theta"] - t) < 2][0]
        pr = r1["profiles"][q.meta["Re_theta"]]
        R = ratio_at(pr, bl.delta99(pr["y"], pr["u"]))
        if R is not None:
            zpg[name][f"R_{t}"] = R
            P(f"        nu_t/nu_eq at y/delta99 0.1 0.3 0.5 0.7 0.9, Re_theta {t}: " + " ".join(f"{x:5.2f}" for x in R))
# sensitivity: start from equilibrium sigma
S0 = np.abs(np.gradient(u0, y)); neq0 = nut0.copy()
for _ in range(30):
    neq0 = 0.5 * neq0 + 0.5 * bl.stress_length_nut(y, u0, neq0, **KW_P)
r1 = bl.march(u0, nut0, y, 4100, dx_frac=0.01, q0=neq0 * S0, **VARIANTS["HS"])
es = [np.interp(t, r1["Re_theta"], r1["cf"]) / q.meta["cf"] - 1 for t, q in zip(targets, B[1:])]
zpg["HS_eqstart"] = dict(err=[float(e) for e in es])
P("  HS, sigma started at sigma_eq (sensitivity) " + " ".join(f"{100*e:+6.1f}%" for e in es))
out["zpg"] = dict(Re_theta=targets, **zpg)

# --- (b) APG -----------------------------------------------------------------------------------
DATA = Path(__file__).resolve().parents[1] / "data" / "apg_bl_dns"
X0, X1 = 347.0, 2300.0
XS = [600, 900, 1200, 1500, 1800, 2100, 2300]
P(f"\n(b) APG boundary layers (Bobke et al. 2017), marched from x = {X0:.0f}, LES U_e(x), dx_frac 0.02 (HS also 0.01)")
apg = {}
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(DATA / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - X0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue_s = lambda xs, x=x, x0=x0, nu=nu, Ue=d["Ue"]: float(np.interp(x0 + xs * nu, x, Ue))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue_s(0.0)
    S = np.gradient(Ud, yd); nutd = np.where(S > 1e-9, -uvd / np.maximum(S, 1e-9), 0.0)
    nutd[yd > 1.3 * d["delta99"][i0] / nu] = 0.0
    na = np.interp(ya, yd, np.maximum(nutd, 0.0), right=0.0)
    xs_rec = [(xx - x0) / nu for xx in XS]
    cf_les = [float(np.interp(xx, x, d["Cf"])) for xx in XS]
    beta = [float(np.interp(xx, x, d["beta"])) for xx in XS]
    # LES profiles at the stored station nearest each x (for U+ rms, y+ to delta99)
    jl = {xx: int(np.argmin(np.abs(x[d["idx"]] - xx))) for xx in (1500, 2300)}
    res = dict(x=XS, beta=beta, cf_les=cf_les)
    P(f"== {case}   x: " + " ".join(f"{xx:7d}" for xx in XS))
    P("   beta      " + " ".join(f"{b:7.2f}" for b in beta))
    P("   cf LES    " + " ".join(f"{c*1e3:7.3f}" for c in cf_les) + "  (x1e-3)")
    runs = list(VARIANTS.items()) + [("HS_dx01", dict(VARIANTS["HS"], dx_frac=0.01))]
    for name, v in runs:
        v = dict(v); dxf = v.pop("dx_frac", 0.02)
        try:
            r = bl.march(ua, na, ya, None, ue=ue_s, x_end=(X1 - x0) / nu, dx_frac=dxf, record_x=xs_rec, **v)
            xm = x0 + r["x"] * nu
            cf = [float(np.interp(xx, xm, r["cf"])) for xx in XS]
            rms, Rs = {}, {}
            for xx in (1500, 2300):
                pr = r["x_rec"][min(r["x_rec"], key=lambda k: abs(k - (xx - x0) / nu))]
                jj = jl[xx]; ii = int(d["idx"][jj]); utl = float(d["ut"][ii]); d99 = float(d["delta99"][ii]) / nu
                ypl = d["y"][jj].astype(float) / nu * utl; Ul = d["U"][jj].astype(float) / utl
                m = (ypl > 0) & (ypl <= d99 * utl)
                utm = np.sqrt(pr["cf"] / 2) * ue_s((xx - x0) / nu)
                Um = np.interp(ypl[m], pr["y"] * utm, pr["u"] / utm)
                rms[xx] = float(np.sqrt(np.mean((Um - Ul[m])**2)))
                R = ratio_at(pr, bl.delta99(pr["y"], pr["u"]))
                if R is not None:
                    Rs[xx] = R
            res[name] = dict(cf=cf, Uplus_rms=rms, R=Rs)
            P(f"   {name:7s} err " + " ".join(f"{100*(m_/c-1):+6.1f}%" for m_, c in zip(cf, cf_les))
              + f"   U+ rms x1500 {rms[1500]:.2f}, x2300 {rms[2300]:.2f}")
        except Exception as e:                       # report, do not hide
            res[name] = dict(cf=[float("nan")] * len(XS)); P(f"   {name} failed: {e!r}")
    if "R" in res["HS"] and 1500 in res["HS"]["R"]:
        P("   HS nu_t/nu_eq at y/delta99 0.1 0.3 0.5 0.7 0.9, x 1500: " + " ".join(f"{v_:5.2f}" for v_ in res["HS"]["R"][1500]))
    apg[case] = res
out["apg"] = apg

# --- verdict by the rule -----------------------------------------------------------------------
P("\nRule check (HS):")
zmax = max(abs(e) for e in zpg["HS"]["err"])
P(f"  ZPG max |err| Re_theta 1007-4061: {100*zmax:.1f}%  (limit 5%) -> {'pass' if zmax <= 0.05 else 'FAIL'}")
ok = zmax <= 0.05
for case, res in apg.items():
    sel = [i for i, xx in enumerate(XS) if xx >= 1500]
    eh = [res["HS"]["cf"][i] / res["cf_les"][i] - 1 for i in sel]
    ep = [res["P"]["cf"][i] / res["cf_les"][i] - 1 for i in sel]
    mh, mp = max(map(abs, eh)), max(map(abs, ep))
    c_ok = mh <= 0.08 and mh - mp <= 0.03
    ok &= c_ok
    P(f"  {case:5s} x 1500-2300: HS {100*min(eh):+.1f}% to {100*max(eh):+.1f}% (max |err| {100*mh:.1f}%), "
      f"P max |err| {100*mp:.1f}% -> {'pass' if c_ok else 'FAIL'}")
P(f"  overall: {'PASS' if ok else 'FAIL'}")
out["pass"] = bool(ok)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1))
