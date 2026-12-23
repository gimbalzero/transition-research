#!/usr/bin/env python3
"""The second k-epsilon code against the sealed free-shear records, without showing a value.  The rules are fixed in
reports/turbmom_ops/b1d/launch_ke_free.md ("Comparison of the second code").

    python tools/b1d_ke_second_compare.py --records RUN/ke_records --ledger RUN/ke_runs.jsonl --out SEALED      # trial
    ... --run-rows                                                                              # the five rows

With --run-rows the second code solves frozen cases with the published constants: only with the permission of the launch
(tools/b1d_run_rows.py require_permission: this checkout, its commit, the model "ke", the output directory SEALED).

Printed per row: the relative difference and "agrees" or "does not agree".  Nothing else of either code: the second
code's own output is thrown away at the file descriptors, its values go to SEALED/second_<flow>.json, whose hash is
printed.  SEALED/compare.json holds the verdicts (no value) for tools/b1d_ke_join.py.  A row is compared once: a row
with a verdict is never solved again.  The first code is not run.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import math
import os
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_ke_answers as A  # noqa: E402
import b1d_ke_rows as T  # noqa: E402

LIMIT = 1e-3
MIXING = ("not compared: only the jets and the wake are single-code; the mixing layer has its agreeing second code "
          "under published constants on r = 0.3 (reports/turbmom_ops/b1d/launch_ke_free.md)")
NOT_COMPARED = {"mixing_r0": MIXING, "mixing_r06": MIXING}      # the scope, fixed before any comparison
SOURCES = ("src/turbmom/b1d_ke_second_shear.py", "src/turbmom/b1d_second.py", "tools/b1d_ke_second_compare.py")


class Refused(Exception):
    pass


def verdict(first, second, settled):
    """(agrees, relative difference or None, why).  Only two finite numbers, a settled second code and a finite
    difference of at most LIMIT agree."""
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
    if not number(first) or first == 0:
        return False, None, "no value in the record"
    if not number(second):
        return False, None, "the second code gave no value"
    d = second / first - 1
    if not math.isfinite(d):
        return False, None, "no finite difference"
    if settled is not True:
        return False, d, "the second code did not settle"
    if not abs(d) <= LIMIT:
        return False, d, "more than 0.1 %"
    return True, d, ""


@contextlib.contextmanager
def silent():
    """nothing reaches the screen or a log, whatever library writes it."""
    sys.stdout.flush()
    sys.stderr.flush()
    keep = [os.dup(1), os.dup(2)]
    null = os.open(os.devnull, os.O_WRONLY)
    try:
        os.dup2(null, 1)
        os.dup2(null, 2)
        with warnings.catch_warnings(), open(os.devnull, "w") as sink, contextlib.redirect_stdout(sink), \
                contextlib.redirect_stderr(sink):
            warnings.simplefilter("ignore")
            yield
    finally:
        os.dup2(keep[0], 1)
        os.dup2(keep[1], 2)
        for fd in [null, *keep]:
            os.close(fd)


def run_second(flow):
    """(value, settled, everything the second code returned).  A failure is (None, False, its type only)."""
    import numpy as np
    from turbmom import b1d_ke_second_shear as second
    try:
        with silent(), np.errstate(all="ignore"):
            got = second.solve(flow, dict(second.PUBLISHED))
    except Exception as e:                                    # its message may hold numbers: the type only
        return None, False, dict(failed=type(e).__name__)
    return float(got["S"]), bool(got["settled"]), json.loads(json.dumps(got, default=float))


def write(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=1, sort_keys=True, default=float) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def records(folder, ledger, rows, trial):
    """[(row id, row, record, provenance, sha256)], each record the one its run list sealed."""
    sealed = {}
    for line in Path(ledger).read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if e["event"] == "written" and len(e["rows"]) == 1:
            sealed.setdefault(e["rows"][0], set()).add(e["record_sha256"])
    out = {}
    for path in sorted(Path(folder).glob("free_*.json")):
        data = path.read_bytes()
        rec, digest = json.loads(data), hashlib.sha256(data).hexdigest()
        if rec["format"] != T.FORMAT or rec["model"] != T.MODEL or rec["trial"] != trial:
            raise Refused(f"{path.name}: not a {'trial' if trial else 'row'} record of this column")
        for rid, row in rec["rows"].items():
            if rid not in rows or rid in out or "altered_model" in row:
                raise Refused(f"{path.name}: row {rid} does not belong to this set")
            if digest not in sealed.get(rid, ()):
                raise Refused(f"{path.name}: not the record the run list sealed")
            out[rid] = (rid, rows[rid], row, rec["provenance"], digest)
    if set(out) != set(rows):
        raise Refused(f"{len(set(rows) - set(out))} rows have no record")
    return [out[rid] for rid in rows]


def compare(entry, out, hashes):
    rid, row, record, prov, digest = entry
    flow = "mixing_r03" if rid.startswith("trial.") else rid.split(".")[-1]
    sealed = out / f"second_{flow}.json"
    if sealed.exists():
        kept = json.loads(sealed.read_text(encoding="utf-8"))
        if kept["record_sha256"] != digest:
            raise Refused(f"{sealed.name}: a comparison with another record; a row is compared once")
        return kept["verdict"], sealed, True
    try:
        answer = A.free_answer(rid, row, record, prov, None)
        start = answer["solves"]["main"]["starts"][0]
        first = start["values"][1] if answer["status"] == "turbulent" else None
        state = answer["status"]
    except Exception as e:                                    # its message may hold numbers: the type only
        raise Refused(f"{rid}: the record cannot be read ({type(e).__name__})") from None
    value, settled, full = None, False, None
    if flow in NOT_COMPARED:
        result = dict(compared=False, follows_flow=False, agrees=False, difference=None, why=NOT_COMPARED[flow])
    elif state != "turbulent":
        result = dict(compared=False, follows_flow=False, agrees=False, difference=None,
                      why="not compared: the first code's row has no accepted value and keeps its status")
    else:
        value, settled, full = run_second(flow)
        agrees, d, why = verdict(first, value, settled)
        result = dict(compared=True, follows_flow=True, agrees=agrees, difference=d, why=why)
    result.update(flow=row["flow"], record_sha256=digest)
    write(sealed, dict(row_id=rid, record_sha256=digest, sources=hashes, second=full, value=value, verdict=result))
    return result, sealed, False


def line(rid, r):
    if not r["compared"]:
        return f"{rid}: {r['why']}"
    d = "none" if r["difference"] is None else f"{r['difference']:+.1e}"
    return f"{rid}: relative difference {d}: " + ("agrees" if r["agrees"] else f"does not agree ({r['why']})")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--records", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--run-rows", action="store_true")
    args = ap.parse_args(argv)
    rows = T.free_rows(args.run_rows)
    if args.run_rows:
        T.R.require_permission(args, [T.MODEL], list(rows), rows)
    try:
        hashes = {f: (T.R.committed(ROOT, f) if args.run_rows else hashlib.sha256((ROOT / f).read_bytes()).hexdigest())
                  for f in SOURCES}
        entries = records(args.records, args.ledger, rows, not args.run_rows)
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        if args.run_rows:
            from turbmom import b1d_ke_second_shear as second
            second.SEALED = True
        print("Second k-epsilon code against the records " + ("(rows)" if args.run_rows else "(trial)") + " ["
              + "; ".join(f"{f} sha256:{h[:16]}" for f, h in hashes.items()) + "]", flush=True)
        verdicts = {}
        for entry in entries:
            verdicts[entry[0]], sealed, again = compare(entry, out, hashes)
            write(out / "compare.json", dict(trial=not args.run_rows, limit=LIMIT, rows=verdicts))
            print(line(entry[0], verdicts[entry[0]]) + (" [compared before; not run again]" if again else ""),
                  flush=True)
            print(f"    sealed {sealed.name} sha256 {hashlib.sha256(sealed.read_bytes()).hexdigest()}", flush=True)
    except Refused as e:
        raise SystemExit(f"refused: {e}") from None
    return 0


if __name__ == "__main__":
    sys.exit(main())
