"""D72 T72' (frozen: reports/turbmom_derivations.md D72 §7.1-7.7 and §7.9, with the rule of §9 (rev 2.1); freezes
9728d3fc (test), f3733f3d (P72c re-frozen: |X_in,72 - X_in,P| <= 0.01 points on every ZPG reference profile), and the
rev 2.1 freeze commit named in §9). Held-out a-priori test, data only, no solver: the inner frozen-stress drag proxy
(y+ <= 100) of the Principle's length and of the D72 rule (rev 2.1)

    l = kappa D max( L_P , 1[y <= y_s and tau > 1] H(y, Y - y) sqrt(tau) ),   y_s = 0.15 delta [1 + (beta/6.2)^4]^(-1/4)

on Rkein & Laval (2023) profiles and Coleman, Rumsey & Spalart (2018) Cases A and C columns, against the Principle's
own proxy on the ZPG reference (Schlatter-Orlu DNS and Eitel-Amor LES, pooled, Re_tau-matched).
X_in = -200 int_{y+ <= 100} (S_eq+ - S_meas+) dy+ / U_e+,  S_eq+ = 2 tau+ / (1 + sqrt(1 + 4 l+^2 tau+)),
tau+ = dU+/dy+ - uv+ (measured, clipped at 0).  Whole-layer exact X and the Kays-Crawford p+ damping
(A / (1 + 20.59 p+)) are reported only.
    python validation/turbmom_d72_t72.py   -> .log
"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "data" / "separation_bubble_coleman2018"))
from turbmom import sigma as SG  # noqa: E402
from turbmom.data import load_all  # noqa: E402
import read_crs  # noqa: E402

K = SG.CONST


def lengths(yp, tau, Yp, beta, deltap, pplus=0.0):
    t = np.maximum(tau, 1e-30)
    lP = SG.length(yp, tau, yp, yp, np.maximum(Yp - yp, 0.0))
    D = 1.0 - np.exp(-yp * np.sqrt(t) / K["A"])
    ys = 0.15 * deltap * (1.0 + (max(beta, 0.0) / 6.2) ** 4) ** -0.25
    Hy = yp * np.maximum(Yp - yp, 0.0) / np.maximum(Yp, 1e-300)                     # rev 2.1 (D72 §9)
    l72 = np.maximum(lP, np.where((yp <= ys) & (t > 1.0), D * K["kappa"] * Hy * np.sqrt(t), 0.0))
    lKC = SG.length(yp, tau, yp, yp, np.maximum(Yp - yp, 0.0), const=dict(A=K["A"] / (1.0 + 20.59 * max(pplus, 0.0))))
    return lP, l72, lKC, ys


def seq(l, tau):
    return 2.0 * tau / (1.0 + np.sqrt(1.0 + 4.0 * l ** 2 * tau))


def proxies(yp, Up, uvp, Uep, deltap, beta, pplus, Sp=None):
    S = np.gradient(Up, yp) if Sp is None else Sp
    tau = np.maximum(S - uvp, 0.0)
    lP, l72, lKC, ys = lengths(yp, tau, K["c"] * deltap, beta, deltap, pplus)
    w = yp <= 100.0
    out = {}
    for k, l in (("P", lP), ("72", l72), ("KC", lKC)):
        Se = seq(l, tau)
        out[k] = -200.0 * np.trapezoid((Se - S)[w], yp[w]) / Uep
        m = yp <= deltap
        Ueq = np.trapezoid(Se[m], yp[m]) + (Uep - float(np.interp(deltap, yp, Up)))
        out["W" + k] = 100.0 * ((Uep / Ueq) ** 2 - 1.0)
    out["ys"] = ys
    out["tau_gt1_below_ys"] = bool(np.any((yp <= ys) & (tau > 1.0)))
    return out


def with_num(yp, Up, uvp, Uep, deltap, beta, pplus, Sp=None):
    a = proxies(yp, Up, uvp, Uep, deltap, beta, pplus, Sp)
    b = proxies(yp[::2], Up[::2], uvp[::2], Uep, deltap, beta, pplus, None if Sp is None else Sp[::2])
    a["un"] = {k: abs(a[k] - b[k]) for k in ("P", "72", "KC")}
    return a


# ------------------------------------------------------------------ ZPG reference (pooled DNS + LES)
ZPG = []
for p in [q for q in load_all(include_bl=True) if q.geometry == "bl"]:
    yp = np.asarray(p.yp, float); Up = np.asarray(p.U, float); uvp = np.asarray(p.uv, float); Sp = np.asarray(p.meta["dUdy"], float)
    if yp[0] > 0:
        yp = np.concatenate([[0.0], yp]); Up = np.concatenate([[0.0], Up]); uvp = np.concatenate([[0.0], uvp]); Sp = np.concatenate([[Sp[0]], Sp])
    r = with_num(yp, Up, uvp, float(np.max(Up)), float(p.Re_tau), 0.0, 0.0, Sp)
    ZPG.append(dict(src="DNS", Ret=float(p.Re_tau), Reth=float(p.meta["Re_theta"]), r=r))
E = ROOT / "data" / "bl_zpg_les_eitelamor2014"
cs = np.genfromtxt(E / "cases.csv", delimiter=",", names=True, dtype=None, encoding="utf-8-sig")
for k in range(len(cs)):
    f = E / f"profile_ReTau_{int(round(float(cs['Re_tau'][k]))):04d}.csv"
    if not f.exists():
        continue
    pr = np.genfromtxt(f, delimiter=",", names=True)
    r = with_num(pr["y_plus"], pr["U_plus"], pr["uv_plus"], float(np.max(pr["U_plus"])), float(cs["Re_tau"][k]), 0.0, 0.0,
                 pr["dUdy_plus"])
    ZPG.append(dict(src="LES", Ret=float(cs["Re_tau"][k]), Reth=float(cs["Re_theta"][k]), r=r))
print("ZPG reference (Principle proxy X_in,P; P72c re-frozen: |X_in,72 - X_in,P| <= 0.01 points)")
p72c = True
for z in ZPG:
    dx = abs(z["r"]["72"] - z["r"]["P"]); same = dx <= 0.01
    p72c &= same
    print(f"  {z['src']} Re_tau {z['Ret']:6.0f} Re_theta {z['Reth']:6.0f}: X_in,P {z['r']['P']:+6.2f} (u_num {z['r']['un']['P']:.2f})  "
          f"|X_in,72 - X_in,P| {dx:.1e} {'ok' if same else 'FAIL'}  tau>1 below y_s: {z['r']['tau_gt1_below_ys']}")
print(f"P72c: {'PASS' if p72c else 'FAIL'}")
if not p72c:
    print("P72c failed: stop (D72 §7.9).")
    sys.exit(0)


def ref(Ret, Reth):
    a = min(ZPG, key=lambda z: abs(z["Ret"] - Ret)); b = min(ZPG, key=lambda z: abs(z["Reth"] - Reth))
    return a["r"]["P"], a["r"]["un"]["P"], abs(a["r"]["P"] - b["r"]["P"]), f"{a['src']} Re_tau {a['Ret']:.0f}"


# ------------------------------------------------------------------ held-out stations
ST = []
RK = ROOT / "data" / "apg_bl_dns_rkein2023"
rc = np.genfromtxt(RK / "cases.csv", delimiter=",", names=True, dtype=None, encoding="utf-8-sig")
for k in range(len(rc)):
    x = float(rc["X"][k])
    if x < 50 or abs(float(rc["Re_theta"][k]) - 7826.4) < 1:
        continue
    pr = np.genfromtxt(RK / str(rc["file_"][k]), delimiter=",", names=True)
    ut, Ue, nu = float(rc["u_tau"][k]), float(rc["Ue"][k]), 1 / 2000.0
    ev = np.genfromtxt(RK / "evolution.csv", delimiter=",", names=True)
    dUe = float(np.interp(x, ev["X"], np.gradient(ev["Ue"], ev["X"])))
    pp = -nu * Ue * dUe / ut ** 3
    yp = np.concatenate([[0.0], pr["y_plus"]]); Up = np.concatenate([[0.0], pr["U_plus"]]); uvp = np.concatenate([[0.0], pr["uv_plus"]])
    ST.append(dict(name=f"Rkein x {x:7.3f}", beta=float(rc["beta"][k]), Ret=float(rc["Re_tau"][k]), Reth=float(rc["Re_theta"][k]),
                   args=(yp, Up, uvp, Ue / ut, float(rc["delta99"][k]) * ut / nu, float(rc["beta"][k]), pp)))
for case, xs, xsep in (("A", (-3.0, -2.5, -2.0, -1.5), -0.849), ("C", (-3.5, -3.0, -2.5, -2.0), -1.439)):
    s = read_crs.surface(case); nu = read_crs.nu(case); cols = read_crs.columns(case)
    dUe = np.gradient(s["Ue"], s["x"], edge_order=2)
    for xt in xs:
        key = min(cols, key=lambda kk: abs(kk - xt)); c = cols[key]; x = float(c["x"][0])
        d995 = float(np.interp(x, s["x"], s["d995"]))
        if xsep - x < 2.0 * d995:
            print(f"Coleman {case} x/Y {x:+.3f}: excluded (x_sep - x = {xsep - x:.3f} < 2 delta99.5 = {2 * d995:.3f})")
            continue
        cf = float(np.interp(x, s["x"], s["Cf"])); ut = np.sqrt(cf / 2.0); Ue = float(np.interp(x, s["x"], s["Ue"]))
        dpdx = -Ue * float(np.interp(x, s["x"], dUe))
        beta = float(np.interp(x, s["x"], s["dstar"])) * dpdx / (cf / 2.0)
        pp = nu * dpdx / ut ** 3
        o = np.argsort(c["y"]); y = c["y"][o]; U = c["U"][o]; uv = c["uv"][o]
        yp = y * ut / nu; Up = U / ut; uvp = uv / ut ** 2
        if yp[0] > 0:
            yp = np.concatenate([[0.0], yp]); Up = np.concatenate([[0.0], Up]); uvp = np.concatenate([[0.0], uvp])
        Ret = d995 * ut / nu
        ST.append(dict(name=f"Coleman {case} x/Y {x:+.3f}", beta=beta, Ret=Ret, Reth=float(np.interp(x, s["x"], s["Rtheta"])),
                       args=(yp, Up, uvp, Ue / ut, Ret, beta, pp)))

print("\nStations: X_in (inner proxy, y+ <= 100) for the Principle (P), the D72 rule (72), Kays-Crawford (KC, report only);"
      " whole-layer X (W, report only); reference; classes")
setA, na, nb = [], 0, 0
for st in ST:
    r = with_num(*st["args"])
    xr, unr, uref, rname = ref(st["Ret"], st["Reth"])
    unres = r["un"]["P"] > 2 or r["un"]["72"] > 2
    bA = 5 + np.sqrt(r["un"]["P"] ** 2 + unr ** 2 + uref ** 2); bB = 5 + np.sqrt(r["un"]["72"] ** 2 + unr ** 2 + uref ** 2)
    a = (r["P"] - xr) < -bA; b = abs(r["72"] - xr) <= bB
    tag = "UNRESOLVED" if unres else (f"a {'Y' if a else 'N'} b {'Y' if b else 'N'}")
    inset = st["beta"] >= 1 and not unres
    if inset:
        setA.append(st["name"]); na += a; nb += b
    print(f"  {st['name']:24s} beta {st['beta']:5.2f} Re_tau {st['Ret']:6.0f} y_s+ {r['ys']:6.1f} | X_in,P {r['P']:+7.2f} "
          f"X_in,72 {r['72']:+7.2f} X_in,KC {r['KC']:+7.2f} | ref {xr:+6.2f} ({rname}; u_ref {uref:.2f}, u_num,ref {unr:.2f}) | "
          f"u_num P {r['un']['P']:.2f} 72 {r['un']['72']:.2f} | bands {bA:.2f}/{bB:.2f} | W P {r['WP']:+7.2f} 72 {r['W72']:+7.2f} "
          f"KC {r['WKC']:+7.2f} | {tag}{'' if inset else '  (not in the beta >= 1 set)'}")
n = len(setA)
print(f"\nbeta >= 1 resolved set: {n} stations")
if n < 6:
    print("VERDICT: NO VERDICT (fewer than 6 resolved beta >= 1 stations)")
else:
    pa = na >= 2 * n / 3; pb = nb >= 2 * n / 3
    print(f"P72a: {na}/{n} stations with X_in,P - X_ref below -(band) -> {'HOLDS' if pa else 'FAILS'}")
    print(f"P72b: {nb}/{n} stations with |X_in,72 - X_ref| within band -> {'HOLDS' if pb else 'FAILS'}")
    print("P72c: PASS (above)")
    v = ("premise does not carry over; rule untested" if not pa else
         ("the rule removes the inner near-wall equilibrium deficit on held-out data (a priori, frozen stress, fixed u_tau)"
          if pb else "NEGATIVE: the rule does not remove the deficit (A72.1, A72.2, estimator or reference; not separated)"))
    print(f"VERDICT: {v}")
