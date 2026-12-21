"""B1D 1-D solver: effect of the sink-flow omega floor (b1d.SINK_OMEGA_FLOOR, a numerical choice added after the first
run of the checks).  Verification case 'sink' (not a row), k-omega and SST, both starts, the full procedure of SPEC
section 4 (ambient sequence, grid doubling, doubled domain).  Prints the status and the relative difference of each
output from the value with the floor used by the solver (1e-7), in units of 1e-4.  "0" is no floor.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d  # noqa: E402

CASE = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]["sink"]
FLOORS = (1e-7, 0.0, 1e-9, 1e-8, 1e-6, 1e-5, 1e-3)


def limit(name, value):
    return 2e-4 * abs(value)


def job(args):
    floor, model = args
    np.seterr(all="ignore")
    b1d.SINK_OMEGA_FLOOR = floor
    try:
        r = b1d.two_starts(CASE, model, limit)
    except Exception as exc:                     # noqa: BLE001 (a solver failure is the result here)
        return "failed: " + type(exc).__name__, {}
    values = {k: float(v) for k, v in (r["values"] or {}).items()}
    return r["status"], values if r["status"] == "turbulent" else {}


def main():
    jobs = [(f, m) for m in ("kw", "sst") for f in FLOORS]
    with Pool(4) as pool:
        res = dict(zip(jobs, pool.map(job, jobs, chunksize=1)))
    print("sink flow: omega floor, status, difference from the floor 1e-7 in units of 1e-4")
    for floor, model in jobs:
        status, values = res[(floor, model)]
        ref = res[(1e-7, model)][1]
        diff = " ".join(f"{k} {abs(v / ref[k] - 1) / 1e-4:8.2f}" for k, v in values.items() if ref)
        print(f"{model:4s} floor {floor:7.0e} {status:12s} {diff}")


if __name__ == "__main__":
    main()
