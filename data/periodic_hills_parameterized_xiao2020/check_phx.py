"""Checks of the derived parameterized-hill data (python -I data/periodic_hills_parameterized_xiao2020/check_phx.py):
1. flow rate int U dy over each bubble column (domain-height variants 2.024/3.036/4.048; U_b defined at the crest);
2. bubble extent per case; 3. points within +-delta_omega of the stress peak at the bubble mid column."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_phx as RP
for n in RP.cases():
    r = RP.case(n)
    if "columns" not in r: print(f"{n}: no separation"); continue
    Ly = float(n.split("-")[2]) / 1000
    Q = [np.trapezoid(c["U"], c["y"]) for c in r["columns"]]
    c = r["columns"][10]; kp = int(np.argmax(-c["uv"])); dU = np.gradient(c["U"], c["y"]); kmin, kmax = int(np.argmin(c["U"])), int(np.argmax(c["U"]))
    dw = (c["U"][kmax] - c["U"][kmin]) / np.max(dU[kmin:kmax + 1])
    print(f"{n}: bubble {r['x_sep']:.3f}..{r['x_reat']:.3f} (L {r['x_reat'] - r['x_sep']:.3f}); int U dy over columns {min(Q):.3f}..{max(Q):.3f} "
          f"(crest section height {Ly - 1:.3f}); mid column: points within +-delta_omega {int(np.sum(np.abs(c['y'] - c['y'][kp]) <= dw))}")
