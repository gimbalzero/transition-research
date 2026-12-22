"""Second reading of Nikuradse's fully rough rows against the data file (data only; nothing is solved, nothing changed).

Compares data/rough_wall/nikuradse_scan_second_reading.dat (read by eye from the scan) with
data/rough_wall/nikuradse_friction.dat (text layer of the same scan) on the rows with printed log(v* k/nu) >= 1.84.
"""
import math
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[1] / "data" / "rough_wall"
new = np.loadtxt(D / "nikuradse_scan_second_reading.dat")      # r/k, logRe, log100lam, c1, logks+, u/U
old = np.loadtxt(D / "nikuradse_friction.dat")                 # r/k, logRe, log100lam, logks+, u/U
old = old[old[:, 3] >= 1.8395]
MOVED = {4.366: 4.386, 5.265: 5.285, 6.006: 6.008}            # r/k 15: log Re misread in the file

seen, wrong, lam_change = set(), [], {}
for r in old:
    rk, lre = r[0], r[1]
    at = MOVED.get(round(lre, 3), lre) if rk == 15 else lre
    j = np.where((new[:, 0] == rk) & (np.abs(new[:, 1] - at) < 5e-4))[0]
    j = [i for i in j if int(i) not in seen]
    assert j, (rk, lre)
    j = [min(j, key=lambda i: (abs(new[i, 2] - r[2]), abs(new[i, 4] - r[3])))]   # two series can share a log Re
    n = new[j[0]]
    seen.add(int(j[0]))
    cols = [name for name, a, b in (("logRe", lre, n[1]), ("log100lam", r[2], n[2]), ("logks+", r[3], n[4]))
            if abs(a - b) > 5e-4]
    if cols:
        wrong.append((rk, lre, n, cols))
    lam_change[int(j[0])] = 10 ** (n[2] - r[2]) - 1.0
missing = [new[i] for i in range(len(new)) if i not in seen]
print(f"rows read {len(new)}; in the file {len(old)}; wrong in some column {len(wrong)}; missing {len(missing)}")
for rk, lre, n, cols in wrong:
    print(f"  wrong   r/k {rk:5.1f} log Re {lre:.3f}: {' '.join(cols)} -> {n[1]:.3f} {n[2]:.4f} {n[4]:.3f}")
for n in missing:
    print(f"  missing r/k {n[0]:5.1f} log Re {n[1]:.3f} log100lam {n[2]:.4f} logks+ {n[4]:.3f}")
print("rows whose printed lambda is wrong in the file:", sum(abs(v) > 1e-9 for v in lam_change.values()))
print(f"mean change of the data lambda over the file's rows: {100 * np.mean(list(lam_change.values())):+.3f}%")

print("largest-Re fully rough row of each r/k (the benchmark's selection rule), file -> scan")
for rk in (15.0, 30.6, 60.0, 126.0, 252.0):
    a = max(old[old[:, 0] == rk], key=lambda r: r[1])
    b = max(new[(new[:, 0] == rk) & (new[:, 4] >= math.log10(70))], key=lambda r: r[1])
    print(f"  r/k {rk:5.1f}: log Re {a[1]:.3f} -> {b[1]:.3f}  lambda {10 ** a[2] / 100:.6f} -> {10 ** b[2] / 100:.6f} "
          f"({100 * (10 ** (b[2] - a[2]) - 1):+.2f}%)  k_s+ printed {10 ** a[3]:.0f} -> {10 ** b[4]:.0f}")

print("rows whose printed columns disagree among themselves (|log k_s+| > 0.015 or |1/sqrt(lambda) - 2 log r/k| > 0.03)")
for rk, lre, l100, c1, lk, _ in new:
    lam = 10 ** l100 / 100
    k2, c = lre + 0.5 * math.log10(lam / 8) - math.log10(2 * rk), 1 / math.sqrt(lam) - 2 * math.log10(rk)
    if abs(k2 - lk) > 0.015 or abs(c - c1) > 0.03:
        print(f"  r/k {rk:5.1f} log Re {lre:.3f}: log k_s+ {lk:.3f} (from the others {k2:.3f}), c1 {c1:.2f} ({c:.2f})")

print("rows with printed log k_s+ < 1.84 (one reading by eye against the file)")
low = np.loadtxt(D / "nikuradse_scan_second_reading_below70.dat")
full_file = np.loadtxt(D / "nikuradse_friction.dat")
full_file = full_file[full_file[:, 3] < 1.8395]
used, bad, unmatched = set(), [], []
for r in full_file:
    at = {3.765: 3.785}.get(round(r[1], 3), r[1]) if r[0] == 60.0 else r[1]      # r/k 60: log Re misread in the file
    j = [i for i in range(len(low)) if low[i, 0] == r[0] and abs(low[i, 1] - at) < 5e-4 and i not in used]
    assert j, (r[0], r[1])
    i = min(j, key=lambda i: (abs(low[i, 2] - r[2]), abs(low[i, 4] - r[3])))
    used.add(i)
    n = low[i]
    cols = [name for name, a, b in (("logRe", r[1], n[1]), ("log100lam", r[2], n[2]), ("logks+", r[3], n[4]),
                                    ("u/U", r[4], n[5])) if not math.isnan(a) and abs(a - b) > 5e-4]
    if cols:
        bad.append((r[0], r[1], n, cols))
print(f"rows read {len(low)}; in the file {len(full_file)}; wrong in some column {len(bad)}; missing {len(low) - len(used)}")
for rk, lre, n, cols in bad:
    print(f"  wrong   r/k {rk:5.1f} log Re {lre:.3f}: {' '.join(cols)} -> {n[1]:.3f} {n[2]:.4f} {n[4]:.3f} {n[5]:.3f}")
for i in range(len(low)):
    if i not in used:
        print(f"  missing r/k {low[i, 0]:5.1f} log Re {low[i, 1]:.3f} log100lam {low[i, 2]:.4f} logks+ {low[i, 4]:.3f}")

v2 = np.loadtxt(D / "nikuradse_friction_v2.dat")
data = [l for l in (D / "nikuradse_friction_v2.dat").read_text().split("\n") if l and not l.startswith("#")]
print(f"version 2: {len(v2)} rows; flagged misprints {sum('misprint' in l for l in data)}; "
      f"marked 'two readings; u/U one reading' {sum('two readings; u/U one reading' in l for l in data)}")
