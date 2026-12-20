"""Result 119 (R118 §3.5 row): self-similar round wake, textbook baseline column, frozen at R119 8df5bbc: the scorer's
sim job for closure 'principle' (iters 1500) with spec TB; n 1001 and 2001; sim_stop not used.  Band 0.27-0.68.
    python validation/turbmom_r119_wake.py > validation/turbmom_r119_wake.log
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r119_common import TB, NAME, two_level, save
import turbmom_r118_wake as W  # noqa: E402
from turbmom import sigma as SG, scorecard as SC  # noqa: E402


def job(n):
    try:
        return SC._sim_out(SG.similarity("round_wake", n=n, **dict(SC._sig_kw(TB), iters=1500)))
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {n}: {e!r}", file=sys.stderr)
        return dict(S=None, conv=False)


def main():
    with Pool(2) as p:
        b, f = p.map(job, (1001, 2001))
    print(f"R119 (R118 §3.5 row) round wake, S band {W.LO}-{W.HI}, textbook baseline (lam_axi branch, never run on a wake before R119).")
    print(f"Spec {TB}.")
    print("column        S n1001     S n2001  | conv | lvl diff | last-iterate min/max (if not converged) | verdict")
    v = two_level(b["S"], f["S"], b["conv"], f["conv"], W.LO, W.HI)
    mm = " ".join(f"[{q.get('S_min', np.nan):.4g}, {q.get('S_max', np.nan):.4g}]" for q in (b, f) if not q["conv"])
    sb = np.nan if b["S"] is None else b["S"]; sf = np.nan if f["S"] is None else f["S"]
    print(f"{NAME:12s} {sb:10.4f} {sf:11.4f}  | {'Y' if b['conv'] and f['conv'] else 'N'}    | "
          f"{100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f}% | {mm or '-'} | {v['status']}")
    save("turbmom_r119_wake", [dict(set="round_wake", col="tb", station="S", cls="Hd", err=float(sf), status=v["status"],
                                    ok=v["ok"], calib="ns", lo=W.LO, hi=W.HI)])


if __name__ == "__main__":
    main()
