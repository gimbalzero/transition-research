"""Sensitivity of the HLNS response to where and how the shock forcing starts near the tip.

The HLNS domain starts at x0 (the similarity flow is not valid at the tip: at 5 mm the
boundary layer already fills over half the shock layer), and the forcing is ramped on
over a length `ramp`. This script repeats the 300 kHz sharp-cone runs for the planar
wave and for the dominant azimuthal mode (n = 8) of the psi = 70 deg wave with
different x0 and ramp, and prints |p_w| / |p_inc| at 240 mm.

Finding: the planar response is receptivity distributed over the first 30-50 mm (it
falls smoothly when that region is ramped out). The oblique response is set by the
start-up of the forcing at the tip: a 30 mm ramp lowers it 15x, and starting at 15 mm with
a 20 mm ramp lowers it 170x. So the oblique coefficients of hwt8_hlns_oblique_modes.py
(x0 = 5 mm, ramp 5 mm) measure an uncontrolled tip transient, not a converged receptivity.

Usage: python validation/hwt8_hlns_tip_sensitivity.py [--rerun]  (about 15 min on 4 cores)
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
sys.path.insert(0, str(HERE))
from hyptran import hlns  # noqa: E402
import hwt8_hlns_bluntness as B  # noqa: E402

CACHE = HERE / "hwt8_hlns_tip_sensitivity.json"
CASES = [("planar", 5, 2), ("planar", 5, 5), ("planar", 5, 30), ("planar", 15, 20), ("planar", 30, 20),
         (8, 2, 2), (8, 3, 2), (8, 5, 2), (8, 5, 5), (8, 5, 15), (8, 5, 30), (8, 10, 5), (8, 15, 5),
         (8, 15, 20)]


def run(case):
    kind, x0, ramp = case
    edge, mf = B.setup()
    beta = B.beta_fun(edge, 0.0)
    if kind == "planar":
        s = hlns.HLNS(mf, B.F, x0, 240, 0.5, edge.shock_angle_deg, N=100, store_single=True)
        fo = hlns.local_shock_forcing(0.0, B.F, mf, B.M1, B.P1, B.T1, beta, s.alpha_ref, ramp=ramp)
    else:
        x = hlns.stretched_x(x0, 160.0, 0.25, 240.0, 1.0)
        s = hlns.HLNS(mf, B.F, x0, 240, 0.25, edge.shock_angle_deg, N=100, x=x, store_single=True,
                      n_az=kind)
        fo = hlns.plane_wave_mode_forcing(70.0, B.F, mf, B.M1, B.P1, B.T1, edge.shock_angle_deg, [kind],
                                          s.alpha_ref, ramp=ramp)[kind]
        f0 = fo.field
        fo.field = lambda xx, yy: {k: v * 0.5 * (1 + np.cos(np.pi * min(1.0, max(0.0, (xx - 140) / 10.0))))
                                   for k, v in f0(xx, yy).items()}
    sol = s.solve(forcing=fo)
    pw = np.abs(sol.q[:, 0, -1]) * edge.rho * edge.U**2
    return dict(kind=kind, x0=x0, ramp=ramp, p240=float(np.interp(240, sol.x, pw)))


def main():
    if "--rerun" in sys.argv or not CACHE.exists():
        with Pool(4) as pool:
            res = pool.map(run, CASES, chunksize=1)
        CACHE.write_text(json.dumps(res, indent=1))
    res = json.loads(CACHE.read_text())
    print("|p_w| / |p_inc| at 240 mm, 300 kHz, sharp cone")
    print("   forcing                 x0 (mm)  ramp (mm)   p(240)")
    for r in res:
        lab = "planar (psi = 0)" if r["kind"] == "planar" else f"psi = 70, mode n = {r['kind']}"
        print(f"   {lab:22s}  {r['x0']:5.0f}    {r['ramp']:5.0f}    {r['p240']:9.4g}")
    pl = {(r["x0"], r["ramp"]): r["p240"] for r in res if r["kind"] == "planar"}
    ob = {(r["x0"], r["ramp"]): r["p240"] for r in res if r["kind"] != "planar"}
    print(f"\n   ratio n = 8 / planar: x0 = 5, ramp 5: {ob[(5, 5)] / pl[(5, 5)]:.2e};  "
          f"x0 = 15, ramp 20: {ob[(15, 20)] / pl[(15, 20)]:.2e}")


if __name__ == "__main__":
    main()
