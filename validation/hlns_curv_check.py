"""Validation of the curvilinear shock-fitted HLNS (hyptran.hlns_curv, module B of
reports/Nose region design.md).

Checks:
  1. Operator: sharp-cone limit (kappa = 0, constant P) equals pse.linearised_equations()
     term by term (symbolic); discrete interior blocks with the ConeSimilarityCurv adapter
     equal hlns.HLNS._blocks.
  2. Manufactured solutions: (a) the operator against the Cartesian nonlinear NS residual
     linearised about an analytic mean flow, on a wall with varying curvature and a
     variable mean pressure; (b) the discrete operator on a curved-shock grid converges
     at second order in ds.
  3. Shock fitting: uniform flow behind a plane oblique shock (no wall influence: Dirichlet
     data from the exact solution at the bottom) against shock_transmission.transmit3d,
     for psi = 0, 20 deg (meridional plane) and an out-of-plane wave (3-D, spanwise
     wavenumber via n_az), at the physical Re and in the inviscid limit (Re = 1e9).
  4. Unforced growth with the adapter vs the linear PSE (HWT-8, 300 kHz).
  5. Forced sharp cone with the adapter vs the existing hlns results (planar wave,
     psi = 0; oblique psi = 70 deg mode n = 8), and the start-location sensitivity.

Usage: python validation/hlns_curv_check.py [--rerun]   (heavy runs cached in
hlns_curv_check.json; about 8 min on 2 cores)
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "src"))
from hyptran import hlns, pse  # noqa: E402
from hyptran import hlns_curv as hc  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

CACHE = HERE / "hlns_curv_check.json"
M1, P1, T1, HALF, TW, F = 8.08, 448.80, 43.90, 7.0, 298.0, 300e3
L0 = 1e-3


def setup():
    gas = PerfectGas()
    edge = cone_edge(M1, P1, T1, HALF, gas)
    prof = similarity_profile(edge.M, edge.T, TW, gas)
    mf = pse.ConeMeanFlow(prof, edge, HALF, L0)
    return gas, edge, mf, hc.ConeSimilarityCurv(mf, M1, P1, T1)


def yi_like_hlns(mf, edge, x0, x1):
    """The Malik parameter hlns.HLNS uses by default, in the normalised Y of hlns_curv."""
    Ys = np.tan(np.radians(edge.shock_angle_deg - HALF))
    xm = 0.5 * (x0 + x1)
    return min(mf.profile.y99 * mf.Lt(xm) / xm, 0.4 * Ys) / Ys


def cut(s):
    return 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (s - 140.0) / 10.0))))


# ------------------------------------------------------------------ heavy cases

def forced(case):
    """case = (kind, x0, ramp, cut?): kind 'planar' or an azimuthal mode n of psi = 70."""
    kind, x0, ramp, use_cut = case
    t0 = time.time()
    gas, edge, mf, ad = setup()
    if kind == "planar":
        x = hlns.stretched_x(x0, 160.0, 0.5, 240.0, 1.0) if use_cut else np.arange(x0, 240.25, 0.5)
        n_az, inc = 0, hc.plane_wave_incident(ad, F, 0.0, 0)
    else:
        x = hlns.stretched_x(x0, 160.0, 0.25, 240.0, 1.0)
        n_az, inc = kind, hc.plane_wave_incident(ad, F, 70.0, kind)
    s = hc.HLNSCurv(ad, F, x, N=100, Yi=yi_like_hlns(mf, edge, x[0], x[-1]), truncate=True,
                    n_az=n_az, store_single=True)
    sol = s.solve(incident=inc, ramp=ramp, envelope=cut if use_cut else None)
    t1 = time.time() - t0
    sc = edge.rho * edge.U**2
    pw = np.abs(sol.p_wall) * sc
    # the same grid and operator with the characteristic top boundary of hlns.py
    if kind == "planar":
        from hyptran.shock_transmission import transmit
        tr = transmit(M1, P1, T1, np.radians(edge.shock_angle_deg), 0.0, F, gas)
        fo = hlns.transmitted_forcing(tr, mf, s.alpha_ref, ramp=ramp)
    else:
        fo = hlns.plane_wave_mode_forcing(70.0, F, mf, M1, P1, T1, edge.shock_angle_deg, [kind],
                                          s.alpha_ref, ramp=ramp)[kind]
    f0 = fo.field
    fo.field = (lambda xx, yy: {k: v * cut(xx) for k, v in f0(xx, yy).items()}) if use_cut else f0
    solc = s.solve(characteristic_forcing=fo)
    pc = np.abs(solc.p_wall) * sc
    st = (160, 180, 200, 220, 240)
    return dict(kind=kind, x0=x0, ramp=ramp, cut=use_cut, n_stations=int(x.size), time_s=t1,
                p_wall={str(v): float(np.interp(v, sol.s, pw)) for v in st},
                p_wall_char={str(v): float(np.interp(v, sol.s, pc)) for v in st},
                p_top={str(v): float(np.interp(v, sol.s, np.abs(sol.q_top[:, 0]) * sc)) for v in (10, 20, 40, 80, 120)},
                p_top_char={str(v): float(np.interp(v, sol.s, np.abs(solc.q_top[:, 0]) * sc)) for v in (10, 20, 40, 80, 120)},
                x=sol.s[::4].tolist(), pw=pw[::4].tolist(), pw_char=pc[::4].tolist(),
                Z=np.abs(sol.Z_full[::4]).tolist())


def unforced_long():
    """As hwt8_hlns_receptivity.unforced_check, with the curvilinear shock-fitted solver."""
    from scipy.interpolate import CubicSpline
    from hyptran.nfactor import find_second_mode, station
    t0 = time.time()
    gas, edge, mf, ad = setup()
    f, kw = F, dict(N=100, ymax_factor=5.0)
    a_L = find_second_mode(mf.profile, edge, f, 0.2, N=100, ymax_factor=15.0)
    L, _ = station(edge, 0.2)
    loc = pse.Config(nonparallel=False, curvature=True)
    xI, xd, ad_ = pse.branch_one(mf, f, 0.2 / L0, a_L * L0 / L, loc, **kw)
    x0 = 0.9 * xI
    a0 = pse.local_track(mf, f, np.geomspace(xd, x0, 6)[1:], ad_, loc, **kw)[-1]
    st = pse.build_station(mf, x0, 2 * np.pi * f * L0 / edge.U, loc, **kw)
    _, qv = pse.local_problem(st).nearest(a0)
    xs_h = np.arange(x0, 200.5, 1.0)
    s = hc.HLNSCurv(ad, f, xs_h, N=100, Yi=yi_like_hlns(mf, edge, x0, 200.0), truncate=True)
    yp, n, yh = st.grid.y, st.n, s.n_points(0)
    o = np.argsort(yp)
    qin = np.zeros((5, s.n), complex)
    ins = yh <= yp.max()
    for e in range(5):
        v = qv[e * n:(e + 1) * n][o]
        qin[e, ins] = CubicSpline(yp[o], v.real)(yh[ins]) + 1j * CubicSpline(yp[o], v.imag)(yh[ins])
    sol = s.solve(q_in=(qin * np.exp(-1j * s.alpha_ref * x0)).ravel())
    lnA = np.log(np.abs(sol.q[:, 0, -1]))
    xs = np.arange(x0, 200.5, 2.0)
    r = pse.march(mf, f, xs, a0, pse.Config(), **kw)
    Np = r.nfactor("p", x_from=xI)
    Nh = lnA - np.interp(xI, sol.s, lnA)
    return dict(xI=float(xI), x=[150, 170, 200], time_s=time.time() - t0,
                N_curv=[float(np.interp(v, sol.s, Nh)) for v in (150, 170, 200)],
                N_pse=[float(np.interp(v, xs, Np)) for v in (150, 170, 200)])


CASES = [("planar", 5.0, 5.0, True), ("planar", 5.0, 5.0, False), ("planar", 5.0, 2.0, False),
         ("planar", 2.0, 2.0, False), ("planar", 15.0, 20.0, False), (8, 5.0, 5.0, True),
         (8, 15.0, 20.0, True)]


def heavy(job):
    if job == "quick":
        return quick()
    if job == "unforced":
        return unforced_long()
    return forced(job)


# ------------------------------------------------------------------ quick checks

def quick():
    out = {}
    t0 = time.time()
    S = hc.linearised_equations()
    Pp = pse.linearised_equations()
    out["symbolic_sharp_cone_zero"] = [bool(sp.expand(hc.sharp_cone_limit(a, S) - b) == 0)
                                       for a, b in zip(S["lin"], Pp["lin"])]
    out["symbolic_time_s"] = time.time() - t0
    errs = []
    for kw in (dict(), dict(s0=1.9, n0=0.4, n_az=3, alpha=-0.4, Re=5.0)):
        op, ref = hc.manufactured_check(**kw)
        errs.append(float(np.max(np.abs(op - ref) / np.abs(ref))))
    out["manufactured_cartesian_relerr"] = errs
    out["discrete_convergence"] = {str(ds): hc.discrete_operator_check(ds) for ds in (0.1, 0.05, 0.025, 0.0125)}
    # discrete blocks vs hlns
    gas, edge, mf, ad = setup()
    x = np.array([100.0, 101.0, 102.5, 104.0, 105.0])
    Ys = np.tan(np.radians(edge.shock_angle_deg - HALF))
    h = hlns.HLNS(mf, F, 0, 0, 1, edge.shock_angle_deg, N=40, x=x, Yi=0.3 * Ys)
    c = hc.HLNSCurv(ad, F, x, N=40, Yi=0.3, truncate=True)
    d = 0.0
    for i in (2, 3, 4):
        A2, A1, B, Cn, _ = h._blocks(i)
        blk = c.interior_blocks(i)[0]
        for k, Mh in ((-2, A2), (-1, A1), (0, B), (1, Cn)):
            if Mh is not None and np.max(np.abs(Mh)) > 0:
                d = max(d, float(np.max(np.abs(blk[k] - Mh)) / np.max(np.abs(Mh))))
    out["blocks_vs_hlns_relerr"] = d
    # shock fitting in uniform flow
    beta = np.radians(edge.shock_angle_deg)
    sf = []
    for psi, chi in ((0, 0), (20, 0), (30, 60)):
        for Re in (None, 1e9):
            for ds in ((0.05, 0.025) if Re else (0.05,)):
                sf.append(shock_fit_case(beta, psi, chi, Re, ds))
    out["shock_fit"] = sf
    out["reflection"] = [reflection_case(beta, kt, kz) for kt, kz in ((1500.0, 0.0), (2100.0, 0.0),
                                                                      (1500.0, 800.0))]
    return out


def reflection_case(beta, kt, kz, N=60, ds=0.05):
    """Acoustic wave arriving at the shock from below (no free-stream wave): exact
    reflected acoustic + entropy + vorticity waves and Z (UniformShockFlow.reflected)."""
    t0 = time.time()
    fl = hc.UniformShockFlow(M1, P1, T1, beta)
    fl.Re = 1e9
    field, Zf, kzl, amp = fl.reflected(F, kt, kz)
    s = np.arange(0.0, 12.0 + 1e-9, ds)
    sv = hc.HLNSCurv(fl, F, s, N=N, Yi=0.35, n_az=kzl * (fl.R0 + fl.n0))
    al = sv.alpha_ref
    sol = sv.solve(q_in=field(s[0], sv.n_points(0)).ravel() * np.exp(-1j * al * s[0]),
                   Z_in=Zf(s[0]) * np.exp(-1j * al * s[0]),
                   bottom=lambda x: field(x, np.array([0.0]))[:, 0] * np.exp(-1j * al * x))
    i = s.size - 3
    ex = field(s[i], sv.n_points(i))
    qt = sol.q[i] * sol.phase[i]
    return dict(kt=kt, kz=kz, p_reflected=float(abs(amp["p_reflected"])),
                err_top=float(np.max(np.abs(qt[:, 0] - ex[:, 0])) / np.max(np.abs(ex[:, 0]))),
                err_field=float(np.max(np.abs(qt - ex)) / np.max(np.abs(ex))),
                err_Z=float(abs(sol.Z_full[i] - Zf(s[i])) / abs(Zf(s[i]))), time_s=time.time() - t0)


def shock_fit_case(beta, psi, chi, Re, ds, N=40):
    t0 = time.time()
    fl = hc.UniformShockFlow(M1, P1, T1, beta)
    if Re:
        fl.Re = Re
    e = (np.cos(np.radians(psi)), np.sin(np.radians(psi)) * np.cos(np.radians(chi)),
         np.sin(np.radians(psi)) * np.sin(np.radians(chi)))
    inc, field, Zf, kz, tr = fl.transmitted(F, e)
    n_az = kz * (fl.R0 + fl.n0)
    s = np.arange(0.0, 12.0 + 1e-9, ds)
    sv = hc.HLNSCurv(fl, F, s, N=N, Yi=0.35, n_az=n_az)
    al = sv.alpha_ref
    sol = sv.solve(incident=inc, q_in=field(s[0], sv.n_points(0)).ravel() * np.exp(-1j * al * s[0]),
                   Z_in=Zf(s[0]) * np.exp(-1j * al * s[0]),
                   bottom=lambda x: field(x, np.array([0.0]))[:, 0] * np.exp(-1j * al * x))
    i = s.size - 3
    ex = field(s[i], sv.n_points(i))
    qt = sol.q[i] * sol.phase[i]
    return dict(psi=psi, chi=chi, Re=fl.Re, ds=ds, s=float(s[i]), p_ac=float(abs(tr.p_ac)),
                err_top=float(np.max(np.abs(qt[:, 0] - ex[:, 0])) / np.max(np.abs(ex[:, 0]))),
                err_field=float(np.max(np.abs(qt - ex)) / np.max(np.abs(ex))),
                err_Z=float(abs(sol.Z_full[i] - Zf(s[i])) / abs(Zf(s[i]))),
                time_s=time.time() - t0)


# ------------------------------------------------------------------ report

def main():
    if "--rerun" in sys.argv or not CACHE.exists():
        with Pool(2) as pool:                  # at most two processes
            res = pool.map(heavy, ["quick", "unforced"] + CASES, chunksize=1)
        CACHE.write_text(json.dumps(dict(quick=res[0], unforced=res[1], forced=res[2:]), indent=1))
    out = json.loads(CACHE.read_text())
    q = out["quick"]
    print("1. Operator")
    print(f"   sharp-cone limit - pse.linearised_equations(), per equation zero: "
          f"{q['symbolic_sharp_cone_zero']}")
    print(f"   discrete interior blocks vs hlns.HLNS._blocks (adapter, N = 40): max rel diff "
          f"{q['blocks_vs_hlns_relerr']:.1e}")
    print("2. Manufactured solutions")
    print(f"   operator vs Cartesian NS residual, max rel err at two points: "
          f"{q['manufactured_cartesian_relerr'][0]:.1e}, {q['manufactured_cartesian_relerr'][1]:.1e}")
    dc = q["discrete_convergence"]
    ks = list(dc)
    print("   discrete operator on a curved-shock grid, max rel err vs ds:")
    for j, k in enumerate(ks):
        rate = "" if j == 0 else f"  (order {np.log(dc[ks[j - 1]] / dc[k]) / np.log(2):.2f})"
        print(f"     ds = {float(k):.4f}: {dc[k]:.3e}{rate}")
    print("3. Shock fitting vs shock_transmission.transmit3d (uniform post-shock flow, s = 11.9 mm)")
    print("   psi  chi      Re        ds    |p_ac|   err(top)   err(field)   err(Z)   time")
    for r in q["shock_fit"]:
        print(f"   {r['psi']:3d}  {r['chi']:3d}  {r['Re']:9.3g}  {r['ds']:.3f}  {r['p_ac']:6.3f}  "
              f"{r['err_top']:.2e}   {r['err_field']:.2e}    {r['err_Z']:.2e}  {r['time_s']:.0f} s")
    print("   reflection of an acoustic wave arriving from below (inviscid limit), N = 60, ds = 0.05:")
    print("   k_t (1/m)  k_z (1/m)  |p_refl|  err(top)   err(field)   err(Z)")
    for r in q["reflection"]:
        print(f"   {r['kt']:8.0f}  {r['kz']:8.0f}   {r['p_reflected']:.4f}   {r['err_top']:.2e}   "
              f"{r['err_field']:.2e}    {r['err_Z']:.2e}")
    u = out["unforced"]
    print(f"4. Unforced growth vs PSE, 300 kHz (N from branch I, x_I = {u['xI']:.1f} mm; "
          f"{u['time_s']:.0f} s)")
    for x, a, b in zip(u["x"], u["N_curv"], u["N_pse"]):
        print(f"   x = {x} mm: N_curv = {a:.3f}, N_PSE = {b:.3f}, diff {a - b:+.3f}")
    print("5. Forced sharp cone, |p_w| / |p_inc| (adapter, shock fitted) vs hlns (characteristic top)")
    ref_rec = json.loads((HERE / "hwt8_hlns_receptivity.json").read_text())
    pl = [r for r in ref_rec["sweep"] if r["psi"] == 0][0]["p_wall"]
    tip = json.loads((HERE / "hwt8_hlns_tip_sensitivity.json").read_text())
    tipd = {(str(r["kind"]), float(r["x0"]), float(r["ramp"])): r["p240"] for r in tip}
    for r in out["forced"]:
        lab = "planar" if r["kind"] == "planar" else f"psi=70 n={r['kind']}"
        cut_ = "cut 150" if r["cut"] else "no cut"
        print(f"   {lab:12s} x0 = {r['x0']:4.0f}, ramp {r['ramp']:4.0f}, {cut_}, "
              f"{r['n_stations']} stations, {r['time_s']:.0f} s")
        print("     curv, shock fitted:   " + "  ".join(f"{k}: {v:8.4g}" for k, v in r["p_wall"].items()))
        print("     curv, characteristic: " + "  ".join(f"{k}: {v:8.4g}" for k, v in r["p_wall_char"].items()))
        print("     ratio fitted / char.: " + "  ".join(f"{k}: {r['p_wall'][k] / r['p_wall_char'][k]:8.3f}"
                                                     for k in r["p_wall"]))
        print("     |p| at the top point, fitted / char.: " + "  ".join(
            f"{k}: {r['p_top'][k]:.3g}/{r['p_top_char'][k]:.3g}" for k in r["p_top"]))
        if r["kind"] == "planar" and r["cut"] and r["x0"] == 5 and r["ramp"] == 5:
            print("     hlns: " + "  ".join(f"{k}: {pl[k]:8.4g}" for k in r["p_wall"]))
            print("     ratio:" + "  ".join(f"{k}: {r['p_wall'][k] / pl[k]:8.3f}" for k in r["p_wall"]))
        key = (str(r["kind"]), float(r["x0"]), float(r["ramp"]))
        if key in tipd:
            print(f"     hlns (tip sensitivity run) p(240) = {tipd[key]:.4g}; ratio curv / hlns = "
                  f"{r['p_wall']['240'] / tipd[key]:.3f}")


if __name__ == "__main__":
    main()
