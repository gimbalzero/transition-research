"""Which benchmark rows did the old low-Re screens come near?  Nothing is solved and no old script is run: the friction searches are replayed on
x U_b(x) = x (U_0 + s ln(x / root)), through the root each screen printed.  s is 1/0.401, moved to 2.1 and 3.1 (the range that low_re_refit_predict.txt
shows between Re_tau 100 and 160), and to 1.0 for the edge value 1.25 in the low channels.  Re_tau is exact at the bracket ends and Re_b there is good to about 2%
in the low channels, 1% elsewhere.  Flows from the local files are named by Re_tau only; none of their numbers is printed."""
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import CLOSED, _off, faces, read_rows  # noqa: E402

ROWS = [r for r in read_rows() if r[1] != CLOSED]
SHOW = 0.04


def near(problem, nums):
    """[(distance, row number, flow)] within 4%"""
    out = []
    for i, name, sides in ROWS:
        d = [max(_off(mine[q], theirs[q]) for q in theirs) for p, mine in faces(problem, nums) for o, theirs in sides
             if o == p and all(q in mine for q in theirs)]
        if d and min(d) <= SHOW:
            out.append((min(d), i, name))
    return sorted(out)


def iwamoto(n):
    t = (ROOT / f"data/sources/kasagi/CH12__PG.WL{n}").read_text(errors="replace")
    Rt, Rm = (float(re.search(rf"{k} = 2?\*?delta\*\w+/nu = ([\d.]+)", t)[1]) for k in ("Re_tau", "Re_m"))
    return "plane", Rt, Rm / 2


def lee_moser(n):
    m = np.loadtxt(ROOT / f"data/wall_budget_dns/channel_lee_moser/LM_Channel_{n}_mean_prof.dat", comments="%")
    return "plane", m[-1, 1] / m[-1, 0], float(np.trapezoid(m[:, 2], m[:, 1]))


F = {"channel 109": iwamoto(6), "channel 150": iwamoto(7), "pipe 181": ("pipe", 181.1, 2650.), "pipe 361": ("pipe", 361.2, 5850.),
     "pipe 550": ("pipe", 550.1, 9500.), "pipe 1000": ("pipe", 999.1, 18850.), "channel 1000.5": lee_moser(1000), "channel 5186": lee_moser(5200)}
# version 1's own bulk velocity where no data stand behind the solve (estimates: Lee & Moser and El Khoury carried by the log law)
F["channel 1000 (L4)"] = "plane", 1000., 1000. * F["channel 1000.5"][2] / F["channel 1000.5"][1]
F["channel 10000"] = "plane", 1e4, 1e4 * (F["channel 5186"][2] / F["channel 5186"][1] + np.log(1e4 / F["channel 5186"][1]) / .401)
F["pipe 10000"] = "pipe", 1e4, 1e4 * (18850 / 999.1 + np.log(1e4 / 999.1) / .401)
F["channel Re_f 2450"] = "plane", 155., 2450.
F["channel 100"] = "plane", 100., 1372.47 * (1.087**.5)**1.22        # from version 1's printed half Re_b at 100 and its printed error

SIX = {k: [0.] for k in ("channel 109", "channel 150", "pipe 181", "pipe 361", "pipe 550", "pipe 1000")}


def table(file, pattern, take):
    out = {}
    for s in (HERE / file).read_text().splitlines():
        if (m := re.match(pattern, s)):
            out.setdefault(m[1].strip(), []).extend(float(m[i]) for i in take)
    return out


