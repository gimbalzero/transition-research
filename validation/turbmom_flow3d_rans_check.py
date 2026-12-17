"""Stage-2 check of src/turbmom/flow3d_rans.py: the k-omega stress-model host of the 3D solver (flow3d).

    python validation/turbmom_flow3d_rans_check.py     # -> turbmom_flow3d_rans_check.log

Model: R = 2k (b + I/3), b = rolls.b_model(name, A, om, c) with A_ij = du_i/dx_j (all nine components);
'boussinesq' (C0), 'qcr' with c = 0.3 (C1), 'rdt2' (D81). pi-only k-omega host (CLOS of
validation/turbmom_rolls_base_check.py): alpha = 1/2, beta = beta* = 1/pi^2, sigma = sigma* = 1, sigma_d = 0.
Units h = 1, u_tau = 1, nu = 1/Re_tau; channel Px = 1; Couette walls at +-Uw.

Criteria (fixed by the coordinator before the first run; not loosened):
  R1 1D (nx = nz = 1), model C0, marched to steady (relative change per step below 1e-10): channel Re_tau 2000 bulk
     velocity and Couette Re_tau 509.5 centre velocity (= Uw here: walls at +-Uw, U(0) = 0) within 0.3% of
     komega.solve(geometry, Re, model="2006", yp=rolls.half_grid(Re, 300, 0.1)) with komega.W06 overridden to the
     pi-only constants as turbmom_rolls_base_check.base does; two Chebyshev N agree within 0.1%. Couette: Uw is
     iterated by a secant until the mean wall shear of the converged state is 1 (|tau_w - 1| < 1e-9, own tolerance).
  R2 the steady 1D state with two nu_imp values differs by less than 1e-9 (relative max over U, k, om).
  R3 the explicit right-hand sides (-div R, P, the k and om sources, diffusion, advection) on smooth 3D manufactured
     fields equal an independent sympy evaluation of the equations at the collocation points to 1e-8 relative
     (max |code - sympy| / max |sympy| per term; om terms at the dynamic rows 2..N-2, the others being fixed by
     the wall rule), for all three models. The fields keep A:A >= 1.17, since QCR's normalisation sqrt(A:A) is not
     smooth where A -> 0.
  R4 2D-3C limit (nx = 1): Couette Re_tau 500 on the R1-type base (C0); growth rate g (u_tau/h) of a small
     perturbation (amplitude 1e-6) at beta h = 3.8256 (D81) and 2.6793 (C1) from the time stepper, against
     validation/turbmom_d81_k2a.log, G2 rows: D81 +0.919457 within 2%, C1 +0.0909977 within 0.01 absolute; C0 decays.
  R5 a run with the model on (rdt2, 3D, nx > 1) interrupted, checkpointed and resumed equals the uninterrupted run
     bit for bit (v, phi, eta, U, W, k, om, t, step).
Reading (no criterion): the cost of one step at 16 x 97 x 32 and 32 x 129 x 64 with rdt2.
"""
import sys
import tempfile
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parent))
from turbmom import komega, rolls  # noqa: E402
from turbmom import flow3d_rans as FR  # noqa: E402
import turbmom_rolls_base_check as BC  # noqa: E402

PI = np.pi
DT = 0.05                 # 1D march (steady states are independent of dt and nu_imp)
FAC = 1.2                 # nu_imp = FAC * max nu_t of the initial state (stability needs nu_t <~ 1.2 nu_imp)
R1_N = {"channel": (128, 192), "couette": (160, 192)}
R4_N = 160
K2A = {"D81": 0.919457, "C1": 0.0909977}          # validation/turbmom_d81_k2a.log, couette 500, G2
BH = {"D81": 3.8256, "C1": 2.6793}
MODEL = {"C0": "boussinesq", "C1": "qcr", "D81": "rdt2"}


