"""HLNS receptivity of the HWT-8 sharp cone to single slow acoustic waves (Step 2, blocks 2-4).

For each incidence angle psi (wavevector angle to the cone axis in the meridional plane,
psi > 0 tilted away from the body; psi = 0 is the planar forcing of Schuabb et al. 2025,
Sec. 2.3), the plane wave is carried through the bow shock (shock_transmission) and
imposed on the shock boundary of the axisymmetric HLNS domain (hlns). The forcing is
switched off smoothly at x_cut, so that downstream of it the wall pressure is the
instability wave alone. Reported: |p_w| / |p_inc| (same Fourier convention on both
sides) at several stations downstream of x_cut.

Checks printed first:
  * unforced HLNS (LST mode at the inflow) vs linear PSE growth, 300 kHz;
  * planar forcing vs the Sec. 2.3 DNS wall amplitude (Fig. 3b, Rn = 0.5 mm).

Approximation: every angle is treated in the meridional plane with axisymmetric
response (n = 0); the azimuthal structure of an oblique plane wave is not represented.

Usage: python validation/hwt8_hlns_receptivity.py [--rerun]   (about 30 min on 4 cores;
results cached in hwt8_hlns_receptivity.json)
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "2")

import json  # noqa: E402
import sys  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0] / "src"))
from hyptran import data, hlns, pse  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.shock_transmission import transmit  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

CACHE = HERE / "hwt8_hlns_receptivity.json"
M1, P1, T1, HALF, TW = 8.08, 448.80, 43.90, 7.0, 298.0
L0 = 1e-3
X0, X_CUT, X1 = 5.0, 150.0, 240.0          # mm
STATIONS = [160, 180, 200, 220, 240]
PSIS = [-10, -2, 0, 1, 2, 5, 10, 20, 30, 40, 50, 60, 70]
N_Y = 100


def setup():
    gas = PerfectGas()
    edge = cone_edge(M1, P1, T1, HALF, gas)
    prof = similarity_profile(edge.M, edge.T, TW, gas)
    return gas, edge, pse.ConeMeanFlow(prof, edge, HALF, L0)


def run(args):
    psi, f_hz = args
    gas, edge, mf = setup()
    beta = np.radians(edge.shock_angle_deg)
    tr = transmit(M1, P1, T1, beta, np.radians(psi), f_hz, gas)
    es = np.array([np.cos(np.radians(HALF)), np.sin(np.radians(HALF))])
    c_s = tr.omega / np.real(tr.k_ac @ es) / edge.U
    k_e = 2 * np.pi * f_hz / edge.U * L0
    beat = 2 * np.pi / (k_e * abs(1 / c_s - 1 / 0.88))       # forcing beat length, mm
    dx = float(np.clip(beat / 16, 0.05, 0.5))
    x = hlns.stretched_x(X0, X_CUT + 10, dx, X1, 1.0)
    sol_ = hlns.HLNS(mf, f_hz, X0, X1, dx, edge.shock_angle_deg, N=N_Y, x=x, store_single=True)
    fo = hlns.transmitted_forcing(tr, mf, sol_.alpha_ref, ramp=5.0)
    f0 = fo.field

    def cut(xx, yy):
        w = 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (xx - X_CUT + 10) / 10.0))))
        return {k: v * w for k, v in f0(xx, yy).items()}
    fo.field = cut
    sol = sol_.solve(forcing=fo)
    pw = np.abs(sol.q[:, 0, -1]) * edge.rho * edge.U**2
    return dict(psi=psi, f_hz=f_hz, c_surface=float(c_s), dx=dx, n_stations=int(x.size),
                p_ac=float(abs(tr.p_ac)),
                p_wall={str(s): float(np.interp(s, sol.x, pw)) for s in STATIONS},
                x=sol.x[::4].tolist(), pw=pw[::4].tolist())


def unforced_check():
    from scipy.interpolate import CubicSpline
    from hyptran.nfactor import find_second_mode, station
    gas, edge, mf = setup()
    f, kw = 300e3, dict(N=100, ymax_factor=5.0)
    a_L = find_second_mode(mf.profile, edge, f, 0.2, N=100, ymax_factor=15.0)
    L, _ = station(edge, 0.2)
    loc = pse.Config(nonparallel=False, curvature=True)
    xI, xd, ad = pse.branch_one(mf, f, 0.2 / L0, a_L * L0 / L, loc, **kw)
    x0 = 0.9 * xI
    a0 = pse.local_track(mf, f, np.geomspace(xd, x0, 6)[1:], ad, loc, **kw)[-1]
    st = pse.build_station(mf, x0, 2 * np.pi * f * L0 / edge.U, loc, **kw)
    _, qv = pse.local_problem(st).nearest(a0)
    s = hlns.HLNS(mf, f, x0, 200.0, 1.0, edge.shock_angle_deg, N=N_Y)
    yp, n, yh = st.grid.y, st.n, x0 * s.Y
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
    Nh = lnA - np.interp(xI, sol.x, lnA)
    return dict(xI=float(xI), x=[150, 170, 200],
                N_hlns=[float(np.interp(v, sol.x, Nh)) for v in (150, 170, 200)],
                N_pse=[float(np.interp(v, xs, Np)) for v in (150, 170, 200)])


def main():
    if "--rerun" in sys.argv or not CACHE.exists():
        with Pool(2) as pool:
            chk = pool.apply_async(unforced_check)
            res = pool.map(run, [(p, 300e3) for p in PSIS])
            out = dict(unforced=chk.get(), sweep=res)
        CACHE.write_text(json.dumps(out, indent=1))
    out = json.loads(CACHE.read_text())

    u = out["unforced"]
    print(f"1. Unforced HLNS vs PSE, 300 kHz (N from branch I, x_I = {u['xI']:.1f} mm)")
    for x, a, b in zip(u["x"], u["N_hlns"], u["N_pse"]):
        print(f"   x = {x} mm: N_HLNS = {a:.3f}, N_PSE = {b:.3f}")

    res = {r["psi"]: r for r in out["sweep"]}
    ds = data.load("schuabb2025_hwt8_dns")
    Ap = 0.0032
    print("\n2. Planar forcing (psi = 0), |p_w| / |p_inc|; DNS Fig. 3b (Rn = 0.5 mm) / A_p")
    for r in ds["records"]:
        if r["id"].startswith("fig3b/wall_pressure/f300/"):
            x = r["conditions"]["x_m"] * 1e3
            if str(int(round(x))) in res[0]["p_wall"]:
                h = res[0]["p_wall"][str(int(round(x)))]
                d = r["value"] * P1 / Ap
                print(f"   x = {x:.0f} mm: HLNS {h:8.1f}   DNS {d:8.1f}   ratio {h / d:.2f}")

    print("\n3. Angle sweep, 300 kHz: wall amplitude downstream of the forcing, relative to planar")
    print("   psi   c_surf  |p_ac/p_inc|   dx(mm)   |p_w|/|p_inc| at 200 mm   R(psi) at 200 / 240 mm")
    ref = res[0]["p_wall"]
    for p in PSIS:
        r = res[p]
        print(f"   {p:4d}   {r['c_surface']:.3f}   {r['p_ac']:6.2f}      {r['dx']:.3f}     "
              f"{r['p_wall']['200']:10.3f}            {r['p_wall']['200'] / ref['200']:.4f} / "
              f"{r['p_wall']['240'] / ref['240']:.4f}")


if __name__ == "__main__":
    main()
