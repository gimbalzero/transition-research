"""Where flows lie in the space a one-point pressure term sees.  Data only, of flows that are not rows; no model evaluated, nothing fitted, no friction read.
x = S k/eps with S the size of the mean gradient; |b| = sqrt(b_ij b_ij); r = P/eps.
lag  = (c k vv/eps) / L^2 * (k/eps), c = 0.22, L = |b| / |db/dy|: how much of the spread of b an eddy's own transport covers in one lifetime k/eps.
cross = S y / sqrt(vv): shear times that pass while an eddy travels its own height."""
import re
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

D = Path(__file__).resolve().parents[1] / "data"


def table(path, skip="%#"):
    rows = []
    for line in open(D / path, errors="replace"):
        if line.lstrip()[:1] in tuple(skip):
            continue
        try:
            rows.append([float(v) for v in line.split()])
        except ValueError:
            pass
    n = max({len(r) for r in rows}, key=[len(r) for r in rows].count)
    return np.array([r for r in rows if len(r) == n])


def aniso(uu, vv, ww, uv):
    k = (uu + vv + ww) / 2
    b = np.stack([uu / 2 / k - 1 / 3, vv / 2 / k - 1 / 3, ww / 2 / k - 1 / 3, uv / 2 / k], axis=-1)
    return k, b, np.sqrt((b[..., :3] ** 2).sum(-1) + 2 * b[..., 3] ** 2)


def wall_flow(name, y, h, S, uu, vv, ww, uv, eps, at):
    k, b, size = aniso(uu, vv, ww, uv)
    x, r = S * k / eps, -uv * S / eps
    db = np.sqrt(sum((1 + (i == 3)) * CubicSpline(y, b[:, i])(y, 1) ** 2 for i in range(4)))
    lag = 0.22 * k * vv / eps * (db / size) ** 2 * k / eps
    cross = S * y / np.sqrt(vv)
    print(f"\n{name}\n   y+     y/h    S k/eps  P/eps   |b|    b11    b22    b12    lag  cross")
    for v in at:
        f = lambda q: float(CubicSpline(y, q)(v))
        print(f"{v:6.0f}  {v / h:6.3f}  {f(x):7.2f}  {f(r):5.2f}  {f(size):5.3f}  {f(b[:, 0]):+.3f} {f(b[:, 1]):+.3f} {f(b[:, 3]):+.3f}  {f(lag):5.2f}  {f(cross):5.2f}")
    return dict(y=y, x=x, r=r, size=size)


def history(name, St, x, r, uu, vv, ww, uv):
    k, b, size = aniso(uu, vv, ww, uv)
    rate = np.sqrt(sum((1 + (i == 3)) * np.gradient(b[:, i], St) ** 2 for i in range(4)))
    end = np.sqrt(sum((1 + (i == 3)) * (b[:, i] - b[-1, i]) ** 2 for i in range(4)))
    print(f"\n{name}\n   St    S k/eps  P/eps   |b|    b11    b22    b12   |db/dSt|  distance to the last state")
    for i in range(len(St)):
        print(f"{St[i]:6.1f}  {x[i]:7.2f}  {r[i]:5.2f}  {size[i]:5.3f}  {b[i, 0]:+.3f} {b[i, 1]:+.3f} {b[i, 3]:+.3f}   {rate[i]:5.3f}   {end[i]:5.3f}")


print("A. STEADY WALL FLOWS")
p, v, e = (table(f"wall_budget_dns/channel_lee_moser/LM_Channel_5200_{n}_prof.dat") for n in ("mean", "vel_fluc", "RSTE_k"))
m = (p[:, 1] > 2) & (p[:, 0] < 0.995)
y, Rt = p[m, 1], p[-1, 1] / p[-1, 0]
at = [5, 10, 15, 30, 60, 100, 300, 1000, 2600, 4100, 4900]
ch = wall_flow("Channel, Re_tau 5186 (Lee & Moser)", y, Rt, p[m, 3], v[m, 2], v[m, 3], v[m, 4], v[m, 5], abs(e[m, 7]), at)
a = table("wall_budget_dns/pipe_el_khoury/pipe_1000.dat")
a = a[np.argsort(a[:, 1])]
m = (a[:, 1] > 2) & (a[:, 0] < 0.98)
a, Rt2 = a[m], float(np.median(a[m, 1] / a[m, 0]))
wall_flow("Pipe, Re_tau 999 (El Khoury et al.)", a[:, 1], Rt2, -a[:, 6], a[:, 4] ** 2, a[:, 2] ** 2, a[:, 3] ** 2, -a[:, 5], abs(a[:, 7:10].sum(1)) / 2, [5, 10, 30, 60, 100, 300, 500, 800, 950])
U = CubicSpline(np.r_[0, p[1:, 1]], np.r_[0, p[1:, 2]])
Ub = float(np.trapezoid(p[:, 2], p[:, 0]))
print("\nVelocity reached, share of the bulk velocity:", ", ".join(f"y+ {q}: {100 * float(U(q)) / Ub:.0f}%" for q in (5, 15, 30, 60, 100, 300)))
log = (ch["y"] > 60) & (ch["y"] < 0.8 * Rt)
print(f"Channel between y+ 60 and y/h 0.8: S k/eps {ch['x'][log].min():.1f} to {ch['x'][log].max():.1f}, P/eps {ch['r'][log].min():.2f} to {ch['r'][log].max():.2f}, |b| {ch['size'][log].min():.2f} to {ch['size'][log].max():.2f}")

