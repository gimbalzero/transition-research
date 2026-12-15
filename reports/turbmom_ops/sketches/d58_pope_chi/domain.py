"""D58 follow-up after judge report (SCREEN-GRADE): does the round-jet window of R2 depend on the domain size L
(the flagged xi_1% ~ 3.00 plateau)? Same solve as screen.py, grid spacing held (n = 200 L + 1). Also prints the
paper chi_hat values behind P3 (HCG shape, S 0.094)."""
import numpy as np
from pathlib import Path
src = Path(__file__).with_name("screen.py").read_text().split("S0, c0, chib0, x0 = solve(0.0)")[0]
ns = {"__file__": str(Path(__file__).with_name("screen.py"))}
exec(compile(src, "screen.py", "exec"), ns)
solve, chi_hat = ns["solve"], ns["chi_hat"]
a = 0.414
for x in (0.25, 0.5, 1.0):
    f = (1 + a * x * x) ** -2; fp = -4 * a * x * (1 + a * x * x) ** -3; I = (1 - 1 / (1 + a * x * x)) / (2 * a)
    print(f"[screen] paper chi_hat (HCG shape, S 0.094) at xi {x}: {float(chi_hat(np.array([x]), np.array([f]), np.array([fp]), np.array([I]), 0.094)[0]):.4f}")
for L in (5.0, 8.0, 12.0):
    n = int(200 * L) + 1
    row = []
    for C in (8.0, 10.0, 12.0, 13.0, 15.0, 16.0, 18.0):
        S, cv, chib, x01 = solve(C, n=n, L=L)
        row.append(f"C {C:g}: S {S:.4f} x1% {x01:.2f}{'' if cv else ' NC'}")
    print(f"[screen] L {L:g} (n {n}): " + "; ".join(row))
