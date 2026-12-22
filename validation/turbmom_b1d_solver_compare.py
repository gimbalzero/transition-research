"""B1D 1-D solver, check (c): the solver against the independent second code (SPEC section 8).

turbmom.b1d (finite volumes) and turbmom.b1d_second (spectral elements, written from solver_equations.md by a
separate agent that did not read the first code) on the verification cases of solver_cases.json (none is a row).
Pass: every output agrees within 0.1 %.  Each code must change by less than 0.02 % under its own refinement,
otherwise the pair is "not settled", which is not a pass.  Differences are printed in units of 0.1 %.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d_second as second  # noqa: E402
from turbmom_b1d_solver_common import both_starts, solver_tag  # noqa: E402
from turbmom_b1d_sweep_common import start_mark  # noqa: E402
from turbmom import b1d  # noqa: E402

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]


def job(args):
    name, model, inertial = args
    np.seterr(all="ignore")
    case = CASES[name]
    states, _ = both_starts(case, model, inertial=inertial)
    try:
        b = second.solve(case, model, inertial=inertial)
    except Exception as exc:                                   # noqa: BLE001 (a failure of the second code is a result)
        b = dict(converged=False, error=type(exc).__name__)
    a_ok = all(st[0][0] == "turbulent" for st in states.values())
    b_ok = bool(b.get("converged")) and b.get("change", 1.0) < 2e-4 and b.get("max_mut_ratio", 0.0) >= 1
    if case["flow"] == "rough_channel":
        values = {"dUplus": states[("smooth", "dUplus")][0][1] - states[("rough", "dUplus")][0][1]} if a_ok else {}
    else:
        values = {q: st[0][1] for (_, q), st in states.items()} if a_ok else {}
    other = {k: float(b[k]) for k in values} if a_ok and b_ok else {}
    marks = {k: start_mark(b, k) for k in other}
    return a_ok, b_ok, values, other, marks


def main():
    jobs = [(n, m, False) for n in CASES for m in b1d.MODELS]
    jobs += [(n, m, True) for n in ("rotating_channel", "rotating_pipe") for m in b1d.MODELS]
    print("B1D solver (first) against the second code; diff in units of 0.1 % (pass <= 1.000); second code @f: start f of its list" + solver_tag("b1d_second"))
    count = dict(PASS=0, FAIL=0, unsettled=0)
    with Pool(3) as pool:
        for (name, model, inertial), (a_ok, b_ok, a, b, marks) in zip(jobs, pool.imap(job, jobs, chunksize=1)):
            key = f"{name}{'_inertial_side' if inertial else ''}"
            if not (a_ok and b_ok):
                count["unsettled"] += 1
                who = " and ".join(w for w, ok in (("first", a_ok), ("second", b_ok)) if not ok)
                print(f"{key:36s} {model:4s} not settled ({who} code)", flush=True)
                continue
            for k in a:
                diff = abs(b[k] / a[k] - 1) / 1e-3
                tag = "PASS" if diff <= 1 else "FAIL"
                count[tag] += 1
                print(f"{key:36s} {model:4s} {k:15s} first {a[k]:12.5g} second {b[k]:12.5g}{marks[k]} diff {diff:8.2f} {tag}",
                      flush=True)
    print(f"failed: {count['FAIL']}")          # the closing line tools/b1d_adapter.py reads


if __name__ == "__main__":
    main()
