"""Result 119 (R118 §3.4 rows): Couette-Poiseuille with one frictionless wall (Cheng et al. 2023; CPQS, Coleman et al.
2017 with R32's zero-stress P0), textbook baseline column, frozen at R119 8df5bbc.  Rows and targets from
validation/turbmom_r118_cp.py (imported); c1's two-wall call with spec TB.  Levels N 1201 and 2401.
    python validation/turbmom_r119_cp.py > validation/turbmom_r119_cp.log
"""
import sys
from multiprocessing import Pool

import numpy as np
from scipy.optimize import brentq

from turbmom_r119_common import TB, NAME, two_level, save
import turbmom_r118_cp as C  # noqa: E402
from turbmom import sigma as SG, scorecard as SC  # noqa: E402

CAP = 200000


def flow(Rt, N):
    s = np.linspace(0, 1, N); y = 1 - np.cos(np.pi * s); tau = 1 - y / 2
    r = SG.parallel(y, tau, 1.0 / Rt, "wall", None, **SC._sig_kw(TB))
    dU = float(r["U"][-1]); Rc = Rt * dU / 2
    RM = -Rc + Rt / 2 * float(np.trapezoid(r["U"], y))
    return dU, Rc, RM, int(r["iters"])


def job(args):
    kind, Re, N = args
    try:
        if kind == "cheng":
            f = lambda R: np.hypot(*flow(R, N)[1:3]) - Re
        else:
            f = lambda R: flow(R, N)[1] - Re
        Rt, bq = brentq(f, 0.01 * Re, 0.2 * Re, xtol=1e-9 * Re, maxiter=100, full_output=True)
        dU, Rc, RM, it = flow(Rt, N)
        return dict(Rt=float(Rt), dU=dU, theta=float(np.degrees(np.arctan2(abs(RM), Rc))), P=float(2 / dU ** 2),
                    conv=bool(bq.converged and it < CAP), iters=it)
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {kind} {Re} {N}: {e!r}", file=sys.stderr)
        return dict(Rt=None, conv=False)


def main():
    jobs = [("cheng", Re, N) for Re, *_ in C.CHENG for N in (1201, 2401)]
    jobs += [("cpqs", Re, N) for Re in C.P0 for N in (1201, 2401)]
    with Pool(2) as p:
        R = dict(zip(jobs, p.map(job, jobs)))
    rows = []
    print("R119 (R118 §3.4 rows) Couette-Poiseuille with one frictionless wall, textbook baseline. err = Re_tau,model/Re_tau,target - 1 (%).")
    print(f"Spec {TB}. Frictionless-wall branch of SG.parallel (stressed wall owns the gap; cap 0.09 x half-gap), never run before R119.")
    print(f"\n{NAME}  Cheng (band +-3% DNS, +-5% WRLES)\n   Re   ref  target | Re_tau N1201  N2401 | err N2401 | lvl diff | theta ref model | conv | verdict")
    for Re, Rtt, th, band, how in C.CHENG:
        b, f = R[("cheng", Re, 1201)], R[("cheng", Re, 2401)]
        v = two_level(b["Rt"], f["Rt"], b["conv"], f["conv"], Rtt * (1 - band), Rtt * (1 + band))
        e = 100 * (f["Rt"] / Rtt - 1) if f["Rt"] else float("nan")
        print(f" {Re:6d} {how:5s} {Rtt:6.0f} | {b.get('Rt') or float('nan'):10.2f} {f.get('Rt') or float('nan'):8.2f} | "
              f"{e:+8.2f}  | {100 * (v['agree'] or float('nan')):7.3f}% | {th:5.1f} {f.get('theta', float('nan')):6.2f} | "
              f"{'Y' if b['conv'] and f['conv'] else 'N'}    | {v['status']}")
        rows.append(dict(set="cheng", col="tb", station=f"Re {Re}", cls="Hd", err=e, status=v["status"], ok=v["ok"],
                         band=band, calib="ns"))
    print("\nCPQS (Coleman et al. 2017): target Re_tau = Re (2 P0)^1/2, P0 at zero APG-wall stress (R32's convention); band +-3%.")
    print(f"\n{NAME}  CPQS\n   Re   P0        target | Re_tau N1201  N2401 | err N2401 | lvl diff | P model | conv | verdict")
    for Re, P in C.P0.items():
        Rtt = Re * np.sqrt(2 * P)
        b, f = R[("cpqs", Re, 1201)], R[("cpqs", Re, 2401)]
        v = two_level(b["Rt"], f["Rt"], b["conv"], f["conv"], Rtt * 0.97, Rtt * 1.03)
        e = 100 * (f["Rt"] / Rtt - 1) if f["Rt"] else float("nan")
        print(f" {Re:6d} {P:.7f} {Rtt:7.1f} | {b.get('Rt') or float('nan'):10.2f} {f.get('Rt') or float('nan'):8.2f} | "
              f"{e:+8.2f}  | {100 * (v['agree'] or float('nan')):7.3f}% | {f.get('P', float('nan')):.6f} | "
              f"{'Y' if b['conv'] and f['conv'] else 'N'}    | {v['status']}")
        rows.append(dict(set="cpqs", col="tb", station=f"Re {Re}", cls="Hd", err=e, status=v["status"], ok=v["ok"],
                         band=0.03, calib="ns"))
    save("turbmom_r119_cp", rows)


if __name__ == "__main__":
    main()
