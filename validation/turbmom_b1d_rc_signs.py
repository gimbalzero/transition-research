"""Signs only: has a solve a side-column record rests on phi <= 0, k <= 0 or nu~ < 0 at an interior node?

For each part the record is made again with the runner and solver of the record's own commit, in a clean checkout, and
every accepted-grid and tighter-tolerance solve it rests on is looked at before any clip (the unknowns themselves:
phi = F["p"], k = F["k"], nu~ = F["nt"]).  Printed per part, nothing else: identical to the stored record (hash of
everything but the "run" block), number of solves looked at, number of interior nodes with a bad sign (summed over
them).  No value, status or comparison is printed.  A frozen row is solved only if the launch's permission allows it.

    python turbmom_b1d_rc_signs.py [test [CHECKOUT]]          off the rows: the count can fail; a replay is identical
                                                              (no checkout: a temporary clone at the launch commit)
    python turbmom_b1d_rc_signs.py part CHECKOUT RUN MODEL INDEX CACHE      one scored part"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

LAUNCH = "214ddad980cb3a6e46c44a6fc3e01117123a16b6"


def load(checkout):
    sys.path[:0] = [f"{checkout}/tools", f"{checkout}/src"]
    import b1d_rc_rows as tool
    return tool


def bad_nodes(sol):
    """interior nodes (not a prescribed end) with phi <= 0, k <= 0 or nu~ < 0."""
    P, F = sol.prob, sol.F
    inner = np.ones(P.n, bool)
    for end, i in ((0, 0), (1, -1)):
        if P.su.bc[end] in ("wall", "free", "far"):
            inner[i] = False
    bad = np.zeros(P.n, bool)
    if "p" in F:
        bad |= ~(F["p"] > 0)
    if "k" in F:
        bad |= ~(F["k"] > 0)
    if "nt" in F:
        bad |= F["nt"] < 0
    return int(np.sum(bad & inner))


def digest(record):
    return hashlib.sha256(json.dumps({k: v for k, v in record.items() if k != "run"}, sort_keys=True).encode()).hexdigest()


def rests_on(record):
    """{(start multiplier, intervals, tolerance)} of the accepted and check solves."""
    out = set()
    for rec in record["rows"].values():
        for solve in rec["solves"].values():
            for t in solve["starts"]:
                if "grids" in t and "values" in t:
                    mult = {1: 1.0, 2: 10.0}[t["start"]]
                    out |= {(mult, n, f"{t['tol']:.0e}") for n in t["grids"]}
                    if "value_tight" in t:
                        out.add((mult, t["grids"][1], f"{t['tol_tight']:.0e}"))
    return out


def replay(tool, model, index, trial, cache):
    """the record made again, and {(mult, n, tol): bad nodes} of every converged solve on the way."""
    rows = tool.the_rows(not trial)
    case, group = tool.cases(rows)[index]
    seen, real_save = {}, tool.R.save_solves

    def save_and_look(b1d, directory):
        real_save(b1d, directory)
        solve = b1d.solve

        def looked(su, m, n, mult=1.0, tol=1e-8, guess=None):
            sol = solve(su, m, n, mult, tol, guess)
            if sol.converged:
                seen[mult, n, f"{tol:.0e}"] = bad_nodes(sol)
            return sol
        b1d.solve = looked
    tool.R.save_solves = save_and_look
    solved = tool.solve_case(case, group, model, saved=Path(cache))
    cap = tool.CAP.get((model, case["flow"]))
    record = dict(format=tool.FORMAT, model=model, column=tool.COLUMNS[model], grid_cap=cap, solver="wall", trial=trial,
                  provenance=tool.provenance(), rows=solved)
    return json.loads(json.dumps(record)), seen


def part(checkout, run, model, index, cache):
    tool = load(checkout)
    name = f"{model}_{index:03d}"
    stored = json.loads(Path(f"{run}/side_records/{name}.json").read_text())
    needed = rests_on(stored)
    commit = stored["provenance"]["commit"]
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=checkout, capture_output=True, text=True).stdout.strip()
    if head != commit:
        raise SystemExit(f"{name}: the checkout is not at the record's commit")
    if not needed:
        print(f"{name}: no accepted or check solve: none to check", flush=True)
        return
    rows = tool.the_rows(True)
    ids = [r["row_id"] for r in tool.cases(rows)[index][1]]
    tool.R.require_permission(SimpleNamespace(out=run), [model], ids, rows)
    record, seen = replay(tool, model, index, False, cache)
    missing = needed - set(seen)
    print(f"{name}: identical {'yes' if digest(record) == digest(stored) else 'NO'}  solves looked at "
          f"{len(needed - missing)} of {len(needed)}  bad nodes {sum(seen[k] for k in needed - missing)}", flush=True)


def test(checkout):
    tool = load(checkout)
    good = True
    state = SimpleNamespace(prob=SimpleNamespace(n=5, su=SimpleNamespace(bc=("wall", "sym"))),
                            F=dict(p=np.array([-1.0, 1.0, -0.1, 1.0, 1.0]), k=np.ones(5)))
    made = bad_nodes(state)
    good &= made == 1
    print(f"made-up state with a negative phi at one interior node and one wall node: bad nodes {made} (expect 1)")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, f"{checkout}/tools/b1d_rc_rows.py", "part", "--model", "sst_vrc", "--index", "2",
                        "--out", tmp], check=True, capture_output=True)
        stored = json.loads(Path(f"{tmp}/side_records/sst_vrc_002.json").read_text())
        needed = rests_on(stored)
        record, seen = replay(tool, "sst_vrc", 2, True, f"{tmp}/c1")
        same = digest(record) == digest(stored)
        clean = sum(seen[k] for k in needed)
        good &= same and needed <= set(seen) and len(needed) > 0
        print(f"off-row part replayed: identical {'yes' if same else 'NO'}, solves looked at {len(needed & set(seen))} "
              f"of {len(needed)}, bad nodes {clean}")

    print("PASS" if good else "FAIL")
    return 0 if good else 1


if __name__ == "__main__":
    np.seterr(all="ignore")
    if sys.argv[1:2] in ([], ["test"]):
        if sys.argv[2:]:
            sys.exit(test(sys.argv[2]))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(__file__).resolve().parents[1]
            subprocess.run(["git", "clone", "-q", "--shared", str(root), f"{tmp}/clone"], check=True)
            subprocess.run(["git", "-C", f"{tmp}/clone", "checkout", "-q", "--detach", LAUNCH], check=True)
            sys.exit(test(f"{tmp}/clone"))
    part(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6])
