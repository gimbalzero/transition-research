"""Check of tools/hst_stationary_readings.py on made-up records of raw samples (no simulation, no sealed file).
Raw samples: k(t) fluctuates (log-normal, 0.25), every ratio of the eddies fluctuates about a true state with an independent, correlated deviation; L and eps/(S k)
have their own deviations, so L is measured directly and is not tied to the budget sample by sample.  A mode uniform along x and y holds a given share of k,
with its own dissipation and no pressure strain.  Five runs (A1, A2, E, A1c, Ec), S t 3000, a sample per shear time, an independent sample every 20."""
import contextlib
import csv
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), str(Path(__file__).resolve().parents[1] / "tools")]
import numpy as np

import hst_stationary_readings as hst
from turbmom_v2_hst_drift import records
from turbmom_v2_hst_rehearsal import BOX, SD, L_of, world

DELTA, NU = np.array([1., 1., 1., 0.]), 1e-3


def raw(q, L, x, k, share, R, ratio):
    """samples of the 24 raw terms from the eddies' ratios q (6), L (3), x = eps/(S k) (all n x ..), their k and the mode's share of the total k"""
    four = lambda d, c33, c12: np.stack([(d - c33) / 2, (-d - c33) / 2, c33, c12], 1)
    b = np.stack([q[:, 0], q[:, 1], -q[:, 0] - q[:, 1], q[:, 2]], 1)
    k = k[:, None]
    stress, rapid = 2 * k * (b + DELTA / 3), k * four(*q[:, 3:].T)
    dev = .3 * x[:, None] * b                                               # some unevenness of the dissipation
    eps, slow = k * (dev + 2 / 3 * x[:, None] * DELTA), k * (four(*L.T) + dev)
    m = np.array([ratio**2, 1, 0, -ratio]) if R == 0 else np.array([1, ratio**2, 0, -ratio])
    line = 2 * k * share / (1 - share) * m / (ratio**2 + 1)
    eline = 2 * NU * 4 * np.pi**2 * line
    return np.hstack([stress + line, rapid, slow, eps + eline, line, eline])