# ------------------------------------------------------------------------------------------------- 1D steady
def kref(geo, Re, n=300, y1=0.1):
    """komega reference, W06 overridden exactly as turbmom_rolls_base_check.base does."""
    komega.W06.clear(); komega.W06.update(a=0.5, b=1 / PI**2, bs=1 / PI**2, s=1.0, ss=1.0, sd=0.0)
    return komega.solve(geo, Re, model="2006", yp=rolls.half_grid(Re, n, y1))


def change(s, U0, k0, w0):
    """Relative change per step: max over U, k and om at the dynamic om nodes."""
    return max(np.max(np.abs(s.U - U0)) / np.max(np.abs(s.U)), np.max(np.abs(s.k - k0)) / np.max(s.k),
               np.max(np.abs(s.om - w0)[2:-2]) / np.max(s.om[2:-2]))


def march(S, s, tol, maxsteps):
    ch = np.inf
    for it in range(maxsteps):
        U0, k0, w0 = s.U.copy(), s.k.copy(), s.om.copy()
        S.step(s)
        ch = change(s, U0, k0, w0)
        if ch < tol:
            break
    return ch, it + 1


def march_steady(S, s, tol=1e-13, after=2000, maxsteps=60000):
    """March until the change is below tol, or for `after` steps once it is below 1e-10 (the round-off floor of
    the change grows with N); returns the final change and the step count."""
    n = 0
    ch, k = march(S, s, 1e-10, maxsteps)
    n += k
    ch, k = march(S, s, tol, after)
    return ch, n + k


def mean_tau(S, s):
    w = S.wall_shear(s)
    return 0.5 * (w["tau_lower"] + w["tau_upper"])


def steady(geo, Re, N, fac=FAC, tol=1e-13):
    """1D steady state of model C0 from the komega profile interpolated onto the Chebyshev nodes."""
    r = kref(geo, Re)
    p = FR.RansParams(nx=1, ny=N + 1, nz=1, Re=Re, dt=DT, flow=geo, Px=1.0 if geo == "channel" else 0.0,
                      Uw=r["Uc"] if geo == "couette" else 0.0, model="boussinesq")
    y = np.cos(PI * np.arange(N + 1) / N); d = (1 - np.abs(y)) * Re
    U = np.interp(d, r["yp"], r["U"]); k = np.interp(d, r["yp"], r["k"]); w = np.interp(d, r["yp"], r["w"]) * Re
    if geo == "couette":
        U = np.sign(y) * (r["Uc"] - U)
    p.nu_imp = fac * float(np.max(k / w))
    S = FR.Solver(p)
    s = S.state_from_modes(U=U, k=k, om=w)
    nsec = 0
    if geo == "couette":                 # secant on Uw for mean tau_w = 1
        x0 = p.Uw; march(S, s, 1e-10, 4000); f0 = mean_tau(S, s) - 1
        x1 = x0 * (1 - 0.5 * f0); S.set_Uw(s, x1); march(S, s, 1e-10, 4000); f1 = mean_tau(S, s) - 1
        while abs(f1) > 1e-10 and nsec < 30:
            x0, f0, x1 = x1, f1, x1 - f1 * (x1 - x0) / (f1 - f0)
            S.set_Uw(s, x1); march(S, s, 1e-10, 4000); f1 = mean_tau(S, s) - 1
            nsec += 1
        for _ in range(5):              # the same secant on fully converged states, so tau_w is that of the result
            ch, n = march_steady(S, s, tol); f2 = mean_tau(S, s) - 1
            if abs(f2) <= 1e-10:
                break
            xn = x1 - f2 * (x1 - x0) / (f2 - f0)
            x0, f0, x1 = x1, f2, xn
            S.set_Uw(s, x1); nsec += 1
        return S, s, r, dict(change=ch, steps=n, secant=nsec)
    ch, n = march_steady(S, s, tol)
    return S, s, r, dict(change=ch, steps=n, secant=nsec)


