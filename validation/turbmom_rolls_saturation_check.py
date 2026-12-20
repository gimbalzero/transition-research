"""Saturation check of src/turbmom/rolls_steady.py (D81 section 9.1; no turbulence model is tested).

    python validation/turbmom_rolls_saturation_check.py     # -> turbmom_rolls_saturation_check.log

Judge report D81_derivation_rev5, finding 1: the 1D base is an exact steady root of the 2D-3C residual, and when it
is linearly unstable a Newton-like march (PTC with growing dt) can return to it, so "no roll" from PTC says nothing
about the physics. This check runs the solver on a problem with an unstable trivial root and a known saturated
state, laminar plane Couette in a frame rotating about the spanwise axis (rolls.Problem rotation option).

Known answers. For streamwise-invariant motion, rotating plane Couette maps exactly onto Rayleigh-Benard convection
at Prandtl number 1 (u' <-> temperature, both diffused by nu; the Coriolis force 2 Om_f d_z u plays buoyancy; the
shear minus rotation 2 Om_f (S - 2 Om_f) d^4 / nu^2 plays the Rayleigh number). Hence:
  (a) onset Ra_c = 1707.762 at k d = 3.117 (rigid-rigid; Reid & Harris 1958, Chandrasekhar 1961);
  (b) above onset a steady saturated roll state exists and is stable to 2D-3C perturbations at this period
      (Busse 1978 review: 2D rolls stable near onset at Pr ~ 1); its torque ratio tau_w / (nu S) plays Nu > 1.
The saturated state's value is "known" here by an independent method: a time-accurate march with a small fixed
step (linearly implicit Euler, dt = 0.02 / lambda) from a small seed. Criteria, frozen before the first run:
  C1 onset: Ra_c from the zero of the leading growth rate at k d = 3.117 within 0.5% of 1707.762 on both grids, and the
     two grids agree within 0.2%;
  C2 the capped march (dt_max = 0.5 / lambda, lambda the base's leading growth rate) from two seeds (max|v| = 1e-3 S H
     and 0.3 S H) converges, and both reach the small-step reference: torque ratio within 1e-6 relative, max|v| within
     1e-5 relative;
  C3 the saturated state is a root: final equilibrated residual <= 1e-8;
  C4 Nu - 1 > 0.05 (the state is a roll, not the base);
  C5 couette_fixed_tau with the capped march on the rotating rolls (rotation held fixed as a rate; from the reference
     state, whose mean wall shear is Nu S < 1) reaches mean wall shear 1 to 1e-7 with the rolls kept (max|v| > 0);
  C6 laminar plane Poiseuille, G-driven, by PTC from a roll seed: the exact parabola to 1e-10 and mean wall shear
     G h to 1e-10 (the channel forcing path of K2b).
Reading (no criterion): the uncapped PTC (dt growing to Newton) from the small seed, its final max|v| (the judge's
predicted snap back to the base).
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import rolls, rolls_steady as RS  # noqa: E402

RA_C, KD_C = 1707.762, 3.117
H = 10.0                       # half gap; gap d = 2 H; nu = 1
D = 2 * H
S = 0.4                        # base shear rate (Ra analogue up to S^2 d^4 / 4 = 6400)
BETA = KD_C / D
NZ = 16
GRIDS = (32, 48)               # half-gap cells (geometric, first cell 0.5 H / n)


def grid(n, nz=8):
    return rolls.Grid(rolls.full_gap(rolls.half_grid(H, n, 0.5 * H / n)), nz=nz)


def ra(r):
    """Rayleigh analogue 2 Om_f (S - 2 Om_f) d^4 with 2 Om_f = r S."""
    return r * S * (S - r * S) * D**4


def problem(g, r, Uw=D * S):
    return rolls.Problem(g, "laminar", walls=(0.0, Uw), rotation=0.5 * r * S)


def growth(g, r):
    q = np.zeros((3, g.ny)); q[0] = S * g.y
    lam, V, X = problem(g, r).eigs(q, BETA)
    i = int(np.argmax(lam.real))
    return float(lam.real[i]), V[:, i], X


def onset(n):
    g = grid(n)
    a, b = 0.06, 0.08
    fa, fb = growth(g, a)[0], growth(g, b)[0]
    for _ in range(40):                       # bisection on the sign of the growth rate
        c = 0.5 * (a + b); fc = growth(g, c)[0]
        if np.sign(fc) == np.sign(fa):
            a, fa = c, fc
        else:
            b, fb = c, fc
    return ra(0.5 * (a + b))


def seed(g8, gz, r, amp):
    lam, v, X = growth(g8, r)
    pr8 = problem(g8, r)
    qh = pr8.full_vector(v, X)
    z = np.arange(NZ) * (2 * np.pi / BETA) / NZ
    Q = np.zeros((3, gz.ny, NZ)); Q[0] = (S * gz.y)[:, None]
    mode = np.real(qh[:, :, None] * np.exp(1j * BETA * z)[None, None, :])
    vmax = np.max(np.abs(rolls.dz(mode[1], BETA)))
    return Q + (amp / vmax) * mode, lam


def torque(pr, Q):
    return RS.mean_wall_shear(pr, Q) / S


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Saturation check of src/turbmom/rolls_steady.py: rotating plane Couette (Rayleigh-Benard analogue, Pr = 1).")
    ok = True
    # C1 onset
    rc = [onset(n) for n in GRIDS]
    c1 = all(abs(x / RA_C - 1) <= 5e-3 for x in rc) and abs(rc[0] / rc[1] - 1) <= 2e-3
    P(f"C1 onset at k d {KD_C}: Ra_c {rc[0]:.2f} (n {GRIDS[0]}), {rc[1]:.2f} (n {GRIDS[1]}); exact {RA_C}: "
      f"{'PASS' if c1 else 'FAIL'}")
    ok &= c1
    # saturated state at Ra = 2 Ra_c
    r2 = 0.5 * (1 - np.sqrt(1 - 4 * 2 * RA_C / (S**2 * D**4)))
    n = GRIDS[0]; g8 = grid(n); gz = grid(n, NZ)
    pr = problem(gz, r2)
    lam = growth(g8, r2)[0]
    cap = 0.5 / lam
    P(f"Ra = 2 Ra_c (2 Om_f / S = {r2:.6f}); base leading growth rate lambda {lam:.4e}; dt_max = 0.5/lambda = {cap:.4e}")
    Q0s, _ = seed(g8, gz, r2, 1e-3 * S * H)
    Q0b, _ = seed(g8, gz, r2, 0.3 * S * H)
    ref, iref = RS.ptc(pr, Q0s, BETA, dt_max=0.02 / lam, dt0=0.02 / lam, maxstep=20000)
    Nref = torque(pr, ref); vref = RS.roll_amplitude(pr, ref, BETA)[0]
    P(f"reference (fixed dt 0.02/lambda, small seed): {iref['steps']} steps, Nu {Nref:.10f}, max|v| {vref:.8e}, "
      f"res {iref['res']:.1e}")
    c2 = c3 = True
    for name, Q0 in (("small", Q0s), ("large", Q0b)):
        Qc, ic = RS.ptc(pr, Q0, BETA, dt_max=cap, maxstep=4000)
        Nc = torque(pr, Qc); vc = RS.roll_amplitude(pr, Qc, BETA)[0]
        dN, dv = abs(Nc / Nref - 1), abs(vc / vref - 1)
        P(f"capped march, {name} seed: {ic['steps']} steps, Nu {Nc:.10f} (rel diff {dN:.1e}), max|v| {vc:.8e} "
          f"(rel diff {dv:.1e}), final res {ic['res']:.1e}")
        c2 &= dN <= 1e-6 and dv <= 1e-5
        c3 &= ic["res"] <= 1e-8
    c4 = Nref - 1 > 0.05
    P(f"C2 capped march reaches the reference from both seeds: {'PASS' if c2 else 'FAIL'}")
    P(f"C3 final residual <= 1e-8: {'PASS' if c3 else 'FAIL'}")
    P(f"C4 Nu - 1 = {Nref - 1:.6f} > 0.05: {'PASS' if c4 else 'FAIL'}")
    ok &= c2 and c3 and c4
    # The uncapped march reaches Newton steps near an unstable root, where its update test (upd <= TOL) sits at the
    # round-off floor: whether and when it stops differs between machine classes (94 steps here, 197 on the AVX2
    # runner, not within 400 under the AVX2 emulation; nightly_drift.md 2026-12-20) while the state does not. The
    # reading therefore reports the final state either way (read back from the march checkpoint on a VOID), with the
    # step count marked as an iteration count.
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        ck = str(Path(td) / "ptc.npz")
        try:
            Qu, iu = RS.ptc(pr, Q0s, BETA, ckpt=ck)
            nst, rfin = iu["steps"], iu["res"]
        except RuntimeError:
            c = np.load(ck)
            Qu, nst, rfin = c["Q"].copy(), int(c["step"]), float(c["hist"][-1][2])
    P(f"reading: uncapped PTC from the small seed: max|v| {RS.roll_amplitude(pr, Qu, BETA)[0]:.3e}, "
      f"Nu {torque(pr, Qu):.10f} (base Nu = 1), final res {rfin:.1e}, iters {nst}")
    # C5 fixed mean wall shear with the capped march (target: mean |dU/dy| at the walls = 1 in these units)
    Qf, Uwf, prf, inf_ = RS.couette_fixed_tau(lambda U: problem(gz, r2, U), ref, D * S, BETA, dt_max=cap, maxstep=4000)
    tf = RS.mean_wall_shear(prf, Qf)
    c5 = abs(tf - 1) <= 1e-7 and RS.roll_amplitude(prf, Qf, BETA)[0] > 1e-3 * vref
    P(f"C5 couette_fixed_tau (capped): U_w {Uwf:.8f}, mean wall shear {tf:.10f}, max|v| "
      f"{RS.roll_amplitude(prf, Qf, BETA)[0]:.3e}, secant steps {inf_['outer']}: {'PASS' if c5 else 'FAIL'}")
    ok &= c5
    # C6 G-driven laminar channel by PTC from a roll seed
    G = 0.01
    prc = rolls.Problem(gz, "laminar", walls=(0.0, 0.0), G=G)
    Qc0 = np.zeros((3, gz.ny, NZ)); zz = np.arange(NZ) * (2 * np.pi / BETA) / NZ
    Qc0[1] = 3.0 * (np.sin(np.pi * gz.y / D) ** 2)[:, None] * np.cos(BETA * zz)[None, :]
    Qp, ip = RS.ptc(prc, Qc0, BETA)
    exact = 0.5 * G * gz.y * (D - gz.y)
    e_u = float(np.max(np.abs(Qp[0] - exact[:, None]))) / exact.max()
    tw = RS.mean_wall_shear(prc, Qp)
    c6 = e_u <= 1e-10 and abs(tw / (G * H) - 1) <= 1e-10 and np.max(np.abs(Qp[1])) <= 1e-10 * 3.0
    P(f"C6 G-driven channel: max |u - parabola| / max {e_u:.1e}, mean wall shear / (G H) - 1 {tw / (G * H) - 1:.1e}, "
      f"max|psi| {np.max(np.abs(Qp[1])):.1e}: {'PASS' if c6 else 'FAIL'}")
    ok &= c6
    P(f"ALL {'PASS' if ok else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
