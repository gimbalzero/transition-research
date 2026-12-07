"""Reference-free check of the cone N-factors: growth between two points of Schuabb Fig. 4(b).

Fig. 4 N-factors are referenced near the leading edge (N ~ 0 at x ~ 0.03-0.07 m, with
excursions below zero), not at the local branch I, so peak values depend on that
convention. The growth Delta N = N(x_down) - N(x_up) between two points on the clean part
of each curve does not. The points are the fig4b/growth records in
data/schuabb2025_hwt8_dns.json (Rn = 0.05 mm DNS, which agrees with PSE per the paper).

Model curves come from validation/schuabb_nfactor.json (parallel LST, step 1) and
validation/schuabb_pse.json (linear PSE, full model). Run those first.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "src"))
from hyptran import data  # noqa: E402

ds = data.load("schuabb2025_hwt8_dns")
lst = json.loads((HERE / "schuabb_nfactor.json").read_text())["results"]
pse = json.loads((HERE / "schuabb_pse.json").read_text())["results"]


def curve(d):
    x = np.array(d["x"], float)
    N = np.array([np.nan if v is None else v for v in d["N"]], float)
    ok = np.isfinite(N)
    return x[ok], N[ok]


pts = {}
for r in data.select(ds, "wall_pressure_n_factor", nose_radius_mm=0.05):
    if r["id"].startswith("fig4b/growth/"):
        pts.setdefault(r["conditions"]["f_kHz"], {})[r["id"].rsplit("/", 1)[1]] = r

print("f(kHz)  x_up   x_down   dN Fig.4b   dN LST   dN PSE    LST-ref  PSE-ref")
rows = []
for f in sorted(pts):
    up, dn = pts[f]["upstream"], pts[f]["downstream"]
    xu, xd = up["conditions"]["x_m"], dn["conditions"]["x_m"]
    ref = dn["value"] - up["value"]
    err = np.hypot(up["readoff_uncertainty"], dn["readoff_uncertainty"])
    out = []
    for src in (lst[str(f)], pse[str(f)]["full"]):
        x, N = curve(src)
        out.append(np.interp(xd, x, N) - np.interp(xu, x, N))
    rows.append((f, ref, *out))
    print(f"{f:5d}  {xu:.3f}   {xd:.3f}    {ref:5.2f}+-{err:.2f}  {out[0]:5.2f}    {out[1]:5.2f}    "
          f"{out[0] - ref:+.2f}    {out[1] - ref:+.2f}")
rows = np.array(rows)
for name, k in (("LST", 2), ("PSE", 3)):
    rel = (rows[:, k] - rows[:, 1]) / rows[:, 1]
    print(f"{name}: mean relative error in dN {100 * rel.mean():+.1f}%, max |error| "
          f"{np.max(abs(rows[:, k] - rows[:, 1])):.2f}")
