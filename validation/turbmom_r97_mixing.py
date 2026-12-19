"""Result 97 Part A, row 3 (reports/turbmom_results/R97.md): candidate K2 (no wall: C = 0.75 x 0.1374) in the spatial mixing layer (sigma.mixing_layer_kl).
lambda = 1/sqrt 2 (stress and turbulence end together at both free edges): L = T/sqrt 2; the solver's W is T/2, so
C -> sqrt2 C and C_D -> C_D/sqrt2 (exact: W enters only as C W and C_D/W), as D20. Velocity ratios 0.6 and 0.9,
n 2401 / 4801 and Richardson (2b - a).   python validation/turbmom_r96_mixing.py -> .log"""
from multiprocessing import Pool
import csv

import numpy as np
import turbmom_r97_common as M
from turbmom import sigma as SG

F = 2 ** 0.5
NS = (2401, 4801)
RS = (0.6, 0.9)


def job(a):
    r, n = a
    o = SG.mixing_layer_kl(dict(C=M.C1 * F, CD=M.CD1 / F, sk=M.SK), r=r, n=n)
    return a, dict(rm=float(o["rm"]), S=float(o["S"]), conv=bool(o["converged"]), iters=int(o["iters"]),
                   Smin=float(o["S_last_min"]), Smax=float(o["S_last_max"]), res=float(o["res"]),
                   q=float(np.sqrt(o["K"].max()) / (1 - r)))


def kmax_data():
    # stdlib csv (pandas is not a pinned dependency: requirements-turbmom.txt; nightly FAIL, nightly_drift.md)
    with open(M.ROOT / "data/mixing_layer_rogers_moser1994/fig14_normal_stresses.csv") as f:
        d = list(csv.DictReader(l for l in f if not l.startswith("#")))
    out = {}
    for case in ("TBL", "BM"):
        x = np.linspace(-5, 5, 2001)
        k = 0.5 * sum(np.interp(x, *np.array(sorted((float(r["xi"]), float(r["value"])) for r in d
                                                     if r["case"] == case and r["component"] == c)).T)
                      for c in ("u2", "v2", "w2"))
        out[case] = float(np.sqrt(k.max()))
    return out


if __name__ == "__main__":
    log = M.Log(__file__)
    with Pool(4) as pool:
        R = dict(pool.map(job, [(r, n) for r in RS for n in NS]))
    kd = kmax_data()
    qlo, qhi = min(kd.values()), max(kd.values())
    log(f"RESULT 97, mixing layer: K2 (C {M.C1:.5f}, C_D {M.CD1}), L = T/sqrt2 (solver: C x sqrt2, C_D / sqrt2), sigma_k 1")
    log(f"targets: r_m 0.014-0.022 (data/mixing_layer_rogers_moser1994); sqrt(k)max/dU from fig. 14, k = (u2+v2+w2)/2: "
        f"TBL DNS {kd['TBL']:.3f}, Bell & Mehta {kd['BM']:.3f} -> band {qlo:.3f}-{qhi:.3f}")
    log("r   | r_m n2401  n4801  Richardson | change 2401->4801 | conv (iters) | last S min/max n4801 | residual | sqrt(k)max/dU n2401 n4801 Richardson")
    out = {}
    for r in RS:
        a, b = R[(r, NS[0])], R[(r, NS[1])]
        rm = 2 * b["rm"] - a["rm"]; q = 2 * b["q"] - a["q"]
        ch = 100 * (b["rm"] / a["rm"] - 1)
        ok = abs(ch) <= 2 and a["conv"] and b["conv"]
        out[str(r)] = dict(rm=rm, q=q, ok=ok)
        log(f"{r} | {a['rm']:.5f} {b['rm']:.5f} {rm:.5f} | {ch:+.2f}% | {a['conv']}/{b['conv']} ({a['iters']}/{b['iters']}) | "
            f"{b['Smin']:.5f}/{b['Smax']:.5f} | {b['res']:.1e} | {a['q']:.4f} {b['q']:.4f} {q:.4f}")
    log("")
    for r in RS:
        o = out[str(r)]
        log(f"  3 mixing layer r {r}: r_m {o['rm']:.4f} ({'inside' if 0.014 <= o['rm'] <= 0.022 else 'OUTSIDE'} 0.014-0.022); "
            f"sqrt(k)max/dU {o['q']:.3f} ({'inside' if qlo <= o['q'] <= qhi else 'OUTSIDE'} {qlo:.3f}-{qhi:.3f}); grids ok {o['ok']}")
    M.save_json(__file__, out)
    log.save()
