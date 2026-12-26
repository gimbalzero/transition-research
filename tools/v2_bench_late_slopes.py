"""Condition 3 of the gate on reports/turbmom_ops/push/bench/late_checks.md, and the lines beside it.  Committed before any csv of RT2x, RT5x or RT1w is compared.
    python tools/v2_bench_late_slopes.py FOLDER      # FOLDER holds RT1.csv and, as they end, RUN.csv with RUN.log.  A run without "row guard: clear" and its WORD line isn't read"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
LINE, SHORT = 0.01, 15.0


def slopes(q, end):
    b = q[(q[:, 0] >= 10 - 1e-9) & (q[:, 0] <= end + 1e-9)]
    return np.array([np.polyfit(b[:, 0], np.log(b[:, k]), 1)[0] for k in (1, 2)])


def look(folder):
    from v2_bench_channel import stretches
    read = lambda n: np.loadtxt(folder / f"{n}.csv", delimiter=",", skiprows=1)
    one = read("RT1")
    for name in ("RT2x", "RT5x", "RT1w"):
        log = folder / f"{name}.log"
        text = log.read_text() if log.exists() else ""
        word = [x for x in text.splitlines() if x.startswith(f"WORD {name}: ")]
        if "row guard: clear" not in text or not word:
            print(f"{name}: no 'row guard: clear' and WORD line; its csv isn't read")
            continue
        q, clock = read(name), "stopped by the clock" in word[0]
        end = min(np.floor(q[-1, 0] + 1e-6) if clock else q[-1, 0], one[-1, 0])                       # a run stopped by the clock counts to its last full unit
        print("%s: ended at t = %.2f%s, compared to t = %g" % (name, q[-1, 0], " by the clock" if clock else "", end))
        if clock:
            low = stretches(q[:, 0], q[:, 3], q[:, 4])
            print("  averages below the lines:", ", ".join("t = %.2f to %.2f" % x for x in low) or "nowhere for over 0.2 units after t = 1")
        for since, till in ((1, 10), (10, end)):
            d = np.array([[a[0], *(100 * (b[k] / a[k] - 1) for k in (1, 2))] for a in one if since - 1e-9 <= a[0] <= min(till, end) + 1e-9 for b in [q[np.argmin(np.abs(q[:, 0] - a[0]))]]])
            if len(d) > 1:
                i = np.unravel_index(np.abs(d[:, 1:]).argmax(), d[:, 1:].shape)
                whole = d[np.abs(d[:, 0] - np.round(d[:, 0])) < 1e-6]
                print("  t = %g to %g: any time at most energy %.2f%%, <uv> %.2f%% (largest at t = %.2f); whole t %.2f%%, %.2f%%: %s 5%%" % (since, min(till, end), *np.abs(d[:, 1:]).max(0), d[i[0], 0], *np.abs(whole[:, 1:]).max(0), "within" if np.abs(d[:, 1:]).max() <= 5 else "OVER"))
        if end < 12:
            print("  ended before t = 12: not checked")
            continue
        a, b = slopes(q, end), slopes(one, end)
        print("  slopes from t = 10 to %g, ln energy and ln <uv> a unit: %+.4f %+.4f; RT1 %+.4f %+.4f; apart %.4f %.4f: %s" % (end, *a, *b, *np.abs(a - b), "too short to check the slope" if end < SHORT else "within 0.01" if np.abs(a - b).max() <= LINE else "OVER 0.01"))


if __name__ == "__main__":
    look(Path(sys.argv[1]))
