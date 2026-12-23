"""T-ID (stage 1) and T-ROT (stage 2) on real data: reports/turbmom_ops/b1d/v2_tid.md. Closed unless the judge has said GO for the stage.
Stage 1: --gate names a committed report in judge/ whose verdict line for stage one says GO.
Stage 2: the same for stage two, and screens/tid_stage1.txt ends in OPEN, COUNTED, and --audit names a committed report on that outcome that upholds it.
Output goes to screens/tid_stage1.txt and tid_stage2.txt, committed unedited."""
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "validation"))
WORD = {1: r"Stage one, T-ID", 2: r"Stage two, T-ROT"}


def committed(path):
    """Text of a file under reports/turbmom_ops/judge/ as committed at HEAD, or nothing if it is untracked, changed or elsewhere."""
    p = os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, "/")
    if not p.startswith("reports/turbmom_ops/judge/") or ".." in p:
        return ""
    if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", p], cwd=ROOT).returncode:
        return ""
    return subprocess.run(["git", "show", f"HEAD:{p}"], cwd=ROOT, capture_output=True, text=True).stdout


def allowed(stage, gate, audit):
    text = committed(gate) if gate else ""
    said = re.findall(rf"^- \*\*{WORD[stage]}: ([^*]+)\*\*", text, re.M)
    if len(said) != 1 or not re.match(r"GO( WITH CONDITIONS)?\b", said[0].strip()):
        return "no committed judge report that says GO for this stage"
    if stage == 2:
        out = os.path.join(HERE, "tid_stage1.txt")
        last = open(out).read().strip().splitlines()[-1] if os.path.exists(out) else ""
        if last != "T-ID OUTCOME: OPEN, COUNTED":
            return "stage one did not end in OPEN, COUNTED"
        a = committed(audit) if audit else ""
        if "tid_stage1" not in a or not re.search(r"^\*{0,2}VERDICT:? ?\*{0,2}:? ?\*{0,2}UPHELD", a, re.M):
            return "no committed audit that upholds stage one"
    return ""


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--stage", type=int, choices=(1, 2), required=True)
    a.add_argument("--gate")
    a.add_argument("--audit")
    a = a.parse_args()
    why = allowed(a.stage, a.gate, a.audit)
    if why:
        raise SystemExit("closed: " + why)
    from turbmom_v2_tid_common import DT, LRR, ROT, SSG, Problem, beside, brethouwer, outcome, shear_sources, show, stage_one, stage_two
    import numpy as np
    S = shear_sources()
    word, one, two = stage_one(S)
    if a.stage == 1:
        show("trend 1/Re_lambda", *(lambda p: (p, outcome(p)))(Problem(S)))
        show("trend 1/Re_lambda^2", *(lambda p: (p, outcome(p)))(Problem(S, trend=2)))
        print("\nBeside, no verdict")
        show("papers differ by a fixed offset only", Problem(S, wander=0.))
        show("shear numbers below 10 only", Problem(S).slow())
        show("without the log layer", Problem([s for s in S if s["name"] != "log layer"]))
        show("time step halved", Problem(S, dt=DT / 2))
        show("quadratic slow term free", Problem(S, extra=True))
        print("\nT-ID OUTCOME: " + word)
    else:
        named = [n for n in one["counts"] if n in two["counts"]]
        if not named:
            raise SystemExit("closed: no constant counts with both forms of the trend")
        read = {k: brethouwer(ROT, k) for k in ("mid", "low", "high")}
        word, bad, (both, c, p), notes = stage_two(S, read, one, named)
        for k, b in bad.items():
            print(f"S k/eps {k}: " + ("; ".join(b) or "no failure") + (f" (reported: {notes[k]})" if notes[k] else ""))
        print("fitted trend " + " ".join(f"{v:+.3f}" for v in both.trend(p)) + f"; chi2/dof {c/both.dof:.2f}; constants {np.round(p, 3)}")
        for n, q in (("this set", p), ("published SSG, linear part", SSG), ("published LRR", LRR)):
            print(f"   tests, {n}: " + ", ".join(f"{k} {v:.3f}" for k, v in beside(q).items()))
        print("T-ROT OUTCOME: " + word)
