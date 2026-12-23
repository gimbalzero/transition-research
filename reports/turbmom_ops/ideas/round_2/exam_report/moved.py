"""Step 6: the author's number times 1.5 and 1/1.5, the channel constant set again, the lines again (examiner's code).  usage: moved.py card"""
import sys

import numpy as np
from scipy.optimize import brentq

from common import LIMIT, LINE, ROOT, flows, laws, my_at_bulk, starter, states

card = int(sys.argv[1])
F = flows()
_, R, Ub5, Reb5 = F["c5186"]
MOVE = {1: ("thr", 1.0, "floor threshold / A"), 2: ("c1", 11.25, "linear load coefficient"), 3: ("power", 1.278, "power on the tension"),
        4: ("L", 25.0, "width L"), 5: ("hi", 40.0, "band upper end"), 6: ("hold", 40.0, "holding height"), 7: ("T", 100.0, "patch life T"),
        8: ("k", 1.0, "holding number / R1")}
key, value, what = MOVE[card]
lm = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")

for factor in (1.5, 1 / 1.5):
    mv = {key: value * factor}
    const = None
    if card != 3:
        c0 = laws.HANDED[card]
        f = lambda c: starter.solve("channel", R, laws.law(card, "channel", c, **mv), asked=Reb5)[3] / Ub5 - 1
        prev, fprev, const = None, None, None
        for c in [c0] + [c0 * m for m in (0.9, 1.1, 0.8, 1.25, 0.65, 1.5, 0.5, 2.0)]:
            v = f(c)
            done = [(c, v)] if prev is None else prev + [(c, v)]
            prev = done
            s = sorted(done)
            hit = [(a, b) for (a, fa), (b, fb) in zip(s, s[1:]) if fa * fb <= 0]
            if hit:
                const = brentq(f, *hit[0], xtol=1e-6)
                break
        if const is None:
            print(f"MOVED card {card} {what} x{factor:.3f}: no constant gives zero error; values tried", [(round(a, 3), round(100 * b, 3)) for a, b in sorted(prev)])
            continue
    head = f"MOVED card {card} {what} x{factor:.3f} const {'none' if const is None else round(const, 4)}"
    for name, limit in LIMIT.items():
        kind, Re, Ub, Reb = F[name]
        try:
            r = my_at_bulk(kind, Reb, Re, limit, laws.law(card, kind, const, **mv))
            if r["state"] == "inside":
                out = f"{100 * r['err']:+.3f}% {states(r['err'], limit)}"
            elif r["state"] in ("above", "below"):
                out = f"dead beyond {'-' if r['state'] == 'above' else '+'}{100 * limit + 0.3:.1f}%"
            else:
                out = r["state"]
        except Exception as e:
            out = f"not run ({type(e).__name__})"
        print(f"{head} {LINE[name]} {name}: {out}", flush=True)
    yc, Sc, _, _ = starter.solve("channel", R, laws.law(card, "channel", const, **mv))
    for n, h in (("0670", 252.2550), ("1000", 359.3794)):
        d = np.loadtxt(ROOT / f"data/bl_dns/vel_{n}_dns.prof", comments="%")
        y, tau, Sd = d[:, 1], d[:, 12] - d[:, 6], d[:, 12]
        yz = np.linspace(10, 40, 31)
        fine = np.unique(np.r_[y, np.linspace(0, y[-1], 6000)])
        Sm = np.asarray(laws.law(card, "plate", const, **mv)(fine, np.interp(fine, y, tau), h))
        miss = np.mean(np.log(np.interp(yz, fine, Sm) / np.interp(yz, yc, Sc))) - np.mean(np.log(np.interp(yz, y, Sd) / np.interp(yz, lm[:, 1], lm[:, 3])))
        state = "dead" if abs(miss) > 0.051 else "held" if abs(miss) < 0.017 else "undecided"
        print(f"{head} W4 plate {h:.0f}: {miss:+.4f} {state}", flush=True)