def r1_job(args):
    geo, Re, N, fac, tol = args
    t0 = time.time()
    S, s, r, info = steady(geo, Re, N, fac, tol)
    _, vel, A = S.gradients(s)
    T = S.kw_terms(s, vel, A)
    tau = S.nu_mol * (S.D1 @ s.U) - T["R"][:, 0, 0, 0, 1]
    tau_ex = -S.Px * S.y if geo == "channel" else np.ones_like(S.y)
    tn = S.tendencies(s)
    dk = slice(1, -1); dw = slice(2, -2)
    res_k = np.max(np.abs(tn["k_rhs"][dk])) / np.max(np.abs(tn["P"][dk]))
    res_w = np.max(np.abs(tn["om_rhs"][dw])) / np.max(np.abs(tn["om_dest"][dw]))
    w = S.wall_shear(s)
    return dict(geo=geo, Re=Re, N=N, fac=fac, U=s.U.copy(), k=s.k[:, 0, 0].copy(), om=s.om[:, 0, 0].copy(),
                Ub=S.bulk_velocity(s), Uw=S.p.Uw, Ub_ko=r["Ub"], Uc_ko=r["Uc"], tau=(w["tau_lower"], w["tau_upper"]),
                stress_res=float(np.max(np.abs(tau - tau_ex))), res_k=res_k, res_w=res_w, nu_imp=S.p.nu_imp,
                y1p=S.y1 * Re, clip=(S.nclip_k, S.nclip_om), sec=time.time() - t0, **info)


def kref_job(args):
    geo, Re, n, y1 = args
    r = kref(geo, Re, n, y1)
    return (geo, n, r["Ub"] if geo == "channel" else r["Uc"])


# ------------------------------------------------------------------------------------------------- R4
def r4_job(args):
    model, bh, dt, base, T = args
    U0, k0, w0, Uw, nuimp = base
    N = len(U0) - 1
    p = FR.RansParams(nx=1, ny=N + 1, nz=4, Lz=2 * PI / bh, Re=500.0, dt=dt, flow="couette", Uw=Uw, model=model,
                      c_qcr=0.3 if model == "qcr" else None, nu_imp=nuimp)
    S = FR.Solver(p)
    y = S.y
    vh = np.zeros((N + 1, S.nkz, S.nkx), complex); eh = vh.copy()
    vh[:, 1, 0] = 0.5e-6 * (1 - y**2) ** 2; vh[:, -1, 0] = np.conj(vh[:, 1, 0])
    eh[:, 1, 0] = 0.5e-6 * 1j * bh * (1 - y**2); eh[:, -1, 0] = np.conj(eh[:, 1, 0])
    s = S.state_from_modes(vh, eh, U=U0, k=k0, om=w0)
    K0, W0 = s.k.copy(), s.om.copy()
    wq = S.wq[:, None, None]

    def norm2(s):        # velocity energy of the kz = +-beta modes + k' and om'/om0 (any norm gives the same rate)
        return S.perturbation_energy(s) + float(np.sum(wq * ((s.k - K0) ** 2 + ((s.om - W0) / W0) ** 2)))

    E0 = norm2(s)
    nst = int(round(1.0 / dt))
    logs = []
    while s.t < T - 1e-9:
        S.advance(s, nst)
        E = norm2(s)
        logs.append(0.5 * np.log(E / E0))
        f = np.sqrt(E0 / E)
        # power iteration: keep the kz = +-beta mode only (the mean and 2 beta parts are O(amplitude^2)), rescale
        s.v *= f; s.phi *= f; s.eta *= f
        s.U = U0.copy(); s.W = np.zeros_like(s.W)
        dk = s.k - K0; dk -= dk.mean(axis=1, keepdims=True)
        dw = s.om - W0; dw -= dw.mean(axis=1, keepdims=True)
        s.k = K0 + f * dk; s.om = W0 + f * dw
    g_last, g_prev = logs[-1], logs[-2]
    g10 = float(np.sum(logs[-10:]) / 10.0)
    return dict(model=model, bh=bh, dt=dt, g=g_last, dg=abs(g_last - g_prev), g10=g10, clip=(S.nclip_k, S.nclip_om))


