"""D38 assumption test (data only; no march, no law evaluated): where does Result 61's wall-region length differ
from the Bobke et al. 2017 APG LES, band by band, at the scored stations?

Assumptions tested (reports/turbmom_derivations.md D38, ledger reports/turbmom_ops/discriminator/assumptions.md):
  A14 (local-equilibrium inner length: l = kappa y D(y+) with van Driest damping in u_tau units, the R61 wall factor
       min(tau_hat, 1) = 1 in APG, so the inner length carries no pressure-gradient response at all), and
  A15 (R61's outer length: the edge cap 1 - y/(c_eff delta99), c_eff = 1 + beta v_E/u_m with W = delta99).
This is NOT evidence for any law. It evaluates only Result 61's own length (and, for reference, the published
Kays-Crawford damping A/(1 + 20.59 p+), R73) on the LES profiles themselves.

Method (as validation/turbmom_apg_x600_apriori.py and R73 step 1): with the measured total stress
tau+ = dU+/dy+ - uv+ held fixed, the local balance S + l^2 S^2 = tau gives S(l). Swapping l_LES -> l_R61 changes the
edge velocity by dU+ = int [S(l_R61) - S_LES] dy+ over 0 < y <= delta99, split into bands
  inner y+ < 50 | log y+ >= 50 and eta < 0.3 | outer eta >= 0.3   (eta = y/delta99),
drag proxy = -2 dU+/Ue+ (percent).  c_eff is evaluated from the LES itself: v_E = d/dx int_0^delta99 U dy
(central differences over stored stations, smoothed over +-1 station), u_m = sqrt(peak total stress inside delta99),
beta = 0.3906 (R61's designated value). Prints, at the scored stations x = 600 and 1500-2300, the band proxies, the
total, R61's marched scorecard error (validation/turbmom_unify_r61_scorecard.log, dx 0.02, quoted), and l_LES/l_R61
at y+ 10, 30 and eta 0.3, 0.5, 0.7, l_LES/delta99 at eta 0.3, 0.5, 0.7 (ZPG and APG), R61's marched c_eff beside the
LES-derived one with the edge-cap factor (1 - eta/c_eff)/(1 - eta/1.118) for each, and at x = 600 the method check of
the fixed-stress estimate on the prediction band y+ < 50 or eta < 0.3 (log band y+ >= 50, eta < 0.3 is inside it).

    python validation/turbmom_d38_apg_bands.py > validation/turbmom_d38_apg_bands.log
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.principle import CONST as K  # noqa: E402

BETA = 0.3906038890506286
XS = (600, 1500, 1800, 2100, 2300)
# R61 marched C_f errors (%), validation/turbmom_unify_r61_scorecard.log (full mode, dx 0.02), quoted for comparison
R61 = {"b1n": (-17.6, -2.9, -1.4, -0.9, -0.3), "b2n": (-22.0, 1.3, 2.6, 2.6, 4.1),
       "m13n": (-21.2, -1.7, -1.7, -1.4, -2.3), "m16n": (-26.1, 4.4, 4.3, 4.0, 2.9),
       "m18n": (-26.3, 10.4, 13.3, 13.9, 6.7)}
# R61 marched c_eff at the same x (validation/turbmom_unify_r61.log, dx 0.02), quoted for comparison
CM = {"b1n": (1.165, 1.149, 1.151, 1.144, 1.131), "b2n": (1.193, 1.173, 1.159, 1.151, 1.152),
      "m13n": (1.191, 1.151, 1.139, 1.135, 1.126), "m16n": (1.203, 1.171, 1.156, 1.149, 1.145),
      "m18n": (1.208, 1.187, 1.180, 1.168, 1.156)}
ETAS = (0.3, 0.5, 0.7)


def S_of_l(l, t):
    t = np.maximum(t, 0.0)
    return 2 * t / (1 + np.sqrt(1 + 4 * l**2 * t))


def station(d, j, i, nu, ut, pp_i, ceff):
    y = d["y"][j].astype(float); u = d["U"][j].astype(float); uv = d["uv"][j].astype(float)
    yp = y * ut / nu; Up = u / ut; Sp = np.gradient(Up, yp); tau = Sp - uv / ut**2
    Re = d["delta99"][i] * ut / nu
    m = (yp > 0) & (yp <= Re)
    yp, Sp, tau, uvp = yp[m], Sp[m], tau[m], (uv / ut**2)[m]
    eta = yp / Re
    ue = float(np.interp(d["delta99"][i], y, u)) / ut
    cap = np.maximum(1 - eta / ceff, 0.0)
    out = {}
    for name, A in (("R61", K["A"]), ("R61+KC", K["A"] / (1 + 20.59 * max(pp_i, 0.0)))):
        l = K["kappa"] * yp * (1 - np.exp(-yp / A)) * np.minimum(1.0, cap)   # tau_hat >= 1 in APG: cap silent
        dS = S_of_l(l, tau) - Sp
        bands = [(yp < 50), (yp >= 50) & (eta < 0.3), (eta >= 0.3)]
        out[name] = [-200 * np.trapezoid(np.where(b, dS, 0.0), yp) / ue for b in bands]
        if name == "R61":
            out["lod"] = [float(np.interp(v, eta, np.sqrt(np.clip(-uvp, 0, None)) / np.maximum(Sp, 1e-12))) / Re for v in ETAS]
            with np.errstate(all="ignore"):
                lles = np.sqrt(np.clip(-uvp, 0, None)) / np.maximum(Sp, 1e-12)
            r = lles / np.maximum(l, 1e-12)
            out["ratio"] = [float(np.interp(v, yp, r)) for v in (10, 30)] + [float(np.interp(v, eta, r)) for v in (0.3, 0.5, 0.7)]
    return out, Re


print("K:", {k: K[k] for k in ("kappa", "A", "p", "c")}, " beta", round(BETA, 4))
# ZPG baseline (Schlatter & Orlu 2010; R61's c_eff = 1.118 there by its designated case): same bands and ratios
from turbmom.data import _bl  # noqa: E402
print("ZPG baseline (c_eff = 1.118, R61's designated value):")
for f in ("vel_1000_dns.prof", "vel_2000_dns.prof", "vel_3970_dns.prof"):
    q = _bl(ROOT / "data/bl_dns" / f); yp = q.yp
    Up = q.U; uvp = q.uv; Sp = q.meta["dUdy"]; tau = Sp - uvp
    Re = q.Re_tau; m = (yp > 0) & (yp <= Re); yp, Up, uvp, Sp, tau = yp[m], Up[m], uvp[m], Sp[m], tau[m]
    eta = yp / Re; ue = float(Up[-1])
    l = K["kappa"] * yp * (1 - np.exp(-yp / K["A"])) * np.maximum(1 - eta / K["c"], 0.0)
    dS = S_of_l(l, tau) - Sp; bands = [(yp < 50), (yp >= 50) & (eta < 0.3), (eta >= 0.3)]
    a = [-200 * np.trapezoid(np.where(b, dS, 0.0), yp) / ue for b in bands]
    with np.errstate(all="ignore"):
        r = np.sqrt(np.clip(-uvp, 0, None)) / np.maximum(Sp, 1e-12) / np.maximum(l, 1e-12)
    rr = [float(np.interp(v, yp, r)) for v in (10, 30)] + [float(np.interp(v, eta, r)) for v in (0.3, 0.5, 0.7)]
    print(f"  Re_theta {q.meta['Re_theta']:5.0f} Ret={Re:5.0f}  R61 {a[0]:+6.1f} {a[1]:+6.1f} {a[2]:+6.1f} | {sum(a):+6.1f}")
    print("     l_DNS/l_R61 at y+ 10, 30, eta 0.3, 0.5, 0.7: " + " ".join(f"{v:5.2f}" for v in rr))
    with np.errstate(all="ignore"):
        lod = np.sqrt(np.clip(-uvp, 0, None)) / np.maximum(Sp, 1e-12) / Re
    print("     l_DNS/delta99 at eta 0.3, 0.5, 0.7: " + " ".join(f"{float(np.interp(v, eta, lod)):.3f}" for v in ETAS))
print("proxy bands (% C_f): inner y+<50 | log y+>=50, eta<0.3 | outer eta>=0.3 | total ; R61 marched (dx 0.02)")
for c in ["b1n", "b2n", "m13n", "m16n", "m18n"]:
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{c}.npz")
    x = d["x"].astype(float); nu = float(d["nu"][0]); ut = d["ut"].astype(float); Ue = d["Ue"].astype(float)
    pp = -nu * Ue * np.gradient(Ue, x) / ut**3
    idx = d["idx"]; xs = x[idx]
    Q = np.array([np.trapezoid(np.where(d["y"][j] <= d["delta99"][i], d["U"][j], 0.0), d["y"][j]) for j, i in enumerate(idx)])
    vE = np.gradient(Q, xs)
    vE = np.convolve(np.pad(vE, 1, mode="edge"), np.ones(3) / 3, mode="valid")
    print(c + ":")
    for k, X in enumerate(XS):
        j = int(np.argmin(np.abs(xs - X))); i = int(idx[j])
        y = d["y"][j].astype(float); S = np.gradient(d["U"][j].astype(float), y)
        tau = nu * S - d["uv"][j].astype(float)
        um = float(np.sqrt(tau[y <= d["delta99"][i]].max()))
        ceff = 1 + BETA * vE[j] / um
        o, Re = station(d, j, i, nu, ut[i], pp[i], ceff)
        a, b = o["R61"], o["R61+KC"]; r = o["ratio"]
        print(f"  x={xs[j]:6.0f} p+={pp[i]:.4f} beta={d['beta'][i]:.2f} Ret={Re:4.0f} tau_R/tau_w={um**2/ut[i]**2:4.2f}"
              f" vE/um={vE[j]/um:.3f} c_eff={ceff:.3f}")
        print(f"     R61    {a[0]:+6.1f} {a[1]:+6.1f} {a[2]:+6.1f} | {sum(a):+6.1f} ; marched {R61[c][k]:+5.1f}")
        print(f"     R61+KC {b[0]:+6.1f} {b[1]:+6.1f} {b[2]:+6.1f} | {sum(b):+6.1f}")
        print("     l_LES/l_R61 at y+ 10, 30, eta 0.3, 0.5, 0.7: " + " ".join(f"{v:5.2f}" for v in r))
        print("     l_LES/delta99 at eta 0.3, 0.5, 0.7: " + " ".join(f"{v:.3f}" for v in o["lod"]))
        fac = lambda ce: [(1 - v / ce) / (1 - v / K["c"]) for v in (0.5, 0.7)]
        print(f"     c_eff: LES-derived {ceff:.3f}, R61 marched {CM[c][k]:.3f}; edge-cap factor vs ZPG c at eta 0.5, 0.7:"
              f" LES {fac(ceff)[0]:.3f} {fac(ceff)[1]:.3f}, marched {fac(CM[c][k])[0]:.3f} {fac(CM[c][k])[1]:.3f}")
        if k == 0:
            print(f"     method check, band y+<50 or eta<0.3 (the prediction band): R61 proxy {a[0] + a[1]:+6.1f}"
                  f" ; marched {R61[c][k]:+5.1f} ; marched - proxy {R61[c][k] - a[0] - a[1]:+5.1f}")
