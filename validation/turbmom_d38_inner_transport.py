"""D38 check script (no solver; data-only assumption test plus algebra). See reports/turbmom_derivations.md, D38.

Part 1 (algebra, sympy): for any stress that is linear from its wall value, tau = 1 + a y, the principle's stress
factor tau^p equals (1 - g)^(-p) with g = y tau'/tau (identity E2). Limits: g -> 0 at the wall; g < 1 for every
tau that is positive and concave on (0, y] with tau(0) > 0 (so the factor is finite); g <= 0 wherever the stress
does not rise (parallel flows, ZPG, favourable gradients, APG above the stress peak).

Part 2 (assumption test A16, data only; NOT evidence for a law): near the wall of the Bobke et al. 2017 APG LES, is
the measured length excess over Result 61's length, relative to the same excess in the ZPG DNS at the same y+, equal
to the stress-gradient factor Phi = max((1 - g)^(-p), 1)? Two readings of g:
  Phi_f: g from the forcing-set stress tau_w + y dp/dx (leading-order inner balance; Phi_f = (1 + p+ y+)^p);
  Phi_t: g from the LES total stress dU+/dy+ - uv+ (includes inertia; 5-point running mean on tau' ).
The ratio M/Phi (M = measured amplification) is printed at y+ 10, 20, 30, 50, binned by p+ and split at x = 1100.

Part 3 (prediction of the x = 600 rows by the increment method, E4): the fixed-stress proxy (validation/
turbmom_d38_apg_bands.py) is used only in the wall region y+ < 50 plus the log band (y+ >= 50, eta < 0.3), where the
stress is set by the wall balance. Predicted marched error = R61's marched x = 600 error + [proxy(L) - proxy(R61)]
summed over those two bands, for the law L of D38 with Phi_t (the march's own stress) and, for reference, Phi_f.
The outer band is not used (the fixed-stress proxy fails there; E4). Downstream rows are not predicted numerically.
The interval is derived explicitly: f * increment with f between R61's own realized fraction on the same band
(marched/proxy at x = 600) and 1, and the increment's range over the tau' smoothing choice (n = 1, 3, 5, 9).

Part 4 (data only): is g <= 0 at every point of the ZPG DNS total stress (E3's condition for ZPG to be unchanged)?

    python validation/turbmom_d38_inner_transport.py > validation/turbmom_d38_inner_transport.log
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import _bl  # noqa: E402
from turbmom.principle import CONST as K  # noqa: E402

BETA = 0.3906038890506286
P = K["p"]
R61_600 = {"b1n": -17.6, "b2n": -22.0, "m13n": -21.2, "m16n": -26.1, "m18n": -26.3}   # unify_r61_scorecard.log

# ---------------- Part 1: algebra
y, a, p = sp.symbols("y a p", positive=True)
tau = 1 + a * y
g = sp.simplify(y * sp.diff(tau, y) / tau)
print("Part 1 (algebra)")
print("  E2 identity (1-g)^(-p) / tau^p for tau = 1 + a y:", sp.simplify(sp.expand_power_base((1 - g) ** (-p) / tau**p, force=True)))
print("  g at y -> 0:", sp.limit(g, y, 0), "; g as y -> oo:", sp.limit(g, y, sp.oo), "(< 1 for every finite y)")
yy = np.linspace(0, 1, 2001)
for name, t in (("channel 1 - y", 1 - yy * 0.999), ("ZPG-like 1 - y^2", 1 - yy**2 * 0.999),
                ("APG-like 1 + 4y - 5y^2", 1 + 4 * yy - 4.999 * yy**2)):
    gg = yy * np.gradient(t, yy) / t
    print(f"  {name:24s} max g = {gg.max():+.3f}  (g <= 0 everywhere: {bool((gg <= 1e-9).all())})")
tc = 1 - yy[:-1]
gc = -yy[:-1] / (1 - yy[:-1])
print("  channel: max |(1-g)^-p - tau^p| =", f"{np.max(np.abs((1 - gc) ** (-P) - tc**P)):.1e}")


def S_of_l(l, t):
    t = np.maximum(t, 0.0)
    return 2 * t / (1 + np.sqrt(1 + 4 * l**2 * t))


def smooth(f, n=5):
    return np.convolve(np.pad(f, n // 2, mode="edge"), np.ones(n) / n, mode="valid")


def lam_r61(yp, eta, ceff):
    return K["kappa"] * yp * (1 - np.exp(-yp / K["A"])) * np.minimum(1.0, np.maximum(1 - eta / ceff, 0.0))


# ZPG reference ratio l_DNS / l_R61 (c = 1.118), mean of Re_theta 1007 and 2001 (Re_tau 360, 671: the APG range)
YQ = (10, 20, 30, 50)
zr = []
for f in ("vel_1000_dns.prof", "vel_2000_dns.prof"):
    q = _bl(ROOT / "data/bl_dns" / f); yp = q.yp; Sp = q.meta["dUdy"]; m = (yp > 0) & (yp <= q.Re_tau)
    with np.errstate(all="ignore"):
        r = np.sqrt(np.clip(-q.uv[m], 0, None)) / np.maximum(Sp[m], 1e-12) / np.maximum(lam_r61(yp[m], yp[m] / q.Re_tau, K["c"]), 1e-12)
    zr.append([float(np.interp(v, yp[m], r)) for v in YQ])
ZR = np.mean(zr, axis=0)
print("\nPart 2 (assumption test A16): ZPG l_DNS/l_R61 at y+ " + str(YQ) + ": " + " ".join(f"{v:.3f}" for v in ZR))

rows, pred = [], {}
for c in ["b1n", "b2n", "m13n", "m16n", "m18n"]:
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{c}.npz")
    x = d["x"].astype(float); nu = float(d["nu"][0]); ut = d["ut"].astype(float); Ue = d["Ue"].astype(float)
    pp = -nu * Ue * np.gradient(Ue, x) / ut**3
    idx = d["idx"]; xs = x[idx]
    Q = np.array([np.trapezoid(np.where(d["y"][j] <= d["delta99"][i], d["U"][j], 0.0), d["y"][j]) for j, i in enumerate(idx)])
    vE = np.convolve(np.pad(np.gradient(Q, xs), 1, mode="edge"), np.ones(3) / 3, mode="valid")
    for j, i in enumerate(idx):
        if xs[j] < 500:
            continue
        yv = d["y"][j].astype(float); u = d["U"][j].astype(float); uv = d["uv"][j].astype(float)
        yp = yv * ut[i] / nu; Up = u / ut[i]; Sp = np.gradient(Up, yp); uvp = uv / ut[i] ** 2; tt = Sp - uvp
        Re = d["delta99"][i] * ut[i] / nu; m = (yp > 0) & (yp <= Re)
        yp, Sp, uvp, tt = yp[m], Sp[m], uvp[m], tt[m]; eta = yp / Re
        tauR = float(tt.max()); um = np.sqrt(tauR) * ut[i]
        ceff = 1 + BETA * vE[j] / um
        l61 = lam_r61(yp, eta, ceff)
        gt = yp * smooth(np.gradient(tt, yp)) / np.maximum(tt, 1e-9)
        Pt = np.maximum((1 - np.minimum(gt, 0.999)) ** (-P), 1.0)
        Pf = (1 + max(pp[i], 0) * yp) ** P
        with np.errstate(all="ignore"):
            M = np.sqrt(np.clip(-uvp, 0, None)) / np.maximum(Sp, 1e-12) / np.maximum(l61, 1e-12)
        for k, v in enumerate(YQ):
            Mv = float(np.interp(v, yp, M)) / ZR[k]
            rows.append((xs[j], pp[i], v, Mv / float(np.interp(v, yp, Pf)), Mv / float(np.interp(v, yp, Pt)), Mv))
        if abs(xs[j] - 600) < 8:
            ue = float(np.interp(d["delta99"][i], yv, u)) / ut[i]
            band = (yp < 50) | (eta < 0.3)
            out = {}
            for name, F in (("R61", 1.0), ("L(Phi_t)", Pt), ("L(Phi_f)", Pf)):
                dS = S_of_l(l61 * F, tt) - Sp
                out[name] = -200 * np.trapezoid(np.where(band, dS, 0.0), yp) / ue
            for n_s in (1, 3, 9):          # smoothing of tau' (choice in the test): 1 = none
                gs = yp * smooth(np.gradient(tt, yp), n_s) / np.maximum(tt, 1e-9)
                Ps = np.maximum((1 - np.minimum(gs, 0.999)) ** (-P), 1.0)
                out[f"s{n_s}"] = -200 * np.trapezoid(np.where(band, S_of_l(l61 * Ps, tt) - Sp, 0.0), yp) / ue
            ipk = int(np.argmax(tt))
            pred[c] = (xs[j], pp[i], out, float(eta[ipk]), float(yp[ipk]))
r = np.array(rows)
print("  M = (l_LES/l_R61)/ZPG ratio; columns: n, median M, median M/Phi_f [p10, p90], median M/Phi_t [p10, p90]")
for v in YQ:
    print(f" y+ {v}")
    for lo, hi in [(0, .010), (.010, .020), (.020, .045)]:
        for xr, lab in [((500, 1100), "x<1100"), ((1100, 2400), "x>=1100")]:
            s = (r[:, 2] == v) & (r[:, 1] >= lo) & (r[:, 1] < hi) & (r[:, 0] >= xr[0]) & (r[:, 0] < xr[1])
            if s.sum() < 3:
                continue
            f, t = r[s, 3], r[s, 4]
            print(f"   p+ {lo:.3f}-{hi:.3f} {lab:8s} n={s.sum():3d}  M {np.median(r[s, 5]):.2f}  M/Phi_f {np.median(f):.2f}"
                  f" [{np.percentile(f, 10):.2f},{np.percentile(f, 90):.2f}]  M/Phi_t {np.median(t):.2f}"
                  f" [{np.percentile(t, 10):.2f},{np.percentile(t, 90):.2f}]")

# realized fraction of a fixed-stress estimate on the prediction band, measured on R61 at x = 600 (absolute level):
# marched/proxy from validation/turbmom_d38_apg_bands.log "method check" lines (proxy -21.7/-25.0/-26.6/-29.3/-28.4)
PROXY61 = {"b1n": -21.7, "b2n": -25.0, "m13n": -26.6, "m16n": -29.3, "m18n": -28.4}
print("\nPart 3 (x = 600, increment method): proxy over y+<50 or eta<0.3 (% C_f); predicted marched = R61 marched + increment")
for c, (X, ppi, o, etapk, yppk) in pred.items():
    inc_t = o["L(Phi_t)"] - o["R61"]; inc_f = o["L(Phi_f)"] - o["R61"]
    print(f"  {c:5s} x={X:5.0f} p+={ppi:.4f} stress peak eta={etapk:.2f} (y+ {yppk:4.0f})  proxy R61 {o['R61']:+6.1f}"
          f"  L(Phi_t) {o['L(Phi_t)']:+6.1f}  L(Phi_f) {o['L(Phi_f)']:+6.1f}  | R61 marched {R61_600[c]:+6.1f}"
          f" -> predicted L(Phi_t) {R61_600[c] + inc_t:+6.1f}  (Phi_f {R61_600[c] + inc_f:+6.1f})")
print("\n  interval for L(Phi_t) (A17): base R61 marched (dx 0.02) + f * increment, f in [f_R61, 1],"
      " f_R61 = marched/proxy of R61 on the band; increment over tau' smoothing n = 1, 3, 5, 9")
for c, (X, ppi, o, etapk, yppk) in pred.items():
    incs = [o[k] - o["R61"] for k in ("s1", "s3", "L(Phi_t)", "s9")]
    f = R61_600[c] / PROXY61[c]
    lo, hi = R61_600[c] + f * min(incs), R61_600[c] + max(incs)
    print(f"  {c:5s} increments {' '.join(f'{v:+5.1f}' for v in incs)}  f_R61 {f:.2f}  -> L(Phi_t) in [{lo:+6.1f}, {hi:+6.1f}]"
          f"  (central {R61_600[c] + o['L(Phi_t)'] - o['R61']:+6.1f})")

# ---------------- Part 4: is g <= 0 on the ZPG DNS total stress? (E3 hedge; data only)
print("\nPart 4 (E3 on data): g = y tau'/tau on the ZPG DNS total stress dU+/dy+ - uv+ (no smoothing; 5-point)")
for f in ("vel_1000_dns.prof", "vel_2000_dns.prof", "vel_3970_dns.prof"):
    q = _bl(ROOT / "data/bl_dns" / f); yp = q.yp; tt = q.meta["tau"]; m = (yp > 0.5) & (yp <= q.Re_tau)
    yp, tt = yp[m], tt[m]
    for n_s in (1, 5):
        gz = yp * smooth(np.gradient(tt, yp), n_s) / np.maximum(tt, 1e-9)
        k = int(np.argmax(gz)); Pz = np.maximum((1 - np.minimum(gz, 0.999)) ** (-P), 1.0)
        print(f"  Re_theta {q.meta['Re_theta']:5.0f} n={n_s}: max g {gz[k]:+.2e} at y+ {yp[k]:7.1f};"
              f" points with g > 0: {int((gz > 0).sum())}/{len(gz)}; max Phi_t - 1 = {Pz.max() - 1:.1e}")
