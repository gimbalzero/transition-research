"""Result 94, implementation check (reports/turbmom_results/R94.md, task item 1): treatment (W) added to the
boundary-layer march `klbl` (wall="klwidth"). Its fully developed channel limit `klbl.developed` uses the march's
own nu_t, length, damping, k-equation assembly and wall condition; it must give klwidth's channel (form d7, nexp 2,
damp 'local', grid 1600) to within 0.1% in U_bulk+, for the D7 pair and the D23 pair (eps_cap 1).
Default wall="patch" bit-identity: tests/test_r88_klbl.py.   python validation/turbmom_r94_check.py > .log"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
from turbmom import klbl, klwidth as K

np.seterr(all="ignore")
print("U_bulk+ : klwidth channel (grid 1600) | klbl.developed grids 400 / 800 | difference % (400 / 800)")
worst = 0.0
for Re in (550.0, 2000.0, 4179.0):
    for lab, ec in (("D7 ", None), ("D23", 1.0)):
        a = K.solve("channel", Re, "tau", n=1600, form="d7", nexp=2.0, eps_cap=ec)["Ub_plus"]
        b = [klbl.developed(Re, n=n, const=dict(eps_cap=ec))["Ub_plus"] for n in (400, 800)]
        d = [100 * (v / a - 1) for v in b]; worst = max(worst, abs(d[1]))
        print(f"  Re_tau {Re:6.0f} {lab} | {a:.4f} | {b[0]:.4f} / {b[1]:.4f} | {d[0]:+.3f} / {d[1]:+.3f}")
print(f"largest |difference| on grid 800: {worst:.3f}%  ({'PASS' if worst < 0.1 else 'FAIL'}: gate 0.1%)")
