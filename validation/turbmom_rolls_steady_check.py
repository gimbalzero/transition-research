"""Check of src/turbmom/rolls_steady.py (steady 2D-3C solver infrastructure for D81 K2b; no turbulence model is tested).

    python validation/turbmom_rolls_steady_check.py     # -> turbmom_rolls_steady_check.log

1. Manufactured steady state, model 'rdt2' on a small grid. A z-varying field q* (sheared u with a streak, a roll
   in psi, k = 0 at the walls, om large near the walls) is made the exact steady solution by the source
   s = r(q*). PTC starts from the z-mean of q* (no roll at all) and must reach q* to 1e-7 of the field scales.
   This checks the sparse Jacobian, the ordering, the coloured assembly and the PTC loop on the nonlinear
   turbulent rows.
2. Laminar plane Couette (h = 1, nu = 1) seeded with a finite roll: PTC must return the exact linear profile with
   psi = 0 (the only steady state).
3. couette_fixed_tau on laminar Couette: mean wall shear 1 requires U_w = 2 exactly.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import rolls, rolls_steady as RS  # noqa: E402

BETA = 3.0
CLOS = dict(a=0.5, b=1 / np.pi**2, bs=1 / np.pi**2, s=1.0, ss=1.0)


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Check of src/turbmom/rolls_steady.py (infrastructure).")
    # 1 manufactured steady state
    y = rolls.full_gap(rolls.half_grid(1.0, 24, 0.01)); nz = 12
    g = rolls.Grid(y, nz=nz)
    pr = rolls.Problem(g, "rdt2", walls=(0.0, 30.0), closure=CLOS)
    z = np.arange(nz) * (2 * np.pi / BETA) / nz
    Yg, Zg = np.meshgrid(y, z, indexing="ij")
    q = np.zeros((5, g.ny, nz))
    q[0] = 15 * Yg + 2 * np.sin(np.pi * Yg / 2) * np.cos(BETA * Zg) * np.sin(np.pi * Yg / 2)
    q[1] = 0.05 * np.sin(np.pi * Yg / 2) ** 2 * np.sin(BETA * Zg)
    lap = lambda f: np.vstack([np.zeros((1, nz)), g.div_face(g.face_diff(f)), np.zeros((1, nz))]) + rolls.dz(f, BETA, 2)
    q[2] = -lap(q[1])
    for (j0, j1, j2, cw) in g.woods:
        q[2, j0] = -(cw[0] * q[1, j1] + cw[1] * q[1, j2])
    q[3] = 3.0 * (Yg * (2 - Yg)) ** 2 * (1 + 0.2 * np.cos(BETA * Zg + Yg))
    q[4] = (20.0 + 200 * np.exp(-Yg / 0.05) + 200 * np.exp(-(2 - Yg) / 0.05)) * (1 + 0.1 * np.sin(BETA * Zg))
    q[4, [0, 1, -2, -1], :] = pr.w_wall
    s = pr.residual(q, BETA)
    Q0 = np.repeat(q.mean(axis=2)[:, :, None], nz, axis=2)
    Q, info = RS.ptc(pr, Q0, BETA, source=s)
    sc = RS._scales(pr, q)
    e1 = float(np.max(np.abs(Q - q) / sc))
    ok1 = e1 < 1e-7
    P(f"1. manufactured steady state (rdt2, ny {g.ny}, nz {nz}): PTC steps {info['steps']}; max |Q - q*| / scale = {e1:.1e}; "
      f"{'PASS' if ok1 else 'FAIL'}")
    # 2 laminar Couette with a finite seed
    y = rolls.full_gap(rolls.half_grid(1.0, 40, 0.01)); nz = 12
    g = rolls.Grid(y, nz=nz)
    pr = rolls.Problem(g, "laminar", walls=(0.0, 2.0))
    z = np.arange(nz) * (2 * np.pi / BETA) / nz
    Yg, Zg = np.meshgrid(y, z, indexing="ij")
    q = np.zeros((3, g.ny, nz)); q[0] = Yg + 0.3 * np.sin(np.pi * Yg / 2) * np.cos(BETA * Zg)
    q[1] = 0.2 * np.sin(np.pi * Yg / 2) ** 2 * np.sin(BETA * Zg)
    Q, info = RS.ptc(pr, q, BETA)
    e2 = max(float(np.max(np.abs(Q[0] - Yg))), float(np.max(np.abs(Q[1]))))
    ok2 = e2 < 1e-9
    P(f"2. laminar Couette, finite roll seed: PTC steps {info['steps']}; max(|U - y|, |psi|) = {e2:.1e}; {'PASS' if ok2 else 'FAIL'}")
    # 3 fixed mean wall shear
    mk = lambda Uw: rolls.Problem(g, "laminar", walls=(0.0, Uw))
    Q, Uw, p, inf = RS.couette_fixed_tau(mk, q, 1.3, BETA)
    ok3 = abs(Uw - 2.0) < 1e-6
    P(f"3. couette_fixed_tau, laminar: U_w = {Uw:.9f} (exact 2), secant steps {inf['outer']}; {'PASS' if ok3 else 'FAIL'}")
    P(f"STEADY CHECK: {'PASS' if (ok1 and ok2 and ok3) else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
