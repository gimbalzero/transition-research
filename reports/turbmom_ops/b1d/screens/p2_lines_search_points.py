"""Which Reynolds numbers did the friction search of p2_lines.py touch?  Nothing is solved: the root search is replayed on x U_b(x) as a power law through
the friction each model printed (f_omega_output.txt, p2_lines_output.txt).  Its slope, 1 + 1/(0.401 U_b+), is estimated and also moved by +-0.04.
Re_b of a search point is then good to about 1%; Re_tau is exact at the bracket ends."""
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "tools"))
from b1d_row_guard import CLOSED, _off, faces, read_rows  # noqa: E402

ROWS = [r for r in read_rows() if r[1] != CLOSED]
FLOWS = {"channel 1000": ("plane", 1000.5, 19999.), "channel 5200": ("plane", 5185.9, 125000.), "pipe 360": ("pipe", 361.2, 5850.), "pipe 550": ("pipe", 550.1, 9500.),
         "pipe 1000": ("pipe", 999., 18850.), "channel 109": ("plane", 109.4, None), "channel 150": ("plane", 150.5, None), "pipe 180": ("pipe", 181.1, 2650.)}


def half(name):
    """U_b h/nu of the simulation: Lee & Moser's from their profile, Iwamoto's from the local file, never printed"""
    if name in ("channel 1000", "channel 5200"):
        m = np.loadtxt(HERE.parents[3] / f"data/wall_budget_dns/channel_lee_moser/LM_Channel_{name.split()[1]}_mean_prof.dat", comments="%")
        return float(np.trapezoid(m[:, 2], m[:, 1]))
    if FLOWS[name][2]:
        return FLOWS[name][2]
    t = (HERE.parents[3] / f"data/sources/kasagi/CH12__PG.WL{6 if name.endswith('109') else 7}").read_text(errors="replace")
    return float(re.search(r"Re_m = 2?\*?delta\*\w+/nu = ([\d.]+)", t)[1]) / 2


def printed(file, names):
    out = {}
    for s in (HERE / file).read_text().splitlines():
        m = re.match(r"friction (channel|pipe) (\d+)\s+(.*)", s)
        if m:
            out[f"{m[1]} {m[2]}"] = [float(v) for v in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", m[3])]
    return {(n, f): v[i] for f, v in out.items() for i, n in names}


runs = {**printed("f_omega_output.txt", list(enumerate(("SSG/LRR-omega", "S-A", "k-omega", "SST", "k-epsilon", "version 1")))),
        **printed("p2_lines_output.txt", [(1, "P2 fitted"), (3, "P2 published")])}
near = {}
total = 0
for (model, flow), fr in runs.items():
    problem, rt, _ = FLOWS[flow]
    h = half(flow)
    root = rt * np.sqrt(1 + fr / 100)
    for shift in (-.04, 0., .04):
        e = 1 + rt / (.401 * h) + shift
        pts = []

        def f(x):
            pts.append(x)
            return h * (x / root)**e - h
        brentq(f, .85 * rt, 1.18 * rt, xtol=1e-4 * rt)
        total += len(pts) if shift == 0 else 0
        for k, x in enumerate(pts):
            nums = dict(Re_tau=x, Re_b=(2 if problem == "pipe" else 1) * h * (x / root)**e)
            for i, name, sides in ROWS:
                d = min((max(_off(mine[q], theirs[q]) for q in theirs) for p, mine in faces(problem, nums) for o, theirs in sides if o == p and all(q in mine for q in theirs)), default=9)
                key = (flow, name, i)
                kind = "low end" if k == 0 else "high end" if k == 1 else "inner"
                if d <= .03:
                    a = near.setdefault(key, {}).setdefault((model, kind), [9, 0, x])
                    if d < a[0]:
                        a[0], a[2] = d, x
print(f"{len(runs)} searches (8 models or constant sets, 8 flows), about {total} evaluations per grid; two grids and more\nwithin 3% of a row (2% is the guard's limit); smallest distance over the three slopes\n")
for (flow, name, i), v in sorted(near.items(), key=lambda t: (t[0][0], t[0][2])):
    print(f"{flow}: {name} row {i}")
    for kind in ("low end", "high end", "inner"):
        w = {m: a for (m, q), a in v.items() if q == kind}
        if w:
            print(f"   {kind:8s} Re_tau {min(a[2] for a in w.values()):.1f} to {max(a[2] for a in w.values()):.1f}: " + ", ".join(f"{m} {100*a[0]:.1f}%" for m, a in w.items()))
clear = [f for f in FLOWS if not any(k[0] == f for k in near)]
print("\nno point within 3% of a row: " + ", ".join(clear))
