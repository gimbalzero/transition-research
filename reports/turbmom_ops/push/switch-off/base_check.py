"""Our undisturbed base against the truth library's large box at the same speed (plan.md, "Told beside it, no mark": U+ within 3% for y+ < 60).
python base_check.py THEIR_DIR GRIDS, e.g. $HOME/bertrand A.  THEIR_DIR holds A_profiles.npz and B_profiles.npz of claude/push-truth-library at cff7595.
Their terms: heights from y+ 30 up only; a miss must exceed the error bars and their A-to-B difference together.  Reads blocks/GRID_base.npz (5-unit averages)."""
import sys
from pathlib import Path
import numpy as np

RE, HERE = 150.0, Path(__file__).resolve().parent
YP = np.array([30, 35, 40, 45, 50, 55, 59.9]); T95 = {2: 12.7, 3: 4.30, 4: 3.18, 5: 2.78, 6: 2.57, 8: 2.36, 10: 2.26}


def half(b):
    """95% half-width of the mean over 5-unit blocks b [block, height]; blocks of 5, 10 and 20 units, the widest counts."""
    h = []
    for m in (1, 2, 4):
        k = len(b) // m
        if k > 1: q = b[:k * m].reshape(k, m, -1).mean(1); h.append(T95.get(k, 2.26 if k < 15 else 2.1) * q.std(0, ddof=1) / k ** .5)
    return np.max(h, axis=0)


def theirs(f):
    z = np.load(f); t = z["t"]; e = np.arange(t[0], t[-1] - 4.9, 5.0)
    u = np.array([z["U"][(t >= a) & (t < a + 5)].mean(0) for a in e]); u = np.array([np.interp(YP, z["y"] * RE, q) for q in u]); return u.mean(0), half(u)


def ours(g):
    z = np.load(HERE / "blocks" / f"{g}_base.npz"); yp = (1 - z["y"]) * RE; n = len(yp); u = z["B"][:, 0]; u = (u + u[:, ::-1]) / 2; s = np.argsort(yp)
    u = np.array([np.interp(YP, yp[s], q[s]) for q in u]); return u.mean(0), half(u)


d = Path(sys.argv[1]); (a, ha), (b, hb) = theirs(d / "A_profiles.npz"), theirs(d / "B_profiles.npz"); ab = 100 * (abs(a - b) + np.hypot(ha, hb)) / a
print("Their terms: A: not converged, not settled; near-wall values open (M3 fail and M4 undecided at y+ 5).  Below y+ 30: open, not compared.")
print("y+                     " + " ".join(f"{y:7.0f}" for y in YP)); print("large box U+           " + " ".join(f"{x:7.2f}" for x in a)); print("its A-to-B + bar, %    " + " ".join(f"{x:7.2f}" for x in ab))
for g in sys.argv[2]:
    u, h = ours(g); r = 100 * (u / a - 1); w = 100 * np.hypot(h, ha) / a
    print(f"ours, grid {g}, U+        " + " ".join(f"{x:7.2f}" for x in u)); print("difference, %          " + " ".join(f"{x:+7.2f}" for x in r)); print("its 95% half-width, %  " + " ".join(f"{x:7.2f}" for x in w))
    m = abs(r).max(); sure = (abs(r) > 3 + w + ab).any()
    print(f"grid {g}: largest difference {m:.2f}% (expected within 3%): " + ("as expected" if m <= 3 else "LARGER than expected" + (", beyond the error bars and their A-to-B difference" if sure else ", but not beyond the error bars and their A-to-B difference together")))
