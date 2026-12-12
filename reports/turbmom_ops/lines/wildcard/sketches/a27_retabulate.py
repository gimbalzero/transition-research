"""Audition 27b (frozen at db38adc): re-tabulate every existing per-flow reading of facts 17-23 at the three windows with
station and point counts, data class, and R-rel (finite at all three windows and max/min <= 1.3). No new data."""
import numpy as np
import scipy, sys
print(f'python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}')
import a24_common as C
import a27_common as R
rows = []
W = C.wall_cases()
CLS = {"hill 5600": "DNS", "hill 10595": "DNS", "hump WRLES": "LES", "step DNS": "DNS", "curved step": "LES",
       "Coleman A": "DNS", "Coleman B": "DNS", "Coleman C": "DNS"}
for case, sts in W.items():
    r = R.read([(s["y"], s["U"], s["uv"], s["nu"]) for s in sts])
    rows.append((case, CLS.get(case, "DNS"), r))
F = C.free_shear()
for name, fl in F.items():
    cls = "DNS" if name.startswith("RM94") else ("measured" if name.startswith("Mehta") else ("fit (measured)" if "HCG" in name else "digitised"))
    r = R.read([(fl["stations"][i]["y"], fl["stations"][i]["U"], fl["stations"][i]["uv"], fl["stations"][i]["nu"]) for i in fl["primary"]], kind=fl["kind"])
    rows.append((name, cls, r))
import importlib.util
src = open("a26_walljet.py").read(); src = src[: src.index("PRIMARY = ")]
J = {}; exec(compile(src, "a26_walljet.py", "exec"), J)
wj = [(y, U, uv, J["NU"]) for xb, y, U, uv in J["ST"] if xb in {"40", "70", "100", "150", "200"}]
rows.append(("wall jet outer", "measured", R.read(wj, kind="jet")))
print(f"{'flow':26} {'class':14} {'w0.05':>6} {'w0.1':>6} {'w0.2':>6}  {'max/min':>7}  R-rel   stations(w0.1) points(w0.1)")
res = {}
for name, cls, r in rows:
    p, f = R.rrel(r); res[name] = (cls, r[0.1][0], p)
    print(f"{name:26} {cls:14} " + " ".join(f"{r[w][0]:6.2f}" for w in R.WINDOWS) + f"  {f:7.2f}  {'PASS' if p else 'fail'}   {r[0.1][2]:3d}  {r[0.1][1]:5d}")
xi = [k for k in res if k.startswith("Xiao")]
print(f"\nXiao: {sum(res[k][2] for k in xi)} of {len(xi)} pass R-rel; passing window-0.1 range "
      + (f"{min(res[k][1] for k in xi if res[k][2]):.2f}-{max(res[k][1] for k in xi if res[k][2]):.2f}" if any(res[k][2] for k in xi) else "none"))
