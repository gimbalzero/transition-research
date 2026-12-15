"""Result 113, defaults check (R113.md R2.5): with every option off, the whole primary scorecard table (every job of
scorecard.jobs on the scorecard_k primary configuration, the seven audited columns) is bit-identical before and after
the Result 113 code changes.

    python validation/turbmom_r113_defaults.py --dump OUT.json [--jobs 4]     # run in a checkout; writes raw job results
    python validation/turbmom_r113_defaults.py                                # compares the two committed dumps -> .log

The two dumps are made on the same machine: `turbmom_r113_defaults_base.json` in a git worktree of main at 5402fa7
(this script copied into it), `turbmom_r113_defaults_head.json` in this checkout at the commit named in the log.
Floats are compared exactly (json round-trips IEEE doubles); run times are dropped.
"""
import argparse
import json
import os
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))


def _work(a):
    import turbmom_r106_common as C
    col, kind, case = a
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    _, r = C.SC._call(C.SC.resolve(C.COLS[col]), kind, case, dict(C.PRIMARY))
    r = C.jsonable(r)
    if r:
        r.pop("_sec", None)
    return f"{col}|{kind}|{case}", r


def dump(out, nproc):
    import turbmom_r106_common as C
    J = [(col, kind, case) for col in C.COLS for kind, case in C.SC.jobs(dict(C.PRIMARY))]
    with Pool(nproc, maxtasksperchild=1) as P:
        res = dict(P.imap_unordered(_work, J, chunksize=1))
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    Path(out).write_text(json.dumps(dict(commit=sha, jobs=res), sort_keys=True))


def compare():
    a = json.loads(HERE.with_name("turbmom_r113_defaults_base.json").read_text())
    b = json.loads(HERE.with_name("turbmom_r113_defaults_head.json").read_text())
    print("Result 113 defaults check: primary scorecard table, options off, before and after the code changes")
    print(f"base commit {a['commit'][:7]} (main before Result 113), head commit {b['commit'][:7]}")
    ja, jb = a["jobs"], b["jobs"]
    print(f"jobs: base {len(ja)}, head {len(jb)}, common {len(set(ja) & set(jb))}")
    diff = [k for k in sorted(set(ja) | set(jb)) if ja.get(k) != jb.get(k)]
    none = sum(1 for k in ja if ja[k] is None)
    print(f"jobs with no solver on the path (None in both): {none}")
    print(f"jobs that differ: {len(diff)}")
    for k in diff:
        print("   DIFFERS " + k)
    print("verdict: " + ("BIT-IDENTICAL" if not diff else "NOT IDENTICAL"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    dump(a.dump, a.jobs) if a.dump else compare()
