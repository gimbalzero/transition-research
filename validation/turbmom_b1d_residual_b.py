"""B1D wall solver, part B of the false-convergence check: a replay of every wall part of scored runs 1 and 2.

CRITERION, fixed before this script was run and chosen from part A only: a solve is solved when its scaled residual
(turbmom_b1d_residual_common, `rel`) is <= 1e-4.  In part A every good state is <= 3.3e-5 and every false one >= 0.36.

All 264 wall parts (88 cases, S-A and k-omega of run 1, SST of run 2) are solved again with the frozen solver, from the
records' own inputs (rows.json of the commit each record names), and compared with the record entry for entry, bit for
bit.  Every converged solve is measured, sorted into: accepted grid, check solve (tighter tolerance), finer grid, the
inertial-frame side value, and coarser than the first accepted grid (every solve where no grid was accepted counts as
accepted).  It is a replay, not a score: nothing is compared with a centre or a band, and no value of a row is printed.
"""
import io
import json
import math
import subprocess
import sys
import tempfile
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import numpy as np  # noqa: E402

from turbmom import b1d, b1d_rows_map as rows_map  # noqa: E402
from turbmom_b1d_residual_common import local_residual, worst  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

RECORDS = "e9ec8f1"                       # the commit that holds both runs' records
RUN = {"sa": "run1", "kw": "run1", "sst": "run2"}
CRITERION = 1e-4
COUNTED = ("accepted", "check", "finer", "side")
SOLVE = b1d.solve
SEEN = []
STATE = dict(mult=None, inertial=False)


