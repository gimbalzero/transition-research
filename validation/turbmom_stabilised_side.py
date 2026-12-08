"""Diagnostic (Result 29): friction on the STABILISED side of rotating and curved channels against
one parameter, the stabilising rotation rate in units of that wall's eddy turnover rate,
    X = 2 Omega_eff h / u_tau,s,    Omega_eff = Omega (system rotation) or U_b / r_wall (curvature,
                                     Bradshaw's analogy), h = half gap,
    Y = tau_s / tau_0,              tau_0 = wall stress of the same flow without rotation/curvature.
Data: Brethouwer 2017 (rotating channel, stable wall), Porpora et al. 2026 (curved channel, convex wall),
Orlandi et al. 2025 (azimuthal annulus, convex wall, r_i/gap >= 1). Non-rotating references: the
Ro = 0 DNS of the same Re_b (Brethouwer) or Dean's correlation Re_tau = 0.09 Re_b(2h)^0.88 (curved).
    python validation/turbmom_stabilised_side.py -> reports/figures/turbmom_stabilised_side.{png,pdf}, .log
"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import _numeric_rows

R = Path(__file__).resolve().parents[1] / "data"
OUT = Path(__file__).resolve().parents[1] / "reports" / "figures"
rows = []
T = _numeric_rows(R / "rotating_channel_dns" / "brethouwer2017_table1.dat")
base = {Reb: Rt for Reb, Ro, Rt, Ru, Rs in T if Ro == 0}
base[30000] = base[31600] * (30000 / 31600) ** 0.88
for Reb, Ro, Rt, Ru, Rs in T:
    if Ro > 0:
        rows.append(("rotating channel, stable wall", Reb, Ro * Reb / Rs, (Rs / base[Reb]) ** 2, 3 * Reb / base[Reb] ** 2))
for Rn in (40, 20, 10, 6, 3):
    for Re in (10000, 20000, 40000, 87000):
        a = _numeric_rows(R / "curved_channel_dns" / f"R{Rn}_Re{Re}_stats_out.dat")
        Rc = 40.5 if Rn == 40 else Rn; ri = Rc - 0.5
        ti = abs(a[0, 9]) / Re
        t0 = (0.09 * Re ** 0.88 / (Re / 2)) ** 2
        rows.append(("curved channel, convex wall", Re / 2, (1 / ri) / np.sqrt(ti), ti / t0, 3 / (Re / 2) / t0))
for ri, al, Rb, Ci, Co in _numeric_rows(R / "annulus_dns" / "orlandi2025_azimuthal.dat"):
    if ri >= 1:
        t0 = (0.09 * Rb ** 0.88 / (Rb / 2)) ** 2
        rows.append(("azimuthal annulus, convex wall (Re_b 2500)", Rb / 2, (1 / ri) / np.sqrt(Ci / 2), Ci / 2 / t0, 3 / (Rb / 2) / t0))

lines = ["flow | Re_b (half gap) | X | Y | Y_laminar"]
for f, Reb, X, Y, Yl in rows:
    lines.append(f"{f} | {Reb:.0f} | {X:.2f} | {Y:.3f} | {Yl:.3f}")
# one curve through the points well above the laminar floor (Y > 2 Y_laminar)
XMAX = 12.0
sel = [(X, Y) for f, Reb, X, Y, Yl in rows if Y > 2 * Yl and X <= XMAX]
Xs, Ys = np.array(sel).T
g = lambda X, a, m: (1 + a * X) ** (-m)
(a, m), _ = curve_fit(g, Xs, Ys, p0=(0.4, 0.6))
res = np.log(Ys / g(Xs, a, m))
lines.append(f"fit Y = (1 + a X)^-m on {len(Xs)} points with X <= {XMAX:.0f} and Y > 2 Y_lam: a = {a:.3f}, m = {m:.3f}; "
             f"rms log-residual {np.sqrt(np.mean(res**2)):.3f} (i.e. +-{100*(np.exp(np.sqrt(np.mean(res**2)))-1):.0f}%)")
for f in sorted(set(r[0] for r in rows)):
    rr = [np.log(Y / g(X, a, m)) for ff, Reb, X, Y, Yl in rows if ff == f and Y > 2 * Yl and X <= XMAX]
    if rr:
        lines.append(f"  {f}: mean residual {100*(np.exp(np.mean(rr))-1):+.0f}%, n = {len(rr)}")
print("\n".join(lines[-5:]))
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")

C = {"rotating channel, stable wall": "#257de0", "curved channel, convex wall": "#f47230",
     "azimuthal annulus, convex wall (Re_b 2500)": "#00b894"}
fig, ax = plt.subplots(figsize=(6.4, 4.4))
for f in C:
    pts = np.array([(X, Y) for ff, Reb, X, Y, Yl in rows if ff == f])
    ax.plot(pts[:, 0], pts[:, 1], "o", ms=6, color=C[f], mec="white", mew=1, label=f)
xx = np.logspace(-1, np.log10(XMAX), 200)
ax.plot(xx, g(xx, a, m), "-", color="#191919", lw=1.2, label=f"(1 + {a:.2f} X)$^{{-{m:.2f}}}$, fitted for X ≤ {XMAX:.0f}")
ax.axvline(XMAX, color="#999999", lw=0.8, ls=":")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("X = 2 Ω_eff h / u_τ,s   (stabilising rotation rate / eddy turnover rate)")
ax.set_ylabel("τ_w,s / τ_w,0   (stabilised-wall friction / no rotation)")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(color="#e6e6e6", lw=0.6, which="major")
ax.legend(frameon=False, fontsize=7.5, loc="lower left")
ax.set_title("Stabilised walls: rotation and curvature collapse for X ≲ 12", loc="left", fontsize=10)
fig.tight_layout()
for e in ("png", "pdf"):
    fig.savefig(OUT / f"turbmom_stabilised_side.{e}", dpi=200)

# --- held-out check: axially rotating pipe (Xiao et al. 2024), X = 2 Omega R / u_tau = 2 N U_b+, Y = 1 - DR
P = _numeric_rows(R / "rotating_pipe_dns" / "summary_all_cases.dat")
lines.append("")
lines.append("HELD-OUT: axially rotating pipe (rotation axis along the flow, perpendicular to the mean-shear vorticity)")
lines.append("Re_tau0 N | X = 2 N U_b+ | Y DNS | curve | curve error")
for r in P:
    if r[2] == 0 or r[0] in (11, 20, 21, 22, 23):
        continue
    X = 2 * r[2] * r[17]; Y = 1 - r[13] / 100
    lines.append(f"{r[1]:7.0f} {r[2]:4.2f} | {X:7.1f} | {Y:.3f} | {g(X, a, m):.3f} | {100*(g(X, a, m)/Y-1):+5.0f}%")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
