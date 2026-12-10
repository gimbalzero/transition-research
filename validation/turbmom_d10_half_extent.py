"""Derivation D10 (reports/turbmom_derivations.md): outer transport length = HALF the stress-weighted extent of the
whole turbulent region, the extent being doubled where the region ends at a symmetry plane or axis.
  channel, open channel, pipe, wake, jet (symmetry plane / axis): half of the doubled one-sided width = W  (D7, R74 unchanged)
  boundary layer (wall to free edge, no symmetry plane):           W / 2
Forward check in the ZPG boundary layer with the Result 88 solver, everything else frozen (D7 constants).
Post hoc for ZPG (the factor 0.52 was seen in the DNS in D8); printed with the R88 as-written numbers for reference."""
import sys
from pathlib import Path
from multiprocessing import Pool
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import klbl
import turbmom_r88_bl_march as R

_w = klbl.width


def job(args):
    fac, n, dxf, start = args
    klbl.width = lambda y, u, nut: fac * _w(y, u, nut)
    y, u, k = R.inflow(start, n)
    tg = [R.dns(s)[1]["Re_theta"] for s in R.STATIONS]
    r = klbl.march(u, k, y, R.END, a1=None, dx_frac=dxf, kinf=1e-8, record=[tg[-1]])
    p = r["profiles"][tg[-1]]
    yy, uu, kk, nt = p["y"], p["u"], p["k"], p["nut"]
    from turbmom import bl
    S = np.gradient(uu, yy); tw = (uu[1] - uu[0]) / (yy[1] - yy[0]); d99 = bl._delta99_interp(yy, uu)
    return args, dict(Rt=r["Re_theta"], cf=r["cf"], H=r["H"], eta=yy / d99, kp=kk / tw, ratio=nt * S / np.maximum(kk, 1e-300))


if __name__ == "__main__":
    tgt = {s: R.dns(s)[1] for s in R.STATIONS}
    jobs = [(0.5, 320, 0.02, "0670"), (0.5, 640, 0.02, "0670"), (0.5, 640, 0.01, "0670"), (0.5, 320, 0.01, "1000"),
            (1.0, 640, 0.01, "0670")]
    with Pool(4) as pool:
        res = dict(pool.map(job, jobs))
    print("Re_theta                  " + " ".join(f"{tgt[s]['Re_theta']:7.0f}" for s in R.STATIONS))
    for j in jobs:
        o = res[j]
        for q in ("cf", "H"):
            e = [100 * (float(np.interp(tgt[s]["Re_theta"], o["Rt"], o[q])) / tgt[s][q] - 1) for s in R.STATIONS]
            print(f"W x {j[0]} n{j[1]} dx{j[2]} in{j[3]} {q:2s} " + " ".join(f"{v:+7.2f}" for v in e))
    o = res[(0.5, 640, 0.01, "0670")]
    a, m = R.dns(R.STATIONS[-1])
    kd = 0.5 * (a[:, 3]**2 + a[:, 4]**2 + a[:, 5]**2); rd = np.abs(a[:, 6]) / np.maximum(kd, 1e-300)
    print(f"\nprofiles at Re_theta {m['Re_theta']:.0f}, W x 0.5:   y/d99    k+ rule  k+ DNS   -uv/k rule  DNS")
    for e in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
        print(f"   {e:.1f}   {np.interp(e, o['eta'], o['kp']):6.2f}  {np.interp(e, a[:, 0], kd):6.2f}    "
              f"{np.interp(e, o['eta'], o['ratio']):.3f}   {np.interp(e, a[:, 0], rd):.3f}")
