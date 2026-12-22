"""B1D 1-D solver: the grid-doubling and two-start logic (SPEC section 4) on the verification cases (none is a row).

Each case and model is solved from both starts on n = 200, 400, ... until two levels agree within 0.02 % (the plan's
refinement tolerance), then with a tenfold tighter iteration tolerance.  The status of each solve is worked out by the
scorer's own functions from the raw records (turbmom_b1d_solver_common.py).
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d  # noqa: E402
from turbmom_b1d_solver_common import both_starts, solver_tag, state_of  # noqa: E402

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]


def job(args):
    name, model, inertial = args
    np.seterr(all="ignore")
    states, _ = both_starts(CASES[name], model, inertial=inertial)
    out = []
    for (solve, q), st in states.items():
        out.append((solve, q, state_of(st), [s[0] for s in st], st[0][1], next((s[2] for s in st if s[2]), "")))
    return out


def main():
    jobs = [(n, m, False) for n in CASES for m in b1d.MODELS]
    jobs += [(n, m, True) for n in ("rotating_channel", "rotating_pipe") for m in b1d.MODELS]
    print("B1D statuses on the verification cases" + solver_tag())
    with Pool(3) as pool:
        for (name, model, inertial), res in zip(jobs, pool.imap(job, jobs, chunksize=1)):
            key = f"{name}{' (inertial side)' if inertial else ''}/{model}"
            for solve, q, status, starts, value, why in res:
                label = f"{key:38s} {solve:6s} {q:15s} {status:12s}"
                print(f"{label} {value:.5g}" if status == "turbulent" else f"{label} starts {starts} {why[:100]}",
                      flush=True)


if __name__ == "__main__":
    main()
