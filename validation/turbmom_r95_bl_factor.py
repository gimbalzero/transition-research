"""Result 95 (reports/turbmom_results/R95.md), POST HOC and NOT ADOPTED: the factor f on T (equal lengths fT,
eps_cap 1, treatment W) that the two highest stations (Re_theta 27000, 50000) would need: f = 0.60-1.00 in steps of
0.05 on grid A (n 320, dx 0.02); the f minimising max |C_f error| there, confirmed on grid C (n 640, dx 0.01).
Usage: python validation/turbmom_r95_bl_factor.py > validation/turbmom_r95_bl_factor.log"""
from multiprocessing import Pool
import numpy as np
import turbmom_r95_common as M

FS = [round(0.60 + 0.05 * i, 2) for i in range(9)]


def job(a):
    f, g = a
    n, dx = M.GRIDS[g]
    return a, M.march(f, 1.0, n, dx)


if __name__ == "__main__":
    cft, Ht, _ = M.targets()
    rts = np.array(M.STATIONS, float)
    with Pool(4) as pool:
        out = dict(pool.map(job, [(f, "A") for f in FS]))
    print("POST HOC, NOT ADOPTED. Equal lengths fT (eps_cap 1), grid A; errors % at Re_theta " + " ".join(f"{s:7d}" for s in M.STATIONS))
    score = {}
    for f in FS:
        v = M.at(out[(f, "A")], rts)
        ecf, eH = 100 * (v["cf"] / cft - 1), 100 * (v["H"] / Ht - 1)
        score[f] = float(np.max(np.abs(ecf[-2:])))
        print(f"   f {f:.2f}  C_f " + M.fmt(ecf) + "  | H " + M.fmt(eH) + f"  | max |C_f err| at 27000/50000 {score[f]:.2f}")
    best = min(FS, key=lambda f: (score[f], f))
    with Pool(1) as pool:
        (_, rc), = pool.map(job, [(best, "C")])
    v = M.at(rc, rts)
    print(f"Factor needed (grid A choice): f = {best:.2f}; grid C check: C_f " + M.fmt(100 * (v["cf"] / cft - 1))
          + " | H " + M.fmt(100 * (v["H"] / Ht - 1)))
