"""D20 (reports/turbmom_derivations.md): outer length L^2 = (1/2) sum_i T_i^2 over the layers of one-signed shear
stress that make up a connected turbulent region, T_i = int|tau| dy / max|tau| of layer i.
Two equal layers (channel, pipe, wake, jet): L = T_side, unchanged.  One layer (mixing layer, boundary layer):
L = T / sqrt(2).  Part A: mixing layer with the Result 74 model (its W is T/2, so the factor is sqrt 2).
Part B: zero-pressure-gradient boundary layer with the Result 88 solver (its width is T, factor 1/sqrt 2)."""
import pathlib
import sys
from multiprocessing import Pool

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_d10_half_extent as D10  # noqa: E402
import turbmom_r74_kwidth as R74  # noqa: E402
import turbmom_r88_bl_march as R88  # noqa: E402
from turbmom import sigma as SG  # noqa: E402

if __name__ == "__main__":
    LOG = open(pathlib.Path(__file__).with_suffix(".log"), "w")

    def out(s):
        print(s, flush=True)
        LOG.write(s + "\n")

    out("A. Mixing layer, momentum-thickness growth r_m.  Measured: 0.014 (DNS unforced) to 0.022; sqrt(k)max/dU 0.17")
    out("   constant | length | r | grid | r_m  q")
    for s, lab in ((1.0, "committed (wake 0.085)"), (0.8, "x0.8 (wake 0.059, unforced)")):
        for f, fl in ((1.0, "T/2 (Result 74)"), (2**0.5, "T/sqrt2 (D20)")):
            for r in (0.6, 0.9):
                for n in (1201, 2401):
                    o = SG.mixing_layer_kl(dict(C=R74.C0 * s * f, CD=R74.CD0 / f, sk=1.0), r=r, n=n)
                    out(f"   {lab} | {fl} | {r} | {n} | {float(o['rm']):.4f}  {float(o['K'].max())**0.5 / (1 - r):.3f}")

    out("B. Boundary layer, error % at the DNS stations (width factor, grid, step, inflow)")
    tgt = {s: R88.dns(s)[1] for s in R88.STATIONS}
    f = 2**-0.5
    jobs = [(f, 320, 0.02, "0670"), (f, 640, 0.02, "0670"), (f, 640, 0.01, "0670"), (f, 320, 0.01, "1000")]
    with Pool(4) as pool:
        res = dict(pool.map(D10.job, jobs))
    out("   Re_theta                        " + " ".join(f"{tgt[s]['Re_theta']:7.0f}" for s in R88.STATIONS))
    for j in jobs:
        for q in ("cf", "H"):
            e = [100 * (float(np.interp(tgt[s]["Re_theta"], res[j]["Rt"], res[j][q])) / tgt[s][q] - 1) for s in R88.STATIONS]
            out(f"   T/sqrt2 n{j[1]} dx{j[2]} in{j[3]} {q:2s} " + " ".join(f"{v:+7.2f}" for v in e))
    out("   for reference (D10 log): width T gives C_f +6.6 to +11.4, T/2 gives -10.1 to -6.2")
    LOG.close()
