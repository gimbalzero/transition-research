"""Build nikuradse_friction_v2.dat from the two readings by eye of NACA TM 1292 tables 2-7.

    python -I data/rough_wall/build_nikuradse_v2.py > data/rough_wall/nikuradse_friction_v2.dat

Values are as printed; a row whose printed columns disagree among themselves is kept and flagged, not corrected.
"""
import math
from pathlib import Path

D = Path(__file__).resolve().parent
rows = []
for name in ("nikuradse_scan_second_reading.dat", "nikuradse_scan_second_reading_below70.dat"):
    for line in (D / name).read_text().split("\n"):
        if line and not line.startswith("#"):
            rows.append(tuple(float(x) for x in line.split()))      # r/k, logRe, log100lam, c1, logks+, u/U

print("""# Nikuradse (1933) rough-pipe friction, NACA TM 1292 (1950) tables 2-7, read by eye from the NTRS scan. Version 2.
# Supersedes nikuradse_friction.dat (PDF text layer: wrong and missing rows), which is kept unchanged so that earlier
# results stay reproducible. Provenance: log(v* k/nu) >= 1.84: two independent readings with identical shared values
# (nikuradse_scan_second_reading.dat, commit f42f3bee; claude/b1d-source-uncertainty 3815c46d, no u/U there).
# Below 1.84: one reading (nikuradse_scan_second_reading_below70.dat, a70792bf), compared with the text layer, then a
# second, independent one (nikuradse_scan_below70.dat, a6709f5c): no differences in log Re, log(100 lambda), log k_s+.
# Rows below 1.84 are marked "two readings; u/U one reading".
# Built by build_nikuradse_v2.py. Values as printed; a trailing
# note with "misprint" marks a row whose printed columns disagree among themselves (|log k_s+| > 0.015 or
# |1/sqrt(lambda) - 2 log r/k| > 0.03 against the value computed from the others).
# columns: r/k   log10(Re)   log10(100 lambda)   log10(k_s+) as printed   u_b/U_max""")
for rk, lre, l100, c1, lk, u in sorted(rows):
    lam = 10 ** l100 / 100
    dk = lk - (lre + 0.5 * math.log10(lam / 8) - math.log10(2 * rk))
    dc = c1 - (1 / math.sqrt(lam) - 2 * math.log10(rk))
    bad = [t for t, v, tol in (("log k_s+", dk, 0.015), ("c1", dc, 0.03)) if abs(v) > tol]
    notes = ["two readings; u/U one reading"] if lk < 1.84 else []
    if bad:
        notes.append("misprint: " + ", ".join(f"{t} off by {(dk if t == 'log k_s+' else dc):+.3f}" for t in bad))
    note = "   # " + "; ".join(notes) if notes else ""
    print(f"{rk:6.1f} {lre:7.3f} {l100:7.4f} {lk:8.5f} {u:6.3f}{note}")
