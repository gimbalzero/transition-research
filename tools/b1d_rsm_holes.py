#!/usr/bin/env python3
"""The value-free check for false coarse-grid states over every row of every sealed SSG/LRR-omega record
(judge/b1d_rsm_failing_parts.md, question 3). It prints yes, no and the categories below, and nothing else from a
record: no value, no difference, no status.

    python tools/b1d_rsm_holes.py --set NAME=FILE ... [--why why.jsonl] [--replay list.jsonl]

NAME is the run (run1, run2, walls, added, layers), FILE a record; `--set` is repeated. --why: the diagnoses
(rsm_residual_replay_why.jsonl); --replay: the replay list (rsm_residual_replay.jsonl). The agreement test and its limit
are the frozen scorer's (tools/b1d_score.py: step2_limit, _within).
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_score as S  # noqa: E402

RULE = """\
It changes no threshold and uses only what SPEC section 4 already records. For each row, print yes or no, without values:
- (a) both starts have an accepted pair, and their values agree within the step-2 limit;
- (b) neither start carries "finer grid moved more than the limit" or "finer grid failed", with grids up to 3200.

Then:
- **(a) and (b) both yes:** the row stands with its SPEC status, even if a coarser solve fails the residual reading, provided |R| is at most 1e-9 of the column and the failing solve is not on the finest grid. The failure stays listed. No new ruling is needed.
- **(a) no:** SPEC's own status applies ("not unique", "unconverged" or "laminar"). The row is named as possibly a coarse-grid state, and is not described as the model having two solutions.
- **(a) yes, (b) no:** comes to me without values.
- **A failure on the finest grid, |R| above 1e-9 of the column, a non-positive node, or a record not reproduced:** comes to me.
- **An accepted pair already ending at 3200 or finer:** say that no finer grid tests it."""

STANDS, SPEC, JUDGE = "stands", "SPEC status applies (possibly a coarse-grid state)", "to the judge"
RUNNERS = {"run1": "b1d_rsm_rows", "run2": "b1d_rsm_other", "walls": "b1d_rsm_walls", "added": "b1d_rsm_walls_add",
           "layers": "b1d_rsm_layers"}
FINE, R_LINE = 3200, 1e-9


def accepted(start, row):
    """the start's accepted pair [coarse, fine], or None: two grids within the limit and a tighter-tolerance value."""
    if not ("grids" in start and "value_tight" in start):
        return None
    a, b = start["values"]
    return list(start["grids"]) if S._within(b - a, S.step2_limit(row, b)) else None


def check_row(row, record_row, failing):
    """one row: dict of yes/no and its category. `failing`: the failing solves of its part's diagnosis."""
    starts = record_row["solves"]["main"]["starts"]
    pairs = [accepted(s, row) for s in starts]
    a = all(p is not None for p in pairs)
    if a:
        first, second = (s["values"][1] for s in starts)
        a = S._within(second - first, S.step2_limit(row, first))
    finer = record_row.get("finer_grids", {}).get("main", [])
    b = all(not f["labels"] for f in finer)
    where, finest, large = [], False, False
    for solve in failing:
        i = solve["start"] - 1
        n, pair = solve["cells"], pairs[i]
        if pair and solve["method"] == "solve" and n in pair:
            half = "coarse" if n == pair[0] else "fine"
            where.append(f"start {i + 1} {half}" + (" (tighter)" if solve["tol"] < 5e-8 else ""))
        grids = list(starts[i].get("grids", [])) + [x for f in finer if f["start"] == i + 1 for x in f["grids"]]
        finest = finest or bool(grids) and n >= max(grids)
        large = large or any(e["R_over_column"] > R_LINE for e in solve["equations"].values())
    return dict(a=a, b=b, pair_to_3200=any(p and p[1] >= FINE for p in pairs), in_pair=sorted(set(where)),
                finest=finest, large=large)


def category(got, nonpositive, reproduced):
    if got["finest"] or got["large"] or nonpositive or not reproduced:
        return JUDGE
    if not got["a"]:
        return SPEC
    return STANDS if got["b"] else JUDGE


def yn(x):
    return "yes" if x else "no"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--set", action="append", required=True, help="NAME=FILE")
    ap.add_argument("--why")
    ap.add_argument("--replay")
    args = ap.parse_args(argv)
    rows = S.load_rows()

    def lines(path):
        return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()] if path else []

    replay = {}
    for x in lines(args.replay):                                       # a later line supersedes an earlier one
        replay[(x["runner"], x["part"])] = x
    why = {}
    for x in lines(args.why):
        why[(x["runner"], x["part"])] = x["solves_above_the_line"]
    totals, judged = Counter(), []
    for item in args.set:
        name, path = item.split("=", 1)
        record = json.loads(Path(path).read_text(encoding="utf-8"))
        key = (RUNNERS[name], int(Path(path).stem.split("_")[-1]))
        got_replay = replay.get(key)
        above = bool(got_replay) and got_replay["largest_node_residual"] > 1e-6
        if above and key not in why:
            raise SystemExit(f"refused: {name} part {key[1]} is above the line and has no diagnosis")
        failing = [s for s in why.get(key, []) if above and not s["artefact_by_the_fixed_reading"]]
        nonpositive = bool(got_replay) and got_replay["nonpositive_nodes"] > 0
        reproduced = not got_replay or got_replay["identical"] == "yes"
        for rid, record_row in record["rows"].items():
            got = check_row(rows[rid], record_row, failing)
            cat = category(got, nonpositive, reproduced)
            totals[(name, cat)] += 1
            if cat == JUDGE:
                judged.append(f"{name} {key[1]:03d} {rid}")
            print(f"{name} {key[1]:03d} {rid} | a {yn(got['a'])} | b {yn(got['b'])} | pair to 3200 {yn(got['pair_to_3200'])}"
                  f" | part fails reading {yn(failing)} | failing solve in the pair: {', '.join(got['in_pair']) or 'no'}"
                  f" | on the finest grid {yn(got['finest'])} | R above 1e-9 {yn(got['large'])}"
                  f" | replayed {yn(got_replay)} | {cat}")
    print("counts by run and category:")
    for (name, cat), n in sorted(totals.items()):
        print(f"  {name}: {cat}: {n}")
    print("rows for the judge: " + (str(len(judged)) if judged else "none"))
    for x in judged:
        print("  " + x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
