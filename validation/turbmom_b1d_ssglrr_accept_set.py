"""SSG/LRR-omega acceptance test on the off-row stand-ins of all runners (b1d/rsm_acceptance.md section 4).

Run:  python validation/turbmom_b1d_ssglrr_accept_set.py
Every solve goes through tools/b1d_row_guard.py. The injection stand-in is left out: its flow is the closed one, which
the guard cannot compare. Printed to the log: per stand-in and quantity the outcome and, with a value,
the value to 5 figures; to stderr the rejected solves. The two processor classes are compared on outcomes and values.
The pair limit also catches ordinary discretisation error on coarse grids, so the size of each difference is printed.
Each converged solve further than the pair limit from the returned value is printed as "converged, not the accepted
value", with start, cells, size and name (b1d_ssglrr_accept.classify, the gate's wording). The value on 3200 cells of each
start is printed with it. The limit of each quantity for the comparison of the classes is printed too.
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


def run(mine, A, C, guard, classes, case, group, limits, key_of, layers):
    """one stand-in: records of both starts, the returned values, the names of the other converged solves, the rejections,
    and the values on 3200 cells."""
    with C.guarded(guard, case, classes), A.installed() as rejected:
        runs = []
        for factor in (1, 10):
            head = (case,) if layers else (case["flow"], case)
            runs.append(mine.start_run(*head, factor, limits))
    out, values, lims, solves, finest, at_fine = {}, {}, {}, {}, {}, {}
    for row in group:
        k = key_of(row)
        rec = dict(solves=dict(main=dict(starts=[r[0][k] for r in runs])),
                   newton_correction=dict(main=max(r[2][k] for r in runs)))
        if all(k in r[1] for r in runs):
            rec["finer_grids"] = dict(main=[r[1][k] for r in runs])
        sink = limits if case["flow"] in ("sink", "sink_flow") else None
        got = A.judge_value(rec, limits[k], sink=sink)
        got["grids"] = [r[0][k].get("grids") for r in runs]
        out[k] = got
        for start, r in enumerate(runs, 1):
            finer = r[1].get(k, {})
            for n, v in zip(finer.get("grids", []), finer.get("values", [])):
                if v is not None:
                    solves.setdefault((start, n), {})[k] = v
                    finest[start, k] = v                                   # grids ascend: the last one stays
                    if n == A.FINE:
                        at_fine.setdefault(k, {})[start] = v
        if "value" in got:
            values[k], lims[k] = got["value"], limits[k]
    complete = {key: v for key, v in solves.items() if all(k in v for k in values)}
    names = A.classify(complete, values, lims, finest) if values else {}
    return out, names, rejected, at_fine


def main():
    np.seterr(all="ignore")
    rows_map = R.load(ROOT, "b1d_rows_map")
    A = R.load(ROOT, "b1d_ssglrr_accept")
    mine = R.load(ROOT, "b1d_ssglrr_rows")
    C = R.load(ROOT, "b1d_ssglrr_accept") and __import__("turbmom_b1d_ssglrr_accept_common")
    m = R.load(ROOT, "b1d_ssglrr")
    L = R.load(ROOT, "b1d_ssglrr_layers")
    guard = C.guard("acceptance set")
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
            if case["flow"] == "injection":
                continue
            label = "%s: %s" % (name, group[0]["row_id"])
            limits, key_of = rows_map.limits(group), rows_map.quantity_key
            try:
                if module == "layers":
                    got = run(lay, A, C, guard, (L.Problem,), case, group, limits, key_of, True)
                elif module is None:
                    got = run(mine, A, C, guard, (m.Solver,), case, group, limits, key_of, False)
                else:
                    with module.installed() as base:
                        got = run(base, A, C, guard, (m.Solver,), case, group, limits, key_of, False)
            except Exception as exc:                                    # reported, never hidden
                print("%-55s RAISED %s" % (label, type(exc).__name__), flush=True)
                continue
            out, names, rejected, at_fine = got
            for key, value in out.items():
                fine = at_fine.get(key, {})
                print("%-55s %-16s %-38s %s | from %s | pair limit %.2e | on 3200 cells %s%s" % (
                    label, key, value["outcome"], "%.6g" % value["value"] if "value" in value else "-",
                    " and ".join("-".join(map(str, g)) if g else "none" for g in value["grids"]),
                    limits[key](value["value"]) / abs(value["value"]) if "value" in value else float("nan"),
                    " ".join("%.6g" % fine[s] if s in fine else "-" for s in (1, 2)),
                    " | pair ends at 3200 or finer" if value["pair ends at 3200 or finer"] else ""), flush=True)
            for (start, n), (kind, size) in names.items():
                print("    %s: converged, not the accepted value: start %d on %d cells, %.2f %% off: %s" % (
                    group[0]["row_id"], start, n, size, kind), flush=True)
            if rejected:
                print(label, "rejected solves:", rejected, file=sys.stderr, flush=True)
    guard.close()


if __name__ == "__main__":
    main()
