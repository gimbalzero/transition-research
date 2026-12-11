"""Zero crossings of the measured skin friction (linear interpolation between neighbouring points).
Cross-check of the separation/reattachment values quoted in README.md. Run: python -I cf_zero_crossings.py"""
from pathlib import Path

rows = []
for line in (Path(__file__).parent / "noflow_cf.exp.dat").read_text().splitlines():
    parts = line.split()
    try:
        rows.append((float(parts[0]), float(parts[1])))
    except (ValueError, IndexError):
        continue
for (x0, c0), (x1, c1) in zip(rows, rows[1:]):
    if (c0 < 0) != (c1 < 0):
        kind = "separation (+ to -)" if c0 > 0 else "reattachment (- to +)"
        print(f"{kind}: between x = {x0:g} and {x1:g}, interpolated x = {x0 + (x1 - x0) * c0 / (c0 - c1):.3f}")
