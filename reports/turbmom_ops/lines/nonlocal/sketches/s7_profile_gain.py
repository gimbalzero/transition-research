"""Sketch S7 (SCREEN-GRADE): spatial vs temporal plane-jet mean profiles; the gain a profile closure would need."""
import csv, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[5]
D = ROOT / "data"
xi = np.linspace(0, 2.0, 401)
# spatial: Gutmark & Wygnanski 1976 (SHL31): first table, columns eta, y/y_half, U
rows = []
for l in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    s = l.split()
    if l.startswith("#") or len(s) != 3:
        if rows and l.startswith("#"):
            break
        continue
    rows.append([float(v) for v in s])
a = np.array(rows)
fS_raw = np.interp(xi, a[:, 1], a[:, 2])
# renormalise to the half-width where U = 1/2 (GW tabulate 0.521 at y/y_half = 1)
xh = np.interp(0.5, a[::-1, 2], a[::-1, 1])
fS = np.interp(xi * xh, a[:, 1], a[:, 2])
print("GW76 table: U(y/y_half=1) = %.3f; own half-width at y/y_half = %.3f (used to renormalise)" % (np.interp(1.0, a[:, 1], a[:, 2]), xh))
# temporal: vRH fit (R79) and digitised panel b; Cimarelli fig 4
fT = np.exp(-(np.log(2) - 0.146) * xi**2 - 0.146 * xi**4)
rv = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4.csv") if not l.startswith("#"))]
pb = np.array(sorted((float(r["x"]), float(r["value"])) for r in rv if r["panel"] == "b"))
fTb = np.interp(xi, np.r_[0, pb[:, 0]], np.r_[1, pb[:, 1]])
rc = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "cimarelli2021_fig4.csv") if not l.startswith("#"))]
zc = np.array([float(r["z"]) for r in rc]); Uc = np.array([float(r["U"]) for r in rc]); Uc = Uc / Uc[0]
zh = np.interp(0.5, Uc[::-1], zc[::-1])
fTc = np.interp(xi * zh, zc, Uc, right=np.nan)
print("Cimarelli half-width z* = %.1f; profile reaches xi = %.2f" % (zh, zc.max() / zh))

def diff(a_, b_):
    m = np.isfinite(a_) & np.isfinite(b_)
    d = a_[m] - b_[m]
    return np.abs(d).max(), np.sqrt(np.trapezoid(d**2, xi[m]) / np.trapezoid(b_[m]**2, xi[m]))

print("\n(1) profile differences on 0 <= xi <= 2 (max abs, relative L2)")
for nm, ft in (("vRH fit", fT), ("vRH panel b", fTb), ("Cimarelli fig4", fTc)):
    mx, l2 = diff(ft, fS)
    print("  %-15s vs GW76: max %.3f  L2rel %.3f" % (nm, mx, l2))
mx, l2 = diff(fTb, fT); print("  vRH panel b vs vRH fit (reading/fit scatter): max %.3f L2rel %.3f" % (mx, l2))
print("  values at xi = 0.5, 1, 1.5, 2:  GW76 %s | vRH fit %s | Cimarelli %s" % (
    " ".join("%.3f" % np.interp(v, xi, fS) for v in (.5, 1, 1.5, 2)),
    " ".join("%.3f" % np.interp(v, xi, fT) for v in (.5, 1, 1.5, 2)),
    " ".join("%.3f" % np.interp(v, xi, fTc) for v in (.5, 1, 1.5, 2))))

print("\n(2) required nu_T/nu_S from the identities with each flow's own f (S_T 0.071, S_S 0.105)")
def nu(f, kind, S):
    fp = np.gradient(f, xi); F = np.r_[0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xi))]
    tau = S * xi * f if kind == "T" else 0.5 * S * f * F
    return tau / np.maximum(np.abs(fp), 1e-9)
nS = nu(fS, "S", 0.105)
for nm, ft in (("vRH fit", fT), ("Cimarelli", fTc)):
    nT = nu(np.nan_to_num(ft, nan=0.0), "T", 0.071)
    r = [np.interp(v, xi, nT / nS) for v in (0.25, 0.5, 1.0, 1.5)]
    print("  %-10s nu_T/nu_S at xi 0.25, 0.5, 1, 1.5: %s" % (nm, " ".join("%.2f" % v for v in r)))
    _, l2 = diff(ft, fS)
    print("             gain |ln ratio| / L2rel at xi 0.5, 1, 1.5: %s" % " ".join("%.1f" % (abs(np.log(np.interp(v, xi, nT / nS))) / l2) for v in (0.5, 1.0, 1.5)))

print("\n(3) tails across sources (overlay symbols of vRH fig. 4b: GW, RC spatial; dSP temporal), U/U_c near xi 1.6-1.9")
ro = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4_overlays.csv") if not l.startswith("#")) if r["panel"] == "b"]
for src, cls in (("GW", "spatial"), ("RC", "spatial"), ("dSP", "temporal")):
    pts = [(float(r["y_over_b"]), float(r["value"])) for r in ro if r["source"] == src and 1.4 <= float(r["y_over_b"]) <= 2.15]
    print("  %-4s %-8s %s" % (src, cls, "  ".join("%.2f:%.3f" % p for p in pts)))
for nm, ft in (("vRH fit", fT), ("Cimarelli", fTc), ("GW76 table", fS)):
    print("  %-10s at 1.5, 1.68, 1.85, 2.1: %s" % (nm, " ".join("%.3f" % np.interp(v, np.r_[xi, 2.1], np.r_[ft, np.nan]) if v <= 2 else "  -  " for v in (1.5, 1.68, 1.85, 2.1))))
