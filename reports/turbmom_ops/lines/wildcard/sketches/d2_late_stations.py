"""Diagnostic d2 (declared in STATE.md before this run): per-station statistic (a24 Part 2 rule, window 0.1) of the hills at
x/L_bubble >= 0.6, against the step DNS (1.06 at x/L_R about 0.64 and 0.96). Krank: separation 0.2, reattachment taken from
the Krank README values 5.2 (Re 5600) and 4.6 (Re 10595) if given there, see output; Xiao: columns k at x_sep + k L/20."""
import numpy as np
import a24_common as C
src = open("a24_h6_wallblock.py").read(); src = src[: src.index("F = C.free_shear()")]
M = {}; exec(compile(src, "a24_h6_wallblock.py", "exec"), M)
A = C.A; ref = M["reference"](0.1); W = C.wall_cases()
def stat(st):
    c = A.sep_set(st["y"], st["U"], st["uv"], st["nu"], 0.1); rF, rP = M["ratios"](c, ref)
    return float(np.median(rF)) if len(rF) >= 5 else (rP[0] if rP else np.nan)
K = C._imp("periodic_hill_krank2018", "read_krank")
late, early = [], []
for re_ in (5600, 10595):
    w = K.wall(re_, "bottom"); x, cf = w["x_H"], w["cf"]; neg = np.where(cf < 0)[0]
    xs, xr = x[neg[0]], x[neg[-1]]
    print(f"Krank {re_}: separation {xs:.2f}, reattachment {xr:.2f} (last cf < 0 on the bottom wall)")
    for st in W[f"hill {re_}"]:
        f = (st["x"] - xs) / (xr - xs); s = stat(st); print(f"   x/H {st['x']:.2f}  x/L {f:.2f}  statistic {s:.2f}")
        (late if f >= 0.6 else early).append(s)
for case, sts in W.items():
    if not case.startswith("Xiao"): continue
    for k, st in enumerate(sts, start=1):
        s = stat(st); (late if k / 20 >= 0.6 else early).append(s)
late = np.array(late); early = np.array(early); late = late[np.isfinite(late)]; early = early[np.isfinite(early)]
print(f"hills x/L >= 0.6: n {len(late)}, median {np.median(late):.2f}, IQR {np.percentile(late, 25):.2f}-{np.percentile(late, 75):.2f}")
print(f"hills x/L <  0.6: n {len(early)}, median {np.median(early):.2f}")
m = np.median(late)
print("d2 reading: " + ("step NOT anomalous (late hill median <= 1.25)" if m <= 1.25 else ("step ANOMALOUS (late hill median >= 1.4)" if m >= 1.4 else "between 1.25 and 1.4: undecided")))
