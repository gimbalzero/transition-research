"""Nikuradse's rough-pipe values as recognised from the text layer against a reading of the scanned tables.

Judge ruling on the B1D limits (2b). Data only; nikuradse_friction.dat and every frozen row are left as they are.
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/rough_wall"
ROWS = [r for r in json.loads((ROOT / "reports/turbmom_ops/b1d/rows.json").read_text())["rows"]
        if r["row_id"].startswith("rough_pipe")]


def table(name):
    return np.array([[float(x) for x in s.split()[:4]] for s in (DATA / name).read_text().splitlines()
                     if s.strip() and not s.startswith("#")])


ocr, scan = table("nikuradse_friction.dat"), table("nikuradse_scan_quadratic.dat")
# the printed log10(v* k/nu) follows from the other two: a check on the reading by eye
calc = scan[:, 1] + 0.5 * np.log10(10 ** scan[:, 2] / 100 / 8) - np.log10(2 * scan[:, 0])
bad = np.abs(calc - scan[:, 3]) > 0.015
print(f"scan readings {len(scan)}; v* k/nu recomputed from the other columns differs by more than 0.015 in {bad.sum()}:")
for r, c in zip(scan[bad], calc[bad]):
    print(f"  r/k {r[0]:5.1f}  log Re {r[1]:.3f}  log(100 lambda) {r[2]:.4f}  printed {r[3]:.3f}  computed {c:.3f}")

print("\nwrong recognised values in the quadratic range (old = text layer, new = scan):")
old_rows = ocr[ocr[:, 3] > 1.83]
used, wrong = np.zeros(len(scan), bool), 0
for o in old_rows:
    k = np.flatnonzero((scan[:, 0] == o[0]) & ~used)
    j = k[np.argmin(np.abs(scan[k, 1] - o[1]) + np.abs(scan[k, 3] - o[3]))]
    used[j] = True
    s = scan[j]
    if abs(s[1] - o[1]) > 5e-4 or abs(s[2] - o[2]) > 5e-5:
        wrong += 1
        print(f"  r/k {o[0]:5.1f}  log Re {o[1]:.3f} -> {s[1]:.3f}   log(100 lambda) {o[2]:.4f} -> {s[2]:.4f}"
              f"   ({100 * (10 ** (s[2] - o[2]) - 1):+.2f}% in lambda)")
print(f"  {wrong} of {len(old_rows)} recognised rows are wrong; {(~used).sum()} rows of the range were missing from the file")

print("\nfarthest point and rms of each r/k from its row's centre, old file and scan:")
for r in ROWS:
    out = []
    for a in (old_rows, scan):
        d = 10 ** a[a[:, 0] == r["case_inputs"]["r_over_k"], 2] / 100 / r["value_centre"] - 1
        out.append(f"n {len(d):2d}  farthest {100 * d[np.abs(d).argmax()]:+.2f}%  mean {100 * d.mean():+.2f}%  "
                   f"rms {100 * np.sqrt((d ** 2).mean()):.2f}%")
    print(f"  {r['row_id']:<38s} old: {out[0]}\n  {'':<38s} new: {out[1]}")
