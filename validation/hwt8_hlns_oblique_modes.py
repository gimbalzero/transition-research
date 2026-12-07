"""HLNS response of the HWT-8 sharp cone to oblique plane slow acoustic waves, summed over
azimuthal modes (Step 2, block 4).

A plane wave with wavevector K (cos psi, sin psi, 0) is transmitted through the locally
plane bow shock at every azimuth (transmit3d) and decomposed into azimuthal modes n on the
shock surface (hlns.plane_wave_mode_forcing). Each mode is solved by the HLNS with the
forcing switched off at 140-150 mm; downstream the wall pressure is the instability wave.
The azimuthal RMS of the wall pressure is sqrt(|p_0|^2 + 2 sum_{n>0} |p_n|^2) (the field is
mirror symmetric, p_-n = p_n), compared with the planar wave (psi = 0, n = 0 only).

Usage: python validation/hwt8_hlns_oblique_modes.py [--rerun]  (about 1.5 h on 4 cores;
cached in hwt8_hlns_oblique_modes.json)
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
from hyptran import hlns, pse  # noqa: E402
from hyptran.boundary_layer import similarity_profile  # noqa: E402
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

CACHE = HERE / "hwt8_hlns_oblique_modes.json"
M1, P1, T1, HALF, TW, F = 8.08, 448.80, 43.90, 7.0, 298.0, 300e3
STATIONS = [200, 220, 240]
NS = list(range(0, 31)) + list(range(32, 41, 2))
PSIS = [30, 50, 70]


def run(args):
    psi, n = args
    gas = PerfectGas()
    edge = cone_edge(M1, P1, T1, HALF, gas)
    prof = similarity_profile(edge.M, edge.T, TW, gas)
    mf = pse.ConeMeanFlow(prof, edge, HALF, 1e-3)
    dx = 0.25
    x = hlns.stretched_x(5.0, 160.0, dx, 240.0, 1.0)
    s = hlns.HLNS(mf, F, 5, 240, dx, edge.shock_angle_deg, N=100, x=x, store_single=True, n_az=n)
    fo = hlns.plane_wave_mode_forcing(psi, F, mf, M1, P1, T1, edge.shock_angle_deg, [n], s.alpha_ref)[n]
    f0 = fo.field

    def cut(xx, yy):
        w = 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (xx - 140) / 10.0))))
        return {k: v * w for k, v in f0(xx, yy).items()}
    fo.field = cut
    sol = s.solve(forcing=fo)
    pw = np.abs(sol.q[:, 0, -1]) * edge.rho * edge.U**2
    return dict(psi=psi, n=n, p_wall={str(v): float(np.interp(v, sol.x, pw)) for v in STATIONS})


def main():
    if "--rerun" in sys.argv or not CACHE.exists():
        jobs = [(p, n) for p in PSIS for n in NS]
        with Pool(4) as pool:
            res = pool.map(run, jobs, chunksize=1)
        CACHE.write_text(json.dumps(res, indent=1))
    res = json.loads(CACHE.read_text())
    planar = json.loads((HERE / "hwt8_hlns_receptivity.json").read_text())
    p0 = {r["psi"]: r for r in planar["sweep"]}[0]["p_wall"]

    print("HLNS wall amplitude |p_n| / |p_inc| per azimuthal mode, 300 kHz, at 240 mm")
    by = {p: {r["n"]: r["p_wall"] for r in res if r["psi"] == p} for p in PSIS}
    print("   n  " + "  ".join(f"psi={p:2d}" .rjust(10) for p in PSIS))
    for n in NS:
        print(f"  {n:2d}  " + "  ".join(f"{by[p][n]['240']:10.4g}" for p in PSIS))
    print("\nAzimuthal RMS relative to the planar wave (psi = 0):")
    print("   psi   " + "   ".join(f"{s} mm" for s in STATIONS) + "   (meridional n = 0 only, 240 mm)")
    out = {}
    for p in PSIS:
        ns = np.array(sorted(by[p]))
        row = []
        for st in STATIONS:
            a = np.array([by[p][n][str(st)] for n in ns])
            # trapezoidal sum over n >= 1 on the (partly every-other) sampled modes
            w = np.gradient(ns.astype(float))
            w[0] = 0.0
            rms = np.sqrt(a[0] ** 2 + 2 * np.sum(w * a**2))
            row.append(rms / p0[str(st)])
        out[p] = row
        tail = by[p][ns[-1]]["240"] / max(by[p][n]["240"] for n in ns)
        print(f"   {p:3d}   " + "   ".join(f"{v:.4f}" for v in row)
              + f"   ({by[p][0]['240'] / p0['240']:.4f}; last mode / peak {tail:.1e})")


if __name__ == "__main__":
    main()