print("\nB. HOMOGENEOUS SHEAR FROM ISOTROPY (calibration list)")
for run in "xuw":
    f = f"homogeneous_shear_rogers_moin1987/hom23{run}U.dat"
    t = table(f)
    S = float(re.search(r"SHEAR\s*=\s*([\d.]+)", (D / f).read_text())[1])
    k = t[:, 1:4].sum(1) / 2
    history(f"Rogers & Moin C128{run.upper()}", t[:, 0], S * k / t[:, 5], -S * t[:, 4] / t[:, 5], t[:, 1], t[:, 2], t[:, 3], t[:, 4])
t = (D / "agard_ar345_homogeneous/HOM25/moonlee.dat").read_text().split("FIELD ID")[2:]
num = lambda block, key, n: np.array([float(q) for q in re.split(rf"\n\s*{re.escape(key)}\s*\n", block, maxsplit=1)[1].split()[:n]])
rows = []
for block in t:
    R, E = num(block, "Rij", 6), num(block, "Dij", 6)
    rows.append([num(block, "TOTAL SHEAR", 1)[0], *R, abs(E[0] + E[3] + E[5]) / 2, abs(num(block, "Ui,j", 9)).max()])
q = np.array(rows)
k = (q[:, 1] + q[:, 4] + q[:, 6]) / 2
history("Lee, Kim & Moin, fast shear", q[:, 0], q[:, 8] * k / q[:, 7], -q[:, 2] * q[:, 8] / q[:, 7], q[:, 1], q[:, 4], q[:, 6], q[:, 2])

print("\nC. ROTATING AND CURVED WALL FLOWS, not rows (the sources give no dissipation, so S k/P = 1/(2 |b12|) stands for S k/eps where P is near eps)")
t = table("rotating_pipe_dns/stats_inn_Retau1140_N1.dat")
N, yf, yc = 1, t[:, 0], t[:, 1]
line = np.polyfit(yf[5:-5], (t[:, 8] - t[:, 9])[5:-5], 1)                 # <uz ur>+ + dUz+/dy+ = 1 - y/R
Rt = -line[1] / line[0]
print(f"rotating pipe N = 1, nominal Re_tau 1140: Re_tau from the total stress {Rt:.0f}")
urms = {n: CubicSpline(yc, t[:, i])(yf) for n, i in (("t", 5), ("r", 6), ("z", 7))}
k, b, size = aniso(urms["z"] ** 2, urms["r"] ** 2, urms["t"] ** 2, -t[:, 8])
Ubp = 44000 / (2 * Rt)
print("   y+     y/R     |b|    b_zz   b_rr   b_rz   S k/P   2 Omega/S (axial shear only)")
for want in (15, 60, 150, 300, 500, 650):
    i = int(np.argmin(abs(yf - want)))
    S = abs(t[i, 9])
    print(f"{yf[i]:6.0f}  {yf[i] / Rt:6.3f}  {size[i]:6.3f}  {b[i, 0]:+.3f} {b[i, 1]:+.3f} {b[i, 3]:+.3f}  {k[i] / t[i, 8]:6.2f}  {2 * N * Ubp / Rt / S:6.2f}")

t = table("curved_channel_dns/R10_Re20000_stats_out.dat")
k, b, size = aniso(t[:, 5] ** 2, t[:, 6] ** 2, t[:, 7] ** 2, -t[:, 8])
print("curved channel r_c/H 10, Re_b 20000 (convex wall at y = 0)\n    y/H     |b|    b11    b22    b12   S k/P   2 (U/r)/S")
for want in (0.05, 0.15, 0.3, 0.7, 0.85, 0.95):
    i = int(np.argmin(abs(t[:, 1] - want)))
    print(f"{t[i, 1]:7.3f}  {size[i]:6.3f}  {b[i, 0]:+.3f} {b[i, 1]:+.3f} {b[i, 3]:+.3f}  {k[i] / abs(t[i, 8]):6.2f}  {2 * t[i, 2] / (9.5 + t[i, 1]) / t[i, 9]:+7.2f}")

print("\nD. THEORY, ORDER OF SIZE: change of the state in one lifetime k/eps (S k/eps taken as 3.5 in the sheared part)")
for name, shear, rate, note in (("plane jet", 0.7 / 0.10, 0.6, "S = 0.7 U_s/y_half, y_half = 0.10 x, U = 0.6 U_s; rate U/x"), ("mixing layer, r = 0", 1 / 0.17, 0.5, "S = dU/delta_omega, delta_omega = 0.17 x"),
                                ("plane wake", 0.7, 0.08, "S = 0.7 U_s/y_half; growth 0.08 U_s/y_half")):
    print(f"  {name:20s} {3.5 / shear * rate:.2f}   ({note}; numbers from memory, for the order only)")
for yp, S, x in ((15, 0.40, 14.4), (100, 0.0236, 4.74), (300, 0.0086, 5.04)):
    print(f"  sink flow K 2.0e-6, U_e+ 20, y+ {yp}: streamwise strain times lifetime {2.0e-6 * 400 * x / S:.2f}  (channel's S+ and S k/eps)")
