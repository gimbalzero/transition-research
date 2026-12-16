#!/usr/bin/env python3
"""Path trace for the constants registry: which turbmom functions the scorecard executes for one rule.

Runs every scorecard job kind of the rule (src/turbmom/scorecard.py, mode 'fast' plus the marched wake and the
high-Re boundary layer, one case per geometry) under a profile hook and records each Python function of
src/turbmom that is entered.  Results of the jobs are discarded and never printed.  Lambdas and generator
expressions are attributed to their enclosing function.  Output: reports/turbmom_ops/constants/<rule>_path.json,
which tools/constants.py reads (every traced function must be scanned or listed as not scanned with a reason).

    python tools/constants_trace.py principle          # about 10 minutes on 4 cores (the high-Re BL is the longest)
    python tools/constants_trace.py baseline_textbook  # the test ladder's textbook baseline (SPECS below)
"""
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOBS = [("parallel", "channel550"), ("parallel", "pipe1132"), ("parallel", "open_channel994"),
        ("parallel", "couette509"), ("kkh", "CP1"), ("zpg", None), ("apg", "b1n"), ("sim", "plane_jet"),
        ("sim", "round_jet"), ("sim", "plane_wake"), ("wakemarch", None), ("mix", 0.6), ("walljet", None),
        ("zpghi", None)]
# registries whose rule is not a scorecard MODELS name: the model spec the scorecard runs for them
SPECS = {"baseline_textbook": dict(path="sigma", closure="principle", ladder=dict(rule="textbook"))}


def _child(model, kind, case):
    sys.path.insert(0, str(ROOT / "src"))
    from turbmom import scorecard as SC
    cfg = dict(SC.FAST, wake_march=True, zpghi=True)
    src = str(ROOT / "src" / "turbmom")
    seen = set()

    def prof(frame, event, arg):
        if event == "call" and frame.f_code.co_filename.startswith(src):
            co = frame.f_code
            q = co.co_qualname.split(".<locals>.")
            q = [x for x in q if not x.startswith("<")] if any(x.startswith("<") for x in q) else q
            seen.add(f"{os.path.relpath(co.co_filename, ROOT)}:{'.'.join(q)}")
    from turbmom import numerics as NUM
    NUM.reset(record=True)          # the recorder is live in the runs that produced the bar (validation/turbmom_r106_common.py)
    sys.setprofile(prof)
    try:
        SC._job(dict(SPECS[model]) if model in SPECS else dict(SC.MODELS[model]), kind, case, cfg)
        ok = True
    except Exception as e:                                   # report, do not hide
        ok = repr(e)[:200]
    sys.setprofile(None)
    print(json.dumps(dict(ok=ok, functions=sorted(seen))))


def main(model):
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")

    def run(j):
        r = subprocess.run([sys.executable, __file__, "--child", model, j[0], json.dumps(j[1])], cwd=ROOT,
                           capture_output=True, text=True, env=env)
        return j, json.loads(r.stdout.strip().splitlines()[-1])
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(run, JOBS))
    bad = [(j, r["ok"]) for j, r in res if r["ok"] is not True]
    if bad:
        raise SystemExit(f"constants_trace: jobs failed: {bad}")
    funcs = sorted({f for _, r in res for f in r["functions"]})
    sha = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()[:16]
           for p in sorted({f.split(":")[0] for f in funcs})}
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    out = dict(rule=model, traced_at=head, source_sha256_16=sha,
               method="tools/constants_trace.py: src/turbmom/scorecard.py _job for each job kind (FAST cfg with "
                      "wake_march and zpghi), with the loop recorder on (numerics.reset(record=True), as in the "
                      "Result 106 runs that produced the bar), sys.setprofile on every Python call into src/turbmom",
               jobs=[[k, c] for k, c in JOBS], functions=funcs)
    p = ROOT / "reports/turbmom_ops/constants" / f"{model}_path.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(f"wrote {p.relative_to(ROOT)}: {len(funcs)} functions")


if __name__ == "__main__":
    if sys.argv[1] == "--child":
        _child(sys.argv[2], sys.argv[3], json.loads(sys.argv[4]))
    else:
        main(sys.argv[1])
