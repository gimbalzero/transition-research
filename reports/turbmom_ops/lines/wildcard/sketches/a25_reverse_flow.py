"""Sketch a25 (screen-grade; declared in STATE.md at 18ea20f before this run): does the reverse-flow fraction r_b = -U_min/U_max
separate the Coleman bubbles from the curved step at matched wall proximity (d_wall/delta_omega in [0.5, 0.8])?
Statistic per station as in a24 Part 2 (window 0.1)."""
import numpy as np
from scipy.stats import spearmanr
import a24_common as C
import importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location("a24", "a24_h6_wallblock.py")
src = open("a24_h6_wallblock.py").read(); src = src[: src.index("F = C.free_shear()")]
M = {}; exec(compile(src, "a24_h6_wallblock.py", "exec"), M)
A = C.A; ref = M["reference"](0.1); W = C.wall_cases(); rows = []
for case, sts in W.items():
    for st in sts:
        c = A.sep_set(st["y"], st["U"], st["uv"], st["nu"], 0.1); rF, rP = M["ratios"](c, ref)
        s_ = float(np.median(rF)) if len(rF) >= 5 else (rP[0] if rP else np.nan)
        if not np.isfinite(s_): continue
        d, dw, ypk = C.d_wall(st)
        if not (0.5 <= d / dw <= 0.8): continue
        rb = -np.min(st["U"]) / np.max(st["U"]); lam = (np.max(st["U"]) - np.min(st["U"])) / (np.max(st["U"]) + np.min(st["U"]))
        rows.append((case.split(" ")[0] if case.startswith("Xiao") else case, rb, lam, s_))
grp = {}
for g, rb, lam, s_ in rows: grp.setdefault("Coleman" if g.startswith("Coleman") else g, []).append((rb, lam, s_))
for g, v in grp.items():
    v = np.array(v); q = lambda a: f"{np.percentile(a, 25):+.3f}..{np.percentile(a, 75):+.3f}"
    print(f"{g:14} n {len(v):3d}  r_b IQR {q(v[:, 0])}  lambda IQR {q(v[:, 1])}  statistic median {np.median(v[:, 2]):.2f}")
co = np.array(grp["Coleman"]); cs = np.array(grp["curved step"])
ov = not (np.percentile(co[:, 0], 75) < np.percentile(cs[:, 0], 25) or np.percentile(cs[:, 0], 75) < np.percentile(co[:, 0], 25))
print(f"r_b IQR overlap Coleman vs curved step: {ov} -> {'KILLED' if ov else 'survives the screen'}")
allv = np.array([(rb, s_) for _, rb, _, s_ in rows]); print(f"reported: Spearman rho(r_b, statistic) over all {len(allv)} matched stations {spearmanr(allv[:, 0], allv[:, 1]).correlation:+.2f}")
xi = np.array(grp.get("Xiao", [])); print(f"reported: within Xiao matched stations rho(r_b, statistic) {spearmanr(xi[:, 0], xi[:, 2]).correlation:+.2f} (n {len(xi)})")
