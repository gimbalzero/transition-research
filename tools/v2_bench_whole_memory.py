"""RT6 (nothing dropped, to t = 10) against RT1 (memory cut at 1.5 units) and RT4x (3), beside the frozen `v2_bench_channel.py RTwindows`: differences at any time, when they start, how fast each run moves at t = 10.
Written after RT6's log and RTwindows were read; it decides no word.
    python tools/v2_bench_whole_memory.py FOLDER      # FOLDER holds RT1.csv, RT4x.csv, RT6.csv and RT6.log.  Without "row guard: clear" and its WORD line RT6 isn't read"""
import sys
from pathlib import Path

import numpy as np


def look(folder):
    text = (folder / "RT6.log").read_text().splitlines()
    if "row guard: clear" not in text or not any(x.startswith("WORD RT6: ") for x in text):
        sys.exit("RT6: no 'row guard: clear' and WORD line; its csv isn't read")
    z = {n: np.loadtxt(folder / f"{n}.csv", delimiter=",", skiprows=1) for n in ("RT1", "RT4x", "RT6")}
    q = z["RT6"]
    t = q[:, 0]
    for n in ("RT1", "RT4x"):
        a = z[n][: len(q)]
        assert np.allclose(a[:, 0], t, atol=1e-9)
        d = 100 * (a[:, 1:3] / q[:, 1:3] - 1)
        for lo, hi in ((2, 5), (5, 10)):
            k = np.flatnonzero((t >= lo - 1e-9) & (t <= hi + 1e-9))
            i = [k[np.abs(d[k, j]).argmax()] for j in (0, 1)]
            print("%s over RT6, t = %d to %d, at any time, per cent: energy at most %+.2f (t = %.2f), largest <uv> %+.2f (t = %.2f)" % (n, lo, hi, d[i[0], 0], t[i[0]], d[i[1], 1], t[i[1]]))
        for line in (1e-6, 1, 5):
            print("%s off RT6 by over %g%% first at t:" % (n, line), *("%s %s" % (w, "%.2f" % t[k[0]] if len(k) else "never") for w, k in (("energy", np.flatnonzero(np.abs(d[:, 0]) > line)), ("<uv>", np.flatnonzero(np.abs(d[:, 1]) > line)))))
    for n, a in z.items():
        w = a[(a[:, 0] >= 9 - 1e-9) & (a[:, 0] <= 10 + 1e-9)]
        s = a[(a[:, 0] >= 5 - 1e-9) & (a[:, 0] <= 10 + 1e-9)]
        print("%s, last unit to t = 10: ln energy %+.3f, ln <uv> %+.3f a unit; t = 5 to 10: energy least %.3f at t = %.2f, <uv> least %.3f at t = %.2f" % (n, *(np.polyfit(w[:, 0], np.log(w[:, k]), 1)[0] for k in (1, 2)), s[:, 1].min(), s[s[:, 1].argmin(), 0], s[:, 2].min(), s[s[:, 2].argmin(), 0]))
        print("%s at t = 1, 2, 4, 6, 8, 10: energy" % n, *("%.2f" % a[np.argmin(np.abs(a[:, 0] - x)), 1] for x in (1, 2, 4, 6, 8, 10)), "; <uv>", *("%.3f" % a[np.argmin(np.abs(a[:, 0] - x)), 2] for x in (1, 2, 4, 6, 8, 10)))
    w = q[t > 1]
    print("RT6 averages after t = 1: lowest %.1e of the largest, %.1e of their own wave's; energy at most %.2f; <uv> least from t = 1: %.3f" % (w[:, 3].min(), w[:, 4].min(), q[:, 1].max(), q[t >= 1, 2].min()))


if __name__ == "__main__":
    look(Path(sys.argv[1]))
