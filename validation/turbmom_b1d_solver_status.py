"""B1D 1-D solver: the grid-doubling and two-start logic (SPEC section 4) on the verification cases (none is a row).

Each case and model is solved from both starts on n = 200, 400, ... until two levels agree within 0.02 % (the plan's
refinement tolerance), then with a tenfold tighter iteration tolerance.  Prints the status of each pair; the values
are what check (c) compares with the second code.  Also writes them to turbmom_b1d_solver_status.cache.json.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d  # noqa: E402

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]


def limit(name, value):
    return 2e-4 * abs(value)


def job(args):
    name, model, inertial = args
    np.seterr(all="ignore")
    r = b1d.two_starts(CASES[name], model, limit, inertial=inertial)
    return dict(status=r["status"], values={k: float(v) for k, v in (r["values"] or {}).items()},
                starts=[dict(status=s["status"], n=s["n"], why=s["why"],
                             values={k: float(v) for k, v in (s["values"] or {}).items()}) for s in r["starts"]])


def main():
    jobs = [(n, m, False) for n in CASES for m in b1d.MODELS]
    jobs += [(n, m, True) for n in ("rotating_channel", "rotating_pipe") for m in b1d.MODELS]
    out = {}
    pool = Pool(3)
    for (name, model, inertial), r in zip(jobs, pool.imap(job, jobs, chunksize=1)):
        key = f"{name}{' (inertial side)' if inertial else ''}/{model}"
        out[key] = r
        why = "; ".join(sorted({s["why"] for s in r["starts"] if s["why"]}))
        # n of an unsettled solve depends on the processor; it is not printed
        print(f"{key:38s} {r['status']:12s} " + " ".join(f"{k}={v:.5g}" for k, v in r["values"].items())
              if r["status"] == "turbulent" else f"{key:38s} {r['status']:12s} {why}", flush=True)
    Path(__file__).with_suffix(".cache.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
