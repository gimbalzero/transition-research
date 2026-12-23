"""Which code is right on the k-omega mixing layers where the second code gave no state (r = 0.65 and 0.85, off the
rows)?  The second code's level-0 march limit is raised from 3000 to 60000 steps here, and its path budget with it;
neither solver file is changed.  The first code is run at the same fixed level.  No S is printed: differences only."""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import splu

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_free as free  # noqa: E402
from turbmom import b1d_second_free as second  # noqa: E402

MADE = tag(second=True)
LIMIT = 60000


def one(job):
    r, level, start = job
    name = f"mixing_{r:g}"
    free.FLOWS[name] = ("mixing", 0, r)
    second.FLOWS[name] = ("mix", 0, r)
    run = free.FreeRun(name, "kw", 10.0 if start == 2 else 1.0, lambda s: 2e-4 * abs(s), level=level)
    run.run().refine()
    accepted = [x for x in run.record if x["status"] == "converged"][-1]

    orig, last = second.march, {}

    def march(pb, u, lev, budget, *args, **kw):
        if lev == 0:
            kw["maxit"] = LIMIT
        u2, state, dt = orig(pb, u, lev, budget, *args, **kw)
        last.update(pb=pb, u=u2, level=lev)
        return u2, state, dt

    second.march = march
    res = second.solve(name, "kw", ambient_level=level, start=start, max_steps=4 * LIMIT)
    second.march = orig
    pb, u = last["pb"], last["u"]
    edge = pb.edge_values(u, last["level"])
    R = pb.residual(u, edge)
    D = (-splu(pb.jacobian(u, edge).tocsc()).solve(R))[: pb.mesh.nn * pb.nv].reshape(pb.mesh.nn, pb.nv)
    step = np.max(np.abs(D[:, : pb.nt]) / (pb.fields(u)[:, : pb.nt] + np.asarray(edge)))
    lines = [f"r={r:g} level {level} start {start}",
             f"    first  {run.status}: Newton step {accepted['newton_step']:.0e}, scaled residual "
             f"{accepted['scaled_residual']:.0e}",
             f"    second {res['status']} ({res['why']}): max residual {np.max(np.abs(R)):.0e}, Newton step "
             f"{step:.0e} (its stop 1e-6)"]
    if res["status"] == "turbulent" and run.status == "turbulent":
        lines.append(f"    relative difference {abs(res['S'] / run.value - 1):.1e} (limit 1e-3)")
    return "\n".join(lines)


if __name__ == "__main__":
    jobs = [(r, level, start) for r in (0.65, 0.85) for level in (3, 4) for start in (1, 2)]
    with Pool(2) as pool:
        out = pool.map(one, jobs)
    print(f"second code with a level-0 march limit of {LIMIT}, k-omega mixing layers off the rows{MADE}")
    print("\n".join(out))
