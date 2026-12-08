"""Free shear flows with the principle (no wall): the wall-free reading of the edge cap,
l = kappa d1 d2/(d1+d2) between the two turbulent edges (src/turbmom/freeshear.py),
constants frozen (kappa = 0.401, c = 1.118; q = 0.352 from the pipe for the round jet).

Measured self-similar spreading rates (Pope 2000, Turbulent Flows, ch. 5, as quoted in the
U. Iowa lecture notes on free shear flows; Ahlman et al. 2007 for context):
  round jet     S = dr_1/2/dx = 0.094 (Hussein, Capp & George 1994; 0.086-0.102 across experiments)
  plane jet     S = dy_1/2/dx = 0.10-0.11
  plane wake    S = (U_inf/U_s) dy_1/2/dx = 0.075 (flat plate), 0.093 (cylinder), 0.103 (airfoil)
  mixing layer  S = (U_c/U_s) d(y_0.9 - y_0.1)/dx: 0.06-0.11 (DNS 0.062; experiment 0.069 at U_l/U_h = 0.6)
Because the self-similar equations depend only on sqrt(S)/lambda, S scales exactly with the
square of the length: the factor the length would need is sqrt(S_measured / S_predicted).
    python validation/turbmom_free_shear.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.freeshear import symmetric, mixing_layer

meas = dict(plane_jet=(0.10, 0.11), round_jet=(0.086, 0.102), plane_wake=(0.075, 0.103))
lines = ["flow                       predicted S   measured S      error vs range     length factor needed"]
def row(name, S, lo, hi):
    err = 0.0 if lo <= S <= hi else (100 * (S / hi - 1) if S > hi else 100 * (S / lo - 1))
    mid = 0.5 * (lo + hi)
    lines.append(f"{name:26s} {S:.4f}        {lo:.3f}-{hi:.3f}     {err:+6.1f}%            {np.sqrt(mid / S):.2f}")
    print(lines[-1], flush=True)

row("plane jet", symmetric("plane_jet")["S"], *meas["plane_jet"])
row("round jet (no axis factor)", symmetric("round_jet")["S"], *meas["round_jet"])
row("round jet (pipe q = 0.352)", symmetric("round_jet", q=0.352)["S"], *meas["round_jet"])
row("plane wake", symmetric("plane_wake")["S"], *meas["plane_wake"])
for r in (0.0, 0.3, 0.6, 0.9, 0.97):
    m = mixing_layer(r)
    row(f"mixing layer U2/U1 = {r:.2f}", m["S"], 0.06, 0.11)
lines.append("\nAlternative reading (eddies bounded by the centre plane and one edge, as by a wall):")
for k in ("plane_jet", "round_jet", "plane_wake"):
    row(f"  {k} (half)", symmetric(k, mode="half")["S"], *meas[k])
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
