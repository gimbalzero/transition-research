"""Stage-1 check of src/turbmom/flow3d.py, the 3D velocity-vorticity pseudo-spectral channel / Couette solver
(no turbulence model is tested).

    python validation/turbmom_flow3d_check.py     # -> turbmom_flow3d_check.log

Criteria (fixed by the coordinator before the first run):
  C1 independent Orr-Sommerfeld eigensolver, plane Poiseuille: Re 10000, alpha 1: c = 0.23752649 + 0.00373967i
     (Orszag 1971, JFM 50, 689) to 1e-7 in each part; Re 5772.22, alpha 1.02056: |Im c| < 1e-5.
  C2 2D time stepper (nz = 1, Lx = 2 pi): Re 10000, C1 mode at amplitude 1e-6, T >= 20: energy growth rate
     = 2 alpha Im c to 0.1% (relative), phase speed = Re c to 1e-5.
  C3 oblique mode alpha = beta = 1 (Lz = 2 pi), Re 10000: 3D OS eigenvalue and Squire's transformation
     c_3D(alpha, beta, Re) = c_2D(k, Re alpha / k) agree to 1e-8; time stepper growth rate to 0.1%; a Squire mode
     (eta only) decays at 2 Re(lam_Squire) to 0.1%.
  C4 laminar Couette (walls +-1, from rest) and Poiseuille (from zero) reach the exact profile and wall shear to 1e-10.
  C5 random divergence-free field with the wall conditions, nu = 0: dE/dt of the explicit terms (u x omega and
     Coriolis, projected) / (E max|grad u|) < 1e-12; divergence after a step < 1e-12 (relative to max|grad u|).
  C6 spanwise-rotating plane Couette, nx = 1 (Rayleigh-Benard analogue, Pr 1; gap d = 2, S = U_w, nu = 1/Re,
     Ra = 2 Om_r (S - 2 Om_r) d^4 / nu^2 with Om_r the frame rotation rate): (a) onset from the time stepper's
     linear growth rate at kz d = 3.117 within 0.5% of Ra_c = 1707.762; (b) at Ra = 2 Ra_c a steady saturated roll;
     torque ratio tau_w / (nu S) within 1% of the coordinator's 2D-3C finite-difference value 1.6634880
     (validation/turbmom_rolls_saturation_check.py scaling: S^2 d^4 / nu^2 = 25600, so Re = 40 with S = 1), and
     two N values agreeing within 1e-5.
  C7 a run interrupted after k steps and resumed from its checkpoint equals the uninterrupted run bit for bit.
"""
import sys
import tempfile
from pathlib import Path

import numpy as np
from numpy.polynomial import chebyshev as cheb

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import flow3d as F  # noqa: E402

C_ORSZAG = 0.23752649 + 0.00373967j
RA_C, KD_C = 1707.762, 3.117
FD_TORQUE = 1.6634880
N_OS = 64                       # Chebyshev degree for C1-C3 (stepper and eigensolver share the nodes)


def run_mode(Re, alpha, beta, v0, eta0, dt=0.01, T=20.0, track="v"):
    """March a small single-mode perturbation of laminar Poiseuille; return (growth rate of energy, phase speed)."""
    N = len(v0) - 1
    nz = 1 if beta == 0 else 4
    p = F.Params(nx=4, ny=N + 1, nz=nz, Lx=2 * np.pi / alpha, Lz=2 * np.pi / beta if beta else 2 * np.pi, Re=Re,
                 dt=dt, flow="channel")
    S = F.Solver(p)
    iz = 0 if beta == 0 else 1
    vh = np.zeros((N + 1, S.nkz, S.nkx), complex); eh = vh.copy()
    amp = 1e-6 / max(np.max(2 * np.abs(v0)), np.max(2 * np.abs(eta0)))
    vh[:, iz, 1] = amp * v0; eh[:, iz, 1] = amp * eta0
    s = S.state_from_modes(vh, eh)
    ref = (vh if track == "v" else eh)[:, iz, 1]
    def proj(s):
        return np.sum(S.wq * np.conj(ref) * (s.v if track == "v" else s.eta)[:, iz, 1])
    E0, ph = S.perturbation_energy(s), [np.angle(proj(s))]
    for _ in range(int(round(T / dt))):
        S.step(s); ph.append(np.angle(proj(s)))
    ph = np.unwrap(ph)
    return np.log(S.perturbation_energy(s) / E0) / s.t, -(ph[-1] - ph[0]) / (alpha * s.t), s.t


