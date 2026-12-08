"""Wilcox k-omega (1988 and 2006 constants) on every parallel-flow profile.
    python validation/turbmom_komega_baseline.py -> .log"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import komega, rans1d
lines = [f"{'case':17s}  {'k-w 1988':>24s}   {'k-w 2006':>24s}"]
for p in load_all():
    row = []
    for m in ("1988", "2006"):
        s = komega.solve(p.geometry, p.Re_tau, model=m); e = rans1d.compare(p, s)
        row.append(f"U_rms {e['U_rms']:5.2f} drag {100*e['Cf_err']:+6.1f}%")
    lines.append(f"{p.name:17s}  " + "   ".join(row))
txt = "\n".join(lines); print(txt); Path(__file__).with_suffix(".log").write_text(txt + "\n")
