"""Result 119 (R118 §3.3 rows): APG boundary layer, Rkein & Laval 2023 DNS, textbook baseline column, frozen at R119
8df5bbc.  D70's construction from X = 54.0 (validation/turbmom_r118_apg.py and turbmom_d70_t2p.py, imported); c1's
march with spec TB.  Levels (n 320, dx factor 1) and (n 640, 1/2); band +-3%.
    python validation/turbmom_r119_apg.py > validation/turbmom_r119_apg.log
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r119_common import TB, NAME, two_level, save
import turbmom_r118_apg as A  # noqa: E402
from turbmom import sigma as SG, scorecard as SC  # noqa: E402

D = A.D


def job(args):
    n, m = args
    case = D.rkein(A.X0, A.XEND, n)
    ya, ua, sa_, la, nut0 = case["grid"]; nu = case["nu"]; L = (case["xend"] - case["x0"]) / nu; ue = case["ue"]
    try:
        kw = dict(SC._sig_kw(TB), **SC._inflow_kw(TB, sa_, la))
        h, _ = SG.march(ya, ua, L, "wall", ue, dx_frac=D.DXP * m, **kw)
        return dict(x=[case["x0"] + float(q["x"]) * nu for q in h], cf=[float(2 * q["tw"] / q["ue"] ** 2) for q in h])
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error n {n}: {e!r}", file=sys.stderr)
        return dict(x=[], cf=[])


def main():
    with Pool(2) as p:
        H = dict(zip(A.LEVELS, p.map(job, A.LEVELS)))
    case = D.rkein(A.X0, A.XEND, 320)
    print("R119 (R118 §3.3 rows) APG, Rkein & Laval 2023 DNS: march from X = 54.0 with the data set's U_e(x); textbook baseline.")
    print(f"err = C_f,model/C_f,target - 1 (%), band +-3%. All rows headline. Spec {TB}. Two-level check is the only numerical check.")
    rows = []
    print(f"\n{NAME}\n      X   Re_theta  Cf target | err base  err fine | lvl diff | conv | verdict")
    for X, Rt in A.stations():
        t = case["cft"](X)
        (qb, cb), (qf, cf) = A.at(H[A.LEVELS[0]], X), A.at(H[A.LEVELS[1]], X)
        v = two_level(qb, qf, cb, cf, t * 0.97, t * 1.03)
        eb = 100 * (qb / t - 1) if qb else float("nan"); ef = 100 * (qf / t - 1) if qf else float("nan")
        print(f" {X:8.3f} {Rt:8.1f} {t:.7f} | {eb:+8.2f} {ef:+9.2f} | "
              f"{100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f}% | {'Y' if cb and cf else 'N'}    | {v['status']}")
        rows.append(dict(set="rkein", col="tb", station=f"X {X:g}", cls="Hd", err=ef, status=v["status"], ok=v["ok"],
                         band=0.03, calib="ns"))
    save("turbmom_r119_apg", rows)


if __name__ == "__main__":
    main()