def rotating_couette(N, nz, Ra, Re=40.0, dt=0.05):
    beta = KD_C / 2.0
    r = 0.5 * (1 - np.sqrt(1 - 4 * Ra / (16 * Re**2)))      # 2 Om_r / S
    p = F.Params(nx=1, ny=N + 1, nz=nz, Lz=2 * np.pi / beta, Re=Re, dt=dt, flow="couette", Uw=1.0, Om=0.5 * r)
    return F.Solver(p), r


def torque(S, s):
    w = S.wall_shear(s)
    return 0.5 * (w["dUdy_lower"] + w["dUdy_upper"])          # S = 1, so tau_w / (nu S) = mean dU/dy at the walls


def vmax_fine(S, s):
    """max |v| of the spectral interpolant (nx = 1): dense sampling (8 N points in y, 8 nzp in z), then Nelder-Mead
    refinement of the maximum in (y, z)."""
    from scipy.optimize import minimize
    mz = np.r_[np.arange(S.Mz + 1), np.arange(-S.Mz, 0)]
    vh = s.v[:, :, 0]

    def field(y, z):
        vy = F.cheb_interp_matrix(S.N, np.atleast_1d(y)) @ vh
        return np.real(vy @ np.exp(1j * np.outer(S.kz, np.atleast_1d(z))))

    yd = np.cos(np.pi * (np.arange(8 * S.N) + 0.5) / (8 * S.N))
    zd = np.arange(8 * S.nzp) * S.p.Lz / (8 * S.nzp)
    A = np.abs(field(yd, zd))
    i, j = np.unravel_index(np.argmax(A), A.shape)
    f = lambda q: -abs(field(np.clip(q[0], -1, 1), q[1])[0, 0])   # noqa: E731
    r = minimize(f, [yd[i], zd[j]], method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-16, maxiter=2000))
    return float(max(-r.fun, A[i, j]))


def onset_growth(N, Ra, dt=0.05, T=150.0, Tw=20.0):
    S, r = rotating_couette(N, 3, Ra, dt=dt)
    vh = np.zeros((N + 1, S.nkz, S.nkx), complex)
    vh[:, 1, 0] = vh[:, 2, 0] = 1e-6 * (1 - S.y**2) ** 2
    s = S.state_from_modes(vh)
    n, m = int(round(T / dt)), int(round(Tw / dt))
    S.advance(s, n - m); E1 = S.perturbation_energy(s)
    S.advance(s, m); E2 = S.perturbation_energy(s)
    return np.log(E2 / E1) / (2 * m * dt)


def saturate(N, nz, T=300.0, dt=0.05, chunk=50.0):
    S, r = rotating_couette(N, nz, 2 * RA_C, dt=dt)
    vh = np.zeros((N + 1, S.nkz, S.nkx), complex)
    vh[:, 1, 0] = vh[:, -1, 0] = 0.05 * (1 - S.y**2) ** 2
    s = S.state_from_modes(vh)
    hist = []
    while s.t < T - 1e-9:
        S.advance(s, int(round(chunk / dt)))
        hist.append((s.t, torque(S, s), vmax_fine(S, s)))
    return S, s, r, hist


