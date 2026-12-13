"""Loader check for data/periodic_hill_les_temmerman_field (no model is tested).
Run: python -I data/periodic_hill_les_temmerman_field/check_hill_les.py"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from read_hill_les import load

d = load(); x, y = d["x"], d["y"]
print("shape", x.shape, "x %.4f..%.4f, y %.4f..%.4f" % (x.min(), x.max(), y.min(), y.max()))
dxl = np.diff(x, axis=1)  # along the first grid line (near wall) and mid-channel
print("streamwise spacing along j=0: %.4f..%.4f h; along j=64: %.4f..%.4f h" % (dxl[0].min(), dxl[0].max(), dxl[64].min(), dxl[64].max()))
print("i-lines vertical? max x spread along j: %.3f h (not vertical)" % np.ptp(x, axis=0).max())
dy = np.diff(y, axis=0)
print("wall-normal spacing: first cell-centre height above wall line %.4f..%.4f; at j=64 %.4f..%.4f h" % (
    (y[1] - y[0]).min(), (y[1] - y[0]).max(), dy[64].min(), dy[64].max()))
neg = d["u"][0] < 0
runs, s0 = [], None
for i in range(neg.size + 1):
    if i < neg.size and neg[i]:
        s0 = i if s0 is None else s0
    elif s0 is not None:
        runs.append((s0, i - 1)); s0 = None
a, b = max(runs, key=lambda r: r[1] - r[0])
print("first grid line U < 0, longest run: x %.3f..%.3f (%d columns, spacing %.3f..%.3f h); other reversed points: %d"
      % (x[0, a], x[0, b], b - a + 1, np.diff(x[0, a:b + 1]).min(), np.diff(x[0, a:b + 1]).max(), neg.sum() - (b - a + 1)))
rev = d["u"] < 0; hh = np.where(rev, y - y[0], 0).max(0)
print("max height of U < 0 above the first grid line: %.3f h at x = %.2f" % (hh.max(), x[0, hh.argmax()]))
k2 = 0.5 * (d["uu"] + d["vv"] + d["ww"])
print("k vs half trace: max |diff| / max k %.2e" % (np.abs(k2 - d["k"]).max() / d["k"].max()))
for c in ("k", "uu", "vv", "ww", "uv"):
    terms = ["production", "turb_transport", "pres_strain", "pres_diffusion", "visc_diffusion", "dissipation", "convection", "sgsterm"]
    s = sum(d[f"budget_{t}_{c}"] for t in terms if f"budget_{t}_{c}" in d)
    s7 = sum(d[f"budget_{t}_{c}"] for t in terms[:7])
    sc = np.sqrt((d[f"budget_production_{c}"] ** 2).mean())
    print("%s: rms(sum of 7 terms)/rms(P) %.1e; rms(sum incl. sgsterm)/rms(P) %.2f; dissipation (residual) range %.3e..%.3e"
          % (c, np.sqrt((s7 ** 2).mean()) / sc, np.sqrt((s ** 2).mean()) / sc, d[f"budget_dissipation_{c}"].min(), d[f"budget_dissipation_{c}"].max()))
# against the committed station columns (data/periodic_hill_les_temmerman_budgets) at x_target = 2: interpolated there
c = np.loadtxt(HERE.parent / "periodic_hill_les_temmerman_budgets" / "columns.csv", delimiter=",", skiprows=2)
worst = 0.0
for xt in (1.0, 2.0, 4.0, 6.0):
    sel = np.isclose(c[:, 0], xt)
    for jj, uc, uvc in zip(c[sel, 1].astype(int), c[sel, 4], c[sel, 11]):
        worst = max(worst, abs(np.interp(xt, x[jj], d["u"][jj]) - uc), abs(np.interp(xt, x[jj], d["uv"][jj]) - uvc))
print("committed periodic_hill_les_temmerman_budgets/columns.csv at x/h 1, 2, 4, 6 vs linear interpolation of this field along j-lines: max |dU|, |d uv| %.1e" % worst)
# differentiability: production of k from resolved stresses and finite differences on the curvilinear grid
xi = np.gradient(x, axis=1); xj = np.gradient(x, axis=0); yi = np.gradient(y, axis=1); yj = np.gradient(y, axis=0)
J = xi * yj - xj * yi
def grad(f):
    fi = np.gradient(f, axis=1); fj = np.gradient(f, axis=0)
    return (fi * yj - fj * yi) / J, (fj * xi - fi * xj) / J
Ux, Uy = grad(d["u"]); Vx, Vy = grad(d["v"])
P = -(d["uu"] * Ux + d["uv"] * (Uy + Vx) + d["vv"] * Vy)
Ps = d["budget_production_k"]; sl = (slice(2, -2), slice(2, -2))
print("P_k from FD (curvilinear) on this grid vs source production_k: rms err / rms %.3f" % np.sqrt(((P - Ps)[sl] ** 2).mean() / (Ps[sl] ** 2).mean()))
print("continuity rms(dU/dx + dV/dy)/rms(dU/dy): %.3f" % np.sqrt(((Ux + Vy)[sl] ** 2).mean() / (Uy[sl] ** 2).mean()))
