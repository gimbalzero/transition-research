#!/usr/bin/env python3
"""Join the answers of the SSG/LRR-omega runs into one document for the frozen scorer.

    python tools/b1d_rsm_join.py --six DIR --other DIR --answers A.json --notes N.md [--document D.md] [--trial]
                                 [--six-rulings R.json] [--other-rulings R.json]

DIR: the run directory of tools/b1d_rsm_rows.py (--six) and of tools/b1d_rsm_other.py (--other). Each is read by its own
reader, in its own process, so nothing is written unless both runs are complete. The two must have been solved with
identical model files. The joined answers are one column, checked with the frozen scorer (tools/b1d_score.py); --document
writes the notes followed by the scorer's own tables. tools/b1d_publish.py cannot take these records (it reads the
reference adapter's notes and record layout), so this document is the column's quoted page. Only counts are printed.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_answers as A  # noqa: E402
import b1d_rsm_other as O  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402

READERS = (("six", ["tools/b1d_rsm_answers.py"]), ("other", ["tools/b1d_rsm_other.py", "answers"]))


def same_model(dirs):
    """every source file the runs have in common has one hash."""
    seen = {}
    for directory in dirs:
        for path in sorted((Path(directory) / "rsm_records").glob("*.json")):
            for name, digest in json.loads(path.read_text(encoding="utf-8"))["provenance"]["source_sha256"].items():
                if seen.setdefault(name, digest) != digest:
                    raise A.Refused(f"the runs were not solved with identical model files: {name}")


def join(docs):
    """one answers document from several: same columns merged, a row answered twice or a check declared twice with a
    different result refused."""
    columns, answers, seen = {}, [], set()
    for doc in docs:
        for name, col in doc["columns"].items():
            have = columns.setdefault(name, dict(cal_key=col["cal_key"], reference=col["reference"], section8={}))
            if (have["cal_key"], have["reference"]) != (col["cal_key"], col["reference"]):
                raise A.Refused(f"column {name} is declared in two ways")
            for flow, checks in col["section8"].items():
                if have["section8"].setdefault(flow, checks) != checks:
                    raise A.Refused(f"column {name}: two different checks for {flow}")
        for a in doc["answers"]:
            key = (a["row_id"], a["column"])
            if key in seen:
                raise A.Refused(f"{a['row_id']} is answered twice")
            seen.add(key)
            answers.append(a)
    return dict(format=S.FORMAT, columns=columns, answers=answers)


def document(doc, notes, rows, answers_sha=None):
    """the notes, then the frozen scorer's tables."""
    return notes + "\n---\n\n" + S.render(S.build(doc, rows, answers_sha=answers_sha), rows)


def rows_of(trial):
    if not trial:
        return S.load_rows()
    return {i: dict(r, cal={}) for i, r in {**T.trial_rows(), **O.trial_rows()}.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name, _ in READERS:
        ap.add_argument(f"--{name}", required=True)
        ap.add_argument(f"--{name}-rulings")
    ap.add_argument("--answers", required=True)
    ap.add_argument("--notes", required=True)
    ap.add_argument("--document")
    ap.add_argument("--trial", action="store_true")
    args = ap.parse_args(argv)
    if args.document and args.trial:
        raise SystemExit("refused: the scorer's tables need the rows' own fields; no --document with --trial")
    try:
        same_model([getattr(args, name) for name, _ in READERS])
        docs, notes = [], []
        with tempfile.TemporaryDirectory() as tmp:
            for name, reader in READERS:
                a, n = Path(tmp) / f"{name}.json", Path(tmp) / f"{name}.md"
                cmd = [sys.executable, str(ROOT / reader[0]), *reader[1:], getattr(args, name), "--answers", str(a),
                       "--notes", str(n)] + (["--trial"] if args.trial else [])
                rulings = getattr(args, f"{name}_rulings")
                cmd += ["--rulings", rulings] if rulings else []
                done = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
                if done.returncode:
                    raise A.Refused(f"the {name} run: {done.stderr.strip().splitlines()[-1]}")
                docs.append(json.loads(a.read_text(encoding="utf-8")))
                notes.append(n.read_text(encoding="utf-8"))
        doc = join(docs)
        rows = rows_of(args.trial)
        text = "\n".join([notes[0]] + [n.split("\n", 2)[2] for n in notes[1:]])
        data = (json.dumps(doc, indent=1, allow_nan=False) + "\n").encode()
        try:
            S.evaluate(json.loads(data), rows)
            page = document(json.loads(data), text, rows, S.sha256(data)) if args.document else None
        except S.Refused as e:
            raise A.Refused(f"the scorer refuses the joined answers: {e}") from None
    except A.Refused as e:
        raise SystemExit(f"refused: {e}") from None
    Path(args.answers).write_bytes(data)
    Path(args.notes).write_text(text, encoding="utf-8")
    if args.document:
        Path(args.document).write_text(page, encoding="utf-8")
    print(f"{len(doc['answers'])} answers joined")
    return 0


if __name__ == "__main__":
    sys.exit(main())
