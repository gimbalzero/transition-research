"""Result 106: MACHINE OR DRIFT procedure (R106.md).  For every row whose R0 value differs from the committed JSON value
by more than a relative 1e-9 (turbmom_r106_R0.json 'machine_diff'), its job is re-run at the base commit on the same
machine (a temporary git worktree of the base commit, the scorer's own job with the primary cfg, nothing recorded).
Equal bit for bit to R0: the difference is the machine or a code change between the JSON's commit and the base
commit; MACHINE OR DRIFT is a note on the cell and every shift is still measured against R0.  Different: a default has
changed and the session must stop (nothing is reported from the changed code).

    python validation/turbmom_r106_machine.py [--jobs 4]   -> .log, .json
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402

CHILD = r'''
import json, sys
sys.path.insert(0, sys.argv[1] + "/src")
from multiprocessing import Pool
from turbmom import scorecard as SC
COLS = {"Principle": "principle", "k-w 2006": "komega", "S-A": "sa", "Result 61": "r61", "K1": "k1",
        "K2 c1.0": SC.k2(1.0), "K2B c1.0": SC.k2(1.0, damped=True)}
cfg = dict(SC.FULL, **SC.KL_CFG, zpghi=True, mix_rm=True)
jobs = json.loads(sys.argv[2])
def one(j):
    col, kind, case = j
    case = None if case == "None" else (float(case) if kind == "mix" else case)
    return j, SC._call(SC.resolve(COLS[col]), kind, case, cfg)[1]
with Pool(int(sys.argv[3])) as p:
    out = p.map(one, jobs)
raw = {}
for (col, kind, case), r in out:
    case = None if case == "None" else (float(case) if kind == "mix" else case)
    raw.setdefault(col, {})[(kind, case)] = r
print(json.dumps({col: {k: v[0] for k, v in SC.values(rr).items()} for col, rr in raw.items()}))
'''


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    J0 = C.load("R0")
    diff = J0["machine_diff"]
    L = []
    P = lambda s="": (print(s), L.append(s))
    P("Result 106: MACHINE OR DRIFT procedure (R0 against the committed JSON values, relative 1e-9)")
    P(f"base commit {C.BASE_COMMIT}")
    jobs, rows = [], []
    for col, keys in diff.items():
        for k in keys:
            j = C.job_of(k)
            if j is None:                                   # ratio row: re-run both S jobs
                for kk in (("sim", "plane_jet"), ("sim", "round_jet"), ("sim", "plane_wake")):
                    if [col, kk[0], str(kk[1])] not in jobs:
                        jobs.append([col, kk[0], str(kk[1])])
            elif [col, j[0], str(j[1])] not in jobs:
                jobs.append([col, j[0], str(j[1])])
            rows.append((col, k))
    out = dict(rows=rows, base={}, verdict={})
    if not rows:
        P("every R0 value equals its committed JSON value within 1e-9: no base-commit re-run needed; no MACHINE OR DRIFT note")
    else:
        for col, k in rows:
            P(f"   differs: {col} {k}")
        with tempfile.TemporaryDirectory() as td:
            wt = Path(td) / "base"
            subprocess.run(["git", "worktree", "add", "--detach", str(wt), C.BASE_COMMIT], cwd=C.ROOT, check=True,
                           capture_output=True)
            try:
                res = subprocess.run([sys.executable, "-c", CHILD, str(wt), json.dumps(jobs), str(a.jobs)], cwd=wt,
                                     capture_output=True, text=True, check=True)
            finally:
                subprocess.run(["git", "worktree", "remove", "--force", str(wt)], cwd=C.ROOT, capture_output=True)
        base = json.loads(res.stdout.strip().splitlines()[-1])
        P("")
        P("base-commit re-run against R0 (bit for bit):")
        for col, k in rows:
            b = base.get(col, {}).get(k)
            r0 = J0["values"][col][k][0]
            same = (b == r0) or (b != b and r0 != r0)
            out["base"].setdefault(col, {})[k] = b
            out["verdict"].setdefault(col, {})[k] = "MACHINE OR DRIFT" if same else "DEFAULT CHANGED"
            P(f"   {col} {k}: R0 {r0!r}, base commit {b!r} -> " + ("MACHINE OR DRIFT (note)" if same
                                                                     else "DEFAULT CHANGED: stop, fix, restart"))
    (C.V / "turbmom_r106_machine.log").write_text("\n".join(L) + "\n")
    (C.V / "turbmom_r106_machine.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
