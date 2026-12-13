"""Loader check for data/gaussian_bump_uzun_malik_dns (no model is tested).
Run: python -I data/gaussian_bump_uzun_malik_dns/check_bump.py"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_bump import load, wall, RE_L

d = load(); x = d["x"][:, 0]; y = d["y"]; yw = y[:, 0]; h = y - yw[:, None]
assert np.ptp(d["x"], axis=1).max() == 0
print("shape", d["x"].shape, "x/L %.4f..%.4f, dx %.5f..%.5f L" % (x[0], x[-1], np.diff(x).min(), np.diff(x).max()))
print("first point off the wall %.2e..%.2e L; top of subset above the wall %.3f..%.3f L" % (h[:, 1].min(), h[:, 1].max(), h[:, -1].min(), h[:, -1].max()))
xc, cf = wall("Cf"); n = cf < 0
print("source Cf < 0: x/L %.4f..%.4f" % (xc[n].min(), xc[n].max()))
inb = (x >= xc[n].min()) & (x <= xc[n].max()); print("subset columns inside: %d" % inb.sum())
rev = d["U"] < 0; hh = np.where(rev, h, 0).max(1)
print("max height of U < 0: %.4f L at x/L = %.3f" % (hh.max(), x[hh.argmax()]))
k = 0.5 * (d["uu"] + d["vv"] + d["ww"])
print("k at the top of the subset / max k: %.2e (subset top is above the turbulent layer)" % (k[:, -1].max() / k.max()))
# wall shear from the subset against the source Cf (incompressible-like M; rho_w taken from the field)
cf_s = 2.0 / RE_L * d["rho"][:, 0] * d["U"][:, 1] / h[:, 1]
# U is along x, the wall is inclined; use the wall-parallel component for the check
dydx = np.gradient(yw, x); t = np.stack([np.ones_like(dydx), dydx]) / np.sqrt(1 + dydx ** 2)
us = d["U"][:, 1] * t[0] + d["V"][:, 1] * t[1]
dn = h[:, 1] * t[0]  # normal distance of the first point above the wall
cf_s = 2.0 / RE_L * us / dn  # mu_w/mu_inf ~ 1 at this Mach number (assumption)
ref = np.interp(x, xc, cf); m = np.abs(ref) > 1e-4
print("Cf from the first point of the subset vs source Cf: median ratio %.3f (assumes mu_w = mu_inf)" % np.median(cf_s[m] / ref[m]))
# mass conservation from finite differences on the subset (along grid line j, chain rule)
def ddy(f): return np.gradient(f, axis=1) / np.gradient(y, axis=1)
def ddx(f): return np.gradient(f, x, axis=0) - np.gradient(y, x, axis=0) * ddy(f)
ru, rv = d["rho"] * d["U"], d["rho"] * d["V"]
div = ddx(ru) + ddy(rv); sl = (slice(2, -2), slice(2, -2))
print("continuity rms(d(rho U)/dx + d(rho V)/dy) / rms(d(rho U)/dy): %.2e" % np.sqrt((div[sl] ** 2).mean() / (ddy(ru)[sl] ** 2).mean()))
print("density range %.4f..%.4f" % (d["rho"].min(), d["rho"].max()))
