"""RT4x (window 3 units) against RT1 (1.5), beside the frozen `v2_bench_channel.py RTwindows`: differences at any time, slopes from t = 10 as in condition 3 of late_checks.md, and how the word hangs on the end time.
Written after RT4x's log was read; it decides no word.
    python tools/v2_bench_window_slopes.py FOLDER      # FOLDER holds RT1.csv, RT4.csv, RT4x.csv and RT4x.log.  Without "row guard: clear" and its WORD line RT4x isn't read"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
from v2_bench_late_slopes import LINE, slopes  # noqa: E402


def look(folder):
    text = (folder / "RT4x.log").read_text().splitlines()
    if "row guard: clear" not in text or not any(x.startswith("WORD RT4x: ") for x in text):
        sys.exit("RT4x: no 'row guard: clear' and WORD line; its csv isn't read")
    one, four, q = (np.loadtxt(folder / f"{n}.csv", delimiter=",", skiprows=1) for n in ("RT1", "RT4", "RT4x"))
    n = len(four)
    print("RT4x holds RT4's track to t = 5 digit for digit:", bool(np.array_equal(q[:n], four)))
    assert np.allclose(one[:, 0], q[:, 0], atol=1e-9)
    d = 100 * (q[:, 1:3] / one[:, 1:3] - 1)
    for a, b in ((2, 5), (5, 10), (10, 20)):
        k = np.flatnonzero((q[:, 0] >= a - 1e-9) & (q[:, 0] <= b + 1e-9))
        i = [k[np.abs(d[k, j]).argmax()] for j in (0, 1)]
        print("RT4x over RT1, t = %d to %d, at any time, per cent: energy at most %+.2f (t = %.2f), largest <uv> %+.2f (t = %.2f); mean %+.2f, %+.2f" % (a, b, d[i[0], 0], q[i[0], 0], d[i[1], 1], q[i[1], 0], *d[k].mean(0)))
    a, b = slopes(q, 20), slopes(one, 20)
    print("slopes t = 10 to 20, ln energy and ln <uv> a unit: RT4x %+.4f %+.4f; RT1 %+.4f %+.4f; apart %.4f %.4f: %s 0.01" % (*a, *b, *np.abs(a - b), "within" if np.abs(a - b).max() <= LINE else "OVER"))
    for name, z in (("RT1", one), ("RT4x", q)):
        print("%s, slopes over the ten units that end at t:" % name, "; ".join("%d: %+.3f %+.3f" % (e, *(np.polyfit(w[:, 0], np.log(w[:, k]), 1)[0] for k in (1, 2))) for e in range(11, 21) for w in [z[(z[:, 0] >= e - 10 - 1e-9) & (z[:, 0] <= e + 1e-9)]]))
        last, late = z[z[:, 0] >= 15 - 1e-9], z[z[:, 0] >= 10 - 1e-9]
        print("%s, last 5 units: energy moves %.1f%%, <uv> %.1f%%; from t = 10 energy %.2f to %.2f, <uv> %.3f to %.3f; mean energy %.3f; <uv> least from t = 1: %.3f" % (name, *(100 * (last[:, k].max() / last[:, k].min() - 1) for k in (1, 2)), late[:, 1].min(), late[:, 1].max(), late[:, 2].min(), late[:, 2].max(), late[:, 1].mean(), z[z[:, 0] >= 1, 2].min()))
    print("energy at t = 1, 2, 4, 6, 10, 15, 20: RT1", *("%.2f" % one[np.argmin(np.abs(one[:, 0] - t)), 1] for t in (1, 2, 4, 6, 10, 15, 20)), "; RT4x", *("%.2f" % q[np.argmin(np.abs(q[:, 0] - t)), 1] for t in (1, 2, 4, 6, 10, 15, 20)))
    w = q[q[:, 0] > 1]
    print("RT4x averages after t = 1: lowest %.1e of the largest, %.1e of their own wave's" % (w[:, 3].min(), w[:, 4].min()))


if __name__ == "__main__":
    look(Path(sys.argv[1]))
