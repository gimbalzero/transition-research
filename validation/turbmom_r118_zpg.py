"""Result 118 §3.1: ZPG boundary layer beyond the bar (Sillero 2013 DNS, Eitel-Amor 2014 LES, HRTF Vallikivi 2015,
Nagib 2007 oil-film relation), principle-c1 / k-w 2006 / S-A, frozen at R118 Amendment 1 (959aded6).
One march per column and level from the scorer's _zpg_inflow() (Schlatter-Orlu Re_theta 677), the scorer's zpghi
recipe with END = 2.5e5 and YMAX = 7.5e6; k-w receives closure="komega" only.  Levels (N 640, DX 0.01) and
(N 1280, DX 0.005).  C_f at a station: np.interp of the march history in Re_theta.
    python validation/turbmom_r118_zpg.py > validation/turbmom_r118_zpg.log
"""
import csv
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r118_common import ROOT, MP, COLS, NAME, two_level, save
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402

END, YMAX = 2.5e5, 7.5e6
LEVELS = ((640, 0.01), (1280, 0.005))
ZPG_HI = 4061 * 1.02                                          # bar ZPG family top (+2%): interpolation rows below


def targets():
    T = []
    d = ROOT / "data"
    for r in csv.DictReader(open(d / "bl_zpg_sillero2013" / "cases.csv")):
        nom = int(float(r["Re_theta_nominal"]))
        P = np.genfromtxt(d / "bl_zpg_sillero2013" / f"profile_ReTheta_{nom}.csv", delimiter=",", names=True)
        cf = 2.0 / float(np.max(P["U_plus"])) ** 2
        cf2 = 2.0 * float(r["u_tau_code"]) ** 2
        T.append(dict(set="sillero", st=f"{nom}", Rt=float(r["Re_theta"]), cf=cf, band=0.03, chk=cf2))
    for r in csv.DictReader(open(d / "bl_zpg_les_eitelamor2014" / "cases.csv")):
        T.append(dict(set="eitelamor", st=f"{float(r['Re_theta']):.1f}", Rt=float(r["Re_theta"]), cf=float(r["c_f"]),
                      band=0.05))
    for r in csv.DictReader(open(d / "bl_hrtf_vallikivi2015" / "properties.csv")):
        T.append(dict(set="hrtf", st=f"{r['probe']} {float(r['Re_Theta']):.0f}", Rt=float(r["Re_Theta"]),
                      cf=float(r["Cf"]), band=0.03))
    tg = SC._bhi_targets()
    for t in SC.BHI_RT:
        T.append(dict(set="nagib", st=f"{t}", Rt=float(t), cf=tg[t][0], band=0.015))
    return T


def job(args):
    col, n, dx = args
    B, y0, u00, s00, l00, nut00 = SC._zpg_inflow()
    y = bl.make_grid(ymax=YMAX, n=n, y1=0.3)
    u0 = np.interp(y, y0, u00, right=1.0)
    try:
        if col == "sa":
            r = bl.march(u0, np.interp(y, y0, nut00, right=0.0), y, END, closure="sa", dx_frac=dx)
            return dict(Rt=[float(v) for v in r["Re_theta"]], cf=[float(v) for v in r["cf"]])
        stop = lambda r: r is not None and r["theta"] > END
        if col == "c1":
            s0, l0 = np.interp(y, y0, s00, right=0.0), np.interp(y, y0, l00, right=0.0)
            kw = dict(SC._sig_kw(MP), **SC._inflow_kw(MP, s0, l0))
        else:
            kw = dict(closure="komega")
        h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=dx, stop=stop, **kw)
        return dict(Rt=[float(q["theta"]) for q in h], cf=[float(2 * q["tw"]) for q in h])
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {col} n {n}: {e!r}", file=sys.stderr)
        return dict(Rt=[], cf=[])


def at(hist, R):
    x, cf = np.asarray(hist["Rt"]), np.asarray(hist["cf"])
    if x.size < 2 or x.max() < R:
        return None, False
    k = x <= R
    return float(np.interp(R, x, cf)), bool(np.all(np.isfinite(cf[k])) and np.all(cf[k] > 0))


def main():
    jobs = [(c, n, dx) for n, dx in LEVELS for c in COLS]
    with Pool(3) as p:
        H = dict(zip(jobs, p.map(job, jobs)))
    T = targets()
    print("R118 §3.1 ZPG boundary layer beyond the bar. err = C_f,model/C_f,target - 1 (%). One march per column and level")
    print(f"from Schlatter-Orlu Re_theta 677; END {END:g}, YMAX {YMAX:g}. For marches the two-level check is the only numerical check.")
    print("Bands: Sillero +-3% (DNS), Eitel-Amor +-5% (LES), HRTF +-3% (README; u_tau probably log-law fitted), Nagib +-1.5%.")
    print("Classes: Int = Re_theta <= 4142 (bar ZPG range +2%); Hd otherwise. k-w on Nagib: calibration-unverified.")
    for c in COLS:
        for n, dx in LEVELS:
            q = H[(c, n, dx)]
            print(f"  march {NAME[c]:12s} N {n:4d} DX {dx:.3f}: Re_theta reached {max(q['Rt']) if q['Rt'] else float('nan'):.0f}")
    print("\nSillero target check: C_f = 2/U+max^2 vs 2 u_tau,code^2 (flag if > 0.6%):")
    for t in T:
        if t["set"] == "sillero":
            d = 100 * (t["chk"] / t["cf"] - 1)
            print(f"  Re_theta {t['st']}: {t['cf']:.7f} vs {t['chk']:.7f}  {d:+.2f}%{'  FLAG' if abs(d) > 0.6 else ''}")
    rows = []
    for c in COLS:
        print(f"\n{NAME[c]}\n set        station          Re_theta  Cf target | err base  err fine | lvl diff | conv | class | verdict")
        for t in T:
            (qb, cb), (qf, cf) = at(H[(c, *LEVELS[0])], t["Rt"]), at(H[(c, *LEVELS[1])], t["Rt"])
            v = two_level(qb, qf, cb, cf, t["cf"] * (1 - t["band"]), t["cf"] * (1 + t["band"]))
            eb = 100 * (qb / t["cf"] - 1) if qb else float("nan"); ef = 100 * (qf / t["cf"] - 1) if qf else float("nan")
            cls = "Int" if t["Rt"] <= ZPG_HI else "Hd"
            cal = "cal-u" if (c == "kw" and t["set"] == "nagib") else "ns"
            print(f" {t['set']:10s} {t['st']:15s} {t['Rt']:9.1f} {t['cf']:.7f} | {eb:+8.2f} {ef:+9.2f} | "
                  f"{100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f}% | {'Y' if cb and cf else 'N'}    | "
                  f"{cls:3s}   | {v['status']}")
            rows.append(dict(set=t["set"], col=c, station=t["st"], cls=cls, err=ef, status=v["status"], ok=v["ok"],
                             calib=cal))
    save("turbmom_r118_zpg", rows)


if __name__ == "__main__":
    main()
