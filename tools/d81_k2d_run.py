"""Driver of the D81 K2d run (reports/turbmom_derivations.md, D81 §10.6): Couette time-step refinement.

Three new jobs, run with the K2c job code unchanged (tools/d81_k2c_run.py, class Job: same grids, seeds, window,
extension, controller, bad-job tests, checkpoints), written to data/d81_k2d/ and checkpointed in
validation/turbmom_d81_k2d.ckpt/:
    couette_D81_R2_a_q   R2, seed a, dt0/4
    couette_D81_R2_b_h   R2, seed b, dt0/2
    couette_D81_R2_b_q   R2, seed b, dt0/4
With the K2c jobs couette_D81_R2_a (dt0), _a_h (dt0/2) and _b (dt0) they give three time steps per seed.
Backend: set by the environment (TURBMOM_FLOW3D_BACKEND=cpp, one thread per job), as in K2c run note 3.

    tools/run_resumable.sh validation/turbmom_d81_k2d.ckpt/run validation/turbmom_d81_k2d.ckpt/run.log \
        'validation/turbmom_d81_k2d.ckpt/*.npz' -- .venv/bin/python tools/d81_k2d_run.py
"""
import json
import os
import sys
import traceback
from multiprocessing import get_context
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import d81_k2c_run as K  # noqa: E402

CKDIR = ROOT / "validation" / "turbmom_d81_k2d.ckpt"
OUTDIR = ROOT / "data" / "d81_k2d"


def jobs():
    """(name, geo, model, grid, seed, dt factor), longest first."""
    return [("couette_D81_R2_a_q", "couette", "D81", "R2", "a", 0.25),
            ("couette_D81_R2_b_q", "couette", "D81", "R2", "b", 0.25),
            ("couette_D81_R2_b_h", "couette", "D81", "R2", "b", 0.5)]


def run_job(spec):
    name = spec[0]
    if (OUTDIR / f"{name}.npz").exists():
        with np.load(OUTDIR / f"{name}.npz") as d:
            return json.loads(str(d["result"]))
    J = K.Job(spec, ckdir=CKDIR, outdir=OUTDIR)
    try:
        r = J.run(resume=os.environ.get("RESUME") == "1")
    except Exception as e:                                           # any exception makes the job bad (§10.3)
        r = dict(name=name, bad=f"{type(e).__name__}: {e}", trace=traceback.format_exc()[-800:])
        OUTDIR.mkdir(parents=True, exist_ok=True)
        np.savez(OUTDIR / f"{name}.npz", result=np.array(json.dumps(r, default=float)))
    print(f"{name}: finished: {json.dumps({k: r.get(k) for k in ('x', 'se', 'av', 'steady', 'bad', 'steps', 'wall_s')}, default=float)}",
          flush=True)
    return r


def main():
    np.seterr(over="ignore", invalid="ignore")
    with get_context("fork").Pool(int(os.environ.get("NWORK", "3")), maxtasksperchild=1) as pool:
        for _ in pool.imap_unordered(run_job, jobs(), chunksize=1):
            pass
    print("all jobs finished", flush=True)


if __name__ == "__main__":
    main()
