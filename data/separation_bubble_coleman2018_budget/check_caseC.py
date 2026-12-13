"""Loader check for data/separation_bubble_coleman2018_budget (no model is tested).
Run: python -I data/separation_bubble_coleman2018_budget/check_caseC.py"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from read_caseC import load, NU

d = load(); x = d["x"][:, 0]; y = d["y"][0]
assert np.ptp(d["x"], axis=1).max() == 0 and np.ptp(d["y"], axis=0).max() == 0
print("shape", d["x"].shape, "x %.4f..%.4f, dx %.5f..%.5f; y 0..%.4f, first point %.2e, dy at y=0.1: %.4f"
      % (x[0], x[-1], np.diff(x).min(), np.diff(x).max(), y[-1], y[1], np.interp(0.1, y[1:], np.diff(y))))
tw = d["U"][:, 1] / y[1]; neg = np.where(tw < 0)[0]
print("wall-reversed (U at first point < 0): x %.3f..%.3f, %d columns" % (x[neg].min(), x[neg].max(), neg.size))
rev = d["U"] < 0; h = np.where(rev, y[None, :], 0).max(1)
print("max height of U < 0: %.4f at x = %.3f" % (h.max(), x[h.argmax()]))
# against the committed columns of data/separation_bubble_coleman2018 (Case C)
c = np.loadtxt(HERE.parent / "separation_bubble_coleman2018" / "columns_caseC.csv", delimiter=",", skiprows=1)
worst = 0.0
for xt in np.unique(c[:, 1]):
    j = np.where(np.isclose(x, xt))[0]
    if j.size == 0:
        continue
    cc = c[np.isclose(c[:, 1], xt)]
    for col, key, sgn in ((3, "U", 1), (9, "uu", 1), (12, "uv", -1)):
        worst = max(worst, np.abs(cc[:, col] - sgn * d[key][j[0]]).max())
print("committed columns_caseC.csv x that fall on this subset: compared U, uu, -uv: max abs diff %.2e" % worst)
# eps against the vorticity variance
m = (y[None, :] > 0.0) & (d["eps"] > 1e-6)
r = d["eps"][m] / (NU * d["omega2"][m])
print("eps / (nu <omega'omega'>): median %.5f, 1-99%% %.4f..%.4f" % (np.median(r), *np.percentile(r, [1, 99])))
k2 = 0.5 * (d["uu"] + d["vv"] + d["ww"])
print("k vs half trace of stresses: max |diff| / max k = %.2e" % (np.abs(d["k"] - k2).max() / d["k"].max()))
# the budget columns sum to Dk/Dt by construction at source; check Dk/Dt independently from U, V and k
def ddx(f): return np.gradient(f, x, axis=0)
def ddy(f): return np.gradient(f, y, axis=1)
adv = d["U"] * ddx(d["k"]) + d["V"] * ddy(d["k"])
sl = (slice(2, -2), slice(2, -2)); s = np.sqrt((d["DkDt"][sl] ** 2).mean())
print("source Dk/Dt - sum(P_k, -eps, T_k, D_k, Pi_k): rms %.1e (definitional)" %
      np.sqrt(((d["DkDt"] - (d["P_k"] - d["eps"] + d["T_k"] + d["D_k"] + d["Pi_k"])) ** 2).mean()))
e = (adv - d["DkDt"])[sl]
print("independent closure: U.grad k (FD on the subset) - source Dk/Dt (= sum of the source terms): rms / rms(Dk/Dt) %.3f, rms / rms(eps) %.3f"
      % (np.sqrt((e ** 2).mean()) / s, np.sqrt((e ** 2).mean() / (d["eps"][sl] ** 2).mean())))
# production from stresses and FD gradients (2-D mean flow)
Ux, Uy, Vx, Vy = ddx(d["U"]), ddy(d["U"]), ddx(d["V"]), ddy(d["V"])
P = -(d["uu"] * Ux + d["uv"] * (Uy + Vx) + d["vv"] * Vy)
print("P_k from FD on the subset vs source P_k: rms err / rms value %.3f" % (np.sqrt(((P - d["P_k"])[sl] ** 2).mean() / (d["P_k"][sl] ** 2).mean())))
print("continuity rms(dU/dx + dV/dy)/rms(dU/dy): %.2e" % (np.sqrt(((Ux + Vy)[sl] ** 2).mean() / (Uy[sl] ** 2).mean())))
print("vorticity: Omega_z vs FD dV/dx - dU/dy: rms err / rms %.3f" % (np.sqrt(((Vx - Uy - d["Omega_z"])[sl] ** 2).mean() / (d["Omega_z"][sl] ** 2).mean())))
mm = (y[None, :] > 0.02) & (d["k"] > 1e-4)
ret = d["k"][mm] ** 2 / (NU * d["eps"][mm])
print("Re_t = k^2/(nu eps), y > 0.02: median %.0f, 5-95%% %.0f..%.0f; min eps %.2e" % (np.median(ret), *np.percentile(ret, [5, 95]), d["eps"].min()))
