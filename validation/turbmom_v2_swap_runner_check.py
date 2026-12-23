"""Does the runner of Tests 1 and 2 (b1d/screens/swap_run.py) read the real files' formats correctly? On made-up files only.
The two fast papers' files are written here with known contents; T-ID's loader reads the other sources from links and their values are not used."""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "reports", "turbmom_ops", "b1d", "screens")]
import numpy as np
import swap_run
import turbmom_v2_tid_common as tid
from turbmom_v2_broken_assumption import linear_theory, needed
from turbmom_v2_swap_common import exact, lump, march, rapid
from turbmom_v2_swap_rehearsal import ST, make

REAL = tid.DATA
SHEAR = "rotating_homogeneous_shear_brethouwer2005"


def write(root, runs, mix=None):
    """runs: b, x, rapid (11, 22, 12) by name. mix: a deliberate mistake in the files."""
    for d in os.listdir(REAL):
        if d not in ("agard_ar345_homogeneous", SHEAR):
            os.symlink(os.path.join(REAL, d), os.path.join(root, d))
    a = os.path.join(root, "agard_ar345_homogeneous")
    os.makedirs(os.path.join(a, "HOM25")); os.makedirs(os.path.join(root, SHEAR))
    for d in os.listdir(os.path.join(REAL, "agard_ar345_homogeneous")):
        if d != "HOM25":
            os.symlink(os.path.join(REAL, "agard_ar345_homogeneous", d), os.path.join(a, d))
    s = runs["lee"]
    six = lambda v: "".join(f"  {c: .8E}" for c in v[:5]) + f"\n  {v[5]: .8E}\n"
    with open(os.path.join(a, "HOM25", "moonlee.dat"), "w") as f:
        f.write("%  made-up file\n")
        for i, t in enumerate(s["t"]):
            k = .09 * np.exp(.1 * t)                   # any energy: it must drop out
            b, R, e = s["b"][i], s["rapid"][i] * 10 * k, s["x"][i] * k * 10
            full = lambda v: np.array([v[0], v[2], .001, v[1], -.001, -v[0] - v[1]])
            if mix == "axes":                          # gradient and span exchanged in the rapid part
                R = np.array([R[0], -R[0] - R[1], R[2]])
            f.write(f" FIELD ID\n SHC{i}\n TIME STEP :\n   {i}\n FLUID\n   1.73089E-03\n TOTAL SHEAR\n   {t:.5E}\n Ui,j\n   0.0 0.0 0.0\n   10.0 0.0 0.0\n Rij\n"
                    + six(2 * k * (full(b) + np.array([1, 0, 0, 1, 0, 1]) / 3)) + " dRij/dt\n" + six(np.full(6, 9.)) + " RPSij\n" + six(full(R)) + " SPSij\n" + six(np.full(6, 7.))
                    + " Dij\n" + six(np.array([.9, .1, 0, .5, 0, .6]) * e) + " bij\n" + six(full(b)) + " dij\n" + six(np.full(6, 5.)) + "\n")
    rows, en = ["quantity,R,series,St,value"], ["R,series,St,k_over_k0,Sk_over_eps_low,Sk_over_eps_high,source"]
    for c in "AB":
        s = runs[f"Brethouwer +0.0 {c}"]
        for t, b, R, x in zip(s["t"], s["b"], s["rapid"], s["x"]):
            v = dict(K=1., b11=b[0], b22=-b[0] - b[1], b33=b[1], b13=b[2], rapid11=R[0], rapid33=R[1], rapid13=R[2], slow11=7., slow33=7., slow13=7.)
            if mix == "axes":
                v["rapid33"] = -R[0] - R[1]
            rows += [f"{q},0,{c},{t:g},{w:.8f}" for q, w in v.items()] + [f"rapid13,-1,{c},{t:g},99"]
            if t > 0:
                en.append(f"0,{c},{t:g},1.0,{1/x:.8f},{1/x:.8f},made-up")
    open(os.path.join(root, SHEAR, "shear.csv"), "w").write("\n".join(rows) + "\n")
    open(os.path.join(root, SHEAR, "energy.csv"), "w").write("\n".join(en) + "\n")


