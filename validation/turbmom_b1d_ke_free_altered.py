#!/usr/bin/env python3
"""Plane jet, round jet and plane wake with an ALTERED model (turbmom_b1d_ke_free_altered.json: NOT Launder-Sharma, no
result): the launch path of the runner and of the reader, two starts, the grids and the residual and positivity
conditions on those flows.  Printed: statuses, grids, relative differences.  No spreading rate is printed and no target
is read.  Needs committed sources (the runner refuses others)."""
import json
import sys
import tempfile
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_ke_rows as T  # noqa: E402
import b1d_ke_answers as A  # noqa: E402


def args(out, index):
    return type("A", (), dict(out=out, index=index, free=True, altered=True, run_rows=False,
                              ledger=str(ROOT / T.LEDGER), repeat_of=None, reason=None))()


def part(job):
    out, index = job
    try:
        T.run_part(args(out, index), index)
    except Exception as e:                              # printed, never dropped
        return f"{type(e).__name__}: {str(e)[:300]}"
    return None


def relative(a, b):
    return f"{b / a - 1:+.1e}"


def main():
    given = json.loads((ROOT / T.ALTERED).read_text(encoding="utf-8"))
    hashes = {f: T.R.committed(ROOT, f)[:16] for f in ("src/turbmom/b1d_free.py", T.OWN_FREE)}
    print(f"Altered model (CMU {given['CMU']}, C2 {given['C2']}; not Launder-Sharma) on the jets and the wake "
          f"[solver " + "; ".join(f"{f} sha256:{h}" for f, h in hashes.items()) + "]", flush=True)
    with tempfile.TemporaryDirectory() as out:
        with Pool(3) as pool:
            failed = pool.map(part, [(out, i) for i in range(3)], chunksize=1)
        for i, flow in enumerate(T.ALTERED_FLOWS):
            if failed[i]:
                print(f"{flow}: no record: {failed[i]}")
                continue
            rec = json.loads(T.part_path(out, i, "free").read_text())["rows"][f"altered.{flow}"]
            starts = rec["solves"]["main"]["starts"]
            r = rec["scaled_residual"]
            print(f"{flow}: solver status of the starts {[s.get('solver_status') for s in starts]}")
            for s in starts:
                if "values" in s:
                    print(f"  start {s['start']}: grids {s['grids']}, second against first {relative(*s['values'])}, "
                          f"tighter against it {relative(s['values'][1], s.get('value_tight', s['values'][1]))}")
                else:
                    print(f"  start {s['start']}: {s.get('attempts')}")
            if all("values" in s for s in starts):
                print(f"  start 2 against start 1: {relative(starts[0]['values'][1], starts[1]['values'][1])}")
            for f in rec.get("finer_grids", {}).get("main", []):
                v = [x for x in f["values"] if x is not None]
                print(f"  finer grids, start {f['start']}: {f['grids']} steps "
                      f"{[relative(a, b) for a, b in zip(v, v[1:])]} labels {f['labels']}")
            print(f"  largest accepted residual {max(r['largest_accepted_by_grid'].values()):.1e}; refused "
                  f"{r['refused']}; non-positive: accepted {r['non_positive_nodes']}, solves "
                  f"{r['solves_with_non_positive_nodes']}")
        if not any(failed):
            doc, _ = A.build_free(out, altered=True)
            print("reader and scorer: " + ", ".join(f"{a['row_id']} {a['status']}" for a in doc["answers"]))


if __name__ == "__main__":
    main()
