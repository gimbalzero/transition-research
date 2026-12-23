"""k-omega mixing layers beside r = 0.6 (r = 0.5 and 0.55, off the rows) through the whole frozen procedure at the rows'
limit of 1e-3 (solver_verification_plan.md).  No S is printed."""
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402
from turbmom import b1d_free as free  # noqa: E402

b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
MADE = tag()


def one(job):
    r, mult = job
    name = f"mixing_{r:g}"
    free.FLOWS[name] = ("mixing", 0, r)
    run = free.FreeRun(name, "kw", mult, lambda s: 1e-3 * abs(s))
    run.run().refine()
    finer = run.finer_grids or {}
    failed = sorted({x["grid"] for x in run.record if x["status"] == "failed"})
    return (f"r={r:g} start x{mult:<2g}: {run.status}{' (' + run.why + ')' if run.why else ''}; pair "
            f"{run.pair['grids'] if run.pair else None}; finer grids to {finer.get('grids', [None])[-1]}, labels "
            f"{finer.get('labels')}; grids with a failed solve {failed}")


if __name__ == "__main__":
    jobs = [(r, mult) for r in (0.5, 0.55) for mult in (1.0, 10.0)]
    with Pool(2) as pool:
        out = pool.map(one, jobs)
    print(f"B1D free shear, k-omega beside r = 0.6 at the rows' limit 1e-3{MADE}")
    print("\n".join(out))
