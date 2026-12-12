"""Audition 11 = I19 (screen-grade; declared in STATE.md at 4a8362d before this script was run).
Two-band (multiple-time-scale) energy model of Kim & Chen 1987 (NASA CR-179222; equations and constants as
reproduced in reports/turbmom_ops/prior_art_reports/two_band_energy_I19.md), (a) as published, nu_t = 0.09 k^2/eps_P,
k = k_P + k_T; (b) the untried variant nu_t = 0.09 k_P^2/eps_P. 1-D plane Couette (Re_tau 500) and channel
(Re_tau 550), standard wall functions at y+ = 50 in the driver (identical in both flows), wall units (u_tau = nu = 1).
The closure object (TwoBand) holds fields only: no wall distance."""
import numpy as np
R = "../../../../../data/"
KAP, E_WF = 0.41, 9.0

class TwoBand:
    names = ("kP", "kT", "eP", "eT")
    sig = {"kP": 0.75, "kT": 0.75, "eP": 1.15, "eT": 1.15}
    def __init__(self, variant):
        self.variant = variant
    def nut(self, f):
        k = f["kP"] + f["kT"] if self.variant == "a" else f["kP"]
        return 0.09 * k ** 2 / f["eP"]
    def sources(self, f, P):
        """(explicit non-negative source, implicit sink coefficient) per field."""
        kP, kT, eP, eT = f["kP"], f["kT"], f["eP"], f["eT"]
        return {"kP": (P, eP / kP), "kT": (eP, eT / kT),
                "eP": ((0.21 * P ** 2 + 1.24 * P * eP) / kP, 1.84 * eP / kP),
                "eT": ((0.29 * eP ** 2 + 1.28 * eP * eT) / kT, 1.66 * eT / kT)}

def tdma(a, b, c, d):
    n = len(d); cp = np.zeros(n); dp = np.zeros(n)
    cp[0] = c[0] / b[0]; dp[0] = d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * cp[i - 1]; cp[i] = c[i] / m; dp[i] = (d[i] - a[i] * dp[i - 1]) / m
    x = np.zeros(n); x[-1] = dp[-1]
    for i in range(n - 2, -1, -1): x[i] = dp[i] - cp[i] * x[i + 1]
    return x

