"""SSG/LRR-omega acceptance test on the off-row stand-ins of all runners (b1d/rsm_acceptance.md section 4).

Run:  python validation/turbmom_b1d_ssglrr_accept_set.py
No stand-in has the inputs of a frozen row. Printed to the log: per stand-in and quantity the outcome and, with a value,
the value to 5 figures; to stderr the rejected solves. The two processor classes are compared on outcomes and values.
The pair limit also catches ordinary discretisation error on coarse grids, so the size of each difference is printed.
Also, for each converged solve whose value differs from the case's returned value by more than the pair limit: "false
coarse-grid state, not an accepted value", with start and cells (the script output the ruling asks for), and the residual
of the ordinary equations and the size of the symmetry-zero components to stderr.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
import b1d_rsm_layers as Y  # noqa: E402
import b1d_rsm_other as O  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_rsm_walls as W  # noqa: E402
import b1d_rsm_walls_add as D  # noqa: E402
import b1d_run_rows as R  # noqa: E402


def checked(rows):
    assert not [i for i, r in rows.items() if R.is_frozen(i, r)]
    return rows


def run(mine, A, case, group, limits, key_of, layers):
    """one stand-in: records of both starts, the converged solves' values, the rejections."""
    seen = []
    with A.installed() as rejected:
        runs = []
        for factor in (1, 10):
            head = (case,) if layers else (case["flow"], case)
            runs.append(mine.start_run(*head, factor, limits))
    out = {}
    for row in group:
        k = key_of(row)
        rec = dict(solves=dict(main=dict(starts=[r[0][k] for r in runs])))
        if all(k in r[1] for r in runs):
            rec["finer_grids"] = dict(main=[r[1][k] for r in runs])
        got = A.judge_value(rec, limits[k])
        false = []
        if "value" in got:
            for start, r in enumerate(runs, 1):
                finer = r[1].get(k, {})
                for n, v in zip(finer.get("grids", []), finer.get("values", [])):
                    if v is not None and not abs(v - got["value"]) <= limits[k](got["value"]):
                        false.append("start %d on %d cells, %.1f %% off" % (start, n, 100 * abs(v / got["value"] - 1)))
        got["grids"] = [r[0][k].get("grids") for r in runs]
        out[k] = (got, false)
    return out, rejected


def main():
    np.seterr(all="ignore")
    rows_map = R.load(ROOT, "b1d_rows_map")
    A = R.load(ROOT, "b1d_ssglrr_accept")
    mine = R.load(ROOT, "b1d_ssglrr_rows")
    lay = R.load(ROOT, "b1d_ssglrr_layer_rows")
    other = R.load(ROOT, "b1d_ssglrr_other")
    walls = R.load(ROOT, "b1d_ssglrr_walls")
    graded = R.load(ROOT, "b1d_ssglrr_graded")
    sets = (("six flows", T.cases(checked(T.trial_rows())), None),
            ("other flows", T.cases(checked(O.trial_rows())), other),
            ("own-wall starts", W.cases(checked(W.trial_rows())), walls),
            ("graded grid", D.cases(checked(D.trial_rows())), graded),
            ("sink and supersonic", T.cases(checked(Y.trial_rows())), "layers"))
    for name, cases, module in sets:
        for case, group in cases:
            label = "%s: %s" % (name, group[0]["row_id"])
            try:
                if module == "layers":
                    out, rejected = run(lay, A, case, group, rows_map.limits(group), rows_map.quantity_key, True)
                elif module is None:
                    out, rejected = run(mine, A, case, group, rows_map.limits(group), rows_map.quantity_key, False)
                else:
                    with module.installed() as base:
                        out, rejected = run(base, A, case, group, rows_map.limits(group), rows_map.quantity_key, False)
            except Exception as exc:                                    # reported, never hidden
                print("%-55s RAISED %s" % (label, type(exc).__name__), flush=True)
                continue
            for key, (got, false) in out.items():
                print("%-55s %-16s %-38s %s%s%s" % (
                    label, key, got["outcome"], "%.5g" % got["value"] if "value" in got else "-",
                    "  from %s" % " and ".join("-".join(map(str, g)) if g else "none" for g in got["grids"]),
                    "  pair ends at 3200 or finer" if got["pair ends at 3200 or finer"] else ""), flush=True)
                for where in false:
                    print("    converged, false coarse-grid state, not an accepted value: %s" % where, flush=True)
            if rejected:
                print(label, "rejected solves:", rejected, file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
