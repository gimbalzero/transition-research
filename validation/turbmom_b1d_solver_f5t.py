"""B1D 1-D solver: checks of the transitional-roughness measures (centre-line and bulk Delta U+), SPEC section 8.

The rough-channel equations are those of the fully rough case (checked in the other turbmom_b1d_solver_* scripts);
here the two new measures are checked on verification cases that are not rows (solver_cases_f5t.json):
(a) laminar: Delta U+ = 0, |computed| <= 1e-4;  (c) second code, agreement within 0.1 %;  and the two-start status.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d  # noqa: E402
from turbmom import b1d_second as second  # noqa: E402
from turbmom_b1d_solver_common import both_starts, state_of, solver_tag  # noqa: E402

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases_f5t.json").read_text())["cases"]


def main():
    np.seterr(all="ignore")
    bad = 0
    print("B1D transitional-roughness measures; laminar |dU| in units of 1e-4, second-code diff in units of 0.1 %" + solver_tag("b1d", "b1d_second"))
    for name, case in CASES.items():
        run = b1d.CaseRun(case, "lam", tol=1e-9)
        lam = abs(run.level(400)["dUplus"])
        passed = run.ok and lam <= 1e-4
        bad += not passed
        print(f"{name:14s} lam  |dU| {lam / 1e-4:8.3f} {'PASS' if passed else 'FAIL'}")
        for model in b1d.MODELS:
            states, _ = both_starts(case, model)
            b = second.solve(case, model)
            settled = bool(b.get("converged")) and b.get("change", 1.0) < 2e-4
            words = sorted({state_of(st) for st in states.values()})
            if words != ["turbulent"] or not settled:
                bad += 1
                print(f"{name:14s} {model:4s} {'/'.join(words)}; second code {'settled' if settled else 'not settled'} FAIL")
                continue
            du = states[("smooth", "dUplus")][0][1] - states[("rough", "dUplus")][0][1]
            diff = abs(b["dUplus"] / du - 1) / 1e-3
            bad += diff > 1
            print(f"{name:14s} {model:4s} first {du:9.4f} second {b['dUplus']:9.4f} diff {diff:6.2f} "
                  f"{'PASS' if diff <= 1 else 'FAIL'}", flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
