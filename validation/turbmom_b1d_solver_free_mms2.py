"""B1D free-shear manufactured solutions, second round (solver_verification_plan.md, items 3 and 4).

A. Round jet k-omega of the first set on finer grids: information only; the limit at n = 800 stays as it is.
B. k-omega with the stress limiter on over PART of the domain: the "low" fields with w = a (2 - c).  Pass as before:
   error below 1e-3 at n = 800 and order log2(e400/e800) >= 1.8 for every unknown.
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_b1d_solver_free_mms as A  # noqa: E402
import turbmom_b1d_solver_free_mms_limiters as B  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402

AMP = dict(jet=1.5, wake=1.0, mixing=1.0)


def partial(form):
    d = B.fields(form, "low")
    c = d["k"] / sp.Float(0.05) - 2                              # the cosine shape of the set
    d["w"] = AMP[B.FORMS[form][0]] * (2 - c)
    return d


def main():
    np.seterr(all="ignore")
    print("A. round jet k-omega, smooth fields, finer grids (information; the n = 800 limit 1e-3 is unchanged)" + tag())
    ns = (800, 1600, 3200, 6400)
    res = [A.run("round_jet", "kw", n) for n in ns]
    print("   n = " + " ".join(map(str, ns)) + "  converged " + " ".join("y" if r[0] else "n" for r in res))
    for v in res[0][1]:
        e = [r[1][v] for r in res]
        print(f"   {v:3s} err " + " ".join(f"{x:.2e}" for x in e) + f"  last order {np.log2(e[-2] / e[-1]):5.2f}", flush=True)
    print("\nB. k-omega, stress limiter on over part of the domain")
    bad = 0
    for form in B.FORMS:
        ev = B.evaluator(partial(form))
        L = B.FORMS[form][3]
        probe = np.linspace(-L if B.FORMS[form][0] == "mixing" else 0.0, L, 2001)
        probe = np.where(probe == 0, 1e-9, probe)
        _, act = B.statement(form, "kw", ev, probe)
        res = [B.solve(form, "kw", "partial", n, ev) for n in B.GRIDS]
        ok = res[-2][1] and res[-1][1]
        print(f"{form}  limiter fraction of domain [" + " ".join(f"{k}:{np.mean(v):.2f}" for k, v in act.items()) + "]"
              + ("" if all(r[1] for r in res) else "  (NOT CONVERGED on some grid)"))
        for name in res[-1][0]:
            e = [r[0][name] for r in res]
            order = np.log2(e[-2] / e[-1])
            passed = all(r[1] for r in res) and ok and e[-1] < 1e-3 and order >= 1.8
            bad += not passed
            tail = f"order {order:5.2f}" if ok else "order  none"
            print(f"   {name:3s} err " + B.shown(res, name) + f"  {tail}  {'PASS' if passed else 'FAIL'}", flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
