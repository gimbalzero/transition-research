"""POST HOC, descriptive only (not part of any frozen test): verified saddle omega_0i+ and UNDETERMINED temporal maxima
by flow class, from task_a_results.json. SCREEN-GRADE. Usage: python -I posthoc_groups.py"""
import json, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import profiles as P
d = json.load(open(H / "task_a_results.json")); F = P.load(); m = d["meta"]
grp = lambda f: "control" if f not in F else ("xiao" if f.startswith("X ") else F[f]["kind"])
G = {}
for k, mm in m.items():
    r = d["r120"].get(k) or d["r80"][k]; g = grp(mm["flow"]); G.setdefault(g, {"sad": [], "und": [], "tb": 0})
    if r["kind"] == "saddle": G[g]["sad"].append(float(r["w0p"]))
    elif r["kind"].startswith("saddle not"): G[g]["und"].append(float(r["witp"]))
    else: G[g]["tb"] += 1
print("class | n saddle: max / median omega_0i+ | n UNDETERMINED: median / max temporal omega_i+ | n temporal bound")
for g, v in G.items():
    s, u = np.array(v["sad"]), np.array(v["und"])
    print(f"{g:8s} | {len(s):3d}: {s.max() if len(s) else np.nan:+.3f} / {np.median(s) if len(s) else np.nan:+.3f} | {len(u):3d}: {np.median(u) if len(u) else np.nan:.3f} / {u.max() if len(u) else np.nan:.3f} | {v['tb']}")