# ------------------------------------------------------------------------------------------------- R3
def r3_fields():
    x, y, z = sp.symbols("x y z", real=True)
    g = (1 - y**2) ** 2 / 5          # perturbation amplitude 1/5 with mean shear ~3: A:A >= 1.17 (QCR's |A| smooth)
    P1 = g * (sp.Rational(2, 5) * sp.sin(2 * z + sp.Rational(3, 10)) + sp.Rational(3, 10) * y * sp.cos(x - 2 * z))
    P2 = g * (sp.Rational(1, 2) * sp.cos(x + sp.Rational(7, 10)) * sp.sin(2 * z) + sp.Rational(1, 5) * y**2 * sp.sin(x))
    P3 = g * (sp.Rational(3, 5) * sp.sin(x) * sp.cos(2 * z) + sp.Rational(1, 4) * y * sp.cos(2 * x + sp.Rational(2, 5)))
    U = 3 * y + sp.Rational(3, 10) * (1 - y**2)
    W = sp.Rational(3, 10) * (1 - y**2) * y
    u = sp.diff(P3, y) - sp.diff(P2, z) + U          # u' = curl Psi: divergence-free, zero with dv/dy at the walls
    v = sp.diff(P1, z) - sp.diff(P3, x)
    w = sp.diff(P2, x) - sp.diff(P1, y) + W
    k = (1 - y**2) * (sp.Rational(3, 2) + sp.Rational(2, 5) * y + sp.Rational(3, 10) * sp.sin(x + 2 * z)
                      + sp.Rational(1, 5) * y**2 * sp.cos(x))
    om = 4 + y**2 + sp.Rational(2, 5) * sp.sin(x - sp.Rational(2, 5)) * sp.cos(2 * z) \
        + sp.Rational(1, 5) * y * sp.cos(x + 2 * z)
    return (x, y, z), (u, v, w, U, W), k, om


def r3_reference(model, Re):
    """The equations of the module docstring, written with sympy from scratch (not from the solver's code)."""
    X, (u, v, w, _, _), k, om = r3_fields()
    nu = sp.Integer(1) / sp.Integer(int(Re))
    al, be, bs, si, ss = sp.Rational(1, 2), 1 / sp.pi**2, 1 / sp.pi**2, sp.Integer(1), sp.Integer(1)
    vel = (u, v, w)
    A = sp.Matrix(3, 3, lambda i, j: sp.diff(vel[i], X[j]))
    S = (A + A.T) / 2
    Wm = (A - A.T) / 2
    I = sp.eye(3)
    if model == "boussinesq":
        b = -S / om
    elif model == "qcr":
        bB = -S / om
        O = 2 * Wm / sp.sqrt(sum(A[i, j] ** 2 for i in range(3) for j in range(3)) + sp.Float("1e-8") ** 2)
        b = bB - sp.Rational(3, 10) * (O * bB - bB * O)
    else:
        SS = S * S
        b = -S / om - sp.Rational(75, 28) * (SS - I * SS.trace() / 3) / om**2 - sp.Rational(15, 8) * (S * Wm - Wm * S) / om**2
    R = 2 * k * (b + I / 3)
    out = {}
    for i, n in enumerate(("fx", "fy", "fz")):
        out[n] = -sum(sp.diff(R[i, j], X[j]) for j in range(3))
    bA = sum(b[i, j] * A[i, j] for i in range(3) for j in range(3))
    out["P"] = -sum(R[i, j] * A[i, j] for i in range(3) for j in range(3))
    nut = k / om
    out["k_adv"] = -sum(vel[j] * sp.diff(k, X[j]) for j in range(3))
    out["k_diff"] = sum(sp.diff((nu + ss * nut) * sp.diff(k, X[j]), X[j]) for j in range(3))
    out["k_dest"] = -bs * k * om
    out["om_adv"] = -sum(vel[j] * sp.diff(om, X[j]) for j in range(3))
    out["om_diff"] = sum(sp.diff((nu + si * nut) * sp.diff(om, X[j]), X[j]) for j in range(3))
    out["om_prod"] = -2 * al * om * bA
    out["om_dest"] = -be * om**2
    out["k_rhs"] = out["k_adv"] + out["P"] + out["k_dest"] + out["k_diff"]
    out["om_rhs"] = out["om_adv"] + out["om_prod"] + out["om_dest"] + out["om_diff"]
    names = list(out)
    f = sp.lambdify(X, [out[n] for n in names], modules="numpy", cse=True)
    return names, f


