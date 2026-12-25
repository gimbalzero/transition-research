"""Exploration, screen-grade, paper only: second, longer test of turbmom_v2_nothing_to_give.py; marks pushed before the results in reports/turbmom_ops/ideas/v2_nothing_to_give.md"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_nothing_to_give import run  # noqa: E402

CASES = [("round", 1, 3), ("one-component", 1, 3), ("nearly largest", 0, 0), ("nearly largest", 1, 3), ("round", 2, 2), ("round", 2, 0), ("round", 3, 3)]

if __name__ == "__main__":
    jobs = [(*c, ds, 20, on) for ds in (0.1, 0.2) for c in CASES for on in (True, False)]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    ok, bare = [True] * 3, 0.0
    for c in CASES:
        a, b, x, y = (out[(*c, ds, 20, on)] for on in (True, False) for ds in (0.2, 0.1))
        bare = min(bare, y[0])
        print("%-14s %d/%d: without the rule %8.1e %8.1e   with it %8.1e %8.1e   share removed %5.1f%% %5.1f%%  (largest at one moment %5.1f%%)"
              % (*c, x[0], y[0], a[0], b[0], 100 * a[2], 100 * b[2], 100 * b[3]))
        ok[0] &= min(a[0], b[0]) > -1e-9 and max(a[1], b[1]) < 1e-12
        ok[1] &= max(a[2], b[2]) < 0.01 or abs(a[2] - b[2]) < 0.2 * max(a[2], b[2])
        ok[2] &= max(a[2], b[2]) < 0.1
    for n, o, t in zip((1, 3, 4, 5), (*ok, bare < -1e-3), ("never negative, energy kept", "share settles with the step", "share removed below 10% in every case", "something to do without the rule")):
        print("(%d) %s:" % (n, t), "holds" if o else "FAILS")
