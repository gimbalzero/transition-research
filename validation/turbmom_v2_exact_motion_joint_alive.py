"""Exploration, screen-grade, averages only: form 1c in the alive test, the same two cases and marks as form 1b (test 4c), with a record of what the cap takes and from whom,
and a half step over S t = 20 to 24.  Marks, pushed first: reports/turbmom_ops/pieces/exact_motion/page.md.  Progress is saved by default; --case 0 or 1 does one case only."""
import os
import shutil
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
import turbmom_v2_exact_motion_alive as A  # noqa: E402
from turbmom.v2_alive import Box, net, step  # noqa: E402
from turbmom.v2_capped import progress_file, run  # noqa: E402
from turbmom.v2_joint import Watched  # noqa: E402

NAMES = ("large streaks", "small streaks", "large others", "small others")
where = lambda c: progress_file(form="Watched", K=2.5, dt=0.05, memory=10, every=True, **c)


def go(*_, form=None, **case):
    """stops once at S t = 20 to put that state aside; the run without exchange keeps its own form"""
    if form is not None:
        return run(None, form=form, **case)
    f, half = where(case), where(case) + ".at20.npz"
    if not os.path.exists(half):
        run(f, form=Watched(200, twin=True), stop=10, **case)
        shutil.copy(f, half)
    return run(f, form=Watched(200, twin=True), **case)


def stretch(case, dt):
    """S t = 20 to 24 from the state put aside, at another step: stored ages by straight lines between the old ones"""
    k, tri, m = net(2.5)
    b = Box(k, tri, case["nu"], 1.0)
    b.every = True
    f = Watched(int(round(10 / dt)), twin=True)
    f.begin(b, dt)
    with np.load(where(case) + ".at20.npz") as z:
        R, old = z["R"], {x: z[x] for x in ("T", "S", "free")}
    zero = dict(T=b.source(b.coef(k), R), S=R)
    zero["free"] = zero["T"]
    pos = np.arange(1, f.J + 1) * dt / 0.05
    i = np.minimum(np.floor(pos + 1e-9).astype(int), 200)
    w = np.where(abs(pos - i) < 1e-9, 0, pos - i)
    for x, y in old.items():
        y = np.concatenate([zero[x][None], y, y[-1:]])
        u = w.reshape((-1,) + (1,) * (y.ndim - 1))
        setattr(f, x, (1 - u) * y[i] + u * y[np.minimum(i + 1, 201)])
    f.first, rows = False, []
    for cyc in range(2):
        for n in range(int(round(2 / dt))):
            rows.append((np.einsum("waa->", R).real / 2, -R[:, 0, 1].sum().real))
            R, _ = step(b, f, R, n * dt, dt)
        R = np.where(m["wave"][:, None, None] >= 0, R[m["wave"]], 0)
        f.remap(m)
    return np.r_[np.mean(rows, 0), np.mean(f.share)]


def who(case):
    with np.load(where(case)) as z:
        w = z["watch"][-400:].mean(0)
    e, cap, free, took = w
    out = lambda x: x.sum(0)[0]
    print("  averages S t 20 to 40; order uu vv ww")
    print("  energy shares %.2f %.2f %.2f" % tuple(e.sum(0) / e.sum()))
    print("  exchange with the cap      %7.3f %7.3f %7.3f" % tuple(cap.sum(0)))
    print("  exchange never capped      %7.3f %7.3f %7.3f" % tuple(free.sum(0)))
    print("  the cap takes from uu, vv, ww: %.0f%% %.0f%% %.0f%%" % tuple(100 * took.sum(0) / took.sum()))
    for n, x, y, z1, z2 in zip(NAMES, e, took, cap, free):
        print("    %-14s %3.0f%% of the energy, %3.0f%% of what the cap takes; into uu %7.3f capped, %7.3f never capped" % (n, 100 * x.sum() / e.sum(), 100 * y.sum() / took.sum(), z1[0], z2[0]))
    print("  D1 out of uu: the cap changes it by %.0f%%" % (100 * (out(cap) / out(free) - 1)))
    print("  D2 more than half of what it takes is uu: %s;  D3 streaks lose more than their part of the energy: %s"
          % (took.sum(0)[0] > took.sum() / 2, took[:2].sum() / took.sum() > e[:2].sum() / e.sum()))


A.run = go
if __name__ == "__main__":
    pick = [A.CASES[int(sys.argv[sys.argv.index("--case") + 1])]] if "--case" in sys.argv else A.CASES
    for c in pick:
        A.show(c)
        who(c)
        a, h = stretch(c, 0.05), stretch(c, 0.025)
        print("  half step over S t 20 to 24: energy %.4f %.4f, -uv %.4f %.4f, share %.3f %.3f; largest change %.1f%%" % (a[0], h[0], a[1], h[1], a[2], h[2], 100 * abs(h / a - 1).max()), flush=True)
