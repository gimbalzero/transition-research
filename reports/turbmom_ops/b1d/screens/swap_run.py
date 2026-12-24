"""Tests 1 and 2 of reports/turbmom_ops/b1d/v2_broken_assumption.md on real data, to the letter of condition C1 (judge/v2_swap_test_gate.md).
    python swap_run.py --test 1     output: screens/swap_test1.txt, committed unedited
    python swap_run.py --test 2     refused until swap_test1.txt is committed
Checked beforehand on made-up files: validation/turbmom_v2_swap_runner_check.py."""
import argparse
import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "validation"))
import numpy as np
import turbmom_v2_swap_common as swap
import turbmom_v2_tid_common as tid

TID = np.array([3.53, 0., .36, .97, .69])              # T-ID's whole-list set, trend 1/Re_lambda, as printed
PAPERS = {"HOM25": ("HOM25",), "Brethouwer R = 0": ("Brethouwer +0.0 A", "Brethouwer +0.0 B")}


class Watch:
    """numpy for swap_common with a clip that remembers whether it ever acted. The rule's code is not touched."""
    acted = False

    def __getattr__(self, name):
        return getattr(np, name)

    def clip(self, a, lo, hi):
        out = np.clip(a, lo, hi)
        Watch.acted |= bool(np.any(out != a))
        return out


def load():
    """b and x from T-ID's loader; R = rapid part over S k as (11, 22, 12), 1 stream, 2 gradient."""
    src = {s["name"]: s for s in tid.shear_sources()}
    runs = {n: dict(t=src[n]["t"], b=src[n]["b"], x=src[n]["x"]) for p in PAPERS.values() for n in p}
    txt = open(os.path.join(tid.DATA, "agard_ar345_homogeneous/HOM25/moonlee.dat")).read().split("FIELD ID\n")[1:]

    def block(s, key):                                 # 11 12 13 22 23 33
        v = []
        for w in re.split(rf"\n ?{key} *:?\n", s)[1].split():
            if not tid.NUM.match(w):
                break
            v.append(float(w))
        return np.array(v[:6])
    txt = [s for s in txt if "TOTAL SHEAR" in s]
    st = np.array([block(s, "TOTAL SHEAR")[0] for s in txt])
    k = np.array([block(s, "Rij")[[0, 3, 5]].sum() / 2 for s in txt])
    rps = np.array([block(s, "RPSij") for s in txt])
    runs["HOM25"]["R"] = rps[:, [0, 3, 1]] / (10 * k[:, None])
    assert np.array_equal(st, runs["HOM25"]["t"])
    path = os.path.join(tid.DATA, "rotating_homogeneous_shear_brethouwer2005/shear.csv")
    val = {(r["quantity"], r["series"], float(r["St"])): float(r["value"]) for r in csv.DictReader(l for l in open(path) if l[0] != "#") if float(r["R"]) == 0}
    for a in "AB":
        run = runs[f"Brethouwer +0.0 {a}"]
        run["R"] = np.array([[val[q, a, s] for q in ("rapid11", "rapid33", "rapid13")] for s in run["t"]])
    for n, run in runs.items():
        if run["t"][0] != 0 or np.max(abs(run["R"][0] - [0, 0, .4])) > .02:
            raise SystemExit(f"STOP: {n}: rapid part at S t 0 is not (0, 0, 0.4) within 0.02")
    return runs


def test_one(runs, say=print):
    swap.np, Watch.acted = Watch(), False
    names = []
    say("Rapid part at S t 0 within 0.02 of (0, 0, 0.4) in all three runs")
    for p, members in PAPERS.items():
        name, (e0, eR, eL) = swap.read([runs[n] for n in members], TID)
        names.append(name)
        say(f"{p:17s} T-ID's set: e0 {e0:.4f}  eR {eR:.4f}  eL {eL:.4f}   eR/e0 {eR/e0:.2f}  eL/e0 {eL/e0:.2f}   name: {name}")
    say(f"clip at 0.7 active with T-ID's set: {'YES' if Watch.acted else 'no'}")
    common = names[0] if names[0] == names[1] else "not decided"
    say(f"common name: {common}")
    out = "rapid" if common == "rapid" else "not decided"
    for p, members in PAPERS.items():
        for n, g in (("SSG, linear part", tid.SSG), ("LRR", tid.LRR)):
            name, e = swap.read([runs[m] for m in members], g)
            say(f"   no vote: {p:17s} {n:17s} e0 {e[0]:.4f}  eR {e[1]:.4f}  eL {e[2]:.4f}   {name}")
    say(f"clip at 0.7 ever active: {'YES' if Watch.acted else 'no'}")
    say("TEST 1 OUTCOME: " + out)
    return out


def test_two(runs, say=print):
    """Y = -1.5 phi_33/b_12, phi_33 = -(R11 + R22). Range: reading error 0.004 on every digitised value (Brethouwer)."""
    low, high = [], []
    for n, run in runs.items():
        t, b, R = run["t"], run["b"], run["R"]
        e = 0. if n == "HOM25" else .004
        Y = {}
        for s in (2., 8.):
            i = list(t).index(s)
            v = [1.5 * (R[i, 0] + R[i, 1] + a * 2 * e) / (b[i, 2] + c * e) for a in (-1, 0, 1) for c in (-1, 0, 1)]
            Y[s] = (v[4], min(v), max(v))
        for i, s in enumerate(t):
            if s >= 2:
                say(f"   {n:18s} S t {s:4.0f}  X {(R[i,0]-R[i,1])/(2*b[i,2]):6.2f}  Y {1.5*(R[i,0]+R[i,1])/b[i,2]:6.2f}  b33 {-b[i,0]-b[i,1]:+.3f}")
        q, lo, hi = Y[2.][0] / Y[8.][0], Y[2.][1] / Y[8.][2], Y[2.][2] / Y[8.][1]
        low.append(lo); high.append(hi)
        say(f"{n:18s} Y(2)/Y(8) = {q:.2f}, range {lo:.2f} to {hi:.2f}: " + ("at least 1.5" if lo >= 1.5 else "at most 1.1" if hi <= 1.1 else "undecided"))
    out = "holds" if min(low) >= 1.5 else "against" if max(high) <= 1.1 else "undecided"
    say("TEST 2 OUTCOME: " + out)
    return out


def committed(path):
    p = os.path.relpath(path, ROOT)
    return subprocess.run(["git", "cat-file", "-e", f"HEAD:{p}"], cwd=ROOT, capture_output=True).returncode == 0 and \
        subprocess.run(["git", "diff", "--quiet", "HEAD", "--", p], cwd=ROOT).returncode == 0


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--test", type=int, choices=(1, 2), required=True)
    a = a.parse_args()
    out = [os.path.join(HERE, f"swap_test{i}.txt") for i in (1, 2)]
    code = [os.path.abspath(__file__)] + [os.path.join(ROOT, "validation", f) for f in ("turbmom_v2_swap_common.py", "turbmom_v2_tid_common.py")]
    if not all(map(committed, code)):
        raise SystemExit("closed: runner or shared code not committed")
    if os.path.exists(out[a.test - 1]):
        raise SystemExit("closed: this test has already been run")
    if a.test == 2 and not committed(out[0]):
        raise SystemExit("closed: Test 1's output is not committed")
    lines = []
    try:
        (test_one if a.test == 1 else test_two)(load(), lambda s: lines.append(s))
    except BaseException as e:
        lines.append(f"STOPPED: {type(e).__name__}: {e}")
        raise
    finally:
        open(out[a.test - 1], "w").write("\n".join(lines) + "\n")
        print("\n".join(lines))
