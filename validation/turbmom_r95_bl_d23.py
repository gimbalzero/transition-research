"""Result 95 (reports/turbmom_results/R95.md): ZPG boundary layer in treatment (W) to Re_theta 52000, pair D23.
Grids A (n 320, dx 0.02), B (n 640, dx 0.02), C (n 640, dx 0.01); target data/bl_zpg_oilfilm_nagib2007.
Usage: python validation/turbmom_r95_bl_d23.py > validation/turbmom_r95_bl_d23.log"""
from multiprocessing import Pool
import numpy as np
import turbmom_r95_common as M

KEY = "D23"


def job(a):
    g, ymax = a
    n, dx = M.GRIDS[g]
    _, f, ec = M.PAIRS[KEY]
    return a, M.march(f, ec, n, dx, ymax)


if __name__ == "__main__":
    jobs = [(g, M.YMAX) for g in ("A", "B", "C")]
    if KEY == "D24":
        jobs.append(("A", 2 * M.YMAX))
    with Pool(len(jobs)) as pool:
        out = dict(pool.map(job, jobs))
    ecf, eH, conv, yp1 = M.report(KEY, {g: out[(g, M.YMAX)] for g in ("A", "B", "C")})
    if KEY == "D24":
        rts = np.array(M.STATIONS, float)
        a1, a2 = M.at(out[("A", M.YMAX)], rts), M.at(out[("A", 2 * M.YMAX)], rts)
        print("   domain check (grid A, ymax 3.0e6 vs 1.5e6) |ratio-1| %: C_f " + M.fmt(100 * np.abs(a2["cf"] / a1["cf"] - 1), "7.3f")
              + " | H " + M.fmt(100 * np.abs(a2["H"] / a1["H"] - 1), "7.3f"))
        hi = slice(2, 5)
        for band in (1.5, 3.0):
            okc = conv["cf"][hi] & (np.abs(ecf[hi]) <= band)
            okh = conv["H"][hi] & (np.abs(eH[hi]) <= 2.0)
            v = bool(okc.all() and okh.all())
            print(f"DECISIVE ({'primary' if band == 1.5 else 'alternate'} reading, C_f band +-{band}%, H +-2%, Re_theta 15000/27000/50000): "
                  f"C_f inside {int(okc.sum())}/3, H inside {int(okh.sum())}/3 -> {'CONFIRMED' if v else 'NOT CONFIRMED'}")
