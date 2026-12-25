"""Exploration, screen-grade, paper only: the two box cases where form 1c dips below zero at step 0.05, again at half the step, to 5 time units.
Reading fixed first: reports/turbmom_ops/pieces/exact_motion/page.md (result of test 4b).  Finished cases are saved."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_exact_motion_joint_box import DONE, run  # noqa: E402

CASES = [("nearly largest", 1, 3), ("one-component", 3, 10)]
if __name__ == "__main__":
    DONE.mkdir(exist_ok=True)
    jobs = [(*c, ds, 5, True) for ds in (0.025, 0.05) for c in CASES]
    with ProcessPoolExecutor(2) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    for c in CASES:
        a, b = (out[(*c, ds, 5, True)] for ds in (0.05, 0.025))
        print("%-14s %d/%-2d to 5, steps 0.05 and 0.025: lowest %8.1e %8.1e   share %.1f%% %.1f%%   -> %s"
              % (*c, a[0], b[0], a[2][0], b[2][0], "an error of the step" if b[0] > -1e-9 or b[0] > a[0] / 3 else "not the step"))
