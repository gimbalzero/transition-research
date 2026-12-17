"""Pre-freeze check for D81 K2c (reports/turbmom_derivations.md, D81 §10.1): the numbers the freeze quotes, computed
by committed code (judge DERIVATION report rev8, fixes 8 and 9). Linear and 1D quantities only; no nonlinear D81 or
C1 state is computed here.

P1 C0 1D bases on the K2c y-grids (Couette Re_tau 509.5 shear-driven, N 128 and 192; channel Re_tau 2000, Px = 1,
   N 128 and 192), marched to steady from the komega profile; composite drag error of fact 62 (inner layer from
   Couette DNS, validation/turbmom_oracle_baumert_inner.py). Criterion: within 0.5 point of fact 62 (-11.52%, +3.49%).
P2 linear growth rates on the flow3d stepper (2D-3C, nx = 1, power iteration as R4 of turbmom_flow3d_rans_check),
   at the K2a periods, with the K2c settings: option hz_imp on (implicit x-z diffusion of k and om), nu_imp = 1.5 max
   nu_t of the base; Couette dt 0.01 and 0.005, channel dt 0.005 and 0.0025:
     channel Re_tau 2000, N 128: D81 at beta h 19.9698 against K2a G2 +1.25055 (validation/turbmom_d81_k2a.log);
     Couette Re_tau 509.5 shear-driven, N 128: D81 at beta h 3.8256 (K2a's value is at Re_tau 500: reading only).
   Criteria: D81 grows (g > 0) at every setting; channel first-order extrapolation dt -> 0 within 2% of K2a;
   nu_imp 1.5x against 1.2x at the larger dt within 1% (both rows); hz_imp on against off in Couette at dt 0.005
   (where off is stable) within 1%.
   Readings: the time-step error at each dt, (g(dt) - g_ext)/g_ext.
   History (disclosed): the first run of this script used hz_imp off, nu_imp 1.2x and 3x, dt 0.01 and 0.005 in both
   rows; the channel jobs at dt 0.01 ended in LinAlgError (blow-up) and gave g 14.4 and 12.2 at dt 0.005, against
   K2a's 1.25: the explicit x-z diffusion of k and om is unstable at the channel's period (dt Gamma k_max^2 > 2). That
   run is why the option hz_imp exists and why the channel dt is 0.005; its Couette rates (stable) were 0.9147 /
   0.9172 (1.2x) and 0.9070 / 0.9136 (3x) at dt 0.01 / 0.005, T 6. It left no log.
P5 (fixed code of src/turbmom/k2c.py, judge rev9 fixes 4-5): (a) the seed on every K2c grid has max |v| = A to
   1e-12, no mean-mode content, zero divergence to 1e-10, and the same Chebyshev coefficients (draw(seed) twice equal);
   (b) a run with nu_imp resets (NuImpController with every = 4 dt and hi = 0, so it resets at each check) interrupted
   after the reset at step 4, checkpointed (state, nu_imp, controller) and resumed on a fresh solver equals the
   uninterrupted run bit for bit (rdt2, Couette shear-driven, 2D-3C 1 x 33 x 16, Re_tau 180, hz_imp on).
P4 resume with hz_imp on: rdt2, 3D (8 x 33 x 8), channel Re_tau 180, 4 steps, checkpoint, fresh solver, 6 steps
   equals 10 steps bit for bit.
P3 reading: the cost of one step of rdt2 at nx = 1 on the four K2c grids (hz_imp on).
"""
import sys
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parent))
from turbmom import flow3d_rans as FR, rans1d  # noqa: E402
import turbmom_flow3d_rans_check as RC  # noqa: E402
import turbmom_oracle_baumert_inner as O  # noqa: E402

