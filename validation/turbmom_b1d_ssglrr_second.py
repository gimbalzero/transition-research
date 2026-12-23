"""SSG/LRR-omega, independent second 1-D code: the six off-row verification cases of solver_cases.json.

No row of the benchmark is solved and no target is read.  Run from the repository root:
    python validation/turbmom_b1d_ssglrr_second.py > validation/turbmom_b1d_ssglrr_second.log
"""
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_ssglrr_second as code  # noqa: E402

FLOWS = ("channel", "pipe", "couette", "rotating_channel", "rotating_pipe", "curved_channel")
LEVELS = (20, 40, 80, 160)      # elements per wall-to-centre half, order 4
LIMIT = 2e-4


def show(values):
    return "  ".join(f"{k}={v:.7g}" for k, v in values.items())


def one(case, nel, order, x0=None, src=None, factor=None, b=5.0):
    prob = code.Problem(case, code.Mesh(case, nel, order, b=b))
    if factor is None:
        x0, dt0 = code.transfer(src, x0, prob), 1.0
    else:
        x0, dt0 = code.start_state(prob, factor), 0.05
    x, ok, it, ch = code.solve(prob, x0, dt0=dt0)
    return prob, x, ok


def report(label, prob, x, ok):
    res, alt = code.outputs(prob, x)
    d = code.diagnostics(prob, x)
    print(f"  {label:34s} converged={ok}  {show(res)}")
    print(f"    wall derivative instead of reaction: {show(alt)}")
    print(f"    max k/(omega nu)={d['nut_over_nu']:.2f}  realisability: min normal/k={d['min_normal_over_k']:.4f} "
          f"min eigenvalue/k={d['min_eigen_over_k']:.4f} max (R_ij^2-R_ii R_jj)/k^2={d['max_schwarz_excess_over_k2']:.2e} "
          f"violating points={d['violations']}/{d['points']}")
    return res


def main():
    cases = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]
    good = True
    print("Laminar exact solutions (momentum rows, stresses zero), relative error, pass line 1e-4")
    for flow in FLOWS:
        got, exact = code.laminar(flow, cases[flow])
        err = {k: abs(got[k] / exact[k] - 1.0) for k in got}
        ok = max(err.values()) < 1e-4
        good &= ok
        print(f"  {flow:18s} " + "  ".join(f"{k}: {v:.1e}" for k, v in err.items()) + f"  pass={ok}")
    final = {}
    for flow in FLOWS:
        case = code.make_case(flow, cases[flow])
        print(f"\n{flow}  {json.dumps(cases[flow])}")
        starts = []
        for factor in (1.0, 10.0, 0.1):
            prob, x, ok = one(case, LEVELS[0], 4, factor=factor)
            res = report(f"start x{factor:g}, {LEVELS[0]} el. p=4", prob, x, ok)
            starts.append((factor, prob, x, ok, res))
        _, prob, x, ok, res = starts[0]
        for factor, _, _, ok_f, res_f in starts[1:]:
            diff = max(abs(res_f[k] / res[k] - 1.0) for k in res)
            print(f"  start x{factor:g} against start x1: converged={ok_f}, largest relative difference {diff:.1e}")
            good &= ok_f and diff < LIMIT
        history = [res]
        for nel in LEVELS[1:]:
            prob, x, ok = one(case, nel, 4, x0=x, src=prob)
            history.append(report(f"continued, {nel} el. p=4", prob, x, ok))
            good &= ok
            step = max(abs(history[-1][k] / history[-2][k] - 1.0) for k in res)
            print(f"    largest relative change from the previous level: {step:.1e}")
        good &= step < LIMIT
        final[flow] = history[-1]
        # independent refinement: other order and other wall clustering, from the SPEC starts
        for factor in (1.0, 10.0):
            p2, x2, ok2 = one(case, 60, 6, factor=factor, b=6.0)
            res2 = report(f"start x{factor:g}, 60 el. p=6, b=6", p2, x2, ok2)
            diff = max(abs(res2[k] / history[-1][k] - 1.0) for k in res)
            print(f"    largest relative difference from {LEVELS[-1]} el. p=4: {diff:.1e}")
            good &= ok2 and diff < LIMIT
    print("\nConverged values")
    for flow, res in final.items():
        print(f"  {flow:18s} {show(res)}")
    print(f"\nall checks passed: {good}")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
