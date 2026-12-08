"""Spalart-Allmaras (standard constants) on every parallel-flow profile.
    python validation/turbmom_sa_baseline.py -> .log"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import sa, rans1d
lines = []
for p in load_all():
    s = sa.solve(p.geometry, p.Re_tau); e = rans1d.compare(p, s)
    lines.append(f"{p.name:17s} U_rms {e['U_rms']:5.2f}  U_max {e['U_max']:5.2f}  drag {100*e['Cf_err']:+6.1f}%")
txt = "\n".join(lines); print(txt); Path(__file__).with_suffix(".log").write_text(txt + "\n")
