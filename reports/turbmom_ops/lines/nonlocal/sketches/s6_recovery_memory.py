"""Sketch S6 of line `nonlocal` (SCREEN-GRADE). Recovery excess R = l/(kappa y) on Driver & Seegmiller alpha = 0."""
import csv, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[5]
F = ROOT / "data" / "backstep_driver1985_profiles" / "profiles_alpha0.csv"
rows = list(csv.DictReader(l for l in open(F) if not l.startswith("#")))
K = 0.401
XS = [8, 10, 12, 14, 16, 20, 32]
YS = [0.15, 0.2, 0.3, 0.4, 0.6]


def e1(y, u):
    h1, h2 = y[1:-1] - y[:-2], y[2:] - y[1:-1]
    return (h1**2 * u[2:] - h2**2 * u[:-2] + (h2**2 - h1**2) * u[1:-1]) / (h1 * h2 * (h1 + h2))


def e2(y, u):
    out = np.empty(len(y) - 2)
    for k in range(1, len(y) - 1):
        a, b = max(0, k - 2), min(len(y), k + 3)
        out[k - 1] = np.polyfit(y[a:b] - y[k], u[a:b], 2)[1]
    return out


R = {}
for x in XS:
    st = sorted([r for r in rows if float(r["x_H"]) == x], key=lambda r: float(r["y_H"]))
    y = np.array([float(r["y_H"]) for r in st]); U = np.array([float(r["U"]) for r in st])
    uv = np.array([float(r["uv"]) for r in st])
    yi, uvi = y[1:-1], uv[1:-1]
    out = []
    for slope in (e1, e2):
        s = slope(y, U)
        l = np.sqrt(np.maximum(-uvi, 0)) / np.abs(s)
        out.append(np.interp(YS, yi, l / (K * yi)))
    R[x] = out
print("R = l/(kappa y), E1 slope (E2 slope)   y/H:", YS)
for x in XS:
    print("x/H %4.0f  " % x + "  ".join("%5.2f (%5.2f)" % (a, b) for a, b in zip(*R[x])))
print("\nDecisive 1: E(32)/E(20), E = R - 1 (E1; reading error = |E1 - E2| at the two stations)")
n_fail = 0
for j, yy in enumerate(YS):
    E20, E32 = R[20][0][j] - 1, R[32][0][j] - 1
    err = abs(R[20][0][j] - R[20][1][j]) + abs(R[32][0][j] - R[32][1][j])
    ok = E32 < E20 - err
    n_fail += (E32 >= E20 - err) and not ok
    print("  y/H %.2f: E20 %+.2f  E32 %+.2f  ratio %s  err %.2f  -> %s" % (
        yy, E20, E32, "%.2f" % (E32 / E20) if abs(E20) > 1e-3 else "n/a", err, "decays" if ok else "does not decay"))
print("Decisive 2: memory length L/H per height from log(E) vs x over x/H 10-32 (E > 0 stations only)")
Ls = []
for j, yy in enumerate(YS):
    xs = np.array([x for x in XS if x >= 10 and R[x][0][j] > 1.0])
    es = np.array([R[x][0][j] - 1 for x in XS if x >= 10 and R[x][0][j] > 1.0])
    if len(xs) >= 3:
        p = np.polyfit(xs, np.log(es), 1)
        L = -1 / p[0] if p[0] < 0 else np.inf
        Ls.append(L); print("  y/H %.2f: L/H = %s (from %d stations)" % (yy, "%.1f" % L if np.isfinite(L) else "inf (excess grows)", len(xs)))
    else:
        print("  y/H %.2f: fewer than 3 stations with E > 0" % yy)
fin = [L for L in Ls if np.isfinite(L) and L > 0]
print("  L spread (max/min of finite positive L): %s" % ("%.2f" % (max(fin) / min(fin)) if len(fin) >= 2 else "n/a"))
