"""Result 118 §3.5: self-similar round wake S = (U_inf/U_0) dr_1/2/dx, principle-c1 / k-w 2006 / S-A, frozen at
R118 Amendment 1 (959aded6): the scorer's sim job for its plane-wake row with case 'round_wake'; n 1001 and 2001;
sim_stop not used.  Band 0.27-0.68 (Johansson, George & Gourlay 2003).
    python validation/turbmom_r118_wake.py > validation/turbmom_r118_wake.log
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r118_common import MP, COLS, NAME, two_level, save
from turbmom import sigma as SG, scorecard as SC  # noqa: E402

LO, HI = 0.27, 0.68


def job(args):
    col, n = args
    if col == "c1":
        kw = dict(SC._sig_kw(MP), iters=1500)
    elif col == "kw":
        kw = dict(closure="komega", iters=3000)
    else:
        kw = dict(SC._SIM_CARRIED, closure="sa", iters=4000)
    try:
        return SC._sim_out(SG.similarity("round_wake", n=n, **kw))
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {col} {n}: {e!r}", file=sys.stderr)
        return dict(S=None, conv=False)


def main():
    jobs = [(c, n) for c in COLS for n in (1001, 2001)]
    with Pool(4) as p:
        R = dict(zip(jobs, p.map(job, jobs)))
    print("R118 §3.5 round wake, S band 0.27-0.68. c1 and S-A never-seen; k-w 2006 calibration-unverified.")
    print("Path (similarity only) chosen with R62's outcomes known (disclosed, R118 §3.5).")
    print("column        S n1001     S n2001  | conv | lvl diff | last-iterate min/max (if not converged) | verdict")
    rows = []
    for c in COLS:
        b, f = R[(c, 1001)], R[(c, 2001)]
        v = two_level(b["S"], f["S"], b["conv"], f["conv"], LO, HI)
        mm = " ".join(f"[{q.get('S_min', np.nan):.4g}, {q.get('S_max', np.nan):.4g}]" for q in (b, f) if not q["conv"])
        sb = np.nan if b["S"] is None else b["S"]; sf = np.nan if f["S"] is None else f["S"]
        print(f"{NAME[c]:12s} {sb:10.4f} {sf:11.4f}  | {'Y' if b['conv'] and f['conv'] else 'N'}    | "
              f"{100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f}% | {mm or '-'} | {v['status']}")
        rows.append(dict(set="round_wake", col=c, station="S", cls="Hd", err=float(sf), status=v["status"], ok=v["ok"],
                         calib=("cal-u" if c == "kw" else "ns")))
    save("turbmom_r118_wake", rows)


if __name__ == "__main__":
    main()
