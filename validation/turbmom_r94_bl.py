"""Result 94, table 2b (reports/turbmom_results/R94.md): zero-pressure-gradient boundary layer in treatment (W)
(klbl.march wall="klwidth": energy equation to the wall, y* damping, as klwidth form d7), Result 88's DNS stations.
Length pairs: (T, 2T) [D7], (T, T) [D23, eps_cap 1], (0.707T, 0.707T) [D24]; W = f T, T = klbl.width.
Grids n 320 dx 0.02 / n 640 dx 0.01 from inflow Re_theta 670; D24 also from inflow 1000 (start check).
Decisive (R94): D24 pair, fine grid, C_f within +-2% at >= 5 of 9 stations and H within +-2% at all 9; a station
counts only if the two grids agree within 2% of the value.   python validation/turbmom_r94_bl.py > .log"""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
from turbmom import klbl
import turbmom_r88_bl_march as R

_w = klbl.width
F = 2 ** -0.5
PAIRS = [("D7  (T, 2T)", 1.0, None), ("D23 (T, T)", 1.0, 1.0), ("D24 (0.707T, 0.707T)", F, 1.0)]
GRIDS = [(320, 0.02), (640, 0.01)]


def job(a):
    fac, ec, n, dxf, start = a
    klbl.width = lambda y, u, nut: fac * _w(y, u, nut)
    y, u, k = R.inflow(start, n)
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, R.END, a1=None, dx_frac=dxf, kinf=1e-8, const=dict(eps_cap=ec), wall="klwidth")
    return a, dict(Rt=r["Re_theta"], cf=r["cf"], H=r["H"])


def at_stations(res, tgt):
    return {q: np.array([float(np.interp(tgt[s]["Re_theta"], res["Rt"], res[q])) for s in R.STATIONS]) for q in ("cf", "H")}


if __name__ == "__main__":
    tgt = {s: R.dns(s)[1] for s in R.STATIONS}
    jobs = [(f, ec, n, dx, "0670") for _, f, ec in PAIRS for n, dx in GRIDS] + [(F, 1.0, 320, 0.01, "1000")]
    with Pool(4) as pool:
        res = dict(pool.map(job, jobs))
    ref = {q: np.array([tgt[s][q] for s in R.STATIONS]) for q in ("cf", "H")}
    print("Treatment (W). Error % at the DNS stations (pair, grid n, step dx_frac, inflow Re_theta)")
    print("   Re_theta                          " + " ".join(f"{tgt[s]['Re_theta']:6.0f}" for s in R.STATIONS))
    V = {}
    for j in jobs:
        V[j] = at_stations(res[j], tgt)
        for q in ("cf", "H"):
            e = 100 * (V[j][q] / ref[q] - 1)
            print(f"   {j[0]:.3f} ec{str(j[1]):4s} n{j[2]} dx{j[3]} in{j[4]} {q:2s}  " + " ".join(f"{v:+6.2f}" for v in e))
    print("\nGrid agreement |fine/coarse - 1| % (inflow 670) and counts on the fine grid")
    verdict = {}
    for lab, f, ec in PAIRS:
        c, fn = V[(f, ec, 320, 0.02, "0670")], V[(f, ec, 640, 0.01, "0670")]
        cnt = {}
        for q in ("cf", "H"):
            ga = 100 * np.abs(fn[q] / c[q] - 1)
            conv = ga <= 2.0
            inside = conv & (np.abs(100 * (fn[q] / ref[q] - 1)) <= 2.0)
            inside_c = (np.abs(100 * (c[q] / ref[q] - 1)) <= 2.0)
            cnt[q] = (int(inside.sum()), int(inside_c.sum()))
            print(f"   {lab:22s} {q:2s} grid diff " + " ".join(f"{v:5.2f}" for v in ga)
                  + f" | converged {int(conv.sum())}/9 | inside +-2%: fine {cnt[q][0]}/9, coarse {cnt[q][1]}/9")
        verdict[lab] = cnt
    cf, H = verdict[PAIRS[2][0]]["cf"], verdict[PAIRS[2][0]]["H"]
    ok = lambda i: cf[i] >= 5 and H[i] == 9
    print(f"\nDECISIVE (D24 pair in treatment W): C_f inside {cf[0]}/9 (>= 5 needed), H inside {H[0]}/9 (9 needed) -> "
          f"{'CONFIRMED' if ok(0) else 'NOT CONFIRMED'}  [coarse grid: {'CONFIRMED' if ok(1) else 'NOT CONFIRMED'}]")
