"""Result 118 §3.4: Couette-Poiseuille with one frictionless wall, principle-c1 and k-w 2006 (S-A: no two-wall path),
frozen at R118 Amendment 1 (959aded6).  Gap y in [0, 2], y = 1 - cos(pi s); stressed wall at y = 0, tau = 1 - y/2,
nu = 1/Re_tau; Delta U+ = U(2).  Cheng et al. 2023: Re = |(Re_c, Re_M)|, Re_c = Re_tau dU+/2,
Re_M = -Re_c + (Re_tau/2) int_0^2 U dy; scored Re_tau,t.  CPQS (Coleman et al. 2017): Re_tau dU+/2 = Re; scored
Re_tau against Re (2 P0)^1/2 with R32's zero-stress P0.  Levels N 1201 and 2401.
    python validation/turbmom_r118_cp.py > validation/turbmom_r118_cp.log
"""
import sys
from multiprocessing import Pool

import numpy as np
from scipy.optimize import brentq

from turbmom_r118_common import MP, NAME, two_level, save
from turbmom import sigma as SG, scorecard as SC  # noqa: E402

CHENG = [(4000, 304.0, 36.0, 0.03, "DNS"), (6000, 433.0, 36.7, 0.03, "DNS"),
         (10000, 685.0, 37.0, 0.05, "WRLES"), (20000, 1256.0, 37.7, 0.05, "WRLES")]
# R32's zero-APG-stress P0 (validation/turbmom_couette_poiseuille.py, dict dns)
P0 = {3000: 0.0044,
      6000: float(np.mean([0.0037836, 0.0038240 + (0.0039440 - 0.0038240) * 3.4e-3 / (3.4e-3 + 1.5e-3)])),
      12000: 0.0034514 + (0.0034514 - 0.0032894) * 1.6e-3 / (6.5e-3 - 1.6e-3)}
CAP = dict(c1=200000, kw=40000)


def flow(col, Rt, N):
    s = np.linspace(0, 1, N); y = 1 - np.cos(np.pi * s); tau = 1 - y / 2
    if col == "c1":
        r = SG.parallel(y, tau, 1.0 / Rt, "wall", None, **SC._sig_kw(MP))
    else:
        r = SG.parallel_komega(y, tau, 1.0 / Rt, "wall", iters=40000, tol=1e-9)
    dU = float(r["U"][-1]); Rc = Rt * dU / 2
    RM = -Rc + Rt / 2 * float(np.trapezoid(r["U"], y))
    return dU, Rc, RM, int(r["iters"])


def job(args):
    kind, col, Re, N = args
    try:
        if kind == "cheng":
            f = lambda R: np.hypot(*flow(col, R, N)[1:3]) - Re
        else:
            f = lambda R: flow(col, R, N)[1] - Re
        Rt, bq = brentq(f, 0.01 * Re, 0.2 * Re, xtol=1e-9 * Re, maxiter=100, full_output=True)
        dU, Rc, RM, it = flow(col, Rt, N)
        return dict(Rt=float(Rt), dU=dU, theta=float(np.degrees(np.arctan2(abs(RM), Rc))), P=float(2 / dU ** 2),
                    conv=bool(bq.converged and it < CAP[col]), iters=it)
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {kind} {col} {Re} {N}: {e!r}", file=sys.stderr)
        return dict(Rt=None, conv=False)


def main():
    jobs = [("cheng", c, Re, N) for c in ("c1", "kw") for Re, *_ in CHENG for N in (1201, 2401)]
    jobs += [("cpqs", c, Re, N) for c in ("c1", "kw") for Re in P0 for N in (1201, 2401)]
    with Pool(4) as p:
        R = dict(zip(jobs, p.map(job, jobs)))
    rows = []
    print("R118 §3.4 Couette-Poiseuille with one frictionless wall. err = Re_tau,model/Re_tau,target - 1 (%).")
    print("Cheng et al. 2023 (Re_tau,t; theta_c logged, not scored); band +-3% DNS, +-5% WRLES. c1 and k-w: never-seen.")
    for c in ("c1", "kw"):
        print(f"\n{NAME[c]}  Cheng\n   Re   ref  target | Re_tau N1201  N2401 | err N2401 | lvl diff | theta ref model | conv | verdict")
        for Re, Rtt, th, band, how in CHENG:
            b, f = R[("cheng", c, Re, 1201)], R[("cheng", c, Re, 2401)]
            v = two_level(b["Rt"], f["Rt"], b["conv"], f["conv"], Rtt * (1 - band), Rtt * (1 + band))
            e = 100 * (f["Rt"] / Rtt - 1) if f["Rt"] else float("nan")
            print(f" {Re:6d} {how:5s} {Rtt:6.0f} | {b.get('Rt') or float('nan'):10.2f} {f.get('Rt') or float('nan'):8.2f} | "
                  f"{e:+8.2f}  | {100 * (v['agree'] or float('nan')):7.3f}% | {th:5.1f} {f.get('theta', float('nan')):6.2f} | "
                  f"{'Y' if b['conv'] and f['conv'] else 'N'}    | {v['status']}")
            rows.append(dict(set="cheng", col=c, station=f"Re {Re}", cls="Hd", err=e, status=v["status"], ok=v["ok"],
                             calib="ns"))
    print("\nCPQS (Coleman et al. 2017): target Re_tau = Re (2 P0)^1/2, P0 at zero APG-wall stress (R32's convention); band +-3%.")
    print("c1: calibration (clause b, R32 87fd8e2); k-w: never-seen. Quantity and band declared with R32's numbers in view (gate limit 1).")
    for c in ("c1", "kw"):
        print(f"\n{NAME[c]}  CPQS\n   Re   P0        target | Re_tau N1201  N2401 | err N2401 | lvl diff | P model | conv | verdict")
        for Re, P in P0.items():
            Rtt = Re * np.sqrt(2 * P)
            b, f = R[("cpqs", c, Re, 1201)], R[("cpqs", c, Re, 2401)]
            v = two_level(b["Rt"], f["Rt"], b["conv"], f["conv"], Rtt * 0.97, Rtt * 1.03)
            e = 100 * (f["Rt"] / Rtt - 1) if f["Rt"] else float("nan")
            print(f" {Re:6d} {P:.7f} {Rtt:7.1f} | {b.get('Rt') or float('nan'):10.2f} {f.get('Rt') or float('nan'):8.2f} | "
                  f"{e:+8.2f}  | {100 * (v['agree'] or float('nan')):7.3f}% | {f.get('P', float('nan')):.6f} | "
                  f"{'Y' if b['conv'] and f['conv'] else 'N'}    | {v['status']}")
            rows.append(dict(set="cpqs", col=c, station=f"Re {Re}", cls=("Cal" if c == "c1" else "Hd"), err=e,
                             status=v["status"], ok=v["ok"], calib=("cal" if c == "c1" else "ns")))
    save("turbmom_r118_cp", rows)


if __name__ == "__main__":
    main()
