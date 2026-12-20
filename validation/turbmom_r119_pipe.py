"""Result 119 (R118 §3.2 rows): Superpipe (McKeon et al. 2004) friction factor, textbook baseline column, frozen at
R119 8df5bbc.  Surveys, classes and band from validation/turbmom_r118_pipe.py (imported); c1's parallel call with TB.
    python validation/turbmom_r119_pipe.py > validation/turbmom_r119_pipe.log
"""
import sys
from multiprocessing import Pool

import numpy as np  # noqa: F401

from turbmom_r119_common import TB, NAME, two_level, save
import turbmom_r118_pipe as P  # noqa: E402
from turbmom import rans1d, sigma as SG, scorecard as SC  # noqa: E402
from turbmom.data import bulk_velocity  # noqa: E402

CAP = 200000                                             # SG.parallel default iteration cap


def solve(args):
    Rt, n = args
    yp = rans1d.grid(Rt, n=n)
    try:
        s = SG.parallel(yp, 1 - yp / Rt, 1.0, "symmetry", Rt - yp, **SC._sig_kw(TB))
        Ub, it = bulk_velocity("pipe", yp, s["U"], Rt), s["iters"]
        return dict(lam=float(8.0 / Ub ** 2), iters=int(it), conv=bool(it < CAP))
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {Rt}: {e!r}", file=sys.stderr)
        return dict(lam=None, iters=None, conv=False)


def main():
    S = P.surveys()
    jobs = [(Rt, n) for (_, Rt, _) in S for n in (600, 1200)]
    with Pool(2) as p:
        R = dict(zip(jobs, p.map(solve, jobs)))
    print("R119 (R118 §3.2 rows) Superpipe (McKeon et al. 2004): lambda, band +-2%, textbook baseline.")
    print(f"err = lambda_model/lambda - 1 (%). Int = Re_tau <= 12296; rows 22, 23, 26 README-flagged possibly rough. Spec {TB}.")
    rows = []
    print(f"\n{NAME}\n survey  Re_tau     lambda    | err n600  err n1200 | lvl diff | iters n600/n1200 | conv | class | verdict")
    for s, Rt, lam in S:
        b, f = R[(Rt, 600)], R[(Rt, 1200)]
        v = two_level(b["lam"], f["lam"], b["conv"], f["conv"], lam * (1 - P.BAND), lam * (1 + P.BAND))
        cls = "Int" if s in P.INT else "Hd"
        eb = 100 * (b["lam"] / lam - 1) if b["lam"] else float("nan")
        ef = 100 * (f["lam"] / lam - 1) if f["lam"] else float("nan")
        flag = " rough?" if s in (22, 23, 26) else ""
        print(f" {s:4d} {Rt:9.0f} {lam:10.7f} | {eb:+8.2f} {ef:+9.2f} | {100 * (v['agree'] or float('nan')):7.3f}% | "
              f"{b['iters']}/{f['iters']} | {'Y' if b['conv'] and f['conv'] else 'N'}    | {cls:3s}   | {v['status']}{flag}")
        rows.append(dict(set="superpipe", col="tb", station=f"survey {s}", cls=cls, err=ef, status=v["status"],
                         ok=v["ok"], band=P.BAND, calib="ns"))
    save("turbmom_r119_pipe", rows)


if __name__ == "__main__":
    main()
