"""The words of C-exact again, from the reduced tracks committed in reports/turbmom_ops/push/exact-control/tracks/ (seconds instead of six hours).  Written apart from tools/exact_control_run.py.
Columns, one row a step:  t | energy | uv: largest <uv> over one number, the same for all runs and not given | side: 0 below 1% of the wall stress, 1 between, 2 above 10% | alive: draws with a tenth of the average energy |
err: standard error of the energy (16 groups of draws left out in turn), at whole t only.
uv is not given in wall units, and left out before t = 0.5, because in wall units it would put a lower bound on the bulk velocity through the mean balance of forces.
Not in the files, so taken from the logs of the runs: finite, the energy budget, the row guard, the standard error of the slopes, the largest draw's share.
python validation/turbmom_exact_control_recompute.py            recompute;       ... REDUCE DIR: write the files from the full tracks in DIR (these hold the bulk velocity and stay outside the repository)"""
import gzip
import io
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1] / "reports/turbmom_ops/push/exact-control/tracks"
RUNS = {"E0": "E0", "E1": "ON-E1", "E2": "ON-E2", "E3": "ON-E3"}            # E1 to E3 with their continuation to t = 30


def reduce(folder):
    HERE.mkdir(exist_ok=True)
    full = {n: np.load(Path(folder) / f"{f}_track.npy") for n, f in RUNS.items()}
    for n in RUNS:                                                             # the continued track begins with the run's own
        own = np.load(Path(folder) / f"{n}_track.npy")
        assert np.array_equal(own, full[n][:len(own)])
    q = full["E1"]
    one = q[(q[:, 0] >= 10) & (q[:, 0] <= 20), 2].mean()
    for n, q in full.items():
        rows = []
        for r in q:
            e, err = r[7:], ""
            if abs(r[0] - round(r[0])) < 1e-6:
                x = np.array([np.delete(e, p).mean() for p in np.array_split(np.arange(len(e)), 16)])
                err = "%.6g" % np.sqrt(15 / 16 * ((x - x.mean()) ** 2).sum())
            rows.append("%.3f,%.9g,%s,%d,%d,%s\n" % (r[0], r[1], "" if r[0] < 0.5 else "%.9g" % (r[2] / one), int(r[2] >= 0.01) + int(r[2] > 0.1), (e >= 0.1 * e.mean()).sum(), err))
        with open(HERE / f"{n}.csv.gz", "wb") as f, gzip.GzipFile("", "wb", 9, f, 0) as z:
            z.write(("t,energy,uv,side,alive,err\n" + "".join(rows)).encode())


def main():
    q = {n: np.genfromtxt(io.StringIO(gzip.decompress((HERE / f"{n}.csv.gz").read_bytes()).decode()), delimiter=",", skip_header=1) for n in RUNS}
    words = {}
    for n, x in q.items():
        x = x[x[:, 0] <= 20 + 1e-9]
        t, E, uv, side = x[:, 0], x[:, 1], x[:, 2], x[:, 3]
        ten, five = t >= 10 - 1e-9, t >= 15 - 1e-9
        a, b = [np.polyfit(t[ten], np.log(v[ten]), 1)[0] for v in (E, uv)]
        whole = np.interp(np.arange(21), t, E)
        died = any(side[(t >= z - 5 - 1e-9) & (t <= z + 1e-9)].max() == 0 and (np.diff(whole[z - 5:z + 1]) < 0).all() for z in range(6, 21))
        band = max(v[five].max() / v[five].min() - 1 for v in (E, uv))
        if died:
            w = "died"
        elif band < 0.005:
            w = "came to rest, if the bulk velocity did too"                   # not in the files
        elif side[ten].min() == 2:
            w = "lives for 20 units" if max(abs(a), abs(b)) < 0.01 else "still fading" if min(a, b) <= -0.01 else "still growing"
        else:
            w = "no answer"
        words[n] = w
        print("%s  %s; energy at t = 20 over its start %.3f; slopes of ln energy %+.4f, of ln largest <uv> %+.4f; band of the last 5 units %.1f%%; alive %d of 128" % (n, w, E[-1] / E[0], a, b, 100 * band, x[-1, 4]))
    at = {n: np.array([x[np.abs(x[:, 0] - s).argmin()] for s in range(21 if n == "E0" else 31)]) for n, x in q.items()}
    fine = []
    for n in ("E2", "E3"):
        a, b = at["E1"], at[n]
        err = 3.5 * np.hypot(a[:, 5] / a[:, 1], b[:, 5] / b[:, 1])
        d, u = np.abs(a[:, 1] / b[:, 1] - 1), np.abs(a[:, 2] / b[:, 2] - 1)
        ok = (d < np.clip(err, 0.05, 0.25)) & ((np.arange(31) < 1) | (err <= 0.25))
        early = n == "E3" or bool((u[1:3] < 0.05).all())
        fine.append((bool(ok[:21].all()) and early, bool(ok[20:].all())))
        print("E1 against %s: largest difference in energy %.1f%% to t = 20, %.1f%% from 20 to 30; in the largest <uv> %.1f%% and %.1f%%; lines hold: %s, %s" % (n, *(100 * v for v in (d[:21].max(), d[20:].max(), u[1:21].max(), u[20:].max())), *fine[-1]))
    half = at["E0"][20, 1] < 0.5 * min(at[n][20, 1] for n in ("E1", "E2", "E3"))
    print("E0 below half of the lowest of the others at t = 20:", bool(half))
    same = len({words[n] for n in ("E1", "E2", "E3")}) == 1
    print("WORD of C-exact:", words["E1"] if same and half and all(f[0] for f in fine) else "not as committed: look")
    over = all(q[n][q[n][:, 0] >= 10 - 1e-9, 3].min() == 2 for n in ("E1", "E2", "E3"))
    print("to t = 30: largest <uv> above 10%% of the wall stress from t = 10 on in all three: %s; lines hold: %s; alive at 30: %s" % (over, all(f[1] for f in fine), [int(at[n][30, 4]) for n in ("E1", "E2", "E3")]))
    good = words == {"E0": "no answer", **dict.fromkeys(("E1", "E2", "E3"), "lives for 20 units")} and half and over and all(map(all, fine))
    print("AS COMMITTED" if good else "NOT AS COMMITTED")
    return not good


if __name__ == "__main__":
    sys.exit(reduce(sys.argv[2]) if sys.argv[1:2] == ["REDUCE"] else main())