def r3_job(model, Re=1000.0, nx=48, ny=65, nz=48):
    p = FR.RansParams(nx=nx, ny=ny, nz=nz, Lx=2 * PI, Lz=PI, Re=Re, dt=1e-3, flow="couette", Uw=3.0, model=model,
                      c_qcr=0.3 if model == "qcr" else None)
    S = FR.Solver(p)
    Xs, (u, v, w, U, W), k, om = r3_fields()
    Y, Z, X = np.meshgrid(S.y, S.z, S.x, indexing="ij")
    ev = lambda e: np.broadcast_to(sp.lambdify(Xs, e, "numpy")(X, Y, Z), X.shape).astype(float)  # noqa: E731
    s = S.state_from_physical(ev(u), ev(v), ev(w), k=ev(k), om=ev(om), consistent=False, apply_bc=False)
    vel_err = max(float(np.max(np.abs(S.to_physical(a) - ev(b)))) for a, b in zip(S.velocity_hat(s), (u, v, w)))
    code = S.tendencies(s, lam_wall=None)
    names, f = r3_reference(model, Re)
    ref = dict(zip(names, (np.broadcast_to(a, X.shape) for a in f(X, Y, Z))))
    err, fixed = {}, 0.0
    for n in names:
        sl = slice(2, -2) if n.startswith("om") else slice(None)    # om: rows 0, 1, N-1, N are fixed by the wall rule
        scale = np.max(np.abs(ref[n][sl]))
        err[n] = float(np.max(np.abs(code[n][sl] - ref[n][sl])) / scale)
        if n.startswith("om"):
            fixed = max(fixed, float(np.max(np.abs(code[n][[1, -2]] - ref[n][[1, -2]])) / scale))
    return model, vel_err, err, fixed


# ------------------------------------------------------------------------------------------------- R5 / cost
def init_3d(nx, ny, nz, Re, model, dt, seed, amp):
    """Channel: komega profile on the Chebyshev nodes + a smooth random divergence-free perturbation."""
    from numpy.polynomial import chebyshev as cheb
    N = ny - 1
    r = kref("channel", Re)
    y = np.cos(PI * np.arange(N + 1) / N); d = (1 - np.abs(y)) * Re
    U = np.interp(d, r["yp"], r["U"]); k = np.interp(d, r["yp"], r["k"]); w = np.interp(d, r["yp"], r["w"]) * Re
    p = FR.RansParams(nx=nx, ny=ny, nz=nz, Lx=2 * PI, Lz=PI, Re=Re, dt=dt, flow="channel", Px=1.0, model=model,
                      c_qcr=0.3 if model == "qcr" else None, nu_imp=FAC * float(np.max(k / w)))
    S = FR.Solver(p)
    rng = np.random.default_rng(seed)
    Tm = np.array([cheb.chebval(y, np.eye(11)[i]) for i in range(11)])
    sh = (S.nkz, S.nkx)
    c = lambda: rng.standard_normal(sh + (11,)) + 1j * rng.standard_normal(sh + (11,))   # noqa: E731
    damp = np.exp(-0.5 * (np.abs(S.KX[0]) + np.abs(S.KZ[0])))[..., None]
    vh = amp * ((1 - y**2) ** 2)[:, None, None] * np.einsum("...k,ky->y...", c() * damp, Tm)
    eh = amp * (1 - y**2)[:, None, None] * np.einsum("...k,ky->y...", c() * damp, Tm)
    return S, S.state_from_modes(vh, eh, U=U, k=k, om=w)