PI = np.pi
ROWS = {"couette": ("couette509", 509.5), "channel": ("channel2000", 2000.0)}
FACT62 = {"couette": -11.52, "channel": 3.49}
K2A_CH = 1.25055
BH = {"channel": 19.9698, "couette": 3.8256}
GRIDS = {"couette": ((128, 64), (192, 96)), "channel": ((128, 96), (192, 144))}
LZ = {"couette": 4 * PI, "channel": PI}


def base(geo, N, tol=1e-13):
    """C0 1D steady state: Couette shear-driven (tau_w = 1), channel Px = 1; from the komega profile."""
    Re = ROWS[geo][1]
    r = RC.kref(geo, Re)
    y = np.cos(PI * np.arange(N + 1) / N); d = (1 - np.abs(y)) * Re
    U = np.interp(d, r["yp"], r["U"]); k = np.interp(d, r["yp"], r["k"]); w = np.interp(d, r["yp"], r["w"]) * Re
    if geo == "couette":
        U = np.sign(y) * (r["Uc"] - U)
        kw = dict(flow="couette", Px=0.0, drive="shear", tau_w=1.0)
    else:
        kw = dict(flow="channel", Px=1.0)
    p = FR.RansParams(nx=1, ny=N + 1, nz=1, Re=Re, dt=RC.DT, model="boussinesq",
                      nu_imp=RC.FAC * float(np.max(k / w)), **kw)
    S = FR.Solver(p)
    s = S.state_from_modes(U=U, k=k, om=w)
    ch, n = RC.march_steady(S, s, tol)
    return S, s, ch, n


def composite_error(geo, y, U):
    """Fact-62 composite on the lower half of the Chebyshev grid, symmetrised; Couette in the frame of the mean
    wall speed (c = (U(+1) + U(-1))/2 removed; U_c+ = (U(+1) - U(-1))/2)."""
    Re = ROWS[geo][1]
    N = len(y) - 1; m = N // 2
    yp = (1 + y[::-1][:m + 1]) * Re
    if geo == "couette":
        c = 0.5 * (U[0] + U[-1]); Uw = 0.5 * (U[0] - U[-1]); V = U - c
        half = 0.5 * ((V[::-1][:m + 1] + Uw) + (Uw - V[:m + 1]))
    else:
        half = 0.5 * (U[::-1][:m + 1] + U[:m + 1])
    P = O.profiles()[ROWS[geo][0]]
    yo, Uo = O.couette_oracle()
    return 100.0 * rans1d.compare(P, O.composite(dict(yp=yp, U=half, geometry=geo, Re_tau=Re), yo, Uo))["Cf_err"]


def p1_job(a):
    geo, N = a
    S, s, ch, n = base(geo, N)
    w = S.wall_shear(s)
    return dict(geo=geo, N=N, e=composite_error(geo, S.y, s.U), change=ch, steps=n,
                tau=(w["tau_lower"], w["tau_upper"]), Uc=0.5 * (s.U[0] - s.U[-1]) if geo == "couette" else
                S.bulk_velocity(s), clip=(S.nclip_k, S.nclip_om))