def solve(model, flow, Ret, n, yw=50.0, iters=60000):
    h = Ret
    xi = np.linspace(0, 1, n); y = yw * (h / yw) ** xi            # clustered toward the wall-function point
    tau = np.ones(n) if flow == "couette" else 1 - y / h
    f = {"kP": np.full(n, 1.67), "kT": np.full(n, 1.67), "eP": 1 / (KAP * y), "eT": 1 / (KAP * y)}
    ew = 1 / (KAP * yw)                                             # wall-function eps at y_w (u_tau^3/(kappa y))
    for it in range(iters):
        nt = model.nut(f); S = tau / (1 + nt); P = nt * S ** 2
        src = model.sources(f, P); old = {q: f[q].copy() for q in f}
        dt = 0.3 * (f["kP"] + f["kT"]) / np.maximum(f["eP"], 1e-12)
        for q in model.names:
            G = 1 + nt / model.sig[q]; Gf = 0.5 * (G[1:] + G[:-1]); dy = np.diff(y)
            a = np.zeros(n); b = np.zeros(n); c = np.zeros(n); d = np.zeros(n)
            for i in range(1, n - 1):
                vol = 0.5 * (y[i + 1] - y[i - 1]); aw = Gf[i - 1] / dy[i - 1] / vol; ae = Gf[i] / dy[i] / vol
                a[i] = -aw; c[i] = -ae; b[i] = 1 / dt[i] + aw + ae + src[q][1][i]; d[i] = f[q][i] / dt[i] + src[q][0][i]
            # centre (i = n-1): zero gradient (symmetry); half volume
            vol = 0.5 * dy[-1]; aw = Gf[-1] / dy[-1] / vol
            a[-1] = -aw; b[-1] = 1 / dt[-1] + aw + src[q][1][-1]; d[-1] = f[q][-1] / dt[-1] + src[q][0][-1]
            if q in ("eP", "eT"):                                    # wall function: Dirichlet eps
                b[0] = 1; c[0] = 0; d[0] = ew * (1.0 if flow == "couette" else 1.0)
            else:                                                    # zero flux at the wall-function point
                vol = 0.5 * dy[0]; ae = Gf[0] / dy[0] / vol
                b[0] = 1 / dt[0] + ae + src[q][1][0]; c[0] = -ae; d[0] = f[q][0] / dt[0] + src[q][0][0]
            f[q] = np.maximum(tdma(a, b, c, d), 1e-10)
        ch = max(np.max(np.abs(f[q] - old[q]) / (np.abs(old[q]) + 1e-12)) for q in f)
        if ch < 1e-9: break
    nt = model.nut(f); S = tau / (1 + nt)
    U0 = np.log(E_WF * yw) / KAP
    U = U0 + np.concatenate([[0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return y / h, f, U, it, ch

def ub_channel(yh, U, Ret, yw=50.0):
    """bulk velocity: the solved U above y_w, the standard two-layer wall-function profile below (identical treatment)."""
    yp = np.linspace(1e-6, yw, 4000); ysub = 11.06
    Uw = np.where(yp < ysub, yp, np.log(E_WF * yp) / KAP)
    return (np.trapezoid(Uw, yp) + np.trapezoid(U, yh * Ret)) / Ret

pr = np.loadtxt(R + "channel_dns/hoyas_jimenez_Re550.prof", comments="%")
Ret_c = pr[-1, 1] / pr[-1, 0]; Ub_dns = np.trapezoid(pr[:, 2], pr[:, 0]); Cf_dns = 2 / Ub_dns ** 2
V = np.loadtxt(R + "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_vel_fluc_prof.txt", comments="%")
tk = lambda q: np.interp(q, V[:, 0], -V[:, 5] / V[:, 8])
rise_meas = tk(0.97) - tk(0.3)
print(f"measured: Couette LM 100pi tau/k y/h 0.3 {tk(0.3):.3f}, 0.97 {tk(0.97):.3f}, rise {rise_meas:+.4f}; "
      f"channel HJ Re_tau {Ret_c:.0f}: U_b {Ub_dns:.3f}, C_f {Cf_dns:.5f}")
verdict = {}
for var in ("a", "b"):
    m = TwoBand(var); res = {}
    for n in (161, 321):
        yh, f, U, it, ch = solve(m, "couette", 500.0, n)
        k = f["kP"] + f["kT"]; t3, t97 = np.interp(0.3, yh, 1 / k), np.interp(0.97, yh, 1 / k)
        yc, fc, Uc, itc, chc = solve(m, "channel", Ret_c, n)
        Ub = ub_channel(yc, Uc, Ret_c); Cf = 2 / Ub ** 2
        res[n] = (t3, t97, t97 - t3, Cf, it, ch, itc, chc, np.interp(0.5, yh, f["kP"] / k))
        print(f"({var}) n {n}: Couette tau/k y/h 0.3 {t3:.3f}, 0.97 {t97:.3f}, rise {t97 - t3:+.4f}; kP/k at 0.5 {res[n][8]:.2f}; "
              f"channel C_f {Cf:.5f} ({100 * (Cf / Cf_dns - 1):+.1f}%); iters {it}/{itc}, last change {ch:.1e}/{chc:.1e}")
    r1, r2 = res[161], res[321]
    conv = abs(r2[3] / r1[3] - 1) < 0.02 and abs(r2[2] - r1[2]) < 0.02 * max(abs(r2[0]), 1e-9) * 10
    dies = r2[2] <= 0.010 or abs(r2[3] / Cf_dns - 1) > 0.05
    verdict[var] = dies
    print(f"({var}) grid check: C_f change {100 * (r2[3] / r1[3] - 1):+.2f}%, rise change {r2[2] - r1[2]:+.4f} -> "
          f"{'converged' if conv else 'NOT converged within 2%'}; KILL RULE: rise {r2[2]:+.4f} (dies if <= +0.010), "
          f"C_f miss {100 * (r2[3] / Cf_dns - 1):+.1f}% (dies if |.| > 5%) -> {'DIES' if dies else 'SURVIVES'}")
print("VERDICT (declared rule, screen-grade): " + "; ".join(f"({v}) {'DIES' if d else 'SURVIVES'}" for v, d in verdict.items()))
