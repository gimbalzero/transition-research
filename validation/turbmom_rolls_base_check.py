"""Base states for D81 K2a on the frozen grids (no eigenvalue is computed here; judge report D81 rev3, fixes 3 and 5).

    python validation/turbmom_rolls_base_check.py     # -> turbmom_rolls_base_check.log

Host: the pi-only k-omega closure (komega.W06 override a = 1/2, b = b* = 1/pi^2, s = s* = 1, sd = 0).
Flows: plane Couette Re_tau 500 (walls held at U = 0 and 2 U_c, U_c from komega) and channel Re_tau 2000
(G = 1/Re_tau). Grids G1 = half_grid(Re_tau, 150, 0.2), G2 = half_grid(Re_tau, 300, 0.1), mirrored.
For each: komega.solve on the half grid, mirror, then rolls.Problem.newton_base with the Boussinesq model (the 1D base
of all three K2a models is the same, D81 section 3). Printed: Newton iterations and last relative update; wall shear
(1 + nut) dU/dy at both walls; bulk velocity against komega's; G1 against G2.
Pass (frozen in D81 section 7): Newton converges; Couette |tau_w - 1| <= 1% at both walls on each grid; bulk
velocity within 1% of komega's on each grid and G1 within 2% of G2.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import komega, rolls  # noqa: E402

PI = np.pi
CLOS = dict(a=0.5, b=1 / PI**2, bs=1 / PI**2, s=1.0, ss=1.0)
GRIDS = ((150, 0.2), (300, 0.1))


def base(geo, Re, n, y1):
    komega.W06.clear(); komega.W06.update(a=0.5, b=1 / PI**2, bs=1 / PI**2, s=1.0, ss=1.0, sd=0.0)
    yh = rolls.half_grid(Re, n, y1)
    s = komega.solve(geo, Re, model="2006", yp=yh)
    y = rolls.full_gap(yh); g = rolls.Grid(y, nz=8)
    if geo == "couette":
        U = np.concatenate([s["U"], 2 * s["U"][-1] - s["U"][-2::-1]]); walls = (0.0, 2 * s["U"][-1]); G = 0.0
    else:
        U = np.concatenate([s["U"], s["U"][-2::-1]]); walls = (0.0, 0.0); G = 1.0 / Re
    k = np.concatenate([s["k"], s["k"][-2::-1]]); w = np.concatenate([s["w"], s["w"][-2::-1]])
    pr = rolls.Problem(g, "boussinesq", walls=walls, G=G, closure=CLOS)
    q0 = np.zeros((5, g.ny)); q0[0] = U; q0[3] = k; q0[4] = w
    q, it, hist = pr.newton_base(q0)
    return pr, q, it, hist, np.trapezoid(U, y) / y[-1]


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("D81 K2a base states (no eigenvalue computed). Host: pi-only k-omega; model C0 for the base (same 1D base for all).")
    P("| flow | grid | Newton it (last rel. update) | tau_w bottom / top | bulk U: rolls / komega |")
    P("|---|---|---|---|---|")
    ok = True
    for geo, Re in (("couette", 500.0), ("channel", 2000.0)):
        ub = []
        for n, y1 in GRIDS:
            pr, q, it, hist, ub0 = base(geo, Re, n, y1)
            tw = pr.wall_shear(q)
            u = np.trapezoid(q[0], pr.g.y) / pr.g.y[-1]
            ub.append(u)
            ok &= abs(u - ub0) <= 0.01 * abs(ub0)
            if geo == "couette":
                ok &= all(abs(t - 1) <= 0.01 for t in tw)
            P(f"| {geo} {Re:g} | n {n}, y1+ {y1} | {it} ({hist[-1]:.0e}) | {tw[0]:.4f} / {tw[1]:.4f} | {u:.4f} / {ub0:.4f} |")
        agree = abs(ub[0] - ub[1]) <= 0.02 * abs(ub[1])
        ok &= agree
        P(f"| {geo} {Re:g} | G1 vs G2 bulk | {100 * (ub[0] - ub[1]) / ub[1]:+.2f}% | | |")
    P(f"BASE CHECK: {'PASS' if ok else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