def growth(geo, N, model, fac, dt, T=20.0, hz=True):
    """Power iteration (R4 of turbmom_flow3d_rans_check) on the C0 base of that grid; nz 4 at the K2a period."""
    S0, s0, _, _ = base(geo, N)
    U0, k0, w0 = s0.U.copy(), s0.k[:, 0, 0].copy(), s0.om[:, 0, 0].copy()
    nut = float(np.max(k0 / w0))
    bh = BH[geo]; Re = ROWS[geo][1]
    kw = dict(flow="couette", Px=0.0, drive="shear", tau_w=1.0) if geo == "couette" else dict(flow="channel", Px=1.0)
    p = FR.RansParams(nx=1, ny=N + 1, nz=4, Lz=2 * PI / bh, Re=Re, dt=dt, model=model,
                      c_qcr=0.3 if model == "qcr" else None, nu_imp=fac * nut, hz_imp=hz, **kw)
    S = FR.Solver(p)
    y = S.y
    vh = np.zeros((N + 1, S.nkz, S.nkx), complex); eh = vh.copy()
    vh[:, 1, 0] = 0.5e-6 * (1 - y**2) ** 2; vh[:, -1, 0] = np.conj(vh[:, 1, 0])
    eh[:, 1, 0] = 0.5e-6 * 1j * bh * (1 - y**2); eh[:, -1, 0] = np.conj(eh[:, 1, 0])
    s = S.state_from_modes(vh, eh, U=U0, k=k0, om=w0)
    K0, W0 = s.k.copy(), s.om.copy()
    wq = S.wq[:, None, None]

    def norm2(s):
        return S.perturbation_energy(s) + float(np.sum(wq * ((s.k - K0) ** 2 + ((s.om - W0) / W0) ** 2)))

    E0 = norm2(s)
    nst = int(round(1.0 / dt))
    logs = []
    while s.t < T - 1e-9:
        S.advance(s, nst)
        E = norm2(s)
        logs.append(0.5 * np.log(E / E0))
        f = np.sqrt(E0 / E)
        s.v *= f; s.phi *= f; s.eta *= f
        s.U = U0.copy(); s.W = np.zeros_like(s.W)
        dk = s.k - K0; dk -= dk.mean(axis=1, keepdims=True)
        dw = s.om - W0; dw -= dw.mean(axis=1, keepdims=True)
        s.k = K0 + f * dk; s.om = W0 + f * dw
    return dict(geo=geo, model=model, fac=fac, dt=dt, g=logs[-1], dg=abs(logs[-1] - logs[-2]),
                clip=(S.nclip_k, S.nclip_om))


def p2_job(a):
    r = growth(*a[:5], hz=a[5] if len(a) > 5 else True)
    r["hz"] = a[5] if len(a) > 5 else True
    return r


def p3_job(a):
    geo, N, nz = a
    S0, s0, _, _ = base(geo, N)
    kw = dict(flow="couette", Px=0.0, drive="shear", tau_w=1.0) if geo == "couette" else dict(flow="channel", Px=1.0)
    p = FR.RansParams(nx=1, ny=N + 1, nz=nz, Lz=LZ[geo], Re=ROWS[geo][1], dt=0.01, model="rdt2",
                      nu_imp=1.5 * float(np.max(s0.k / s0.om)), hz_imp=True, **kw)
    S = FR.Solver(p)
    s = S.state_from_modes(U=s0.U, k=s0.k[:, 0, 0], om=s0.om[:, 0, 0])
    S.step(s)
    t0 = time.perf_counter()
    for _ in range(5):
        S.step(s)
    return geo, N, nz, (time.perf_counter() - t0) / 5


def p4_job(_=None):
    import tempfile

    def make():
        S, s = RC.init_3d(8, 33, 8, 180.0, "rdt2", 2e-3, 7, 0.05)
        S.p.hz_imp = True
        return S, s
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
    same = all(np.array_equal(A[n], B[n]) for n in A) and set(A) == set(B) and sa.step == sb.step
    return same, float(np.max(np.abs(sa.k - s0.k)))


