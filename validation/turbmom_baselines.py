"""Score the reference closures (published constants, nothing tuned) on every DNS profile.

    python validation/turbmom_baselines.py   -> validation/turbmom_baselines.json
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import load_all
from turbmom import rans1d, closures

out = {}
profs = load_all()
for key, mk in closures.REFERENCE.items():
    c = mk(); rows = {}
    for p in profs:
        rows[p.name] = rans1d.compare(p, rans1d.solve(c, p.geometry, p.Re_tau))
    out[key] = dict(label=c.label, cases=rows)
    print(f"== {c.label}")
    for g in ("channel", "pipe", "couette"):
        e = [r for n, r in rows.items() if n.startswith(g)]
        print(f"  {g:8s} U_rms {sum(r['U_rms'] for r in e)/len(e):5.2f}   "
              f"|Cf err| max {100*max(abs(r['Cf_err']) for r in e):5.1f}%")
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1))
