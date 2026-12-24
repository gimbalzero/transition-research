"""S-A-RC / SST-RC: SPEC section 4 steps 2 to 4 (grid doubling, tighter tolerance, two starts) by the frozen
`b1d.records`, on the verification cases (none is a row), at a relative limit of 1e-3.  Also the time of one record
(one case, one model, both starts).  SST-RC on the rotating channel is stopped at 800 intervals (SPEC goes to 25600):
it fails on every grid and the full sequence takes hours."""
import time
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_rc_common import CASES
from turbmom_b1d_solver_common import check_row, solver_tag, start_state
from turbmom import b1d, b1d_rc

SHORT = 800


def job(args):
    name, model = args
    np.seterr(all="ignore")
    case = CASES[name]
    names = dict(rotating_channel=["Retau_unstable", "Retau_stable"], rotating_pipe=["lambda"],
                 curved_channel=["Cf_convex", "Cf_concave"])[case["flow"]]
    lim = {q: (lambda v: 1e-3 * abs(v)) for q in names}
    short = model == "sst" and case["flow"] == "rotating_channel"
    t = time.time()
    with b1d_rc.corrected():
        runs = [b1d.records(case, model, mult, lim, nmax=SHORT if short else b1d.NMAX) for mult in (1.0, 10.0)]
    seconds = time.time() - t
    siblings = {q: check_row(case, q) for q in names}
    lines = []
    for q in names:
        for i, r in enumerate(runs):
            rec = r[q]["main"]
            state, value, reason = start_state(rec, siblings[q], siblings)
            grids = rec.get("grids") or rec.get("grid")
            lines.append(f"{name:22s} {model:4s} {q:16s} start {i + 1} {state:12s} "
                         + (f"{value:.6g}" if isinstance(value, float) else "-") + f" grids {grids}")
    return lines, seconds, short


def main():
    jobs = [(n, m) for n in CASES for m in b1d_rc.MODELS]
    print("S-A-RC / SST-RC grids and starts" + solver_tag("b1d_rc"))
    with Pool(4) as pool:
        for (name, model), (lines, seconds, short) in zip(jobs, pool.imap(job, jobs, chunksize=1)):
            print("\n".join(lines), flush=True)
            print(f"{name:22s} {model:4s} both starts, run time {seconds:.0f} s"
                  + (f" (stopped at {SHORT} intervals)" if short else ""), flush=True)


if __name__ == "__main__":
    main()
