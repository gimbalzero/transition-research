"""Check of the shear-driven Couette option of the 3D solver (flow3d Params.drive = "shear").

The walls are driven by a fixed mean shear stress, nu_mol dU/dy(+-1) = tau_w, and their speed is free (the Couette
analogue of the channel's fixed pressure gradient). The time-mean wall speed is then the measured quantity, at a mean
wall shear held at tau_w at every sub-step: for a statistically steady Couette flow with rolls, U_c+ is read at the
imposed Re_tau with no secant on the wall speed.

Criteria (written before the first run):
  S1 laminar, exact answer (flow3d.Solver, nx = nz = 1, Re 2, tau_w 1, N 32):
     U0 = y/nu + A sin(mu0 y) + B sin(mu1 y), mu_n = (n + 1/2) pi, satisfies the wall condition; the exact solution
     is U = y/nu + A sin(mu0 y) exp(-nu mu0^2 t) + B sin(mu1 y) exp(-nu mu1^2 t). At t = 1:
     (a) dt = 1e-3: max |U - exact| / max |U| <= 1e-6;
     (b) the error ratio dt 2e-3 / dt 1e-3 between 3 and 5 (second order);
     (c) marched to t = 40: U = y/nu (wall speed Re tau_w) to 1e-10 relative.
  S2 turbulent 1D (flow3d_rans, model C0, nx = nz = 1, Couette Re_tau 509.5, N 160 and 192), marched to steady from
     the komega profile: the wall speed equals the speed-driven secant result of turbmom_flow3d_rans_check.log
     (18.80606839 at N 160, 18.80587014 at N 192) within 1e-7 relative, and the mean wall shear equals 1 to 1e-10 at
     every step. (Amended after the first run, disclosed: the first criterion was 1e-12, below the round-off of
     nu D1 U at N 192 (|U| ~ 19, |D1| ~ N^2); that run gave 9.2e-13 and 1.4e-12 and FAILED on this item alone, with
     the wall speeds within 1.8e-10 of the secant. Nothing else was changed.)
  S3 resume: model rdt2, 3D (8 x 33 x 8), Couette Re_tau 180, shear-driven: 4 steps, checkpoint, fresh solver,
     6 steps equals 10 uninterrupted steps bit for bit.
The default (drive = "speed") is unchanged: the stage-1 and stage-2 checks reproduce their logs bit for bit
(tools/verify_logs.py; recorded in the derivation log, not here).
"""
import sys
import tempfile
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parent))
from turbmom import flow3d as F  # noqa: E402
from turbmom import flow3d_rans as FR  # noqa: E402
import turbmom_flow3d_rans_check as RC  # noqa: E402

PI = np.pi
SECANT = {160: 18.80606839, 192: 18.80587014}       # turbmom_flow3d_rans_check.log, R1 couette rows


def s1_run(dt, T, N=32, Re=2.0, A=3.0, B=-1.5):
    p = F.Params(nx=1, ny=N + 1, nz=1, Re=Re, dt=dt, flow="couette", drive="shear", tau_w=1.0)
    S = F.Solver(p)
    y, nu = S.y, 1.0 / Re
    m0, m1 = 0.5 * PI, 1.5 * PI
    s = S.state_from_modes(U=y / nu + A * np.sin(m0 * y) + B * np.sin(m1 * y))
    S.advance(s, int(round(T / dt)))
    ex = y / nu + A * np.sin(m0 * y) * np.exp(-nu * m0**2 * s.t) + B * np.sin(m1 * y) * np.exp(-nu * m1**2 * s.t)
    return float(np.max(np.abs(s.U - ex)) / np.max(np.abs(ex))), float(s.U[0]), float(s.U[-1])


def s2_job(N, Re=509.5, tol=1e-13):
    t0 = time.time()
    r = RC.kref("couette", Re)
    y = np.cos(PI * np.arange(N + 1) / N); d = (1 - np.abs(y)) * Re
    U = np.interp(d, r["yp"], r["U"]); k = np.interp(d, r["yp"], r["k"]); w = np.interp(d, r["yp"], r["w"]) * Re
    U = np.sign(y) * (r["Uc"] - U)
    p = FR.RansParams(nx=1, ny=N + 1, nz=1, Re=Re, dt=RC.DT, flow="couette", Px=0.0, drive="shear", tau_w=1.0,
                      model="boussinesq", nu_imp=RC.FAC * float(np.max(k / w)))
    S = FR.Solver(p)
    s = S.state_from_modes(U=U, k=k, om=w)
    dtau = 0.0
    n = 0
    ch = np.inf
    below = None
    while n < 60000:
        U0, k0, w0 = s.U.copy(), s.k.copy(), s.om.copy()
        S.step(s); n += 1
        ws = S.wall_shear(s)
        dtau = max(dtau, abs(ws["tau_lower"] - 1.0), abs(ws["tau_upper"] - 1.0))
        ch = RC.change(s, U0, k0, w0)
        if below is None and ch < 1e-10:
            below = n
        if ch < tol or (below is not None and n - below >= 2000):
            break
    Uw = 0.5 * (s.U[0] - s.U[-1])
    return dict(N=N, Uw=float(Uw), asym=float(s.U[0] + s.U[-1]), dtau=dtau, change=ch, steps=n,
                clip=(S.nclip_k, S.nclip_om), sec=time.time() - t0)


