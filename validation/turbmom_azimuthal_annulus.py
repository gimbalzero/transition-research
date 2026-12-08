"""Held-out streamline-curvature test: pressure-driven azimuthal flow between concentric cylinders
(Orlandi, Soldati & Pirozzoli 2025, JFM 1009 A29, Table 1; data/annulus_dns/orlandi2025_azimuthal.dat),
R_b = u_b gap / nu ~ 5000, r_i / gap from 0.025 to 95.5 (r_c / gap = r_i + 0.5). Two-wall solver of
Result 17 (exact balance tau = a r + b / r^2), with and without the Bradshaw Richardson factor whose
beta = 2.299 was fitted on Porpora et al.'s R10/Re40000 case (Result 17b). Nothing refitted.
    python validation/turbmom_azimuthal_annulus.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
V = Path(__file__).resolve().parent
src = (V / "turbmom_curved_channel_ri.py").read_text().split("def dns(")[0]
src = src.replace("Path(__file__)", f"Path({str(V / 'x.py')!r})")
src = src.replace("Fn = np.clip(1 / np.maximum(1 + beta * Ri, 1e-3), 0.2, 3.0)",
                  "Fn = np.clip(np.maximum(1 + beta * Ri, 1e-3) ** (-MEXP), 0.2, 3.0)")
MEXP = 1.0
exec(compile(src, "turbmom_curved_channel_ri.py", "exec"))
T = _numeric_rows(V.parent / "data" / "annulus_dns" / "orlandi2025_azimuthal.dat")
BETA = 2.299
import builtins
lines = ["r_i/gap  Rb   | convex Cf_i: DNS  beta=0  linear-Ri  power-Ri | concave Cf_o: same | Cf_o/Cf_i DNS  beta=0  linear  power",
         "(linear: 1/(1+2.299 Ri), Result 17b; power: (1+0.550 Ri)^-5.705, Result 21; both fitted on Porpora et al.)"]
for ri, al, Rb, Ci, Co in T:
    Rc = ri + 0.5
    row = []
    for b, mexp in ((0.0, 1.0), (BETA, 1.0), (0.550, 5.705)):
        MEXP = mexp
        try:
            i1, o1 = solve(Rc, Rb, b)
            row.append((2 * i1, 2 * o1))
        except Exception as e:
            row.append((np.nan, np.nan))
    (a0, b0), (a1, b1), (a2, b2) = row
    lines.append(f"{ri:7.3f} {Rb:5.0f} | {Ci:.5f} {100*(a0/Ci-1):+6.1f}% {100*(a1/Ci-1):+6.1f}% {100*(a2/Ci-1):+6.1f}% | "
                 f"{Co:.5f} {100*(b0/Co-1):+6.1f}% {100*(b1/Co-1):+6.1f}% {100*(b2/Co-1):+6.1f}% | {Co/Ci:.2f} {b0/a0:.2f} {b1/a1:.2f} {b2/a2:.2f}")
    print(lines[-1], flush=True)
(V / "turbmom_azimuthal_annulus.log").write_text("\n".join(lines) + "\n")
