"""Partial nose-bluntness model for the HWT-8 HLNS receptivity (Step 2 follow-up).

The Sec. 2.3 / Sec. 3 DNS of Schuabb et al. (2025) use Rn = 0.5 mm; our mean flow is a sharp
cone. Near a blunted nose the bow shock is steeper than the conical shock (Billig 1967
sphere-cone correlation: 13 deg at 10 mm, 11.6 deg at 20 mm, 11 deg at 30 mm), and the
planar wave's transmission, which is amplified at the critical angle of the conical shock
(x7.8 at 10.25 deg), falls quickly with shock angle (x2.8 at 12 deg). The planar
receptivity happens within about 50 mm of the tip, where this matters.

Model: transmission through a locally plane shock at the local Billig angle, imposed on the
unchanged conical boundary of the HLNS domain. The shock-layer geometry and the entropy
layer are not modelled. Runs:
  * planar wave, Rn = 0 (check: reproduces the sharp result), 0.25, 0.5, 1.0 mm;
  * psi = 70 deg, all azimuthal modes, Rn = 0.5 mm (the tunnel-noise DNS geometry).

Usage: python validation/hwt8_hlns_bluntness.py [--rerun]  (about 40 min on 4 cores)
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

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
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

CACHE = HERE / "hwt8_hlns_bluntness.json"
M1, P1, T1, HALF, TW, F = 8.08, 448.80, 43.90, 7.0, 298.0, 300e3
STATIONS = [20, 40, 60, 100, 150, 180, 200, 220, 240]
NS = list(range(0, 31)) + list(range(32, 41, 2))


def setup():
    gas = PerfectGas()
    edge = cone_edge(M1, P1, T1, HALF, gas)
    prof = similarity_profile(edge.M, edge.T, TW, gas)
    return edge, pse.ConeMeanFlow(prof, edge, HALF, 1e-3)


def beta_fun(edge, rn):
    b = np.radians(edge.shock_angle_deg)
    return hlns.billig_shock_angle(M1, rn, b, HALF) if rn > 0 else (lambda x: b)


def planar(rn):
    edge, mf = setup()
    s = hlns.HLNS(mf, F, 5, 240, 0.5, edge.shock_angle_deg, N=100, store_single=True)
    fo = hlns.local_shock_forcing(0.0, F, mf, M1, P1, T1, beta_fun(edge, rn), s.alpha_ref)
    sol = s.solve(forcing=fo)
    pw = np.abs(sol.q[:, 0, -1]) * edge.rho * edge.U**2
    return dict(kind="planar", rn=rn, p_wall={str(v): float(np.interp(v, sol.x, pw)) for v in STATIONS})


def oblique(args):
    psi, n, rn = args
    edge, mf = setup()
    x = hlns.stretched_x(5.0, 160.0, 0.25, 240.0, 1.0)
    s = hlns.HLNS(mf, F, 5, 240, 0.25, edge.shock_angle_deg, N=100, x=x, store_single=True, n_az=n)
    fo = hlns.plane_wave_mode_forcing(psi, F, mf, M1, P1, T1, edge.shock_angle_deg, [n], s.alpha_ref,
                                      beta_of_x=beta_fun(edge, rn))[n]
    f0 = fo.field

    def cut(xx, yy):
        w = 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (xx - 140) / 10.0))))
        return {k: v * w for k, v in f0(xx, yy).items()}
    fo.field = cut
    sol = s.solve(forcing=fo)
    pw = np.abs(sol.q[:, 0, -1]) * edge.rho * edge.U**2
    return dict(kind="oblique", psi=psi, n=n, rn=rn,
                p_wall={str(v): float(np.interp(v, sol.x, pw)) for v in (200, 220, 240)})


def run(job):
    return planar(job[1]) if job[0] == "planar" else oblique(job[1:])


def rms(rows, st):
    by = {r["n"]: r["p_wall"][st] for r in rows}
    ns = np.array(sorted(by))
    w = np.gradient(ns.astype(float))
    w[0] = 0
    a = np.array([by[n] for n in ns])
    return float(np.sqrt(a[0] ** 2 + 2 * np.sum(w * a**2)))


def main():
    if "--rerun" in sys.argv or not CACHE.exists():
        jobs = [("planar", rn) for rn in (0.0, 0.25e-3, 0.5e-3, 1.0e-3)]
        jobs += [("oblique", 70.0, n, 0.5e-3) for n in NS]
        with Pool(4) as pool:
            res = pool.map(run, jobs, chunksize=1)
        CACHE.write_text(json.dumps(res, indent=1))
    res = json.loads(CACHE.read_text())
    edge, _ = setup()
    beta = beta_fun(edge, 0.5e-3)
    print("Billig local shock angle, Rn = 0.5 mm: " + ", ".join(
        f"{x:.0f} mm {np.degrees(beta(x / 1e3)):.2f} deg" for x in (5, 10, 20, 30, 50, 80)))

    ds = data.load("schuabb2025_hwt8_dns")
    ref = {round(r["conditions"]["x_m"] * 1e3): r["value"] * P1 / 0.0032
           for r in ds["records"] if r["id"].startswith("fig3b/wall_pressure/f300/")}
    print("\n1. Planar wave, |p_w| / |p_inc| (DNS Fig. 3b, Rn = 0.5 mm, at 180-240 mm; near the tip the"
          " DNS reads about 1e-5 p_inf = 1.4 A_p, from the figure)")
    print("   x (mm) " + "".join(f"{s:>8}" for s in STATIONS))
    for r in res:
        if r["kind"] == "planar":
            print(f"   Rn={r['rn'] * 1e3:4.2f}" + "".join(f"{r['p_wall'][str(s)]:8.3g}" for s in STATIONS))
    print("   DNS     " + "".join(f"{ref[s]:8.3g}" if s in ref else "       -" for s in STATIONS))
    for r in res:
        if r["kind"] == "planar":
            print(f"   ratio to DNS, Rn = {r['rn'] * 1e3:.2f} mm: " + ", ".join(
                f"{r['p_wall'][str(s)] / ref[s]:.2f}" for s in STATIONS if s in ref))

    ob = [r for r in res if r["kind"] == "oblique"]
    sharp = json.loads((HERE / "hwt8_hlns_oblique_modes.json").read_text())
    sh70 = [r for r in sharp if r["psi"] == 70]
    pl = {r["rn"]: r for r in res if r["kind"] == "planar"}
    print("\n2. psi = 70 deg, azimuthal RMS (modes 0-40)")
    for st in ("200", "220", "240"):
        rb, rs = rms(ob, st), rms(sh70, st)
        pb, ps_ = pl[0.5e-3]["p_wall"][st], pl[0.0]["p_wall"][st]
        print(f"   {st} mm: sharp {rs:.3g} (R = {rs / ps_:.4f});  Rn = 0.5 mm {rb:.3g} (R = {rb / pb:.4f});"
              f"  blunt/sharp {rb / rs:.2f}")

    dsn = {r["id"]: r for r in ds["records"]}
    n4a = {round(r["conditions"]["x_m"] * 1e3): dsn[f"fig4a/n_factor/f300/x{r['conditions']['x_m']:.3f}"]["value"]
           for r in ds["records"] if r["id"].startswith("fig3b/wall_pressure/f300/")}
    st = 240
    cpl_b = pl[0.5e-3]["p_wall"][str(st)] / np.exp(n4a[st])
    c70_b = rms(ob, str(st)) / np.exp(n4a[st])
    print(f"\n3. Coefficients on the Fig. 4 reference at {st} mm (DNS-inferred: planar 1.99, tunnel noise 0.32"
          f" (0.28-0.37), ratio 0.16 (0.14-0.19)):")
    print(f"   Rn = 0.5 mm model: planar {cpl_b:.2f}, psi = 70 {c70_b:.3f}, ratio {c70_b / cpl_b:.3f}")


if __name__ == "__main__":
    main()
