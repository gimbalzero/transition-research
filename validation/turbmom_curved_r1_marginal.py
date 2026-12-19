"""Result 30: R1 curved channels (Soldati et al. 2025) with the marginal-stability constraint of Result 29a,
with and without the frozen Richardson factor. Reuses the solver in turbmom_marginal_curvature.py."""
import sys
from pathlib import Path
V = Path(__file__).resolve().parent
src = (V / "turbmom_marginal_curvature.py").read_text().split("VAR = [")[0]
src = src.replace("Path(__file__)", f"Path({str(V / 'x.py')!r})")
exec(compile(src, "m", "exec"))
import numpy as np


def pct_cell(ei, eo):
    """As cell() in turbmom_marginal_curvature.py, with percent signs (the log's original format)."""
    if STATUS["res"] <= INNER_TOL and STATUS["outer_ok"]:
        return f"{ei:+6.1f}% {eo:+6.1f}%"
    return cell(ei, eo)


LOG = ["Re_b | Ri+marginal: convex concave | marginal only: convex concave  (r_c/gap = 1)"]
T = _numeric_rows(V.parent / "data" / "curved_channel_dns" / "soldati2025_table1.dat")
for rc, Re, Ri_d, Ro_d in T:
    if rc != 1.0: continue
    s = f"{Re:6.0f}"
    for b, m in ((BETA, True), (0.0, True)):
        i1, o1 = solve(rc, Re, b, m)
        s += f" | b={b:.2f} marg: {pct_cell(100*(np.sqrt(i1)*Re/2/Ri_d-1), 100*(np.sqrt(o1)*Re/2/Ro_d-1))}"
    print(s, flush=True); LOG.append(s)
(V / "turbmom_curved_r1_marginal.log").write_text("\n".join(LOG) + "\n")
