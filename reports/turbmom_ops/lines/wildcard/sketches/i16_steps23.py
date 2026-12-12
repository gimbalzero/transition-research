"""I16 audition, steps 2-3 (screen-grade): L_a = tau^(3/2)/eps against kappa d tau_hat (kappa 0.41), true DNS dissipation."""
import numpy as np
R = "../../../../../data/"; K = 0.41


def rows(path):
    return np.array([[float(v) for v in l.split()] for l in open(path) if l.strip() and not l.lstrip()[0] in "%#*"
                     and all(c in "0123456789.+-eE " for c in l.strip())])


print("Step 3: channel (Hoyas & Jimenez), L_a/(kappa y tau_hat) at eta 0.1-0.7; KILL if any point outside [0.92, 1.15]")
eta_pts = np.round(np.arange(0.10, 0.7001, 0.05), 2)
kill3 = False
for re in (550, 950, 2000):
    b = rows(R + f"channel_dns/hoyas_jimenez_Re{re}.bal.kbal"); p = rows(R + f"channel_dns/hoyas_jimenez_Re{re}.prof")
    eps = np.abs(np.interp(eta_pts, b[:, 0], b[:, 2])); tau = -np.interp(eta_pts, p[:, 0], p[:, 10])
    Ret = p[-1, 1] / p[-1, 0]; yplus = eta_pts * Ret
    r = tau ** 1.5 / eps / (K * yplus * tau)
    out = (r < 0.92) | (r > 1.15); kill3 |= bool(out.any())
    print(f"  Re_tau {Ret:.0f}: " + " ".join(f"{e:.2f}:{v:.3f}" for e, v in zip(eta_pts, r)) + f"   outside: {int(out.sum())}")
print("  step 3:", "KILL" if kill3 else "pass")

print("Step 2: Couette (Hoyas & Oberlack Re_tau 2000), tau^(3/2)/(eps kappa d) at y/h 0.3-0.95; KILL if > 2 of 14 outside [0.85, 1.2]")
eps_k = None
for c in ("uu", "vv", "ww"):
    b = rows(R + f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt")
    e = np.abs(b[:, 2]); eps_k = (0.5 * e) if eps_k is None else eps_k + 0.5 * e
y_b = b[:, 0]
a = rows(R + "couette_dns/Cou2000.16pi.avg.txt")
pts = np.round(np.arange(0.30, 0.9501, 0.05), 2)
tau = -np.interp(pts, a[:, 0], a[:, 6]); Ret = a[-1, 1] / a[-1, 0]
eps = np.interp(pts, y_b, eps_k)          # y_b spans 0-2; pts in the lower half
r = tau ** 1.5 / eps / (K * pts * Ret)
out = (r < 0.85) | (r > 1.2)
print(f"  Re_tau {Ret:.0f}: " + " ".join(f"{e:.2f}:{v:.3f}" for e, v in zip(pts, r)) + f"   outside: {int(out.sum())}")
print("  step 2:", "KILL" if out.sum() > 2 else "pass")
