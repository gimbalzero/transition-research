#!/usr/bin/env python3
"""B1D F7 and F5-transitional targets: second routes from the sources' own data, and checks of the similarity forms.
Data only: no turbulence model is run."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rows_f7_f5t as b  # noqa: E402

D = ROOT / "data"


def cum(y, x):
    return np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(x))])


print("1. similarity forms: constant eddy viscosity solutions put into the equations of rows_f7_f5t.md section 2")
e = np.linspace(1e-3, 3.0, 30001)
g = 0.02
for name, m, f in (("plane jet", 0, lambda a: 1 / np.cosh(a * e) ** 2), ("round jet", 1, lambda a: (1 + (a * e) ** 2) ** -2)):
    p = (m + 1) / 2
    a = np.sqrt(p / (2 * g)) if m == 0 else np.sqrt(p / (8 * g))
    u = f(a)
    F = e[0] ** (m + 1) / (m + 1) + cum(u * e ** m, e)
    res = g * np.gradient(u, e) + p * F * u / e ** m
    print(f"   {name}: max residual of g f' = -p F f / eta^m  {np.max(np.abs(res[5:-5])) / np.max(np.abs(g * np.gradient(u, e))):.1e}")
S = 0.09
u = np.exp(-S * e ** 2 / (2 * g))
print(f"   small-deficit wake: max residual of g f' = -S eta f  {np.max(np.abs(g * np.gradient(u, e) + S * e * u)[5:-5]) / np.max(S * e * u):.1e}")

print("2. jets: spreading rate implied by the source's own stresses (momentum equation), stated value in brackets")
a = b.table(D / "free_shear_agard/SHL31_planejet.dat", 3)
U, up, vp, uv = a[0], a[1], a[2], a[4]
eta = uv[:, 0]
f = np.interp(eta, U[:, 0], U[:, 2])
F = cum(f, eta)
N = np.interp(eta, up[:, 0], up[:, 2]) ** 2 - np.interp(eta, vp[:, 0], vp[:, 2]) ** 2
for label, pred in (("with u2-v2", f * F / 2 + eta * N), ("thin layer", f * F / 2)):
    k = (eta >= 0.04) & (eta <= 0.12)
    print(f"   plane jet, {label}: S = {0.1 * np.mean(uv[k, 2] / pred[k]):.4f} [0.100]")
r = np.genfromtxt(D / "round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
e_, f, uv = r["eta"], r["U_Uc"], r["uv_Uc2"]
F = cum(f * e_, e_)
for label, N in (("with u2-v2", r["uu_Uc2"] - r["vv_Uc2"]), ("thin layer", 0 * f)):
    k = (e_ >= 0.04) & (e_ <= 0.12)
    pred = f[k] * F[k] / e_[k] + e_[k] * N[k]
    print(f"   round jet, {label}: S = {0.094 * np.mean(uv[k] / pred):.4f} [0.094]")

print("3. small-deficit plane wake: S = max(-uv/us^2) / max(xi f), xi = y/y_half")
m = np.genfromtxt(D / "plane_wake_moser1998/fig4_mean_deficit.csv", delimiter=",", names=True, dtype=None, encoding=None)
for case, peak, stated in (("unforced", 0.029, 0.060), ("weakly_forced", 0.054, 0.105)):
    k = m["case"] == case
    xi, ff = m["y_over_yhalf"][k], m["deficit_over_Us"][k]
    print(f"   Moser et al. {case}: {peak / np.max(xi * ff):.4f} [{stated:.3f}]")
t = b.table(D / "plane_wake_weygandt_mehta1989/stations_turb.dat", 5)[0]
k = m["case"] == "weygandt_mehta"
o = np.argsort(m["y_over_yhalf"][k])
xi, ff = m["y_over_yhalf"][k][o], m["deficit_over_Us"][k][o]
print(f"   Weygandt and Mehta, peak uv at x/theta 722-1064: {np.mean(t[-2:, 4]) / np.max(xi * ff):.4f} [{b.wm_spreading():.4f}]")

print("4. mixing layers")
ratio, th = b.oster_w_theta()
for first in (0, 2):
    print(f"   Oster and Wygnanski: d theta/dx {b.oster_theta_slope(first):.5f} from station {first + 1} on; "
          f"theta/x of the profile {th:.5f}")
wf = b.table(D / "free_shear_r85/wygnanski_fiedler1970_shl00/c02.dat")[0]
w, th = b.width_theta(wf[:, 0], wf[:, 1])
c61 = b.table(D / "free_shear_r85/wygnanski_fiedler1970_shl00/c61.dat")[0]
slope = np.polyfit(c61[:, 0], c61[:, 1], 1)[0]
print(f"   Wygnanski and Fiedler S: profile width {0.5 * w:.4f}; c61 slope times w/theta {0.5 * slope * w / th:.4f} "
      f"(c61 taken to be theta(x): its file carries no label); Birch and Eggers sigma = 9: {0.5 * b.ERF_W / 9:.4f}")

print("5. transitional roughness")
for x in sorted(b.f5_candidates()[0], key=lambda x: x["ks_plus"]):
    if x["surface"] == "g24":
        print(f"   {x['id']}: recomputed {x['value']:.3f}; {x['note']}")

print("6. rows")
d = b.build()
for row in d["rows"]:
    w = "-" if row["w"] is None else f"{row['w']:.4f}"
    print(f"   {row['row_id']}: centre {row['value_centre']:.5g} w {w} scored {row['scored']}")
