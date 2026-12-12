"""D50 check script: the between-class factor F on the axis (spatial vs temporal plane jet). No flow solver.

  E1  Axis identity (sympy): near the axis the momentum identities give S_T = sqrt(k0) Lambda0 kappa_T / U_s and
      S_S = 2 sqrt(k0) Lambda0 kappa_S / U_s, with kappa = |f''(0)| and Lambda0 = nu_t(0)/(sqrt(k0) y_half);
      hence F = (S_S/sqrt k0_S)/(S_T/sqrt k0_T) = 2 (kappa_S/kappa_T) (Lambda0_S/Lambda0_T), for any closure.
  E2  Check: uniform nu_t (Pope's similarity solutions, sech^2 and Gaussian) gives F = 2 kappa_sech/kappa_gauss
      = 2.243 = 1/0.4461 (D45's ratio).
  D1  Data: F with k on the axis and at its peak (committed directories, listed below); kappa from each measured
      profile; Lambda0 per source; the implied Lambda0_S/Lambda0_T.
  E3  The stress-weighted width W = int_0^inf |tau| dxi / max|tau| of Result 74's k-L closure, for one Gaussian f:
      temporal tau ~ xi f, spatial tau ~ f F (E2/E4 of D46). W_S/W_T is the factor by which a closure with
      Lambda0 = C W separates the classes at equal f.
Data used (k on the axis, k at the peak reported alongside): data/free_shear_agard/SHL31_planejet.dat (GW76,
spatial, U and stresses), data/plane_jet_spatial_stanley2002/fig12_13_dns.csv (Stanley DNS, spatial, stresses only),
data/plane_jet_temporal/vrh2014_fig4.csv (vRH, temporal; U from R79's fit c = 0.146), data/plane_jet_temporal/
cimarelli2021_fig4.csv (temporal), data/plane_jet_temporal_er2023/fig4a.csv (Er, temporal, centreplane k only).
S: GW76 0.100 (its own value), Stanley 0.105 (spatial band midpoint; the paper's growth is not used), vRH 0.0715 and
Cimarelli 0.0711 (R79 momentum balance), Er 0.059 (its A and fig. 4b).
"""
import csv, pathlib
import numpy as np
import sympy as sp

ROOT = pathlib.Path(__file__).resolve().parents[1]; D = ROOT / "data"
print("D50 check script")
# ---------------- E1
xi, S, k0, L0, Us, kap = sp.symbols("xi S k0 Lambda0 U_s kappa", positive=True)
f = 1 - kap * xi**2 / 2                       # f near the axis (f(0) = 1, f'(0) = 0, |f''(0)| = kappa)
Fint = sp.integrate(f, (xi, 0, xi))
nu = sp.sqrt(k0) * L0                        # nu_t(0)/y_half in units where y_half = 1
fp = sp.diff(f, xi)
ST = sp.solve(sp.Eq(sp.series(S * xi * f, xi, 0, 2).removeO(), sp.series(nu * (-fp) / Us, xi, 0, 2).removeO()), S)[0]
SS = sp.solve(sp.Eq(sp.series(S / 2 * f * Fint, xi, 0, 2).removeO(), sp.series(nu * (-fp) / Us, xi, 0, 2).removeO()), S)[0]
print("E1 temporal: S_T =", ST, "; spatial: S_S =", SS)
kS, kT, LS, LT = sp.symbols("kappa_S kappa_T Lambda_S Lambda_T", positive=True)
Fsym = sp.simplify((SS.subs({kap: kS, L0: LS}) / sp.sqrt(k0)) / (ST.subs({kap: kT, L0: LT}) / sp.sqrt(k0)))
print("   F =", Fsym)
# ---------------- E2
kg = 2 * np.log(2)                            # Gaussian exp(-ln2 xi^2)
a = np.arccosh(np.sqrt(2)); ks = 2 * a**2      # sech^2(a xi), half at xi = 1
print("E2 uniform nu_t: 2 kappa_sech/kappa_gauss = %.4f; 1/0.4461 = %.4f" % (2 * ks / kg, 1 / 0.4461))
# ---------------- D1
rd = lambda p: [r for r in csv.DictReader(l for l in open(p) if not l.startswith("#"))]
def curv(x, f, hi=0.5):
    m = (x > 0) & (x <= hi)
    c = np.polyfit(x[m] ** 2, f[m], 2)[1]      # f = 1 + c1 xi^2 + c2 xi^4 near the axis, |f''(0)| = -2 c1
    return -2 * c
blocks, cur, name = {}, [], None
for l in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    if l.startswith("# eta"):
        if name: blocks[name] = np.array(cur)
        name, cur = l.split()[-1], []
    elif not l.startswith("#") and l.strip():
        cur.append([float(v) for v in l.split()])
