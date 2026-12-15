"""Result 115, defaults check (R115.md §D): with the option off, every APG job of the four audited columns that have an
APG solver (the Principle, k-w 2006 at the default free stream and at Result 113's F4 setting, S-A, Result 61) on the
scorecard_k primary configuration is bit-identical at main a14199e and at the final Result 115 commit.

    python validation/turbmom_r115_defaults.py --dump OUT.json [--jobs 4]   # run in a checkout; writes raw job results
    python validation/turbmom_r115_defaults.py                              # compares the two committed dumps -> .log

`turbmom_r115_defaults_base.json` is made in a git worktree of main at a14199e (this script and
turbmom_r106_common.py from this branch copied into it); `turbmom_r115_defaults_head.json` in this checkout at the
commit named in the log.  Floats are compared exactly (json round-trips IEEE doubles); run times are dropped.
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
COLS = ("Principle", "k-w 2006", "S-A", "Result 61")
APG = ("b1n", "b2n", "m13n", "m16n", "m18n")
SETTINGS = {"default": {}, "F4": dict(kw_free=dict(kinf=1e-12, nutinf_rel=1.0))}


def _work(a):
    import turbmom_r106_common as C
    col, case, st = a
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    _, r = C.SC._call(C.SC.resolve(C.COLS[col]), "apg", case, dict(C.PRIMARY, **SETTINGS[st]))
    r = C.jsonable(r)
    if r:
        r.pop("_sec", None)
    return f"{col}|apg|{case}|{st}", r


def jobs():
    return [(col, case, st) for col in COLS for case in APG for st in (("default", "F4") if col == "k-w 2006" else ("default",))]


def dump(out, nproc):
    J = jobs()
    with Pool(nproc, maxtasksperchild=1) as P:
        res = dict(P.imap_unordered(_work, J, chunksize=1))
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=HERE.parent).stdout.strip()
    Path(out).write_text(json.dumps(dict(commit=sha, jobs=res), sort_keys=True))


def compare():
    a = json.loads(HERE.with_name("turbmom_r115_defaults_base.json").read_text())
    b = json.loads(HERE.with_name("turbmom_r115_defaults_head.json").read_text())
    print("Result 115 defaults check: every APG job of the four audited columns, option apg_clip off, before and after the code change")
    print(f"base commit {a['commit'][:7]} (main a14199e), head commit {b['commit'][:7]}")
    ja, jb = a["jobs"], b["jobs"]
    print(f"jobs: base {len(ja)}, head {len(jb)}, common {len(set(ja) & set(jb))}")
    err = [k for k in ja if not ja[k] or "error" in ja[k]]
    print(f"jobs with no result or an error: {len(err)}" + ("" if not err else ": " + ", ".join(sorted(err))))
    diff = [k for k in sorted(set(ja) | set(jb)) if ja.get(k) != jb.get(k)]
    print(f"jobs that differ: {len(diff)}")
    for k in diff:
        print("   DIFFERS " + k)
    print("verdict: " + ("BIT-IDENTICAL" if not diff and not err and len(ja) == len(jb) == len(jobs()) else "NOT IDENTICAL"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    dump(a.dump, a.jobs) if a.dump else compare()
