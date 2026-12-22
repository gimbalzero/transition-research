"""ASBM first code on the off-row cases of reports/turbmom_ops/b1d/asbm_cases.json: two starts (SPEC section 4 step 4)
and a sequence of grids.  No frozen row is solved (the solver refuses one)."""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_asbm as B  # noqa: E402

# the code's names for the case file's outputs
NAMES = {"Cf_inner": "Cf_lower", "Cf_outer": "Cf_upper", "Cf_convex": "Cf_lower", "Cf_concave": "Cf_upper",
         "Cf_blown": "Cf_lower", "Cf_suction": "Cf_upper", "Retau_fixed": "Retau_lower",
         "Retau_moving": "Retau_upper", "Retau_fpg": "Retau_lower", "Retau_top": "Retau_lower"}


def values(case, r):
    o = r["out"]
    out = {}
    for name in case["outputs"]:
        key = NAMES.get(name, name)
        if case["flow"] == "cp_corenflos":  # y = 0 is the moving wall
            key = {"Retau_moving": "Retau_lower", "Retau_fixed": "Retau_upper"}[name]
        out[name] = float(o[key])
    return out


def main():
    cases = json.loads((ROOT / "reports/turbmom_ops/b1d/asbm_cases.json").read_text(encoding="utf-8"))["cases"]
    for case in cases:
        prev = None
        print(case["name"], " ".join(f"{k} {v}" for k, v in case["inputs"].items()), flush=True)
        first = B.solve(case["flow"], n=200, factor=1.0, **case["inputs"])
        second = B.solve(case["flow"], n=200, factor=10.0, **case["inputs"])
        a, b = values(case, first), values(case, second)
        spread = max(abs(a[k] - b[k]) / abs(a[k]) for k in a)
        print(f"   two starts at 200: converged {first['converged']} {second['converged']}, largest difference "
              f"{spread:.1e}")
        old = None
        prev = first
        for n in (200, 400, 800, 1600):
            r = prev if n == 200 else B.solve(case["flow"], n=n, x0=(prev["P"], prev["x"]), **case["inputs"])
            v = values(case, r)
            change = "" if old is None else "  change " + " ".join(f"{(v[k] - old[k]) / v[k]:+.1e}" for k in v)
            print(f"   n {n:5d} converged {r['converged']}  " + "  ".join(f"{k} {v[k]:.7g}" for k in v) + change,
                  flush=True)
            prev, old = r, v


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
