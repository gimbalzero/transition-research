"""Held-out curved channels (Soldati et al. 2025, J. Fluid Mech. 1007, A28, Table 1;
data/curved_channel_dns/soldati2025_table1.dat): R40 (r_c/gap = 40.5) at Re_b = 3000-87000 and
R1 (r_c/gap = 1.0, not used anywhere before) at Re_b = 3000-87000. Solver of Results 17/17b, beta = 2.299 frozen.
Also the stabilised-wall rotation number X of Result 29 for each case.
    python validation/turbmom_curved_soldati.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
V = Path(__file__).resolve().parent
src = (V / "turbmom_curved_channel_ri.py").read_text().split("def dns(")[0]
src = src.replace("Path(__file__)", f"Path({str(V / 'x.py')!r})")
exec(compile(src, "turbmom_curved_channel_ri.py", "exec"))
T = _numeric_rows(V.parent / "data" / "curved_channel_dns" / "soldati2025_table1.dat")
lines = ["rc/gap Re_b  | convex Re_tau,i DNS  beta=0  Ri | concave Re_tau,o DNS  beta=0  Ri | X (convex, Result 29) | in Porpora set"]
for rc, Re, Ri_d, Ro_d in T:
    out = []
    for b in (0.0, 2.299):
        i1, o1 = solve(rc, Re, b)
        out.append((np.sqrt(i1) * Re / 2, np.sqrt(o1) * Re / 2))
    (a0, c0), (a1, c1) = out
    X = (1 / (rc - 0.5)) / (Ri_d / (Re / 2))
    seen = "yes" if (rc == 40.5 and Re in (10000, 20000, 40000, 87000)) else "no"
    lines.append(f"{rc:5.1f} {Re:6.0f} | {Ri_d:5.0f} {100*(a0/Ri_d-1):+6.1f}% {100*(a1/Ri_d-1):+6.1f}% | "
                 f"{Ro_d:5.0f} {100*(c0/Ro_d-1):+6.1f}% {100*(c1/Ro_d-1):+6.1f}% | {X:6.2f} | {seen}")
    print(lines[-1], flush=True)
(V / "turbmom_curved_soldati.log").write_text("\n".join(lines) + "\n")