blocks[name] = np.array(cur)
gx = blocks["U"][:, 1]; xh = np.interp(0.5, blocks["U"][::-1, 2], gx[::-1])
kapGW = curv(gx / xh, blocks["U"][:, 2])
yq = np.linspace(0, 2.0, 201)
gq = lambda q: np.interp(yq, blocks[q][:, 1], blocks[q][:, 2])
kGW = 0.5 * (gq("u'")**2 + gq("v'")**2 + gq("w'")**2)
xv = np.linspace(0.01, 0.5, 50); cfit = 0.146
kapV = curv(xv, np.exp(-(np.log(2) - cfit) * xv**2 - cfit * xv**4))
rc = rd(D / "plane_jet_temporal" / "cimarelli2021_fig4.csv")
zc = np.array([float(r["z"]) for r in rc]); Uc = np.array([float(r["U"]) for r in rc]) / float(rc[0]["U"])
zh = np.interp(0.5, Uc[::-1], zc[::-1]); kapC = curv(zc / zh, Uc)
kC = np.array([0.5 * (float(r["u_rms"])**2 + float(r["v_rms"])**2 + float(r["w_rms"])**2) for r in rc]) / float(rc[0]["U"])**2
rv = rd(D / "plane_jet_temporal" / "vrh2014_fig4.csv"); ev = np.array([float(r["value"]) for r in rv if r["panel"] == "e"])
st = rd(D / "plane_jet_spatial_stanley2002" / "fig12_13_dns.csv")
sv = lambda q: np.array([float(r["value"]) for r in st if r["quantity"] == q])
kST = 0.5 * (sv("uu")**2 + sv("vv")**2 + sv("ww")**2)
er = rd(D / "plane_jet_temporal_er2023" / "fig4a.csv"); kEr = np.mean([float(r["K0_over_u0sq"]) for r in er if float(r["t_over_Tref"]) <= 80])
for hi in (0.3, 0.4, 0.5, 0.6, 0.7):
    print("D1 curvature sensitivity, fit range 0 < xi <= %.1f: GW76 %.3f, vRH fit %.3f, Cimarelli %.3f, ratio GW/median(T) %.3f" % (
        hi, curv(gx / xh, blocks["U"][:, 2], hi), curv(np.linspace(0.01, hi, 50), np.exp(-(np.log(2) - cfit) * np.linspace(0.01, hi, 50)**2 - cfit * np.linspace(0.01, hi, 50)**4), hi),
        curv(zc / zh, Uc, hi), curv(gx / xh, blocks["U"][:, 2], hi) / np.median([curv(np.linspace(0.01, hi, 50), np.exp(-(np.log(2) - cfit) * np.linspace(0.01, hi, 50)**2 - cfit * np.linspace(0.01, hi, 50)**4), hi), curv(zc / zh, Uc, hi)])))
print("D1 axis curvature |f''(0)| (fit of f against xi^2 on 0 < xi <= 0.5): GW76 %.3f, vRH fit %.3f, Cimarelli %.3f; Gaussian %.3f"
      % (kapGW, kapV, kapC, kg))
rows = [("GW76", "S", 0.100, kGW[0], kGW.max(), kapGW), ("Stanley DNS", "S", 0.105, kST[0], kST.max(), kapGW),
        ("vRH 2014", "T", 0.0715, ev[0]**2, (ev**2).max(), kapV), ("Cimarelli 2021", "T", 0.0711, kC[0], kC.max(), kapC),
        ("Er 2023", "T", 0.059, kEr, np.nan, kapV)]
print("   source          class   S       k_axis  k_peak  kappa   Lambda0 = S/(c sqrt(k_axis) kappa), c = 2 (S) or 1 (T)")
lam = {"S": [], "T": []}
for n, c, s, ka, kp, kp_ in rows:
    L = s / ((2 if c == "S" else 1) * np.sqrt(ka) * kp_)
    lam[c].append(L)
    print("   %-15s %-6s %.4f  %.4f  %s  %.3f   %.3f%s" % (n, c, s, ka, "%.4f" % kp if np.isfinite(kp) else "  -   ", kp_, L,
          "  (kappa of GW76 used: no U profile)" if n == "Stanley DNS" else ("  (kappa of the vRH fit used: profile not digitised)" if n == "Er 2023" else "")))
FA = np.median([r[2] / np.sqrt(r[3]) for r in rows if r[1] == "S"]) / np.median([r[2] / np.sqrt(r[3]) for r in rows if r[1] == "T"])
FB = np.median([r[2] / np.sqrt(r[4]) for r in rows if r[1] == "S"]) / np.median([r[2] / np.sqrt(r[4]) for r in rows if r[1] == "T" and np.isfinite(r[4])])
kr = np.median([kapGW]) / np.median([kapV, kapC])
print("   F (axis k) %.2f; F (peak k) %.2f; kappa_S/kappa_T %.3f; implied Lambda0_S/Lambda0_T = F/(2 kappa ratio) = %.3f (axis k)"
      % (FA, FB, kr, FA / (2 * kr)))
print("   median Lambda0: spatial %.3f, temporal %.3f, ratio %.3f" % (np.median(lam["S"]), np.median(lam["T"]), np.median(lam["S"]) / np.median(lam["T"])))
# ---------------- E3
x = np.linspace(0, 8, 80001); fg = np.exp(-np.log(2) * x**2)
Fg = np.r_[0, np.cumsum(0.5 * (fg[1:] + fg[:-1]) * np.diff(x))]
W = lambda t: np.trapezoid(np.abs(t), x) / np.abs(t).max()
WT, WS = W(x * fg), W(fg * Fg)
print("E3 stress-weighted width (Gaussian f): W_T %.4f, W_S %.4f, W_S/W_T %.4f; 2 W_S/W_T = %.3f (F of Lambda0 = C W at kappa_S = kappa_T)"
      % (WT, WS, WS / WT, 2 * WS / WT))
