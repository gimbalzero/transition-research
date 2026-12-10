"""Parent screen on Result 83's table (POST HOC, not a committed test): normalise every planar free-shear flow by
the velocity excursion U_ex between the free stream and the plane of symmetry (jets, wakes: the centreline
excess/deficit) or antisymmetry (mixing layers: half the velocity difference), instead of by the full dU.
Reads validation/turbmom_r83_shapefree.json (Result 83, dU = 1 per shear layer)."""
import json
from pathlib import Path
A = json.load(open(Path(__file__).with_name("turbmom_r83_shapefree.json")))["partA"]
rows = []
for name, v in A.items():
    if name.startswith("round") or "repo" in name:
        continue
    f = 0.5 if " ML " in name else 1.0                       # U_ex / dU
    rows.append((name, v["uv_max"] / f**2, v["k_max"] / f**2, v["M2"] / f))
print("flow | uv_max/U_ex^2 | k_max/U_ex^2 | M2 = uv_max/(U_ex sqrt(k_max))")
for r in rows:
    print(f"{r[0]:32s} | {r[1]:.4f} | {r[2]:.4f} | {r[3]:.4f}")
def spread(sel, j):
    x = [r[j] for r in rows if sel(r[0])]
    return max(x) / min(x), min(x), max(x)
sets = {"temporal, unforced (2 jets, MRE unforced wake, R&M TBL and FTBL)":
            lambda n: n in ("temporal jet vRH2014", "temporal jet Cimarelli2021", "plane wake MRE unforced",
                            "temporal ML R&M TBL", "temporal ML R&M FTBL"),
        "all temporal incl. forced": lambda n: n.startswith("temporal") or "MRE" in n,
        "all planar except Mehta r0.8, r0.9 (not self-similar per Mehta)": lambda n: "r0.8" not in n and "r0.9" not in n}
for label, sel in sets.items():
    for j, q in ((1, "uv_max/U_ex^2"), (2, "k_max/U_ex^2"), (3, "M2")):
        s, lo, hi = spread(sel, j)
        print(f"{label}: {q} spread {s:.2f} ({lo:.4f}-{hi:.4f})")