def p5_job(_=None):
    import tempfile
    from turbmom import k2c
    out = []
    for geo in ("couette", "channel"):
        for N, nz in GRIDS[geo]:
            kw = dict(flow="couette", Px=0.0, drive="shear", tau_w=1.0) if geo == "couette" else \
                dict(flow="channel", Px=1.0)
            S = FR.Solver(FR.RansParams(nx=1, ny=N + 1, nz=nz, Lz=LZ[geo], Re=ROWS[geo][1], dt=0.01, model="laminar",
                                        **kw))
            vh, eh = k2c.seed_modes(S, 1, 0.05)
            s = S.state_from_modes(vh, eh, U=S.laminar_U())
            vmax = float(np.max(np.abs(S.to_physical(s.v))))
            out.append((geo, N, nz, vmax, float(np.max(np.abs(vh[:, 0, 0]))), S.divergence(s)))
    c1, d1 = k2c.draw(1); c2, d2 = k2c.draw(1)
    same_draw = np.array_equal(c1, c2) and np.array_equal(d1, d2)

    def make():
        q = FR.RansParams(nx=1, ny=33, nz=16, Lz=2.0, Re=180.0, dt=2e-3, flow="couette", Px=0.0, drive="shear",
                          tau_w=1.0, model="rdt2", nu_imp=0.05, hz_imp=True)
        S = FR.Solver(q)
        y = S.y
        U = S.laminar_U() * 0.1
        k = np.broadcast_to((0.5 * (1 - y**2))[:, None, None], S._pshape()).copy()
        om = np.broadcast_to((20.0 + 0 * y)[:, None, None], S._pshape()).copy()
        vh, eh = k2c.seed_modes(S, 2, 0.05, M=7)
        return S, S.state_from_modes(vh, eh, U=U, k=k, om=om)

    def run(S, s, C, n):
        for _ in range(n):
            S.step(s)
            if C.due(s, S.dt):
                C.check(S, s)
    S, s0 = make()
    Ca = k2c.NuImpController(hi=0.0, every=4 * 2e-3)
    sa = s0.copy(); run(S, sa, Ca, 10)
    S, _ = make()
    Cb = k2c.NuImpController(hi=0.0, every=4 * 2e-3)
    sb = s0.copy(); run(S, sb, Cb, 6)
    nu_saved, cst = S.p.nu_imp, Cb.state()
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "ckpt.npz"
        FR.save(sb, path)
        del sb
        S2, _ = make()
        sb = FR.load(path)
    S2.set_nu_imp(nu_saved)
    Cc = k2c.NuImpController(hi=0.0, every=4 * 2e-3); Cc.load(cst)
    run(S2, sb, Cc, 4)
    A_, B_ = sa.arrays(), sb.arrays()
    same = all(np.array_equal(A_[n], B_[n]) for n in A_) and sa.step == sb.step
    return out, same_draw, same, Ca.resets, Cc.resets


