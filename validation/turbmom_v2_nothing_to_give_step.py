"""Exploration, screen-grade, paper only: third time step for the cases of turbmom_v2_nothing_to_give_long.py whose removed share hadn't settled.  Page: reports/turbmom_ops/ideas/v2_nothing_to_give.md"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_nothing_to_give import run  # noqa: E402

CASES = [("round", 1, 3), ("one-component", 1, 3), ("nearly largest", 1, 3), ("round", 3, 3)]

if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        out = list(ex.map(run, [(*c, 0.05, 20, True) for c in CASES]))
    for c, a in zip(CASES, out):
        print("%-14s %d/%d, step 0.05: lowest %8.1e   share removed %5.1f%%  (largest at one moment %5.1f%%)" % (*c, a[0], 100 * a[2], 100 * a[3]))
