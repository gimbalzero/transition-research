"""Result 118 §3.2: Superpipe (McKeon et al. 2004) friction factor, principle-c1 / k-w 2006 / S-A, frozen at R118
Amendment 1 (959aded6).  lambda_model = 8/Ub+^2 at the survey's Re_tau; levels rans1d.grid n 600 and 1200.
    python validation/turbmom_r118_pipe.py > validation/turbmom_r118_pipe.log
"""
import csv
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r118_common import ROOT, MP, COLS, NAME, two_level, save
from turbmom import rans1d, komega, sa, sigma as SG, scorecard as SC  # noqa: E402
from turbmom.data import bulk_velocity  # noqa: E402

BAND = 0.02
INT = {4, 6, 8, 9, 10, 11}                               # Re_tau <= 12296: interpolation rows (R5)
CAPS = dict(c1=200000, kw=40000, sa=400000)


def surveys():
    seen, out = set(), []
    for r in csv.DictReader(open(ROOT / "data" / "superpipe_mckeon2004" / "friction.csv")):
        s = int(r["survey"])
        if s not in seen:
            seen.add(s); out.append((s, float(r["Re_tau"]), float(r["lambda"])))
    return out


def solve(args):
    col, Rt, n = args
    yp = rans1d.grid(Rt, n=n)
    try:
        if col == "c1":
            eta = yp / Rt
            s = SG.parallel(yp, 1 - eta, 1.0, "symmetry", Rt - yp, **SC._sig_kw(MP))
            Ub, it = bulk_velocity("pipe", yp, s["U"], Rt), s["iters"]
        elif col == "kw":
            s = komega.solve("pipe", Rt, model="2006", yp=yp); Ub, it = s["Ub"], s["iters"]
        else:
            s = sa.solve("pipe", Rt, yp=yp, iters=400000); Ub, it = s["Ub"], s["iters"]
        return dict(lam=float(8.0 / Ub ** 2), iters=int(it), conv=bool(it < CAPS[col]))
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {col} {Rt}: {e!r}", file=sys.stderr)
        return dict(lam=None, iters=None, conv=False)


def main():
    S = surveys()
    jobs = [(c, Rt, n) for c in COLS for (_, Rt, _) in S for n in (600, 1200)]
    with Pool(4) as p:
        R = dict(zip(jobs, p.map(solve, jobs)))
    print("R118 §3.2 Superpipe (McKeon et al. 2004): lambda, band +-2% (README). err = lambda_model/lambda - 1 (%).")
    print("Row classes: Int = interpolation (Re_tau <= 12296, R5); Hd = headline; rows 22, 23, 26 README-flagged possibly rough.")
    print("k-w 2006 rows are calibration-unverified (2004 < 2006); c1 and S-A never-seen.")
    rows = []
    for c in COLS:
        print(f"\n{NAME[c]}\n survey  Re_tau     lambda    | err n600  err n1200 | lvl diff | conv | class | verdict")
        for s, Rt, lam in S:
            b, f = R[(c, Rt, 600)], R[(c, Rt, 1200)]
            v = two_level(b["lam"], f["lam"], b["conv"], f["conv"], lam * (1 - BAND), lam * (1 + BAND))
            cls = "Int" if s in INT else "Hd"
            eb = 100 * (b["lam"] / lam - 1) if b["lam"] else float("nan")
            ef = 100 * (f["lam"] / lam - 1) if f["lam"] else float("nan")
            flag = " rough?" if s in (22, 23, 26) else ""
            print(f" {s:4d} {Rt:9.0f} {lam:10.7f} | {eb:+8.2f} {ef:+9.2f} | {100 * (v['agree'] or float('nan')):7.3f}% | "
                  f"{'Y' if b['conv'] and f['conv'] else 'N'}    | {cls:3s}   | {v['status']}{flag}")
            rows.append(dict(set="superpipe", col=c, station=f"survey {s}", cls=cls, err=ef, status=v["status"],
                             ok=v["ok"], calib=("cal-u" if c == "kw" else "ns")))
    save("turbmom_r118_pipe", rows)


if __name__ == "__main__":
    main()
