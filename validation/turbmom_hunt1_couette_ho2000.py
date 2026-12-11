"""HUNT #1 confirmation on a second Couette DNS with tabulated budgets (Hoyas & Oberlack 2024, Re_tau 1974).

Data only. k-budget transport T = 1/2 (T-diff + p-diff) summed over uu, vv, ww; flux q = <v k'> + <p v>, with
dq/dy = -T. Two routes: q integrated from the centreline (q(h) = 0 by symmetry) and from the wall (q(0) = 0).
Gradient diffusion with the DNS eddy viscosity: q_GD = -nu_t dk/dy, nu_t = -uv/(dU/dy) (sigma_k = 1).
r = q_GD/q_meas (sigma_k = 1 needs r = 1; r = 1/sigma_eff). Compare with HUNT #1 anomaly 1 (Pirozzoli, digitised):
r = 1.57, 2.04, 2.45, 2.70, 2.80 at y/h 0.6-0.95, Re_tau 989.
Run: python validation/turbmom_hunt1_couette_ho2000.py
"""
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
B = ROOT / "data" / "couette_budget_hoyas2024"


def load(p):
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if line.lstrip().startswith("%") or not line.strip():
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


bud = {c: load(B / f"Cou2000.16pi6pi.{c}.txt") for c in ("uu", "vv", "ww")}
yh_b = bud["uu"][:, 0]
yp_b = bud["uu"][:, 1]
T = 0.5 * sum(bud[c][:, 6] + bud[c][:, 5] for c in bud)          # turbulent + pressure transport of k
P = 0.5 * sum(bud[c][:, 3] for c in bud)
E = 0.5 * sum(bud[c][:, 2] for c in bud)
V = 0.5 * sum(bud[c][:, 7] for c in bud)
ret = yp_b[np.argmin(abs(yh_b - 1.0))] / 1.0
lower = yh_b <= 1.0 + 1e-9
y = yp_b[lower]; t = T[lower]


def cumtrapz(f, x):
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(x))])

q_wall = -cumtrapz(t, y)                       # q(0) = 0
q_cent = q_wall - q_wall[-1]                   # q(h) = 0
print("Hoyas & Oberlack Couette Re_tau %.0f; budget points in lower half %d" % (ret, lower.sum()))
print("closure: q from the wall at the centreline = %+.4e (flux units u_tau^3); max |q| = %.4e" % (q_wall[-1], abs(q_wall).max()))
print("k-budget balance check in the core (y/h 0.3-0.9): max |P - eps + T + V| / eps = %.3f" % (
    np.max(abs((P + E + T + V)[lower][(yh_b[lower] > 0.3) & (yh_b[lower] < 0.9)] / E[lower][(yh_b[lower] > 0.3) & (yh_b[lower] < 0.9)]))))

m = load(ROOT / "data" / "couette_dns" / "Cou2000.16pi.avg.txt")
yhm, ypm, U, ur, vr, wr, uv, dU = m.T[:8]
k = 0.5 * (ur**2 + vr**2 + wr**2)
for tag, stride in (("native grid", 1), ("every second point", 2)):
    s = slice(None, None, stride)
    kk, ypp = k[s], ypm[s]
    dk = np.gradient(kk, ypp)
    nut = -uv[s] / dU[s]
    qgd = -nut * dk
    print()
    print("[%s]" % tag)
    print(" y/h    k+    nu_t+   q_GD      q_meas(centre) q_meas(wall)  r_centre r_wall")
    for yv in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95):
        g = np.interp(yv, yhm[s], qgd)
        qc = np.interp(yv, yh_b[lower], q_cent)
        qw = np.interp(yv, yh_b[lower], q_wall)
        print(" %.2f %6.3f %7.1f %+.3e %+.3e      %+.3e    %6.2f  %6.2f" % (
            yv, np.interp(yv, yhm[s], kk), np.interp(yv, yhm[s], nut), g, qc, qw, g / qc, g / qw))

# Route check: the Pirozzoli reduction had no transport columns and used T = -(P - eps) (viscous diffusion
# neglected in the core). Apply the same route to these tabulated budgets to see what the route itself does.
t_res = -(P + E)[lower]                          # E is stored as a negative (loss) term
q_res = -cumtrapz(t_res, y); q_res_c = q_res - q_res[-1]
print()
print("route check: flux from T = -(P - eps) (the digitised-source route) against the tabulated transport")
print(" y/h   q_tab(centre)  q_resid(centre)  r_tab  r_resid")
kk = k; dk = np.gradient(kk, ypm); qgd_n = -(-uv / dU) * dk
for yv in (0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95):
    g = np.interp(yv, yhm, qgd_n)
    a = np.interp(yv, yh_b[lower], q_cent); b = np.interp(yv, yh_b[lower], q_res_c)
    print(" %.2f  %+.3e     %+.3e       %5.2f  %5.2f" % (yv, a, b, g / a, g / b))
