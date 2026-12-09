"""Result 60, a-priori check (data only, no model solution), made before the rule was committed:
the entrainment extrapolation length lambda_E = beta v_E W/u_m of Result 52 relative to the region's front,
in the plane jet, round jet and plane wake, with W geometric (front distance, Result 52) or stress-weighted
(Result 56: planar int|tau|dy/tau_R over the stress region; axisymmetric equivalent-disc radius
sqrt(2 int|tau| r dr/tau_R)). beta is fixed on the ZPG boundary layer, so what matters is each flow's
(v_E/u_m)(W/front) relative to the boundary layer's (v_E/u_m)(W/delta99).

Similarity kinematics (U_c or U_s = 1, xi = y/y_1/2, f = velocity difference / centreline difference):
  plane jet  v_E = S F(xi_f)/2,   F = int_0^xi f dxi
  round jet  v_E = S G(xi_f)/xi_f, G = int_0^xi f xi dxi
  wake       v_E = S xi_f
u_m = sqrt(max|uv|). Front xi_f = 1% point of f. Measured S: plane jet 0.10 (G&W), round jet 0.094 (HCG),
wake 0.085 (W&M, stress from the momentum balance of the Gaussian deficit), 0.060 / 0.105 (MRE).
Plane jet: G&W measured to 1.8 y_1/2 only; U and uv are extended with Gaussian tails fitted on the last
quarter (flagged, as in Result 58). Boundary layer: Schlatter-Orlu DNS, tau = -uv + dU/dy (nu = 1 units),
W_s = int_0^delta99 |tau| dy / tau_max.

    .venv/bin/python validation/turbmom_entrain_apriori.py -> .log alongside
"""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_unify_invariant as INV  # noqa: E402  (Result 51 loaders, unchanged)

LOG = []
def emit(s=""):
    LOG.append(s); print(s, flush=True)

def cumtrapz(y, x):
    return np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))])

def half(p):
    """Result 51's loaders mirror the half profile about its OUTER end (y = 0 is the edge, the centre is at
    y = +-h); recover the centre-to-edge half: xi = h - y on y >= 0."""
    m = p["y"] >= -1e-12
    h = p["y"].max(); xi = h - p["y"][m]; o = np.argsort(xi)
    return xi[o], p["U"][m][o], np.abs(p["uv"][m][o])

def gauss_tail(x, g, xe):
    q = x >= x[0] + 0.75 * (x[-1] - x[0])
    a, b = np.polyfit(x[q] ** 2, np.log(np.maximum(g[q], 1e-12)), 1)
    xx = np.linspace(x[-1], xe, 400)[1:]
    return np.concatenate([x, xx]), np.concatenate([g, np.exp(b + a * xx ** 2)])

def measures(kind, xi, f, uv, S):
    i = int(np.argmax(f < 0.01)); xf = float(np.interp(0.01, [f[i], f[i - 1]], [xi[i], xi[i - 1]]))
    m = xi <= xf; um = np.sqrt(uv[m].max())
    if kind == "plane_jet":
        vE = S * np.interp(xf, xi, cumtrapz(f, xi)) / 2
    elif kind == "round_jet":
        vE = S * np.interp(xf, xi, cumtrapz(f * xi, xi)) / xf
    else:
        vE = S * xf
    Ws = np.trapezoid(uv[m], xi[m]) / uv[m].max()
    Wsa = np.sqrt(2 * np.trapezoid(uv[m] * xi[m], xi[m]) / uv[m].max())
    return dict(xf=xf, vE_um=vE / um, Ws=Ws, Wsa=Wsa)

rows = {}
# plane jet
p = INV.load_plane_jet()[0]; y, U, uv = half(p)
xg, Ug = gauss_tail(y, U, 4.0); _, uvg = gauss_tail(y, uv, 4.0)
rows["plane jet (G&W, S 0.10; tails extended)"] = ("plane_jet", measures("plane_jet", xg, Ug / Ug[0], uvg / Ug[0] ** 2, 0.10))
# round jet
S_rj = 0.094; y = np.linspace(0, 0.40 / S_rj, 1200)          # HCG curve fits, beyond Result 51's cut at 2.66 y_1/2
U = INV._round_fit("U", y * S_rj); uv = np.abs(INV._round_fit("uv", y * S_rj))
rows["round jet (HCG fits, S 0.094)"] = ("round_jet", measures("round_jet", y, U / U[0], uv / U[0] ** 2, 0.094))
# wakes
for S, lab in ((0.085, "W&M"), (0.060, "MRE unforced"), (0.105, "MRE forced")):
    p = INV.load_wake(S)[0]; y, U, uv = half(p)
    f = 1 - U
    rows[f"plane wake ({lab}, S {S})"] = ("plane_wake", measures("plane_wake", y, f, uv, S))

# ZPG boundary layer: W_s / delta99
emit("ZPG boundary layer (Schlatter-Orlu DNS): stress-weighted W_s = int_0^delta99 |tau| dy / tau_max over delta99")
wbl = []
for b in INV.load_bl():
    y, U, uv = b["y"], b["U"], b["uv"]
    d99 = float(np.interp(0.99 * U[-1], U, y)); m = y <= d99
    tau = -uv + np.gradient(U, y)
    w = np.trapezoid(np.abs(tau[m]), y[m]) / np.abs(tau[m]).max() / d99; wbl.append(w)
    emit(f"  {b['case']:16s} W_s/delta99 = {w:.3f}")
WBL = float(np.mean(wbl)); VBL = 0.302   # Result 52: v_E/u_m of the principle's ZPG march, Re_theta 1800-2200
emit(f"  mean {WBL:.3f}; v_E/u_m (Result 52, principle's own march, designated window) = {VBL}")
emit()
emit("Free shear: front xi_f (1% of f), v_E/u_m, W/xi_f, and lambda_E/xi_f implied with beta fixed on the ZPG layer")
emit("(lambda_E/front = 0.118 x [(v_E/u_m)(W/front)]_flow / [(v_E/u_m)(W/delta99)]_BL; Result 52 geometric W: plane jet 0.124,")
emit(" round jet 0.076, wake 0.208 from the model's own solutions)")
emit(f"{'flow':38s} {'xi_f':>5s} {'vE/um':>6s} {'Ws/xi_f':>8s} {'Wsa/xi_f':>8s} {'lamE/xi_f geo':>14s} {'stress (planar)':>15s} {'stress (r dr)':>13s}")
out = {}
for lab, (kind, r) in rows.items():
    geo = 0.118 * r["vE_um"] / VBL
    sp = 0.118 * r["vE_um"] * (r["Ws"] / r["xf"]) / (VBL * WBL)
    sa = 0.118 * r["vE_um"] * (r["Wsa"] / r["xf"]) / (VBL * WBL)
    out[lab] = (geo, sp, sa)
    emit(f"{lab:38s} {r['xf']:5.2f} {r['vE_um']:6.3f} {r['Ws']/r['xf']:8.3f} {r['Wsa']/r['xf']:8.3f} {geo:14.3f} {sp:15.3f} "
         f"{(sa if kind == 'round_jet' else sp):13.3f}")
emit()
pj = out["plane jet (G&W, S 0.10; tails extended)"]; rj = out["round jet (HCG fits, S 0.094)"]
emit(f"round/plane ratio of lambda_E/front: geometric {rj[0]/pj[0]:.2f}; stress-weighted with the geometry's weighting {rj[2]/pj[1]:.2f}"
     f" (planar weighting in the round jet {rj[1]/pj[1]:.2f})")
Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")
