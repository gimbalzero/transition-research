"""B1D free-shear manufactured solutions with a source averaged finely enough (solver_verification_plan.md).

The sets of ..._mms_limiters.py and ..._mms2.py (whose logs stay, with their failing lines) re-run with the source
averaged over 4096 points per control volume, against 64 before: at a limiter switch the 64-point average was itself a
first-order error.  Pass as committed: error below 1e-3 at n = 800, order log2(e400/e800) >= 1.8.  "fitted" is the
least-squares order over nine grids from 400 to 1600, information only.
"""
import os
import sys
from functools import partial as bind
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_b1d_solver_free_mms_limiters as B  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402
import turbmom_b1d_solver_free_mms2 as C  # noqa: E402

B.volume_average = bind(B.volume_average, sub=4096)
NS = [2 * int(round(200 * 2 ** (i / 4))) for i in range(9)]
CASES = [(f, "kw", s) for s in ("low", "high", "partial") for f in B.FORMS] + [(f, "sst", "high") for f in B.FORMS]


def one(case):
    form, model, fieldset = case
    np.seterr(all="ignore")
    ev = B.evaluator(C.partial(form) if fieldset == "partial" else B.fields(form, fieldset))
    res = [B.solve(form, model, fieldset, n, ev) for n in NS]
    i4, i8 = NS.index(400), NS.index(800)
    lines, bad = [f"{form} {model} {fieldset}" + ("" if all(r[1] for r in res) else
                  "  (NOT CONVERGED on " + ", ".join(f"n={n}" for n, r in zip(NS, res) if not r[1]) + ")")], 0
    for name in res[0][0]:
        e = np.array([r[0][name] for r in res])
        good = np.array([r[1] for r in res])
        order = np.log2(e[i4] / e[i8]) if good[i4] and good[i8] else float("nan")
        fitted = -np.polyfit(np.log(np.array(NS)[good]), np.log(e[good]), 1)[0] if good.sum() > 2 else float("nan")
        passed = bool(good[i4] and good[i8] and e[i8] < 1e-3 and order >= 1.8)
        bad += not passed
        lines.append(f"   {name:3s} err400 {e[i4]:.2e} err800 {e[i8]:.2e} err1600 {e[-1]:.2e}  order {order:5.2f}"
                     f"  fitted {fitted:5.2f}  {'PASS' if passed else 'FAIL'}")
    return "\n".join(lines), bad


def main():
    print("source over 4096 points per volume; grids " + " ".join(map(str, NS)) + tag())
    total = 0
    with Pool(int(os.environ.get("B1D_WORKERS", "1"))) as pool:
        for text, bad in pool.imap(one, CASES):
            print(text, flush=True)
            total += bad
    print(f"failed: {total}")


if __name__ == "__main__":
    main()
