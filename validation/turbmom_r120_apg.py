"""Result 120: Rkein APG rows re-scored with U_e smoothed (input version rkein-ue-s4: sigma 4 X-units + cubic spline,
frozen c035800c); sigma 8 (rkein-ue-s8) as sensitivity only.  Frozen reservation reports/turbmom_results/R120.md
(Amendment 1).  Levels L1 (320,1), L2 (640,1/2), L3 (1280,1/4); row rule: L2 vs L3 within 2%, fine = L3, band +-3%,
target = raw evolution.csv C_f (R118 3.3).  Marches as turbmom_rkein_conv.job.
    python validation/turbmom_r120_apg.py > validation/turbmom_r120_apg.log
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r118_common import COLS, NAME, two_level, save
import turbmom_d70_t2p as D  # noqa: E402
import turbmom_r118_apg as A  # noqa: E402
import turbmom_rkein_conv as K  # noqa: E402

LEV = ((320, 1.0), (640, 0.5), (1280, 0.25))
GRID = K.GRID


def job(args):
    col, n, m, sg = args
    try:
        x, cf = K.job(col, n, m, sigma=sg)
        return dict(x=[float(v) for v in x], cf=[float(v) for v in cf])
    except Exception as e:                                 # noqa: BLE001
        print(f"solver error {col} n {n}: {e!r}", file=sys.stderr)
        return dict(x=[], cf=[])


def main():
    jobs = [(c, n, m, sg) for sg in (4.0, 8.0) for c in COLS for n, m in LEV if sg == 4.0 or n > 320]
    with Pool(3) as p:
        H = dict(zip(jobs, p.map(job, jobs, chunksize=1)))
    case = D.rkein(A.X0, A.XEND, 320, ue_sigma=4.0)
    ev = np.genfromtxt(D.RK / "evolution.csv", delimiter=",", names=True)
    from scipy.ndimage import gaussian_filter1d
    from scipy.interpolate import CubicSpline
    sm = {sg: CubicSpline(ev["X"], gaussian_filter1d(ev["Ue"], sg, mode="nearest")) for sg in (4.0, 8.0)}
    print("R120: Rkein APG, U_e input rkein-ue-s4 (headline) and rkein-ue-s8 (sensitivity only). Target: raw evolution.csv C_f,")
    print("band +-3% (convention; README states no uncertainty). err = C_f,model/C_f,target - 1 (%). Rule: L2 vs L3 within 2%, L3 in band.")
    print("SEEN rows (R118): a re-score, not a never-seen test. mismatch = 2(U_e,raw/U_e,smoothed - 1) (%): model C_f uses smoothed U_e, target raw.")
    st = A.stations()
    rows, res = [], {}
    for sg in (4.0, 8.0):
        print(f"\n=== sigma {sg:g} ({'HEADLINE' if sg == 4 else 'SENSITIVITY, not counted'}) ===")
        for c in COLS:
            print(f"\n{NAME[c]}\n      X   Re_theta  Cf target | err L2   err L3 | L2-L3 % | L1-L2 % | mism % | s4/s8 % | margin to band | verdict")
            for X, Rt in st:
                t = case["cft"](X)
                q = [A.at(H[(c, n, m, sg)], X) for n, m in LEV if (sg == 4.0 or n > 320)]
                (q2, c2), (q3, c3) = q[-2], q[-1]
                v = two_level(q2, q3, c2, c3, t * 0.97, t * 1.03)
                e3 = 100 * (q3 / t - 1) if q3 else float("nan"); e2 = 100 * (q2 / t - 1) if q2 else float("nan")
                l12 = 100 * (q[0][0] / q2 - 1) if sg == 4.0 and q[0][0] and q2 else float("nan")
                mm = 200 * (float(np.interp(X, ev["X"], ev["Ue"])) / float(sm[sg](X)) - 1)
                marg = 3.0 - abs(e3)
                c4 = A.at(H[(c, 1280, 0.25, 4.0)], X)[0]; c8 = A.at(H[(c, 1280, 0.25, 8.0)], X)[0]
                d48 = abs(100 * (c8 / c4 - 1)) if c4 and c8 else float("nan")
                nd = " ND" if v["status"] in ("PASS", "FAIL(band)") and (abs(marg) < abs(mm) or abs(marg) < d48) else ""
                print(f" {X:8.3f} {Rt:8.1f} {t:.7f} | {e2:+7.2f} {e3:+8.2f} | {100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f} | "
                      f"{l12:+7.3f} | {mm:+6.2f} | {d48:6.2f} | {marg:+7.2f} | {v['status']}{nd}")
                res[(sg, c, X)] = (v["ok"], v["status"], e3)
                if sg == 4.0:
                    rows.append(dict(set="rkein", col=c, station=f"X {X:g}", cls="SEEN", err=e3, status=v["status"], ok=v["ok"], calib="ns"))
    print("\nCounts, sigma 4 headline (passes / 11):")
    for c in COLS:
        ps = [X for X, _ in st if res[(4.0, c, X)][0]]
        print(f"  {NAME[c]:14s} {len(ps)}/11  passes at X {ps}")
    print("  R118 raw-U_e counts quoted from R118 11.1 (not re-run): 0/11, 0/11, 0/11.")
    print("\nSensitivity sigma 8 vs sigma 4 (not counted; sigma 8 is above the freeze cap delta99_min/2 = 5.9):")
    for c in COLS:
        same = sum(res[(4.0, c, X)][0] == res[(8.0, c, X)][0] for X, _ in st)
        dX = [X for X, _ in st if res[(4.0, c, X)][0] != res[(8.0, c, X)][0]]
        a, b = K.on((np.array(H[(c, 1280, 0.25, 4.0)]["x"]), np.array(H[(c, 1280, 0.25, 4.0)]["cf"])), GRID), \
            K.on((np.array(H[(c, 1280, 0.25, 8.0)]["x"]), np.array(H[(c, 1280, 0.25, 8.0)]["cf"])), GRID)
        sd = max(abs(100 * (K.on((np.array(H[(c, 1280, 0.25, 8.0)]["x"]), np.array(H[(c, 1280, 0.25, 8.0)]["cf"])), np.array([X])) /
                            K.on((np.array(H[(c, 1280, 0.25, 4.0)]["x"]), np.array(H[(c, 1280, 0.25, 4.0)]["cf"])), np.array([X])) - 1))[0] for X, _ in st)
        print(f"  {NAME[c]:14s} same verdict {same}/11; differing rows X {dX}; max |Cf(s8)/Cf(s4)-1| at stations {sd:.3f}%, "
              f"on grid X 90..690 {np.abs(100 * (b / a - 1)).max():.3f}%")
        print("    per-station sigma 8 err L3 (%): " + " ".join(f"{res[(8.0, c, X)][2]:+.2f}" for X, _ in st))
    save("turbmom_r120_apg", rows)


if __name__ == "__main__":
    main()