def git(commit, path):
    return subprocess.run(["git", "show", f"{commit}:{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def record(model, index):
    return json.loads(git(RECORDS, f"reports/turbmom_ops/b1d/{RUN[model]}/records/{model}_wall_{index:03d}.json"))


def cases_at(commit):
    """the wall cases, and the row dicts, from the row files as they were at `commit`."""
    cases, rows = [], {}
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("rows.json", "rows_f7_f5t.json"):
            text = git(commit, f"reports/turbmom_ops/b1d/{name}")
            path = Path(tmp) / name
            path.write_text(text)
            cases += rows_map.cases(path)
            rows.update({r["row_id"]: r for r in json.loads(text)["rows"]})
    return cases, rows


def measured(su, model, n, mult=1.0, tol=1e-8, guess=None):
    sol = SOLVE(su, model, n, mult, tol, guess)
    if sol.converged and not su.__dict__.get("constraint") == "gapmean":
        try:
            res = local_residual(sol)
            name, rel, _, node, d, _ = worst(res)
            rel = max(rel, res["constraint"])
        except AssertionError:
            name, rel, node, d = "?", math.inf, -1, -1.0
        SEEN.append(dict(n=n, tol=tol, start=1 if mult == 1.0 else 2, inertial=STATE["inertial"], rel=float(rel),
                         name=name, node=node, d=d))
    return sol


def solve_part(case, group, model):
    """what tools/b1d_run_rows.py's wall_part records, per row."""
    captured, real = {}, b1d.records

    def records(case_, model_, mult, limits, *args, **kw):
        STATE["inertial"] = bool(kw.get("inertial"))
        out = real(case_, model_, mult, limits, *args, **kw)
        if kw.get("finer") is not None:
            captured[mult] = kw["finer"]
        return out

    b1d.records, b1d.solve = records, measured
    try:
        beside = {}
        solved = rows_map.run_case(case, group, model, beside=beside)
        out = {}
        for row in group:
            rid, q = row["row_id"], rows_map.quantity_key(row)
            got = out[rid] = dict(solves=solved[rid])
            note = beside.get(rid, {})
            got.update({k: note[k] for k in ("finer_grids", "gap_mean", "newton_correction", "newton_shift",
                                             "failed_checks") if k in note})
            if "finer_grids" not in got:
                found = [captured[m][q] for m in sorted(captured) if q in captured[m]]
                if found:
                    got["finer_grids"] = {s: [f[s] for f in found] for s in found[0]}
            for key in ("newton_correction", "newton_shift"):
                if isinstance(got.get(key), dict):
                    got[key] = {n: float(v) if v is not None and math.isfinite(v) else None if v is None else "inf"
                                for n, v in got[key].items()}
        if group[0]["flow"] in ("rotating_channel", "rotating_pipe"):
            side = b1d.records(case, model, 1.0, rows_map.limits(group), inertial=True)
            for row in group:
                start = side[rows_map.quantity_key(row)]["main"]
                if start.get("iteration_converged") and "value_tight" in start:
                    out[row["row_id"]]["side"] = dict(inertial_frame=start["values"][1])
    finally:
        b1d.records, b1d.solve = real, SOLVE
        STATE["inertial"] = False
    return json.loads(json.dumps(out))


def differences(a, b, where=""):
    """[(path, relative difference or None)] between two records' entries; no value is kept."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = [(f"{where}.{k}", None) for k in set(a) ^ set(b)]
        return out + [d for k in set(a) & set(b) for d in differences(a[k], b[k], f"{where}.{k}")]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in differences(x, y, f"{where}.{i}")]
    if a == b and type(a) is type(b):
        return []
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    return [(where, abs(a - b) / max(abs(a), abs(b), 1e-300) if number(a) and number(b) else None)]


def kind(s, entries):
    """accepted | check | finer | side | coarse, for one measured solve of a part."""
    if s["inertial"]:
        return "side"
    if s["tol"] < 5e-8:
        return "check"
    pairs = [st["starts"][s["start"] - 1].get("grids") for e in entries for st in e["solves"].values()]
    if not pairs or not all(pairs):
        return "accepted"
    if s["n"] < min(p[0] for p in pairs):
        return "coarse"
    return "finer" if s["n"] > max(p[1] for p in pairs) else "accepted"


def job(args):
    model, index = args
    np.seterr(all="ignore")
    rec = record(model, index)
    cases, _ = cases_at(rec["provenance"]["commit"])
    case, group = cases[index]
    ids = [r["row_id"] for r in group]
    if sorted(ids) != sorted(rec["rows"]):
        raise RuntimeError(f"{model} {index}: the case's rows are not the record's")
    SEEN.clear()
    got = solve_part(case, group, model)
    diff = []
    for rid in ids:
        old = {k: rec["rows"][rid][k] for k in ("solves", "finer_grids", "gap_mean", "newton_correction",
                                                "newton_shift", "failed_checks", "side") if k in rec["rows"][rid]}
        diff += differences(old, got[rid], rid)
    solves = [dict(s, kind=kind(s, [got[r] for r in ids]), model=model, index=index, rows=ids) for s in SEEN]
    return model, index, ids, diff, solves


def main():
    jobs = [(m, i) for m in ("sa", "kw", "sst") for i in range(88)]
    print(f"B1D replay of the wall parts of scored runs 1 and 2: bit-for-bit match and scaled residual (criterion "
          f"{CRITERION:.0e})" + solver_tag())
    every, unmatched = [], []
    with Pool(4) as pool:
        for model, index, ids, diff, solves in pool.imap(job, jobs, chunksize=1):
            counted = [s for s in solves if s["kind"] in COUNTED]
            top = max(counted, key=lambda s: s["rel"], default=None)
            largest = max((d for _, d in diff if d is not None), default=None)
            match = "bit for bit" if not diff else (f"NOT REPRODUCED ({len(diff)} entries, largest relative difference "
                                                    + ("not a number" if largest is None else f"{largest:.1e}") + ")")
            line = f"{model:3s} {index:3d} {match:12s} solves {len(counted):3d}"
            if top:
                line += f" largest {top['rel']:7.1e} ({top['kind']}, n {top['n']})"
            print(line + "  " + " ".join(ids), flush=True)
            if diff:
                unmatched.append((model, index))
                for path, d in sorted(diff, key=lambda x: x[0]):       # off the records' machine class only; not the log
                    print(f"{model} {index} differs: {path}" + ("" if d is None else f"  relative {d:.1e}"),
                          file=sys.stderr, flush=True)
            every += solves
    counted = [s for s in every if s["kind"] in COUNTED]
    say = lambda s: (f"{s['rel']:8.1e} {s['model']:3s} {s['kind']:8s} n {s['n']:5d} start {s['start']} "
                     f"{s['name']:2s} node {s['node']:5d} d {s['d']:8.2e}  {' '.join(s['rows'])}")
    print(f"parts {len(jobs)}; reproduced bit for bit {len(jobs) - len(unmatched)}; not reproduced {len(unmatched)}")
    for k in COUNTED + ("coarse",):
        some = [s for s in every if s["kind"] == k]
        print(f"{k:8s} solves {len(some):5d}  above criterion {sum(s['rel'] > CRITERION for s in some):4d}")
    print("ten worst of the accepted, check, finer and side solves:")
    for s in sorted(counted, key=lambda s: -s["rel"])[:10]:
        print("  " + say(s))
    print("every solve above the criterion, coarse grids included:")
    for s in sorted((s for s in every if s["rel"] > CRITERION), key=lambda s: -s["rel"]):
        print("  " + say(s))


if __name__ == "__main__":
    main()
