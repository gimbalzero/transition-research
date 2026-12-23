"""SST-VRC on the spanwise-rotating channel OFF the rows: does the second code converge where the first does not?

The first code converges on no grid to 3200 intervals at Ro 1.0 and 2.2 (turbmom_b1d_rc_residual.log).  Here
`b1d_second.solve` as it stands (its own list of starts and meshes of 20 to 160 elements), with the factor added from the
tensor formula as in turbmom_b1d_rc_compare.py.  Control on the same cases: SST without the correction.
"Converges", fixed before the run and as in the comparison: the code reports converged and its last refinement changes
the outputs by less than 2e-4.  It says nothing about whether a solution exists.  Of a solve that does not converge
nothing else is printed: its numbers are no result and differ between processor classes."""
import os
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_rc_compare import Base, Second
from turbmom_b1d_rc_common import CASES, assert_not_a_row
from turbmom_b1d_solver_common import solver_tag
from turbmom import b1d_second as second

MINE = dict(ro_1_0=CASES["rotating_channel"], ro_2_2=dict(CASES["rotating_channel"], Ro=2.2))
for _c in MINE.values():
    assert_not_a_row(_c)

Plain = type("Plain", (Second,), dict(point=Base.point))       # two walls, no frame in production, no factor


def job(args):
    name, corrected = args
    np.seterr(all="ignore")
    second.Problem = Second if corrected else Plain
    screen, null = os.dup(1), os.open(os.devnull, os.O_WRONLY)      # BLAS complains on stdout when a solve runs away
    os.dup2(null, 1)
    try:
        r = second.solve(MINE[name], "sst")
    except Exception as exc:                                   # noqa: BLE001 (a failure of the second code is a result)
        return f"does NOT converge (raised {type(exc).__name__})"
    finally:
        os.dup2(screen, 1)
        os.close(screen)
        os.close(null)
    if not (r["converged"] and r["change"] < 2e-4):
        return "does NOT converge"
    return (f"{'converges':17s} flag {r['converged']} change {r['change']:8.1e} "
            f"elements {r['elements']} mu_t/mu {r['max_mut_ratio']:.3g} "
            + " ".join(f"{k} {r[k]:.6g}" for k in ("Retau_unstable", "Retau_stable"))
            + (f" other settled states {len(r['other_states'])}" if r.get("other_states") else ""))


if __name__ == "__main__":
    jobs = [(n, c) for c in (False, True) for n in MINE]
    print("second code, SST with and without the correction, rotating channel off the rows"
          + solver_tag("b1d_rc", "b1d_second"))
    for n, c in MINE.items():
        print(n, c)
    with Pool(2) as pool:
        for (name, corrected), line in zip(jobs, pool.imap(job, jobs, chunksize=1)):
            print(f"{name} {'SST-VRC' if corrected else 'SST    '} {line}", flush=True)
