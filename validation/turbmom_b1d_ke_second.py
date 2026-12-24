#!/usr/bin/env python3
"""Verification runs of the second Launder-Sharma k-epsilon code (src/turbmom/b1d_ke_second.py).

Solves every off-row case of reports/turbmom_ops/b1d/solver_cases.json (rough walls excluded: the model has no
rough-wall condition), the published channel check at Re_tau 300 and the free mixing layer r = 0.3. No scored row is
solved: each case is checked against frozen_inputs.json before it is solved. Nothing is compared with a target.
"""
import json
import os
import sys
import warnings

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from turbmom import b1d_ke_second as ke  # noqa: E402

B1D = os.path.join(ROOT, "reports", "turbmom_ops", "b1d")


def is_row(case, frozen):
    """True if every frozen input of some row of this flow is within 1 % of the case's"""
    for w in frozen["wall"]:
        flow = {"annulus_axial": "annulus"}.get(w["flow"], w["flow"])
        if flow != case["flow"]:
            continue
        pairs = []
        for key, val in w["inputs"].items():
            mine = case.get(key, case.get({"Re_D": "Re_b", "Re_b": "Re_D"}.get(key, key)))
            pairs.append((mine, val))
        if all(a is not None and (a == b if isinstance(b, str) else abs(a - b) <= 0.01 * abs(b)) for a, b in pairs):
            return True
    return False


def fmt(out):
    return " ".join(f"{k}={v:.7g}" for k, v in out.items())


def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    cases = json.load(open(os.path.join(B1D, "solver_cases.json")))["cases"]
    frozen = json.load(open(os.path.join(B1D, "frozen_inputs.json")))
    cases.update(json.load(open(os.path.join(B1D, "solver_cases_ke.json")))["cases"])
    cases["channel_hps300"] = {"flow": "channel", "Re_tau": 300, "utau": 1.0}
    names = sys.argv[1:] or [n for n in cases if not n.startswith("rough")]
    print("# Launder-Sharma k-epsilon, second code; off-row verification cases, no targets", flush=True)
    if not sys.argv[1:]:
        print("rough_pipe, rough_channel: cannot run (no rough-wall condition in the model)", flush=True)
    for name in names:
        if name == "mixing_r03":
            r = ke.solve_free()
            print(f"mixing_r03: S={r['S']:.7g} settled={r['settled']} level={r['level']} half={r['half']:.4g} "
                  f"elements={r['elements']}", flush=True)
            print(f"  level_change={r['level_change']:.1e} domain_change={r['domain_change']:.1e} "
                  f"refine_change={r['change']:.1e}", flush=True)
            for m, (good, s) in r["starts"].items():
                print(f"  start x{m:g}: S={s:.7g} settled={good}", flush=True)
            continue
        case = cases[name]
        if is_row(case, frozen):
            print(f"{name}: REFUSED, matches a frozen row", flush=True)
            continue
        r = ke.solve(case)
        if "out" not in r and "starts" not in r:
            print(f"{name}: FAILED {r}", flush=True)
            continue
        out = {k: v for k, v in r["starts"][r["start"]][2].items()} if "starts" in r else {}
        print(f"{name}: {fmt(out)} settled={r['settled']}", flush=True)
        print(f"  converged={r.get('converged')} refine_change={r.get('change', float('nan')):.1e} "
              f"elements={r.get('elements')} start=x{r.get('start', 0):g} "
              f"max_mut_ratio={r.get('max_mut_ratio', 0):.4g}", flush=True)
        for m, (good, mr, o) in r.get("starts", {}).items():
            print(f"  start x{m:g}: {fmt(o) if o else 'failed'} settled={good} max_mut_ratio={mr:.4g}", flush=True)
        if "kap_inf" in r:
            print(f"  kap_inf={r['kap_inf']:.3g} kap_change={r['kap_change']:.1e} "
                  f"domain_change={r['domain_change']:.1e}", flush=True)
        if name == "channel_hps300":
            print(f"  bulk Reynolds number 2 h U_b / nu = {600 * out['Ub_plus']:.7g} "
                  "(Hunsaker et al., 401 nodes: 10889)", flush=True)


if __name__ == "__main__":
    main()
