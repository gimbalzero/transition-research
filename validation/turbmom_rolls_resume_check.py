"""Exact-resume check of src/turbmom/rolls_steady.py (owner decision 2026-12-15: a long run may be resumed only with a
solver whose resume is shown bit-identical in a committed check). No turbulence model is tested.

    python validation/turbmom_rolls_resume_check.py     # -> turbmom_rolls_resume_check.log

1. ptc on the manufactured 'rdt2' steady problem of validation/turbmom_rolls_steady_check.py (turbulent rows,
   positivity clip, lagged Jacobian): an uninterrupted march against one interrupted at step 5 (between Jacobian
   refreshes) and one at step 6 (at a refresh), each resumed from its checkpoint. The final states must be equal bit
   for bit, and so must the step count, the final residual and the whole (dt, residual, update) history.
2. couette_fixed_tau with the capped march on the rotating plane Couette problem of
   validation/turbmom_rolls_saturation_check.py: uninterrupted against interrupted in the second inner march at
   step 3, then resumed (the first march is loaded from its finished file). Final state, wall speed and inner step
   counts equal bit for bit.
"""
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parent))
from turbmom import rolls, rolls_steady as RS  # noqa: E402
import turbmom_rolls_saturation_check as SC  # noqa: E402

BETA = 3.0
CLOS = dict(a=0.5, b=1 / np.pi**2, bs=1 / np.pi**2, s=1.0, ss=1.0)


def manufactured():
    """The steady check's case 1 (same fields)."""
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
    return pr, q, pr.residual(q, BETA), np.repeat(q.mean(axis=2)[:, :, None], nz, axis=2)


def same(a, b):
    return np.array_equal(a, b)


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Exact-resume check of src/turbmom/rolls_steady.py (ptc and couette_fixed_tau checkpoints).")
    ok = True
    pr, qs, src, Q0 = manufactured()
    Qa, ia = RS.ptc(pr, Q0, BETA, source=src)
    for k in (5, 6):
        with tempfile.TemporaryDirectory() as d:
            ck = str(Path(d) / "m.npz")
            try:
                RS.ptc(pr, Q0, BETA, source=src, ckpt=ck, _abort_at=k)
                P(f"1 interruption at step {k} did not happen"); ok = False; continue
            except RS.Interrupted:
                pass
            Qb, ib = RS.ptc(pr, Q0, BETA, source=src, ckpt=ck)
        eq = same(Qa, Qb) and ia["steps"] == ib["steps"] and ia["res"] == ib["res"] and ia["hist"] == ib["hist"]
        P(f"1 manufactured rdt2, interrupted at step {k} and resumed: steps {ia['steps']} / {ib['steps']}, "
          f"max |dQ| {float(np.max(np.abs(Qa - Qb))):.1e}, history equal {ia['hist'] == ib['hist']}: "
          f"{'PASS' if eq else 'FAIL'}")
        ok &= eq
    # 2 secant on the rotating Couette rolls
    r2 = 0.5 * (1 - np.sqrt(1 - 4 * 2 * SC.RA_C / (SC.S**2 * SC.D**4)))
    g8 = SC.grid(SC.GRIDS[0]); gz = SC.grid(SC.GRIDS[0], SC.NZ)
    lam = SC.growth(g8, r2)[0]
    Q0, _ = SC.seed(g8, gz, r2, 0.3 * SC.S * SC.H)
    mk = lambda U: SC.problem(gz, r2, U)
    Qa, Ua, _, ia = RS.couette_fixed_tau(mk, Q0, SC.D * SC.S, SC.BETA, dt_max=0.5 / lam, maxstep=4000)
    with tempfile.TemporaryDirectory() as d:
        try:
            RS.couette_fixed_tau(mk, Q0, SC.D * SC.S, SC.BETA, dt_max=0.5 / lam, maxstep=4000, ckpt_dir=d, _abort=(1, 3))
            P("2 interruption did not happen"); ok = False
        except RS.Interrupted:
            Qb, Ub, _, ib = RS.couette_fixed_tau(mk, Q0, SC.D * SC.S, SC.BETA, dt_max=0.5 / lam, maxstep=4000, ckpt_dir=d)
            eq = same(Qa, Qb) and Ua == Ub and ia["inner"] == ib["inner"] and ia["res"] == ib["res"]
            P(f"2 couette_fixed_tau (capped), interrupted in march 2 at step 3 and resumed: U_w {Ua!r} / {Ub!r}, "
              f"inner steps {ia['inner']} / {ib['inner']}, max |dQ| {float(np.max(np.abs(Qa - Qb))):.1e}: "
              f"{'PASS' if eq else 'FAIL'}")
            ok &= eq
    P(f"ALL {'PASS' if ok else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