def start(runs):
    """S t 0 as in the real files: S k/eps 18 for Brethouwer (the loader's value), rapid part exact. The made-up drift acts from the first instant."""
    for s in runs.values():
        s["rapid"][0] = [0, 0, .4]
        if s["name"] != "lee":
            s["x"][0] = 1 / 18


def through(runs, mix=None):
    with tempfile.TemporaryDirectory() as d:
        write(d, runs, mix)
        tid.DATA = d
        try:
            return swap_run.load()
        finally:
            tid.DATA = REAL


if __name__ == "__main__":
    drift = np.vstack([[0., 24 / 7, 0.], [needed(B, F) for B, F, _ in linear_theory(ST[1:])]])
    fast = ("lee", "Brethouwer +0.0 A", "Brethouwer +0.0 B")
    quiet = lambda s: None
    # known answers, no noise: the runner's own constants, with the fault in one place only
    model = lambda s, b: rapid(b, swap_run.TID)
    moved = lambda s, b: rapid(b, np.array([0., 0., *[np.interp(s, ST, drift[:, j]) for j in range(3)]]))
    def clean(R, k12):
        out = {}
        for n, T, dt, sk in (("lee", 16, 2., 16.8), (fast[1], 8, 2., 18.), (fast[2], 12, 2., 18.)):
            t = np.arange(0, T + 1, dt)
            L = lambda b: lump(b, 1 / sk, swap_run.TID) * np.array([1, 1, k12])
            b = march(np.zeros(3), t, lambda s, q: (exact(q, 1 / sk) + R(s, q) + L(q)) / 2)
            out[n] = dict(t=t, b=b, x=np.full(len(t), 1 / sk), rapid=np.array([R(s, q) for s, q in zip(t, b)]))
        return out
    known = clean(moved, 1.)
    print("Known answers, no noise, through the files:")
    print("   rapid part drifts as linear theory asks, nothing else wrong:", swap_run.test_one(through(known), quiet))
    print("   the same file with gradient and span exchanged in the rapid part:", swap_run.test_one(through(known, "axes"), quiet))
    print("   loss of b12 ten times too fast, nothing else wrong:", swap_run.test_one(through(clean(model, 10.)), quiet))
    print("   nothing wrong:", swap_run.test_one(through(clean(model, 1.)), quiet))
    print("   Test 2 with the drift:", swap_run.test_two(through(known), quiet), "; with constants:", swap_run.test_two(through(clean(model, 1.)), quiet))
    print("Noisy sets of the rehearsal (law LRR or like it, constants not refitted here):")
    for world in ("rapid", "none"):
        names, worst = [], 0.
        for seed in range(7000, 7006, 2):
            runs = {s["name"]: s for s in make(world, seed, drift) if s["name"] in fast}
            start(runs)
            if world == "none":                        # no fault for the runner's own constants: measured rapid part = its model on the measured b
                for s in runs.values():
                    s["rapid"] = np.array([rapid(b, swap_run.TID) for b in s["b"]])
                    s["rapid"][0] = [0, 0, .4]
            got = through(runs)
            for a, b in zip(fast, ("HOM25", *fast[1:])):
                for q, w in (("b", "b"), ("x", "x"), ("R", "rapid")):
                    worst = max(worst, abs(got[b][q] - runs[a][w]).max())
            names.append(swap_run.test_one(got, quiet))
        print(f"world '{world}', three sets through the files: outcomes {names}; largest difference between what was written and what was read, b, x and R by component: {worst:.0e}")
    runs = {s["name"]: s for s in make("rapid", 7000, drift) if s["name"] in fast}
    start(runs)
    good, bad = through(runs), through(runs, "axes")
    print(f"gradient and span exchanged in the files: read back differently by {max(abs(good[n]['R'] - bad[n]['R']).max() for n in good):.2f}")
    print("Test 2 on the noisy rapid world:")
    print("   " + swap_run.test_two(good, quiet) + "; Y(2)/Y(8) of the drift put in: " + f"{np.interp(2, ST, drift[:, 1]) / np.interp(8, ST, drift[:, 1]):.2f}")
    runs["lee"]["rapid"] = runs["lee"]["rapid"] + np.array([0, 0, .03])
    try:
        through(runs)
        print("start check: NOT WORKING")
    except SystemExit as e:
        print(f"start check: {e}")