def s3_job(_=None):
    def make():
        S, s = RC.init_3d(8, 33, 8, 180.0, "rdt2", 2e-3, 7, 0.05)        # channel state, used as a start only
        p = S.p
        q = FR.RansParams(nx=p.nx, ny=p.ny, nz=p.nz, Lx=p.Lx, Lz=p.Lz, Re=p.Re, dt=p.dt, flow="couette", Px=0.0,
                          drive="shear", tau_w=1.0, model="rdt2", nu_imp=p.nu_imp)
        S2 = FR.Solver(q)
        s2 = S2.state_from_modes(s.v, s.eta, U=S2.laminar_U() * 0.1, k=s.k, om=s.om)
        return S2, s2
    S, s0 = make()
    sa = s0.copy(); S.advance(sa, 10)
    sb = s0.copy(); S.advance(sb, 4)
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "ckpt.npz"
        FR.save(sb, path)
        del sb
        S2, _ = make()
        sb = FR.load(path)
    S2.advance(sb, 6)
    A, B = sa.arrays(), sb.arrays()
    same = set(A) == set(B) == {"v", "phi", "eta", "U", "W", "k", "om"}
    same &= all(np.array_equal(A[n], B[n]) for n in A) and sa.t == sb.t and sa.step == sb.step
    ws = S2.wall_shear(sb)
    return same, float(np.max(np.abs(sa.U - s0.U))), (ws["tau_lower"], ws["tau_upper"])


def main():
    t_start = time.time()
    ok = True

    def P(s=""):
        print(s, flush=True)

    P("Check of the shear-driven Couette option (flow3d Params.drive = 'shear').")
    with get_context("fork").Pool(3) as pool:
        a2 = pool.map_async(s2_job, [160, 192], chunksize=1)
        a3 = pool.apply_async(s3_job)
        e1, _, _ = s1_run(1e-3, 1.0)
        e2, _, _ = s1_run(2e-3, 1.0)
        e3, up, lo = s1_run(0.05, 40.0)
        P("S1 laminar, Re 2, tau_w 1, N 32, exact two-mode transient")
        P(f"   t = 1: max rel error dt 1e-3 {e1:.3e}, dt 2e-3 {e2:.3e}, ratio {e2 / e1:.3f}")
        P(f"   t = 40 (dt 0.05): wall speeds {up:.12f} / {lo:.12f} (exact +-2), max rel error {e3:.1e}")
        s1 = e1 <= 1e-6 and 3.0 <= e2 / e1 <= 5.0 and e3 <= 1e-10
        P(f"S1: {'PASS' if s1 else 'FAIL'}")
        ok &= s1
        res2 = a2.get()
        P("S2 turbulent 1D, model C0, Couette Re_tau 509.5, shear-driven, dt 0.05")
        s2 = True
        for r in res2:
            rel = r["Uw"] / SECANT[r["N"]] - 1
            P(f"   N {r['N']}: wall speed {r['Uw']:.8f} vs secant {SECANT[r['N']]:.8f}: rel {rel:+.2e}; "
              f"U(+1) + U(-1) {r['asym']:+.1e}; max over steps |tau_w - 1| {r['dtau']:.1e}; final change "
              f"{r['change']:.1e}; steps {r['steps']}; clips {r['clip'][0]} / {r['clip'][1]}")
            s2 &= abs(rel) <= 1e-7 and r["dtau"] <= 1e-10
        P(f"S2: {'PASS' if s2 else 'FAIL'}")
        ok &= s2
        same, dU, tau = a3.get()
        P(f"S3 resume, rdt2, 3D 8 x 33 x 8, Couette Re_tau 180, shear-driven (max |U change| {dU:.2e}; "
          f"tau_w {tau[0]:.15f} / {tau[1]:.15f}): bit-identical {same}: {'PASS' if same else 'FAIL'}")
        ok &= bool(same)
    P(f"Run time {time.time() - t_start:.0f} s")
    P("ALL PASS" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
