"""D36 screen (criterion committed in reports/turbmom_derivations.md before this script was written).
Outer cap tied to the fall of the stress: 1/Lambda_a^2 = 1/(2.86 y)^2 + 1/(c tau/|dtau/dy|)^2.
Lambda_a = C_D k_a^1.5/eps, k_a = sqrt(2 nu_t eps/(C C_D)) (D35, F = 2).  c from Lee-Moser 1000 only.
"""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_wall_budget_dns as M

C, CD, A = 0.1374, 0.8371, 2.86
PTS = np.array([0.3, 0.4, 0.5, 0.6, 0.7])


def prof(mean, bud):
    eta, yplus, k, tau, shear = mean
    rt = M.friction_reynolds(eta, yplus)
    dtau = np.gradient(tau, eta)                      # per unit y/l
    t, s, dt = (np.interp(PTS, eta, q) for q in (tau, shear, dtau))
    eps = np.interp(PTS, bud[0], bud[1])
    ka = np.sqrt(2 * (t / s) * eps / (C * CD))
    lam = CD * ka**1.5 / eps / rt                     # in l
    g = np.where(np.abs(dt) > 1e-6 * np.max(np.abs(t)), t / np.maximum(np.abs(dt), 1e-30), np.inf)
    return rt, lam, g


cases = []
for fam, gen in (("boundary layer", M.schlatter_cases()), ("boundary layer", M.sillero_cases()),
                 ("channel", M.lee_moser_cases()), ("pipe", M.pirozzoli_pipe_cases(1)),
                 ("Couette", M.pirozzoli_couette_cases(1))):
    for name, mean, bud in gen:
        cases.append((fam, name) + prof(mean, bud))

# c from Lee-Moser 1000
fam, name, rt, lam, g = [c for c in cases if "1000" in c[1] and c[0] == "channel"][0]
cs = g**-1 / np.sqrt(np.maximum(lam**-2 - (A * PTS)**-2, 1e-30))
c = float(np.mean(cs))
print("c from %s: pointwise %s -> c = %.3f" % (name, " ".join("%.3f" % v for v in cs), c))
print("tau/|dtau/dy| check (y/l %s): channel %s" % (PTS, " ".join("%.2f" % v for v in g)))
print()
print("%-15s %-24s %6s  %s" % ("family", "case", "Re_tau", "predicted/measured Lambda_a at y/l " + " ".join("%.1f" % v for v in PTS)))
res = {}
for fam, name, rt, lam, g in cases:
    pred = 1 / np.sqrt((A * PTS)**-2 + np.where(np.isfinite(g), (c * g)**-2, 0.0))
    r = pred / lam
    res[name] = (fam, rt, r)
    print("%-15s %-24s %6.0f  %s" % (fam, name, rt, " ".join("%6.3f" % v for v in r)))
print()
ok1 = all(np.all(np.abs(r - 1) <= 0.10) for f, rt, r in res.values() if f in ("pipe", "boundary layer") and rt >= 1000)
ok2 = all(np.all(np.abs(r - 1) <= 0.10) for n, (f, rt, r) in res.items() if f == "channel" and "5200" in n)
ok3 = all(np.all(np.abs(r - 1) <= 0.15) for f, rt, r in res.values() if f == "Couette" and rt > 400)
print("criterion (1) pipe and BL at Re_tau >= 1000 within 10%%: %s" % ("PASS" if ok1 else "FAIL"))
print("criterion (2) Lee-Moser 5200 within 10%%: %s" % ("PASS" if ok2 else "FAIL"))
print("criterion (3) Couette 509/989 within 15%%: %s" % ("PASS" if ok3 else "FAIL"))
