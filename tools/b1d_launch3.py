#!/usr/bin/env python3
"""Version 1's one scored run on the WALL rows (reports/turbmom_ops/b1d/launch3.md).

    python tools/b1d_launch3.py list
    python tools/b1d_launch3.py start --out DIR [--jobs 4] --run-rows [--repeat-of ID --reason TEXT]
    python tools/b1d_launch3.py present RUN_DIR ANSWERS SCORES -o FILE

tools/b1d_run_rows.py is frozen and its `start --v1` ignores --wall-only.  Here its functions run unchanged on the wall parts
alone: the list of parts is filtered, nothing else.  `present` writes the page that is quoted: the texts SPEC sections 9 and 13
ask for, counts split by calibration, then scores.md unchanged.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import b1d_run_rows as R  # noqa: E402  (frozen; imported, never edited)

B1D = ROOT / "reports" / "turbmom_ops" / "b1d"
ALL_PARTS = R.all_parts


def wall_parts(args):
    return [p for p in ALL_PARTS(args) if p[1] == "wall"]


def runner_args(out, jobs, shard=None, repeat_of=None, reason=None):
    return argparse.Namespace(v1=True, wall_only=True, model=None, machine="1/1", jobs=jobs, shard=shard, out=str(Path(out).resolve()),
                              wall_root=str(ROOT), free_root=str(ROOT), ledger=str(ROOT / R.RUN_LIST), repeat_of=repeat_of, reason=reason)


def listing():
    rows = R.S.load_rows()
    args = runner_args(".", 4)
    parts = wall_parts(args)
    ids = [r for m, s, i in parts for r in R.part_rows(args, s, m, i, rows)]
    assert len(ids) == len(set(ids)) and not any(rows[r]["family"] in ("F4", "F7") for r in ids)
    return parts, ids, rows


def start(out, jobs, repeat_of=None, reason=None):
    parts, ids, rows = listing()
    args = runner_args(out, jobs, None, repeat_of, reason)
    for model, solver, index in parts:                            # nothing is launched that would be refused
        R.require_permission(args, [model], R.part_rows(args, solver, model, index, rows), rows)
    Path(args.out).mkdir(parents=True, exist_ok=True)
    print(f"run {R.out_id(Path(args.out))}: {len(parts)} wall parts")
    for k in range(1, jobs + 1):
        name = Path(args.out) / f"shard{k}of{jobs}-wall-v1"
        cmd = [str(ROOT / "tools" / "run_resumable.sh"), str(name), f"{name}.log", str(Path(args.out) / "records" / "*.json"), "--",
               sys.executable, str(Path(__file__).resolve()), "shard", "--shard", f"{k}/{jobs}", "--out", args.out, "--run-rows"] \
            + R.repeat_args(args)
        subprocess.run(cmd, cwd=ROOT, check=True)


def verdicts(answers, edition1=False):
    """row -> passed, of version 1, by the frozen scorer."""
    code = ("import sys, json; sys.path.insert(0, 'tools'); import b1d_score_edition1 as E; S = E.S\n"
            + ("E.use_first_edition()\n" if edition1 else "")
            + "S.main([sys.argv[1], '--json', sys.argv[2]])")
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "t.json"
        subprocess.run([sys.executable, "-c", code, str(answers), str(target)], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        return {c: {r["row_id"]: r["status"] for r in v["rows"] if r["status"] != "not run"}
                for c, v in json.loads(target.read_text())["rows"].items()}


def present(run, answers, scores):
    beside = json.loads((B1D / "v1_beside_score.json").read_text())
    fitted = {r for group, ids in beside["calibration_rows"].items() if group != "free shear" for r in ids}
    (_, mine), = verdicts(answers).items()
    (_, first), = verdicts(answers, True).items()
    others = {}
    for path in ("run1/answers.json", "run2/answers.json"):
        others.update(verdicts(B1D / path))
    good = {r for r, s in mine.items() if s == "pass"}
    held = json.loads(Path(str(answers) + ".notes.json").read_text())["held"]
    spec = (B1D / "SPEC.md").read_text()
    a = spec.index("> Second edition. 67 of the 106")
    fixed = "\n".join(line.strip() for line in spec[a:spec.index("\n- ", a)].splitlines())
    logged = re.search(r"M so far: (\d+)", (B1D / "versions.md").read_text()).group(1)
    n = lambda rows: f"{len(good & rows)} of {len(mine.keys() & rows)}"
    every = set(mine)
    lines = ["# Version 1 (principle-c1) on the wall rows: the page to quote", "",
             f"**{n(every)} wall rows passed. Final check (2 injection/suction rows) not run. 13 rough-wall rows cannot run and count as misses. "
             "Free shear not run: version 1's score is incomplete until it is, with the same files.**", "",
             "| Rows | Passed |", "|---|---|",
             f"| Its own calibration rows | {n(fitted)} |", f"| All other wall rows | {n(every - fitted)} |",
             f"| First edition of the limits, same answers | {sum(s == 'pass' for s in first.values())} of {len(first)} |"]
    for column, theirs in others.items():
        lines.append(f"| {column}, on the same rows | {sum(theirs.get(r) == 'pass' for r in every)} of {len(every)} |")
    some = {r for r in every if any(v.get(r) != "pass" for v in others.values())}
    none = {r for r in every if all(v.get(r) != "pass" for v in others.values())}
    lines += [f"| Rows that at least one standard model misses | {n(some)} |", f"| Rows that all three standard models miss | {n(none)} |", "",
              "Rows passed that all three miss: " + (", ".join(sorted(good & none)) or "none") + ".", "",
              f"Held rows: {len(held)}. One version scored; M = {logged} logged screens (counted from 2026-12-22 only), all for later versions ([versions.md](../versions.md)). Not blind: the data of 106 of the 108 "
              "first-edition wall rows had been touched by our code, and the constants were fitted to, or the form was chosen with sight of, the 45 calibration rows. No ranking on small differences.", "", fixed, "",
              "Version 1's own notes, wall rows (the file says 117 and 50, free shear and the final check included; here 110 and 45):", ""]
    lines += [f"- {t}" for t in beside["notes"] if "ree shear" not in t and "ixing" not in t and "Of 117" not in t and "50" not in t
              and "joint document" not in t]
    return "\n".join(lines) + "\n\n---\n\n" + Path(scores).read_text()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("list", "start", "shard", "present"))
    ap.add_argument("files", nargs="*")
    ap.add_argument("--out", "-o")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--shard")
    ap.add_argument("--run-rows", action="store_true")
    ap.add_argument("--repeat-of")
    ap.add_argument("--reason")
    a = ap.parse_args(argv)
    if a.command == "list":
        parts, ids, rows = listing()
        for (m, s, i) in parts:
            print(f"{s} {i:03d}: {' '.join(R.part_rows(runner_args('.', 4), s, m, i, rows))}")
        print(f"{len(parts)} parts, {len(ids)} rows, {sum(bool(rows[r]['scored']) for r in ids)} scored; reported only: "
              + ", ".join(r for r in ids if not rows[r]["scored"]))
        return 0
    if a.command == "present":
        Path(a.out).write_text(present(*a.files))
        return 0
    if not a.run_rows or not a.out:
        raise SystemExit("this command solves benchmark rows: give --out and --run-rows")
    if a.command == "start":
        start(a.out, a.jobs, a.repeat_of, a.reason)
        return 0
    R.all_parts = wall_parts                                      # the one change: free shear is not in the list
    k, n = a.shard.split("/")
    return R.run_shard(runner_args(a.out, int(n), a.shard, a.repeat_of, a.reason))


if __name__ == "__main__":
    sys.exit(main())
