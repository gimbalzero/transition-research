"""Side checks after grid B's reading; none replaces a word of read_switch_AB.log.  python side_checks.py OUTDIR
1. Grid B's r: one block has U' < 0 at two heights, its logarithm isn't defined, and the program printed 0.00 from a 'not a number'.  Is 0 right?
2. The same block meets the floor 1e-4 of the redraws: do words change without the floor on blocks, or without the two heights?
3. Intervals with r = 0.2 and 0.4 put in by hand: how much do the words hang on r?"""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import t as student
import read_switch as s

out = Path(sys.argv[1]); need = ["base"] + [f"{c}_{e}" for c in s.MARKED for e in ("0.7", "1.3")]; floor = s.widen


def nofloor(q, r):
    n = len(q); m = q.mean(0); return m + (q - m) * np.sqrt((1 + r) / (1 - r)) * student.ppf(.975, n - 1) / 1.96


def words(sh, r):
    a = s.analyse(sh, s.CLASSES, r); return a, [s.word(a["lo"][i], a["hi"][i]) for i in range(7)]


for g in "AB":
    sh = {n: s.load(out / g / f"{n}.npz")["sh"] for n in need}; L = list(sh.values()); ok = np.all([(q > 0).all(0) for q in L], 0); a = b = 0.0
    for q in L: d = q / q.mean(0) - 1; a += (d[1:] * d[:-1]).sum(); b += (d * d).sum()
    r = s.correlation([q[:, ok] for q in L]); print(f"\n== Grid {g} ==\nheights with U' > 0 in every block: {ok.sum()} of 25; blocks with U' <= 0: " + (", ".join(f"{n} block {i} at y+ {s.YP[j]:.0f}" for n, q in sh.items() for i, j in zip(*np.where(q <= 0))) or "none"))
    print(f"r: those heights only {r:.3f}; runs without such a block only {s.correlation([q for q in L if (q > 0).all()]):.3f}; U'/mean in place of ln U' {max(0, a / b + 1 / min(map(len, L))):.3f}")
    runs = [("as read", sh, r, floor), ("no floor on blocks", sh, r, nofloor), ("heights with U' > 0 only", {k: q[:, ok] for k, q in sh.items()}, r, floor), ("r = 0.2", sh, .2, floor), ("r = 0.4", sh, .4, floor)]
    for t, q, x, w in runs:
        s.widen = w
        with np.errstate(invalid="ignore"): a, W = words(q, x)
        print(f"  {t:26s}" + "; ".join(f"{c} {v} Q[{a['lo'][i, 1]:.2f},{a['hi'][i, 1]:.2f}]" for i, (c, v) in enumerate(zip(s.CLASSES, W))))
    s.widen = floor
