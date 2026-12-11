"""D33: the outer cap of the dissipation length, read from true dissipation in the channel and the boundary layer.

Assume the duct-family form 1/Lambda^2 = 1/(2.86 y)^2 + 1/Lc^2 (2.86 y = the log-layer dissipation length of D7)
and solve for Lc point by point from the measured Lambda = C_D k^1.5/eps.  Inputs are the committed tables of
D27 (Hoyas-Jimenez channel budgets), D32 (Schlatter-Orlu and Sillero boundary-layer budgets), and the Lee–Moser
channel tables read through the D32 reduction. No constant is fitted.
"""
import re
from pathlib import Path
import numpy as np
from turbmom_wall_budget_dns import POINTS, lee_moser_cases, reduce_case

ROOT = Path(__file__).resolve().parents[1]
A = 2.86


def lc(y, lam):
    v = 1 / lam**2 - 1 / (A * y)**2
    return np.where(v > 0, 1 / np.sqrt(np.maximum(v, 1e-30)), np.inf)


def show(name, y, lam, unit):
    c = lc(y, lam)
    print("%-26s Re_tau %6s  Lc/%s: " % (name[0], name[1], unit) + " ".join("%5.3f" % v for v in c))
    return c


print("channel (Hoyas-Jimenez), y/h: " + " ".join("%5.2f" % v for v in (0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)))
txt = (ROOT / "validation/turbmom_d27_blocking_ratio_true_dissipation.log").read_text()
yc = np.array([0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90])
for m in re.finditer(r"channel (\d+)\n(?:.*\n)*?\s+Lambda/h\s+([\d. ]+)\n", txt):
    lam = np.array([float(v) for v in m.group(2).split()])
    show(("channel", m.group(1)), yc[1:], lam[1:], "h")
print()
print("boundary layer (ZPG), y/delta99: " + " ".join("%5.2f" % v for v in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)))
txt = (ROOT / "validation/turbmom_wall_budget_dns.log").read_text()
yb = np.array([0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90])
for m in re.finditer(r"^(.+?) (\d+): Re_tau ([\d.]+);.*\n(?:.*\n)*?Lambda/delta\s+([\d. ]+)\n", txt, re.M):
    lam = np.array([float(v) for v in m.group(4).split()])
    show((m.group(1).split()[0] + " " + m.group(2), "%.0f" % float(m.group(3))), yb[1:], lam[1:], "d")

print()
print("channel (Lee–Moser), y/h:   " + " ".join(f"{v:5.2f}" for v in POINTS[1:]))
for name, mean, budget in lee_moser_cases():
    fine = reduce_case(mean, budget, 1)
    coarse = reduce_case(mean, budget, 2)
    y = POINTS[1:]
    cap = show((name, f"{fine['Re_tau']:.0f}"), y, fine["Lambda/delta"][1:], "h")
    thinned_cap = lc(y, coarse["Lambda/delta"][1:])
    finite = np.isfinite(cap) & np.isfinite(thinned_cap)
    ratios = np.divide(thinned_cap, cap, where=finite, out=np.full_like(cap, np.nan))
    print("thinning change %: " + " ".join(
        f"{100 * abs(v - 1):5.2f}" if np.isfinite(v) else "  n/a" for v in ratios
    ))

print()
print("pipe (Pirozzoli 2021, reconstructed eps), y/R: " + " ".join("%5.2f" % v for v in yb[1:]))
for m in re.finditer(r"^Pirozzoli pipe (\d+): Re_tau ([\d.]+);.*\n(?:.*\n)*?Lambda/R\s+([\d. ]+)\n", txt, re.M):
    lam = np.array([float(v) for v in m.group(3).split()])
    show(("pipe " + m.group(1), "%.0f" % float(m.group(2))), yb[1:], lam[1:], "R")
print()
print("plane Couette (Pirozzoli 2014, reconstructed eps), Lambda/y at y/h: " + " ".join("%5.2f" % v for v in yb))
for m in re.finditer(r"^Pirozzoli Couette (\d+): Re_tau ([\d.]+);.*\n(?:.*\n)*?Lambda/y\s+([\d. ]+)\n", txt, re.M):
    print("%-26s Re_tau %6.0f  Lambda/y: %s" % ("Couette " + m.group(1), float(m.group(2)), m.group(3).strip()))