def r5_job(_=None):
    def make():
        return init_3d(8, 33, 8, 180.0, "rdt2", 2e-3, 7, 0.05)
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
    return same, float(np.max(np.abs(sa.k - s0.k))), S.nclip_k + S.nclip_om


def cost_job(shape):
    nx, ny, nz = shape
    S, s = init_3d(nx, ny, nz, 550.0, "rdt2", 1e-3, 3, 0.02)
    S.step(s)
    t0 = time.perf_counter(); F_ = FR.F.Solver.step(S, s); t1 = time.perf_counter()
    S.komega_step(s); t2 = time.perf_counter()
    return shape, t1 - t0, t2 - t1


# ------------------------------------------------------------------------------------------------- main
def main():
    t_start = time.time()
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Stage-2 check of src/turbmom/flow3d_rans.py (k-omega stress-model host of the 3D solver; flow3d stage 1).")
    clos = FR.RansParams(nx=1, ny=9, nz=1)
    same_clos = (clos.alpha, clos.beta, clos.beta_s, clos.sigma, clos.sigma_s) == \
        (BC.CLOS["a"], BC.CLOS["b"], BC.CLOS["bs"], BC.CLOS["s"], BC.CLOS["ss"])
    P(f"Host constants = CLOS of turbmom_rolls_base_check (alpha 1/2, beta = beta* = 1/pi^2, sigma = sigma* = 1): "
      f"{same_clos}")
    ok = same_clos
    ctx = get_context("fork")
    jobs1 = [("channel", 2000.0, N, FAC, 1e-13) for N in R1_N["channel"]] + \
            [("couette", 509.5, N, FAC, 1e-13) for N in R1_N["couette"]] + [("channel", 2000.0, 128, 2 * FAC, 1e-13)]
    jobs4b = [("couette", 500.0, R4_N, FAC, 1e-13)]
    jobsk = [(g, Re, n, y1) for g, Re in (("channel", 2000.0), ("couette", 509.5)) for n, y1 in
             ((150, 0.2), (300, 0.1), (600, 0.05))]
    with ctx.Pool(4) as pool:
        a1 = pool.map_async(r1_job, jobs1 + jobs4b, chunksize=1)
        ak = pool.map_async(kref_job, jobsk, chunksize=1)
        a3 = pool.map_async(r3_job, ["boussinesq", "qcr", "rdt2"], chunksize=1)
        a5 = pool.apply_async(r5_job)
        res1 = a1.get()
        base = res1[-1]
        b4 = (base["U"], base["k"], base["om"], base["Uw"], base["nu_imp"])
        jobs4 = [("rdt2", BH["D81"], 0.005, b4, 20.0), ("rdt2", BH["D81"], 0.01, b4, 20.0),
                 ("qcr", BH["C1"], 0.005, b4, 20.0), ("qcr", BH["C1"], 0.01, b4, 20.0),
                 ("boussinesq", BH["D81"], 0.01, b4, 20.0), ("boussinesq", BH["C1"], 0.01, b4, 20.0)]
        a4 = pool.map_async(r4_job, jobs4, chunksize=1)
        resk, res3, res5, res4 = ak.get(), a3.get(), a5.get(), a4.get()
    t_par = time.time() - t_start

    # ---------------------------------------------------------------- R1
    P("R1 1D steady states, model C0, dt 0.05, nu_imp = 1.2 max nu_t (initial state); start: komega G2 profile")
    P("| flow | N | y1+ | U (Chebyshev) | U (komega G2) | rel diff | tau_w lower / upper | max|tau(y) - exact| | "
      "steady residual k / om | final change | steps | clips |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|")
    r1 = {}
    for r in res1[:4]:
        U, Uk = (r["Ub"], r["Ub_ko"]) if r["geo"] == "channel" else (r["Uw"], r["Uc_ko"])
        rel = U / Uk - 1
        r1.setdefault(r["geo"], []).append(U)
        good = abs(rel) <= 3e-3 and r["change"] < 1e-10
        if r["geo"] == "couette":
            good &= abs(0.5 * (r["tau"][0] + r["tau"][1]) - 1) < 1e-9
        ok &= good
        name = "channel 2000, U_b" if r["geo"] == "channel" else f"couette 509.5, U_w (secant {r['secant']} it)"
        P(f"| {name} | {r['N']} | {r['y1p']:.3f} | {U:.8f} | {Uk:.6f} | {rel:+.4e} | {r['tau'][0]:.10f} / "
          f"{r['tau'][1]:.10f} | {r['stress_res']:.1e} | {r['res_k']:.1e} / {r['res_w']:.1e} | {r['change']:.1e} | "
          f"{r['steps']} | {r['clip'][0]} / {r['clip'][1]} |")
    for geo, (a, b) in r1.items():
        d = b / a - 1
        ok &= abs(d) <= 1e-3
        P(f"   {geo}: N {R1_N[geo][0]} vs {R1_N[geo][1]}: rel diff {d:+.2e}")
    kv = {}
    for geo, n, val in resk:
        kv.setdefault(geo, []).append(val)
    for geo, (g1, g2, g3) in kv.items():
        q = (g1 - g2) / (g2 - g3)
        ext = g3 - (g2 - g3) / (q - 1)
        mine = r1[geo][-1]
        P(f"   reading, komega grid trend ({geo}): G1 {g1:.6f}, G2 {g2:.6f}, G3 (600 cells, y1+ 0.05) {g3:.6f}; "
          f"ratio of differences {q:.3f}, Richardson limit {ext:.6f}; Chebyshev (largest N) vs limit {mine / ext - 1:+.2e}")
    c1 = all(abs(r["Ub"] / r["Ub_ko"] - 1) <= 3e-3 if r["geo"] == "channel" else abs(r["Uw"] / r["Uc_ko"] - 1) <= 3e-3
             for r in res1[:4]) and all(abs(b / a - 1) <= 1e-3 for a, b in r1.values())
    P(f"R1 within 0.3% of komega G2, two N within 0.1%, steady (change < 1e-10), Couette mean tau_w = 1: "
      f"{'PASS' if c1 and ok else 'FAIL'}")

    # ---------------------------------------------------------------- R2
    ra, rb = res1[0], res1[4]
    dU = np.max(np.abs(ra["U"] - rb["U"])) / np.max(np.abs(ra["U"]))
    dk = np.max(np.abs(ra["k"] - rb["k"])) / np.max(ra["k"])
    dw = np.max(np.abs(ra["om"] - rb["om"])[2:-2]) / np.max(ra["om"][2:-2])
    c2 = max(dU, dk, dw) < 1e-9 and rb["change"] < 1e-10
    ok &= c2
    P(f"R2 channel 2000, N 128, nu_imp {ra['nu_imp']:.6f} vs {rb['nu_imp']:.6f} (final change {ra['change']:.1e}, "
      f"{rb['change']:.1e}): rel max diff U {dU:.1e}, k {dk:.1e}, om {dw:.1e}: {'PASS' if c2 else 'FAIL'}")

    # ---------------------------------------------------------------- R3
    P("R3 manufactured 3D fields (48 x 65 x 48, dealiased grid 72 x 65 x 72, Lx 2 pi, Lz pi, Re 1000): "
      "max |code - sympy| / max |sympy| (k terms at all nodes; om terms at the dynamic rows 2..N-2)")
    names = ["fx", "fy", "fz", "P", "k_adv", "k_diff", "k_dest", "k_rhs", "om_adv", "om_prod", "om_dest", "om_diff",
             "om_rhs"]
    P("| model | velocity |" + " | ".join(names) + " |")
    P("|---|---|" + "---|" * len(names))
    c3 = True
    fx = 0.0
    for model, vel_err, err, fixed in res3:
        c3 &= max(err.values()) <= 1e-8
        fx = max(fx, fixed)
        P(f"| {model} | {vel_err:.0e} | " + " | ".join(f"{err[n]:.0e}" for n in names) + " |")
    P(f"   reading: om terms at the fixed rows 1, N-1 (never used; round-off amplified by 1/m, m = (1 - y^2)^2): {fx:.0e}")
    ok &= c3
    P(f"R3 every term to 1e-8 for all three models: {'PASS' if c3 else 'FAIL'}")

    # ---------------------------------------------------------------- R4
    P(f"R4 2D-3C limit, couette Re_tau 500, N {R4_N}: base C0 U_w {base['Uw']:.6f} (tau_w {base['tau'][0]:.10f} / "
      f"{base['tau'][1]:.10f}), nz 4, power iteration (renormalised every 1.0), T 20")
    g = {}
    for r in res4:
        tag = {"rdt2": "D81", "qcr": "C1", "boussinesq": "C0"}[r["model"]]
        g[(tag, r["bh"], r["dt"])] = r
        P(f"   {tag} beta h {r['bh']}: dt {r['dt']}: g {r['g']:+.7f} (change over the last interval {r['dg']:.1e}; "
          f"mean of the last 10 {r['g10']:+.7f}), clips {r['clip'][0]} / {r['clip'][1]}")
    c4 = True
    for tag in ("D81", "C1"):
        a, b = g[(tag, BH[tag], 0.01)]["g"], g[(tag, BH[tag], 0.005)]["g"]
        ext = 2 * b - a
        ref = K2A[tag]
        good = abs(b / ref - 1) <= 0.02 if tag == "D81" else abs(b - ref) <= 0.01
        c4 &= good
        P(f"   {tag}: g (dt 0.005) {b:+.7f} vs K2a G2 {ref:+.7f}: diff {b - ref:+.7f} (rel {b / ref - 1:+.3e}); "
          f"reading: dt 0.01 {a:+.7f}, first-order extrapolation dt -> 0 {ext:+.7f} (rel {ext / ref - 1:+.3e}): "
          f"{'PASS' if good else 'FAIL'}")
    c0 = [g[("C0", bh, 0.01)]["g10"] for bh in (BH["D81"], BH["C1"])]
    good = all(x < 0 for x in c0)
    c4 &= good
    P(f"   C0 decays: mean g over the last 10 at beta h {BH['D81']}: {c0[0]:+.4f}, at {BH['C1']}: {c0[1]:+.4f}: "
      f"{'PASS' if good else 'FAIL'}")
    ok &= c4
    P(f"R4 D81 within 2%, C1 within 0.01, C0 decays: {'PASS' if c4 else 'FAIL'}")

    # ---------------------------------------------------------------- R5
    same, dkmax, nclip = res5
    ok &= same
    P(f"R5 resume, rdt2, channel Re_tau 180, 8 x 33 x 8 (4 steps, checkpoint, fresh solver, 6 steps vs 10 steps; "
      f"max |k change| {dkmax:.2e}, clips {nclip}): bit-identical {same}: {'PASS' if same else 'FAIL'}")

    # ---------------------------------------------------------------- cost reading (serial, after the pool)
    for shape in ((16, 97, 32), (32, 129, 64)):
        _, tm, tk = cost_job(shape)
        P(f"Reading, cost of one step, rdt2, {shape[0]} x {shape[1]} x {shape[2]} (single thread): momentum RK3 "
          f"{tm:.2f} seconds + k-om column step {tk:.2f} seconds = {tm + tk:.2f} seconds")
    P(f"Run time {time.time() - t_start:.0f} s (parallel part {t_par:.0f} s on 4 processes)")
    P(f"ALL {'PASS' if ok else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
