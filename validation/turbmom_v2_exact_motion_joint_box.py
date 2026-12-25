"""Exploration, screen-grade, paper only: form 1c in the box of test 2b, all 21 cases (test 4b).  Marks, pushed first: reports/turbmom_ops/pieces/exact_motion/page.md.
Form 1b's shares are read from its log.  Every finished case is saved (temporary directory) and not computed again; --fresh starts over."""
import json
import os
import re
import sys
import tempfile
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
import turbmom_v2_exact_motion_box as X  # noqa: E402
from turbmom.v2_joint import joint_map  # noqa: E402

FIRST = np.minimum(np.arange(X.N), X.V.P.MIRROR)
FLIP = FIRST != np.arange(X.N)
DONE = Path(tempfile.gettempdir()) / "turbmom_progress"


def paired(R, S):
    M, c, _ = joint_map(R, S, X.FLOOR / X.N)
    M = M[:, FIRST]
    M[:, FLIP] = M[:, FLIP].conj()
    return M, c


def run(job):
    warnings.simplefilter("ignore")
    f = DONE / ("joint_box_" + "_".join(map(str, job)).replace(" ", "-") + ".json")
    if not f.exists():
        X.hold = paired
        try:
            out = X.run(job)
        except np.linalg.LinAlgError:
            out = -np.inf, np.nan, [np.nan], 0
        f.with_suffix(".new").write_text(json.dumps([float(out[0]), float(out[1]), [float(x) for x in out[2]]]))
        os.replace(f.with_suffix(".new"), f)
    return json.loads(f.read_text())


if __name__ == "__main__":
    DONE.mkdir(exist_ok=True)
    if "--fresh" in sys.argv:
        for f in DONE.glob("joint_box_*.json"):
            f.unlink()
    order = sorted(X.CASES, key=lambda c: -c[3])
    jobs = [(*c[:3], 0.05, c[3], True) for c in order] + [(*c[:3], 0.1, c[3], True) for c in order] + [(*c[:3], 0.05, c[3], False) for c in order]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    old = [float(re.search(r"largest window\s+\S+\s+(\S+)%", line).group(1)) for line in (ROOT / "validation/turbmom_v2_exact_motion_least2.log").read_text().splitlines() if "largest window" in line]
    low, energy, bare = [], [], 0
    print("lowest eigenvalue over the mean energy per wave; share = largest window of 5; two numbers: steps 0.1 and 0.05")
    for c, was in zip(X.CASES, old):
        a, b = (out[(*c[:3], ds, c[3], True)] for ds in X.STEPS)
        n = out[(*c[:3], 0.05, c[3], False)][0]
        print("%-14s %3g/%-2g to %d: without the rule %8.1e   form 1c %8.1e %8.1e   share %5.1f%% %5.1f%% (form 1b %5.1f%%)   energy error %.0e %.0e" % (*c, n, a[0], b[0], max(a[2]), max(b[2]), was, a[1], b[1]))
        low.append(b[0]); energy += [a[1], b[1]]; bare += n < -1e-2
    print("(M1) lowest eigenvalue above -1e-9 at step 0.05 in all cases:", "holds" if min(low) > -1e-9 else "FAILS")
    print("(M2) exchange makes no energy, 1e-12:", "holds" if max(energy) < 1e-12 else "FAILS")
    print("(M3) at least three cases fail without the rule:", "holds" if bare >= 3 else "FAILS")
