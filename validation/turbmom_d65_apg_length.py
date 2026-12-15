"""D65 (data only, no solver): measured stress length l_m = sqrt(-uv)/|dU/dy| against the Principle's wall-branch
length evaluated on the measured state, l_P = kappa y D min(tau^p, 1 - y/(c delta99)), D = 1 - exp(-y+ sqrt(tau)/A),
tau = (-uv + nu dU/dy)/tau_w. Bobke et al. 2017 LES (APG) at x 1500/1800/2100/2300 and Schlatter-Orlu ZPG DNS at
matched Re_theta. Plus the inflow-recovery correlation over the 20 APG rows at x >= 1500 (diagnostic table)."""
import re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
K, A, P, C = 0.401, 25.2, 0.639, 1.118
REG = {"inner (y+30..eta0.1)": (None, 0.1), "middle (eta 0.1-0.3)": (0.1, 0.3), "outer (eta 0.3-0.7)": (0.3, 0.7)}


def ratios(eta, yp, uvp, dudyp):
    """uvp = -uv+ (positive), dudyp = dU+/dy+; returns mean R = l_P/l_m per region"""
    tau = np.maximum(uvp + dudyp, 1e-12)
    D = 1 - np.exp(-yp * np.sqrt(tau) / A)
    lP = K * yp * D * np.minimum(tau**P, np.maximum(1 - eta / C, 0))
    lm = np.sqrt(np.maximum(uvp, 0)) / np.maximum(np.abs(dudyp), 1e-12)
    out = {}
    for name, (a, b) in REG.items():
        m = (eta <= b) & ((yp >= 30) if a is None else (eta >= a)) & (uvp > 0)
        out[name] = float(np.mean(lP[m] / lm[m])) if m.sum() > 2 else float("nan")
    return out


# ZPG reference (Schlatter & Orlu): columns y/d99, y+, U+, urms+, vrms+, wrms+, uv+, ..., dU+/dy+ (col 12)
zpg = {}
for f in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
    d = np.loadtxt(f, comments="%")
    zpg[int(f.name[4:8])] = ratios(d[:, 0], d[:, 1], -d[:, 6], d[:, 12])
print("ZPG reference (Schlatter-Orlu DNS): R = l_P/l_m per region")
for re_, r in zpg.items():
    print(f"  Re_theta {re_:5d}: " + "  ".join(f"{k} {v:.3f}" for k, v in r.items()))
zre = np.array(sorted(zpg))

print("APG (Bobke 2017 LES): R per region, and R / R_ZPG(matched Re_theta)")
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{case}.npz")
    nu = float(d["nu"][0])
    for xs in (1500, 1800, 2100, 2300):
        j = int(np.argmin(np.abs(d["x"][d["idx"]] - xs)))
        i = int(d["idx"][j])
        y = d["y"][j]; U = d["U"][j]; uv = d["uv"][j]
        ut = float(d["ut"][i]); d99 = float(d["delta99"][i]); Rth = float(d["Reth"][i]); beta = float(d["beta"][i])
        m = (y > 0) & (y <= d99)
        y, U, uv = y[m], U[m], uv[m]
        dudy = np.gradient(U, y)
        r = ratios(y / d99, y * ut / nu, -uv / ut**2, dudy * nu / ut**2)
        zr = zpg[int(zre[np.argmin(np.abs(zre - Rth))])]
        print(f"  {case:4s} x {float(d['x'][i]):6.0f} beta {beta:4.2f} Re_th {Rth:5.0f}: " +
              "  ".join(f"{k.split()[0]} {v:.3f} ({v / zr[k]:.3f})" for k, v in r.items()))

# inflow-recovery test over the 20 APG rows at x >= 1500 (values from the diagnostic table, Principle error %)
tab = (ROOT / "reports/turbmom_ops/diagnostics/bl_family_r113.md").read_text()
rows = re.findall(r"\| \d+ \| apg:(\w+):(\d+) \| -5\.\.\+5 \| ([\d.]+) / ([\d.]+) / (\d+) \| ([-+\d.]+) \|", tab)
X, B, H, E = [], [], [], []
for case, x, beta, h, rth, err in rows:
    if int(x) >= 1500:
        X.append(int(x) - 347); B.append(float(beta)); H.append(float(h)); E.append(float(err))
X, B, H, E = map(np.array, (X, B, H, E))
print(f"recovery test ({len(E)} rows): r(error, x-347) = {np.corrcoef(E, X)[0, 1]:+.2f}; r(error, beta) = "
      f"{np.corrcoef(E, B)[0, 1]:+.2f}; r(error, H) = {np.corrcoef(E, H)[0, 1]:+.2f}")
