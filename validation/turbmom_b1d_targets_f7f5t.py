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


print("1. similarity forms: constant eddy viscosity solutions put into the equations of rows_f7_f5t.md section 2")
cum = b.cum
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

print("2. SPEC section 5 rule c: every route from a source's own numbers, per row (jets: averaged over "
      f"{b.ROUTE_WINDOW[0]} <= eta <= {b.ROUTE_WINDOW[1]})")
d = b.build()
for row in d["rows"]:
    for r_ in row.get("routes", []):
        print(f"   {row['row_id']}: {r_['route']}: S = {r_['S']:.4f}, {100 * r_['from_centre']:.1f}% from the centre "
              f"{row['value_centre']:.4f}")
print("2b. readings of unlabelled files: printed, not routes")
for row in d["rows"]:
    for r_ in row.get("not_routes", []):
        print(f"   {row['row_id']}: {r_['reading']}: S = {r_['S']:.4f}, {100 * r_['from_centre']:.1f}% from the centre")

print("3. the peak-stress method on a forced wake (not admitted, so not a route of any row)")
m = np.genfromtxt(D / "plane_wake_moser1998/fig4_mean_deficit.csv", delimiter=",", names=True, dtype=None, encoding=None)
k = m["case"] == "weakly_forced"
print(f"   Moser et al. weakly forced: {0.054 / np.max(m['y_over_yhalf'][k] * m['deficit_over_Us'][k]):.4f} [0.105]")

print("5. transitional roughness")
for x in sorted(b.f5_candidates()[0], key=lambda x: x["ks_plus"]):
    if x["surface"] == "g24":
        print(f"   {x['id']}: recomputed {x['value']:.3f}; {x['note']}")

print("6. rows")
for row in d["rows"]:
    w = "-" if row["w"] is None else f"{100 * row['w']:.2f}%" if row["family"] == "F7" else f"{row['w']:.4f}"
    print(f"   {row['row_id']}: centre {row['value_centre']:.6g} w {w} scored {row['scored']}")
    if row["family"] == "F5":
        q = row["case_inputs"]
        print(f"      inputs: Re_tau {q['Re_tau']:.6g}  k_s/delta {q['k_s_over_delta']:.6g}  k_s+ {q['k_s_plus']:.6g}")