v3 = table("low_re_driver_damping_output.txt", r"((?:channel|pipe) \d+)\s+(?:version 1|driver)\s+([-+][\d.]+)", [2])
v4 = table("low_re_refit_check.txt", r"((?:channel|pipe) \d+)\s+([-+][\d.]+)\s+([-+][\d.]+) \|\s+([-+][\d.]+)\s+([-+][\d.]+)", [2, 3, 4, 5])
SEARCH = [  # script, flow, printed friction changes in % (the root is the start value times sqrt(1 + e/100)), bracket
    ("low_re_channel", "channel 109", [8.29], (.8, 1.2)), ("low_re_channel", "channel 150", [2.95], (.8, 1.2)),
    ("S-DAMP-1", "channel 109", [8.29, -1.15], (.7, 1.4)), ("S-DAMP-1", "channel 150", [2.95, -4.46], (.7, 1.4)),
    ("S-DAMP-1", "pipe 181", [4.64, -3.45], (.7, 1.4)),
    ("S-DAMP-1", "channel 1000 (L4)", [0., -.729], (.7, 1.4)), ("S-DAMP-1", "channel 10000", [0., -.051], (.7, 1.4)),
    *[("S-DAMP-3", k, v3[k], (.7, 1.4)) for k in SIX],
    ("S-DAMP-3", "channel 1000 (L4)", [0., -.570], (.7, 1.4)), ("S-DAMP-3", "channel 10000", [0., -.044], (.7, 1.4)),
    ("S-DAMP-4", "channel 1000.5", [-.51, -.52], (.7, 1.4)), ("S-DAMP-4", "channel 5186", [-.31, .06], (.7, 1.4)),
    ("S-DAMP-4", "channel Re_f 2450", [100 * ((r / 155)**2 - 1) for r in (161.42, 157.80, 159.55, 154.91)], (.7, 1.4)),
    *[("S-DAMP-4", k, v4[k], (.7, 1.4)) for k in SIX],
    ("S-DAMP-4", "channel 10000", [.396], (.7, 1.4)), ("S-DAMP-4", "pipe 10000", [.393], (.7, 1.4)),
    ("S-DAMP-4", "channel 100", [8.70, -1.26, 3.60, -12.20], (.7, 1.4)),
]
assert all(len(v) == n for v, n in [(v3[k], 2) for k in SIX] + [(v4[k], 4) for k in SIX])

print("A. Solves at a fixed Reynolds number (rows within 4%; Re_b is the simulation's, or version 1's estimate where there are no data)")
for name, (p, rt, h) in F.items():
    if name == "channel Re_f 2450":
        n = near(p, dict(Re_b=h))
    else:
        n = near(p, dict(Re_tau=rt, Re_b=h) if p == "plane" else dict(Re_b=2 * h))
    print(f"   {name:20s} " + (", ".join(f"{f} row {i} {100 * d:.1f}%" for d, i, f in n) or "none"))
for a, R in ((.5, 4900.), (.1, 4900.), (.1, 6124.)):
    n = near("annulus", dict(alpha=a, R_b=R))
    print(f"   annulus {a} R_b {R:.0f}   " + (", ".join(f"{f} row {i} {100 * d:.1f}%" for d, i, f in n) or "none"))

print("\nB. Points of the friction searches (smallest and largest distance over the forms and slopes; the root is at the flow of A)")
for script, name, errs, (lo, hi) in SEARCH:
    p, rt, h = F[name]
    seen = {}
    for j, e in enumerate(errs):
        root = rt * (1 + e / 100)**.5
        slopes = [2.1, 1 / .401, 3.1] + ([1.0] if j == 3 and p == "plane" else [])
        for s in slopes:
            pts = []

            def f(x):
                pts.append(x)
                return x * (h / root + s * np.log(x / root)) - h
            brentq(f, lo * rt, hi * rt)
            # brentq evaluates both ends again after bracket_root has: the same points
            for k, x in enumerate(pts):
                b = h + f(x)
                pts.pop()
                where = "low end" if k == 0 else "high end" if k == 1 else "at the root" if abs(x / root - 1) < .002 else "between"
                for d, i, fl in near(p, dict(Re_tau=x, Re_b=b) if p == "plane" else dict(Re_b=2 * b)):
                    a = seen.setdefault((i, fl, where), {}).setdefault((j, s), [])
                    a.append(d)
    total = sum(len([2.1, 1, 3.1]) + (1 if j == 3 and p == "plane" else 0) for j in range(len(errs)))
    print(f"{script} {name}: " + ("nothing within 4%" if not seen else ""))
    for (i, fl, where), v in sorted(seen.items()):
        best = [min(a) for a in v.values()]
        print(f"   {where:11s} {fl} row {i}: {100 * min(best):.1f} to {100 * max(best):.1f}%, in {len(best)} of {total} replays")