def campaign(true, shares, rng, f=.7, T=3000, apart=20):
    q = [true[i] + BOX * rng.normal(0, 1, 6) for i in range(3)]
    q, R, sh = q + [q[0], q[2]], (0., 0., -1., 0., -1.), (shares[0], shares[0], shares[1], shares[0], shares[1])
    n, st, ratio = records(5, T, apart, rng, 11), {}, rng.uniform(10, 25)
    sd = np.append(SD, [SD[3], SD[4], SD[5], .005]) * f * np.sqrt(T / apart)
    for i, name in enumerate(("A1", "A2", "E", "A1c", "Ec")):
        v = np.concatenate([q[i], L_of(q[i], R[i]), [-2 * q[i][2]]]) + n[i, :, :10] * sd
        z = raw(v[:, :6], v[:, 6:9], v[:, 9], .05 * np.exp(.25 * n[i, :, 10]), sh[i], R[i], ratio)
        st[name] = hst.State([(np.arange(T, dtype=float), z)])
    return st


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("1. Recovery without noise: largest error over ten numbers, eddies alone from samples that hold a mode")
    worst = [0., 0., 0.]
    for _ in range(20):
        t = world("rapid", 1., rng)
        for i, R in ((0, 0.), (2, -1.)):
            want = np.concatenate([t[i], L_of(t[i], R), [-2 * t[i][2]]])
            put = lambda s: raw(t[i][None], want[None, 6:9], want[9:], np.array([.05]), s, R, 15.)[0]
            worst = [max(w, abs(v - want).max()) for w, v in zip(worst, (hst.numbers(put(0.)), hst.numbers(put(.2), True), hst.numbers(put(.2))))]
    print("   no mode: %.1e;  mode of 20%% taken out by the recipe: %.1e;  left in: %.2f" % tuple(worst))
    n = int(os.environ.get("HST_SETS", 200))
    print(f"\n2. Whole campaigns through the tool, mean errors 0.7 of the targets")
    for kind, shares in (("all constant", (0, 0)), ("all constant", (.10, .05)), ("all constant", (.05, .10)), ("all constant", (.10, .20)), ("all constant", (.20, .10)),
                         ("rapid", (0, 0)), ("L", (0, 0)), ("both", (0, 0)), ("rapid", (.10, .20)), ("L", (.20, .10))):
        rng, out, ratio, met = np.random.default_rng(2), [], [], 0
        sets = 5 * n if shares == (.10, .05) else n                           # the hardest line for false "varies"
        for _ in range(sets):
            st = campaign(world(kind, 0. if kind == "all constant" else 1., rng), shares, rng)
            if all(s.steady for s in st.values()):
                met += 1
                out.append(hst.readings(st)[0])
        cell = lambda i: "/".join("%3.0f" % (100 * np.mean([v[i] == w for v in out])) for w in ("constant", "varies", "open"))
        names = [hst.outcome(v) for v in out]
        top = max(sorted(set(names)), key=names.count)
        print(f"   {kind:12s} mode shares {100*shares[0]:2.0f}/{100*shares[1]:2.0f}: {sets} campaigns, met {met/sets:4.0%}; constant/varies/open  reading 1 {cell(0)}  rapid {cell(1)}  L {cell(2)}; any 'varies' {np.mean(['varies' in v[1:] for v in out]):.1%}; most often: {top} ({names.count(top)/len(names):.0%})", flush=True)
    print("\n3. Errors of the means: root mean square of (found - true) over the stated error, first run of each campaign, 200 records")
    rng, d = np.random.default_rng(3), []
    for _ in range(200):
        t = world("all constant", 0., rng)
        v = np.concatenate([t[0], L_of(t[0], 0.), [-2 * t[0][2]]])
        m = records(1, 3000, 20, rng, 11)[0]
        sd = np.append(SD, [SD[3], SD[4], SD[5], .005]) * .7 * np.sqrt(150)
        y = v + m[:, :10] * sd
        s = hst.State([(np.arange(3000.), raw(y[:, :6], y[:, 6:9], y[:, 9], .05 * np.exp(.25 * m[:, 10]), 0., 0., 15.))])
        d.append((s.q - v) / np.sqrt(np.diag(s.C)))
    print("   b11 b22 b12, rapid 11-22 33 12, L 11-22 33 12, eps/(S k): " + " ".join("%.2f" % x for x in np.sqrt(np.mean(np.square(d), 0))))

    print("\n4. End to end from files: A1 and E in two pieces each, a drifting run, and the order of the readings (temporary repository)")
    rng = np.random.default_rng(5)
    t = world("rapid", 1., rng)
    with tempfile.TemporaryDirectory() as d:
        git = lambda *a: subprocess.run(["git", "-c", "user.name=x", "-c", "user.email=x@example.org", *a], cwd=d, capture_output=True, check=True)
        git("init", "-q", "-b", "work")
        bare = os.path.join(d, "remote.git")
        git("init", "-q", "--bare", bare)
        git("remote", "add", "origin", bare)
        git("commit", "-q", "--allow-empty", "-m", "start")
        git("push", "-q", "-u", "origin", "work")

        def split(when):
            try:
                hst.main("reading2", c)
            except SystemExit as e:
                print(f"   {when}: {e}")
        for drift in (0., 3.):
            cfg = {}
            for name, i, R in (("A1", 0, 0.), ("A2", 1, 0.), ("E", 2, -1.), ("A1c", 0, 0.), ("Ec", 2, -1.)):
                v = np.concatenate([t[i], L_of(t[i], R), [-2 * t[i][2]]])
                files = []
                for piece in range(2 if name in ("A1", "E") else 1):
                    T = 1600 if name in ("A1", "E") else 3100
                    m = records(1, T, 20, rng, 11)[0]
                    y = v + m[:, :10] * np.append(SD, [SD[3], SD[4], SD[5], .005]) * .7 * np.sqrt(150)
                    k = .05 * np.exp(.25 * m[:, 10] + (.25 * drift * np.linspace(0, 1, T) if name == "Ec" else 0))
                    z = raw(y[:, :6], y[:, 6:9], y[:, 9], k, 0., R, 15.)
                    files.append(os.path.join(d, f"{name}{piece}.csv"))
                    with open(files[-1], "w", newline="") as f:
                        w = csv.writer(f)
                        w.writerow(["t", *hst.RAW, *(f"dropped_{c}" for c in hst.IJ)])
                        w.writerows([[j, *map(repr, map(float, r)), 0, 0, 0, 0] for j, r in enumerate(z)])
                grid = [240, 160, 56] if name == "A2" else [108, 76, 38] if name.endswith("c") else [160, 112, 56]
                cfg[name] = dict(R=R, grid=grid, box=[4.5, 3, 1] if name == "A2" else [3, 2, 1], re_z=1000, discard=100, files=files)
            c = os.path.join(d, "runs.json")
            Path(c).write_text(json.dumps(cfg))
            print(f"   -- {'Ec drifts by 3 fluctuations of ln k' if drift else 'steady'}")
            hst.main("states", c)
            if not drift:
                first = Path(c + ".reading1.txt")
                split("before reading 1")
                with contextlib.redirect_stdout(io.StringIO()) as said:
                    hst.main("reading1", c)
                said = said.getvalue().splitlines()
                print("\n".join(v for v in said if not v.startswith("sha256")) + f"\n({sum(v.startswith('sha256') for v in said)} hashes: configuration, script, rules, seven sample files)")
                split("written, not committed")
                git("add", first.name)
                git("commit", "-qm", "reading 1")
                split("committed, not pushed")
                git("push", "-q")
                kept = first.read_text()
                first.write_text(kept.replace("reading 1: ", "reading 1: not "))
                split("file changed here after the push")
                first.write_text(kept)
                old = Path(cfg["A2"]["files"][0]).read_bytes()
                Path(cfg["A2"]["files"][0]).write_bytes(old[:old.rstrip().rindex(b"\n") + 1])
                split("one sample taken out of A2")
                Path(cfg["A2"]["files"][0]).write_bytes(old)
                split("pushed and equal")