def main():
    t_start = time.time()
    ok = True

    def P(s=""):
        print(s, flush=True)

    P("Pre-freeze check for D81 K2c (P1 C0 bases and composites, P2 linear growth on the flow3d stepper, P3 cost).")
    jobs1 = [(g, N) for g in ("couette", "channel") for N, _ in GRIDS[g]]
    DT = {"couette": (0.01, 0.005), "channel": (0.005, 0.0025)}
    jobs2 = [(g, 128, "rdt2", 1.5, dt) for g in ("channel", "couette") for dt in DT[g]] + \
            [(g, 128, "rdt2", 1.2, DT[g][0]) for g in ("channel", "couette")] + [("couette", 128, "rdt2", 1.5, 0.005, False)]
    jobs3 = [(g, N, nz) for g in ("couette", "channel") for N, nz in GRIDS[g]]
    with get_context("fork").Pool(4) as pool:
        r1 = pool.map(p1_job, jobs1, chunksize=1)
        r2 = pool.map(p2_job, jobs2, chunksize=1)
        same4, dk4 = pool.apply(p4_job)
        seeds5, draw5, same5, ra5, rc5 = pool.apply(p5_job)
    r3 = [p3_job(a) for a in jobs3]                 # serial, so the timing is of one process alone
    P("P1 C0 1D bases (Couette shear-driven tau_w 1; channel Px 1), fact-62 composite drag error")
    p1 = True
    for r in r1:
        d = r["e"] - FACT62[r["geo"]]
        P(f"   {r['geo']} N {r['N']}: e {r['e']:+.4f}% (fact 62 {FACT62[r['geo']]:+.2f}; diff {d:+.3f}); "
          f"{'U_c' if r['geo'] == 'couette' else 'U_b'} {r['Uc']:.8f}; tau_w {r['tau'][0]:+.12f} / {r['tau'][1]:+.12f}; "
          f"final change {r['change']:.1e}; steps {r['steps']}; clips {r['clip'][0]} / {r['clip'][1]}")
        p1 &= abs(d) <= 0.5
    P(f"P1: {'PASS' if p1 else 'FAIL'}")
    ok &= p1
    P("P2 linear growth rate g (u_tau/h), D81 rdt2, power iteration T 20, nz 4 at the K2a period, N 128")
    G = {(r["geo"], r["fac"], r["dt"], r["hz"]): r for r in r2}
    p2 = True
    for r in r2:
        P(f"   {r['geo']} beta h {BH[r['geo']]}: hz_imp {r['hz']}, nu_imp {r['fac']} max nu_t, dt {r['dt']}: "
          f"g {r['g']:+.7f} (last change {r['dg']:.1e}; clips {r['clip'][0]} / {r['clip'][1]})")
        p2 &= r["g"] > 0
    for geo in ("channel", "couette"):
        d1, d2 = DT[geo]
        g1, g2 = G[(geo, 1.5, d1, True)]["g"], G[(geo, 1.5, d2, True)]["g"]
        ext = 2 * g2 - g1
        P(f"   {geo}: extrapolation dt -> 0 {ext:+.7f}; reading: error at dt {d1} {(g1 - ext) / ext:+.3e}, "
          f"at dt {d2} {(g2 - ext) / ext:+.3e}")
        if geo == "channel":
            P(f"   channel: extrapolated vs K2a G2 {K2A_CH:+.5f}: rel {ext / K2A_CH - 1:+.3e}")
            p2 &= abs(ext / K2A_CH - 1) <= 0.02
        else:
            P(f"   couette: reading only (K2a's +0.919457 is at Re_tau 500): rel {ext / 0.919457 - 1:+.3e}")
        a, b = G[(geo, 1.5, d1, True)]["g"], G[(geo, 1.2, d1, True)]["g"]
        P(f"   {geo}: dt {d1}: nu_imp 1.5x vs 1.2x rel {a / b - 1:+.3e}")
        p2 &= abs(a / b - 1) <= 0.01
    a, b = G[("couette", 1.5, 0.005, True)]["g"], G[("couette", 1.5, 0.005, False)]["g"]
    P(f"   couette: dt 0.005: hz_imp on vs off rel {a / b - 1:+.3e}")
    p2 &= abs(a / b - 1) <= 0.01
    P(f"P2: {'PASS' if p2 else 'FAIL'}")
    ok &= p2
    P(f"P4 resume with hz_imp on, rdt2, 3D 8 x 33 x 8, channel Re_tau 180 (max |k change| {dk4:.2e}): "
      f"bit-identical {same4}: {'PASS' if same4 else 'FAIL'}")
    ok &= bool(same4)
    p5 = draw5 and same5 and ra5 == rc5 and ra5 >= 2
    for geo, N, nz, vmax, mean, div in seeds5:
        P(f"P5a seed 1, A 0.05, {geo} N {N} nz {nz}: max |v| {vmax:.15f}; mean-mode |v| {mean:.1e}; divergence {div:.1e}")
        p5 &= abs(vmax - 0.05) <= 1e-12 and mean == 0.0 and div <= 1e-10
    P(f"P5a draw(1) twice identical: {draw5}")
    P(f"P5b resume across nu_imp resets (resets uninterrupted {ra5}, resumed run total {rc5}): bit-identical {same5}")
    P(f"P5: {'PASS' if p5 else 'FAIL'}")
    ok &= p5
    for geo, N, nz, c in r3:
        P(f"Reading P3: cost of one rdt2 step, {geo}, nx 1, N {N}, nz {nz}, Lz {LZ[geo] / PI:.0f} pi: {c:.3f} seconds")
    P(f"Run time {time.time() - t_start:.0f} s")
    P("ALL PASS" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
