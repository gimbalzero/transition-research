"""Were other solutions of the old code falsely converged?  Every wall verification case (none is a row) solved again by
the code at OLD (the commit the judge ruled "not testable"), both starts, on 200 to 3200 intervals, and each accepted
grid's state measured with the scaled residual of the present code (b1d_ke.KEProblem.scaled_residual, limit
RES_LIMIT).  The old sources are read from git, so this needs the history."""
import json
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OLD = "f2cdfdf1"
GRIDS = (200, 400, 800, 1600, 3200)
LIMIT = 900                                                       # seconds per case and start


def old_solve(name, mult, out):
    """run in a process whose turbmom is the old one."""
    import signal
    import warnings

    from turbmom import b1d_ke  # noqa: F401
    from turbmom import b1d
    warnings.simplefilter("ignore")
    np.seterr(all="ignore")
    cases = {}
    for f in ("solver_cases.json", "solver_cases_ke.json"):
        cases.update(json.loads((ROOT / "reports/turbmom_ops/b1d" / f).read_text())["cases"])

    def stop(*_):
        raise TimeoutError

    signal.signal(signal.SIGALRM, stop)
    signal.alarm(LIMIT)
    sol = None
    try:
        for n in GRIDS:
            sol = b1d.solve(b1d.setup(cases[name]), "ke", n, mult, 1e-7, guess=sol)
            if sol.converged:
                np.savez(f"{out}/{name}_{mult:g}_{n}.npz", G=sol.g.get("G", np.nan), P=sol.g.get("P", np.nan), **sol.F)
    except TimeoutError:
        pass


def job(args):
    name, mult, out, old = args
    env = dict(os.environ, PYTHONPATH=old, OMP_NUM_THREADS="1")
    subprocess.run([sys.executable, __file__, "--old", name, str(mult), out], env=env, check=False,
                   stderr=subprocess.DEVNULL)
    return name


def main():
    sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
    from turbmom_b1d_ke_common import CASES, WALL, not_a_row, tag
    from turbmom import b1d_ke
    from turbmom import b1d
    np.seterr(all="ignore")
    with tempfile.TemporaryDirectory() as tmp:
        old = Path(tmp) / "old"
        (old / "turbmom").mkdir(parents=True)
        for f in ("__init__.py", "b1d.py", "b1d_ke.py"):
            text = subprocess.run(["git", "show", f"{OLD}:src/turbmom/{f}"], cwd=ROOT, capture_output=True, check=True)
            (old / "turbmom" / f).write_bytes(text.stdout)
        out = str(Path(tmp) / "states")
        os.makedirs(out)
        for name in WALL:
            not_a_row(CASES[name])
        with Pool(4) as pool:
            pool.map(job, [(name, mult, out, str(old)) for name in WALL for mult in (1.0, 10.0)], chunksize=1)
        print(f"Old solutions ({OLD}) under the present residual, limit {b1d_ke.RES_LIMIT:g}" + tag())
        print(f"{'case':24s} {'states':>6s} {'over limit':>10s}  largest scaled residual (grid, start)")
        for name in WALL:
            found = []
            for f in sorted(Path(out).glob(f"{name}_*.npz")):
                mult, n = f.stem[len(name) + 1:].split("_") if f.stem.rsplit("_", 2)[0] == name else (None, None)
                if mult is None:
                    continue
                stored = np.load(f)
                P = b1d.Problem(b1d.setup(CASES[name]), "ke", int(n))
                F = {v: stored[v] for v in P.names}
                g = {k: float(stored[k]) for k in P.gnames}
                found.append((P.scaled_residual(F, g), int(n), float(mult)))
            if not found:
                print(f"{name:24s} {0:6d}          -  no converged state within {LIMIT} s")
                continue
            worst = max(found)
            over = sum(r > b1d_ke.RES_LIMIT for r, _, _ in found)
            print(f"{name:24s} {len(found):6d} {over:10d}  {worst[0]:.1e} ({worst[1]}, x{worst[2]:g})")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--old"]:
        old_solve(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    else:
        main()
