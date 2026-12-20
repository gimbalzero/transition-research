"""Result 119 (R118 §3.1 rows): ZPG boundary layer beyond the bar, textbook baseline column, frozen at R119 8df5bbc.
Targets, interpolation and classes from validation/turbmom_r118_zpg.py (imported); c1's march with spec TB.
    python validation/turbmom_r119_zpg.py > validation/turbmom_r119_zpg.log
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r119_common import TB, NAME, two_level, save
import turbmom_r118_zpg as Z  # noqa: E402
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402


def job(args):
    n, dx = args
    B, y0, u00, s00, l00, nut00 = SC._zpg_inflow()
    y = bl.make_grid(ymax=Z.YMAX, n=n, y1=0.3)
    u0 = np.interp(y, y0, u00, right=1.0)
    try:
        s0, l0 = np.interp(y, y0, s00, right=0.0), np.interp(y, y0, l00, right=0.0)
        kw = dict(SC._sig_kw(TB), **SC._inflow_kw(TB, s0, l0))
        h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=dx, stop=lambda r: r is not None and r["theta"] > Z.END, **kw)
        return dict(Rt=[float(q["theta"]) for q in h], cf=[float(2 * q["tw"]) for q in h])
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error n {n}: {e!r}", file=sys.stderr)
        return dict(Rt=[], cf=[])


def main():
    with Pool(2) as p:
        H = dict(zip(Z.LEVELS, p.map(job, Z.LEVELS)))
    T = Z.targets()
    print("R119 (R118 §3.1 rows) ZPG boundary layer beyond the bar, textbook baseline. err = C_f,model/C_f,target - 1 (%).")
    print(f"One march per level from Schlatter-Orlu Re_theta 677; END {Z.END:g}, YMAX {Z.YMAX:g}; model spec {TB}.")
    print(f"inflow keywords for this spec: {sorted(SC._inflow_kw(TB, 0, 0))} (none: closure 'principle').")
    print("Bands: Sillero +-3%, Eitel-Amor +-5%, HRTF +-3% (u_tau probably log-law fitted), Nagib +-1.5%. For marches the")
    print("two-level check is the only numerical check. Classes: Int = Re_theta <= 4142; Hd otherwise (no Cal rows).")
    for n, dx in Z.LEVELS:
        q = H[(n, dx)]
        print(f"  march N {n:4d} DX {dx:.3f}: Re_theta reached {max(q['Rt']) if q['Rt'] else float('nan'):.0f}")
    rows = []
    print(f"\n{NAME}\n set        station          Re_theta  Cf target | err base  err fine | lvl diff | conv | class | verdict")
    for t in T:
        (qb, cb), (qf, cf) = Z.at(H[Z.LEVELS[0]], t["Rt"]), Z.at(H[Z.LEVELS[1]], t["Rt"])
        v = two_level(qb, qf, cb, cf, t["cf"] * (1 - t["band"]), t["cf"] * (1 + t["band"]))
        eb = 100 * (qb / t["cf"] - 1) if qb else float("nan"); ef = 100 * (qf / t["cf"] - 1) if qf else float("nan")
        cls = "Int" if t["Rt"] <= Z.ZPG_HI else "Hd"
        print(f" {t['set']:10s} {t['st']:15s} {t['Rt']:9.1f} {t['cf']:.7f} | {eb:+8.2f} {ef:+9.2f} | "
              f"{100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f}% | {'Y' if cb and cf else 'N'}    | "
              f"{cls:3s}   | {v['status']}")
        rows.append(dict(set=t["set"], col="tb", station=t["st"], cls=cls, err=ef, status=v["status"], ok=v["ok"],
                         band=t["band"], calib="ns"))
    save("turbmom_r119_zpg", rows)


if __name__ == "__main__":
    main()