def random_field(S, rng, Uw_zero=True):
    y = S.y
    def rpoly(deg, shape):
        c = rng.standard_normal(shape + (deg + 1,)) + 1j * rng.standard_normal(shape + (deg + 1,))
        T = np.array([cheb.chebval(y, np.eye(deg + 1)[k]) for k in range(deg + 1)])
        return np.einsum("...k,ky->y...", c, T)
    sh = (S.nkz, S.nkx)
    vh = ((1 - y**2) ** 2)[:, None, None] * rpoly(10, sh)       # v = v' = 0 at the walls, degree 14
    eh = (1 - y**2)[:, None, None] * rpoly(12, sh)              # eta = 0 at the walls, degree 14
    U = (1 - y**2) * rpoly(12, ()).real
    W = (1 - y**2) * rpoly(12, ()).real
    return S.state_from_modes(vh, eh, U, W)


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Stage-1 check of src/turbmom/flow3d.py (3D velocity-vorticity pseudo-spectral solver, KMM 1987; SMR91 RK3/CN).")
    ok = True

    # ---------------------------------------------------------------- C1
    res = {}
    for N in (N_OS, 80):
        c, _ = F.os_eigs(N, 10000.0, 1.0)
        cc, _ = F.os_eigs(N, 5772.22, 1.02056)
        res[N] = (c[0], cc[0])
        P(f"C1 OS eigensolver N {N}: Re 10000 alpha 1: c = {c[0].real:.10f} + {c[0].imag:.10f}i "
          f"(diff from Orszag {c[0].real - C_ORSZAG.real:+.1e}, {c[0].imag - C_ORSZAG.imag:+.1e}); "
          f"Re 5772.22 alpha 1.02056: Im c = {cc[0].imag:+.2e}")
    c1 = all(abs(a.real - C_ORSZAG.real) <= 1e-7 and abs(a.imag - C_ORSZAG.imag) <= 1e-7 and abs(b.imag) < 1e-5
             for a, b in res.values())
    P(f"C1 Orszag value to 1e-7 and critical point |Im c| < 1e-5 (both N): {'PASS' if c1 else 'FAIL'}")
    ok &= c1

    # ---------------------------------------------------------------- C2
    lam, v0, e0 = F.os_mode_3d(N_OS, 10000.0, 1.0, 0.0)
    c2d = 1j * lam / 1.0
    rate, cr, T = run_mode(10000.0, 1.0, 0.0, v0, e0)
    er, ec = rate / (2 * 1.0 * c2d.imag) - 1, cr - c2d.real
    c2 = abs(er) <= 1e-3 and abs(ec) <= 1e-5
    P(f"C2 2D TS mode, N {N_OS}, dt 0.01, T {T:.1f}: growth rate {rate:.8e} vs 2 alpha Im c {2 * c2d.imag:.8e} "
      f"(rel {er:+.2e}); phase speed {cr:.10f} vs {c2d.real:.10f} (diff {ec:+.1e}): {'PASS' if c2 else 'FAIL'}")
    ok &= c2

    # ---------------------------------------------------------------- C3
    c3d, _ = F.os_eigs(N_OS, 10000.0, 1.0, 1.0)
    k = np.sqrt(2.0)
    csq, _ = F.os_eigs(N_OS, 10000.0 / k, k)
    dsq = abs(c3d[0] - csq[0])
    lam3, v3, e3 = F.os_mode_3d(N_OS, 10000.0, 1.0, 1.0)
    rate3, cr3, T = run_mode(10000.0, 1.0, 1.0, v3, e3)
    er3 = rate3 / (2 * lam3.real) - 1
    P(f"C3 oblique OS mode alpha = beta = 1: c_3D = {c3d[0].real:.10f} {c3d[0].imag:+.10f}i, via Squire c_2D(k, Re/k) "
      f"= {csq[0].real:.10f} {csq[0].imag:+.10f}i, |diff| {dsq:.1e}")
    P(f"   time stepper: growth rate {rate3:.8e} vs 2 Re(lam) {2 * lam3.real:.8e} (rel {er3:+.2e}); phase speed "
      f"{cr3:.10f} vs {c3d[0].real:.10f}")
    lsq, Esq = F.squire_eigs(N_OS, 10000.0, 1.0, 1.0)
    rsq, crsq, T = run_mode(10000.0, 1.0, 1.0, np.zeros(N_OS + 1, complex), Esq[:, 0], track="eta")
    ersq = rsq / (2 * lsq[0].real) - 1
    P(f"   Squire mode (eta only): lam = {lsq[0].real:.8e} {lsq[0].imag:+.8e}i; stepper decay rate {rsq:.8e} vs "
      f"2 Re(lam) {2 * lsq[0].real:.8e} (rel {ersq:+.2e}); phase speed {crsq:.10f} vs {-lsq[0].imag:.10f}")
    c3 = dsq <= 1e-8 and abs(er3) <= 1e-3 and abs(ersq) <= 1e-3
    P(f"C3 Squire transformation to 1e-8, oblique and Squire rates to 0.1%: {'PASS' if c3 else 'FAIL'}")
    ok &= c3

    # ---------------------------------------------------------------- C4
    c4 = True
    for flow, how in (("couette", "Px"), ("channel", "Px"), ("channel", "body force")):
        bf = None
        p = F.Params(nx=4, ny=33, nz=4, Re=1.0, dt=0.01, flow=flow, Uw=1.0)
        if how == "body force":
            p.Px = 0.0
            bf = lambda u, v, w, t: (2.0 + 0 * u, None, None)        # noqa: E731  fx = 2 nu
        S = F.Solver(p, body_force=bf)
        U0 = np.zeros(33)
        if flow == "couette":
            U0[0], U0[-1] = 1.0, -1.0                                # walls set in motion at t = 0
        s = S.state_from_modes(U=U0)
        S.advance(s, 1600)
        y = S.y
        ex, dex = (y, (1.0, 1.0)) if flow == "couette" else (1 - y**2, (2.0, -2.0))
        eU = float(np.max(np.abs(s.U - ex)))
        w = S.wall_shear(s)
        eT = max(abs(w["dUdy_lower"] - dex[0]), abs(w["dUdy_upper"] - dex[1])) / 2.0 ** (flow == "channel")
        good = eU <= 1e-10 and eT <= 1e-10
        c4 &= good
        P(f"C4 laminar {flow} ({how}), N 32, Re 1, t {s.t:.0f}: max|U - exact| {eU:.1e}, wall shear rel err {eT:.1e}, "
          f"bulk {S.bulk_velocity(s):.12f}, tau (lower, upper) ({w['tau_lower']:.12f}, {w['tau_upper']:.12f}): "
          f"{'PASS' if good else 'FAIL'}")
    ok &= c4

    # ---------------------------------------------------------------- C5
    rng = np.random.default_rng(20261217)
    p = F.Params(nx=8, ny=33, nz=8, Lx=2 * np.pi, Lz=np.pi, Re=100.0, dt=0.01, flow="couette", Uw=0.0, Om=0.3)
    S = F.Solver(p)
    s = random_field(S, rng)
    tend = S.inviscid_tendency(s)
    uh, vh, wh = S.velocity_hat(s)
    ut, vt, wt = S.velocity_hat(tend)
    Nf = 2 * S.N
    Pm = F.cheb_interp_matrix(S.N, np.cos(np.pi * np.arange(Nf + 1) / Nf)); wf = F.clencurt(Nf)
    def ip(a, b):       # exact integral of the product of the two polynomial interpolants, summed over modes
        return float((np.tensordot(wf, (np.conj(F._apply(Pm, a)) * F._apply(Pm, b)).real, 1) * S.mult).sum())
    dE = sum(ip(a, b) for a, b in ((uh, ut), (vh, vt), (wh, wt)))
    E = 0.5 * sum(ip(a, a) for a in (uh, vh, wh))
    G = S.max_grad(s)
    r5 = abs(dE) / (E * G)
    S.step(s)
    d5 = S.divergence(s) / S.max_grad(s)
    c5 = r5 < 1e-12 and d5 < 1e-12
    P(f"C5 random field (8 x 33 x 8, y-degree 14, Om 0.3): E {E:.6e}, max|grad u| {G:.6e}, "
      f"|dE/dt| / (E max|grad u|) {r5:.1e}; divergence after one step (Re 100) / max|grad u| {d5:.1e}: "
      f"{'PASS' if c5 else 'FAIL'}")
    ok &= c5

    # ---------------------------------------------------------------- C6 (a)
    a, b = 1650.0, 1770.0
    fa, fb = onset_growth(32, a), onset_growth(32, b)
    for _ in range(3):
        c = b - fb * (b - a) / (fb - fa); fc = onset_growth(32, c)
        a, fa, b, fb = b, fb, c, fc
    c6a = abs(b / RA_C - 1) <= 5e-3
    P(f"C6a rotating Couette onset (nx 1, N 32, kz d {KD_C}, secant on the stepper's growth rate): Ra_c {b:.4f} "
      f"(growth rate there {fb:+.1e}); exact {RA_C} (rel {b / RA_C - 1:+.1e}): {'PASS' if c6a else 'FAIL'}")
    ok &= c6a

    # ---------------------------------------------------------------- C6 (b)
    out = {}
    for N in (32, 48):
        S, s, r, hist = saturate(N, 32)
        (t1, q1, v1), (t2, q2, v2) = hist[-2], hist[-1]
        out[N] = (q2, v2, abs(q2 / q1 - 1), abs(v2 / v1 - 1))
        P(f"C6b Ra = 2 Ra_c (2 Om_r / S = {r:.6f}), N {N}, nz 32, dt 0.05, t {t2:.0f}: torque ratio {q2:.10f}, "
          f"max|v| / (S d/2) {v2:.10f}; change over the last {t2 - t1:.0f}: {out[N][2]:.1e}, {out[N][3]:.1e}")
    q32, v32 = out[32][:2]; q48, v48 = out[48][:2]
    steady = all(o[2] <= 1e-10 and o[3] <= 1e-9 for o in out.values())
    conv = abs(q48 / q32 - 1) <= 1e-5 and abs(v48 / v32 - 1) <= 1e-5
    agree = abs(q48 / FD_TORQUE - 1) <= 1e-2
    P(f"   N convergence: torque rel diff {abs(q48 / q32 - 1):.1e}, max|v| rel diff {abs(v48 / v32 - 1):.1e}; "
      f"vs 2D-3C FD (32 cells) {FD_TORQUE}: diff {q48 - FD_TORQUE:+.7f} (rel {q48 / FD_TORQUE - 1:+.4e}); "
      f"Nu - 1 = {q48 - 1:.8f}")
    c6b = steady and conv and agree
    P(f"C6b steady, N-converged within 1e-5, within 1% of FD: {'PASS' if c6b else 'FAIL'}")
    ok &= c6b

    # ---------------------------------------------------------------- C7
    def make():
        p = F.Params(nx=8, ny=33, nz=8, Lx=2 * np.pi, Lz=np.pi, Re=100.0, dt=0.01, flow="couette", Uw=1.0, Om=0.3)
        bf = lambda u, v, w, t: (0.1 * np.sin(t) * v, None, 0.05 * u * w)   # noqa: E731
        return F.Solver(p, body_force=bf)
    S = make()
    s0 = random_field(S, np.random.default_rng(7))
    for a in ("v", "phi", "eta", "U", "W"):
        setattr(s0, a, 1e-2 * getattr(s0, a))                  # O(0.1) velocities: a smooth, stable march
    s0.U = s0.U + S.y
    S.make_consistent(s0)
    sa = s0.copy(); S.advance(sa, 10)
    sb = s0.copy(); S.advance(sb, 4)
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "ckpt.npz"
        F.save(sb, path)
        del sb
        S2 = make()
        sb = F.load(path)
    S2.advance(sb, 6)
    same = all(np.array_equal(x, y) for x, y in zip(sa.arrays().values(), sb.arrays().values()))
    same &= sa.t == sb.t and sa.step == sb.step
    P(f"C7 resume (8 x 33 x 8, rotation and body force; 4 steps, checkpoint, fresh solver, 6 steps vs 10 steps): "
      f"bit-identical {same}: {'PASS' if same else 'FAIL'}")
    ok &= same

    P(f"ALL {'PASS' if ok else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
