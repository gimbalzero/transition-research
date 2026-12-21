"""Result 118 §3.3: APG boundary layer, Rkein & Laval 2023 DNS, principle-c1 / k-w 2006 / S-A, frozen at R118
Amendment 1 (959aded6).  D70's construction M(D, x0) (validation/turbmom_d70_t2p.py: build, rkein; imported) from
the profile at X = 54.0 to X = 697.875 with the data set's U_e(x); the marches are D70's run() calls, keeping the
whole C_f(x) history.  Levels: (n 320, dx factor 1) and (n 640, dx factor 1/2).  C_f target 2 (u_tau/U_e)^2 from
evolution.csv at the 11 profile stations with X > 54; band +-3%.
    python validation/turbmom_r118_apg.py > validation/turbmom_r118_apg.log
"""
import sys
from multiprocessing import Pool

import numpy as np

from turbmom_r118_common import COLS, NAME, two_level, save
import turbmom_d70_t2p as D  # noqa: E402
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402

X0, XEND = 54.0, 697.875
LEVELS = ((320, 1.0), (640, 0.5))


def stations():
    cs = np.genfromtxt(D.RK / "cases.csv", delimiter=",", names=True, dtype=None, encoding="utf-8-sig")
    return [(float(x), float(r)) for x, r in zip(cs["X"], cs["Re_theta"]) if x > X0 + 1e-9]


def job(args):
    col, n, m = args
    case = D.rkein(X0, XEND, n)
    ya, ua, sa_, la, nut0 = case["grid"]; nu = case["nu"]; L = (case["xend"] - case["x0"]) / nu; ue = case["ue"]
    try:
        if col == "c1":
            kw = dict(SC._sig_kw(D.MP), **SC._inflow_kw(D.MP, sa_, la))
            h, _ = SG.march(ya, ua, L, "wall", ue, dx_frac=D.DXP * m, **kw)
        elif col == "kw":
            h, _ = SG.march(ya, ua, L, "wall", ue, dx_frac=D.DXP * m, closure="komega")
        else:
            r = bl.march(ua, nut0, ya, None, closure="sa", ue=ue, x_end=L, dx_frac=D.DXS * m, nu_inf=3.0)
            return dict(x=[case["x0"] + float(v) * nu for v in r["x"]], cf=[float(v) for v in r["cf"]])
        return dict(x=[case["x0"] + float(q["x"]) * nu for q in h], cf=[float(2 * q["tw"] / q["ue"] ** 2) for q in h])
    except Exception as e:                                 # noqa: BLE001  (reported, counts as failure)
        print(f"solver error {col} n {n}: {e!r}", file=sys.stderr)
        return dict(x=[], cf=[])


def at(hist, X):
    """C_f at X and the march convergence test (R118 §4): history covers X, every C_f up to X finite and positive."""
    x, cf = np.asarray(hist["x"]), np.asarray(hist["cf"])
    if x.size < 2 or x.max() < X - 1e-9:
        return None, False
    k = x <= X + 1e-9
    ok = bool(np.all(np.isfinite(cf[k])) and np.all(cf[k] > 0))
    return float(np.interp(X, x, cf)), ok


def main():
    jobs = [(c, n, m) for c in COLS for n, m in LEVELS]
    with Pool(3) as p:
        H = dict(zip(jobs, p.map(job, jobs)))
    case = D.rkein(X0, XEND, 320)
    print("R118 §3.3 APG, Rkein & Laval 2023 DNS: march from X = 54.0 (Re_theta 3003) with the data set's U_e(x).")
    print("err = C_f,model/C_f,target - 1 (%), band +-3%. All rows headline never-seen for all three columns.")
    print("X = 54 was chosen with D70/D72/D73 outcomes in view (disclosed). For marches the two-level check is the only numerical check.")
    rows = []
    for c in COLS:
        print(f"\n{NAME[c]}\n      X   Re_theta  Cf target | err base  err fine | lvl diff | conv | verdict")
        for X, Rt in stations():
            t = case["cft"](X)
            (qb, cb), (qf, cf) = at(H[(c, *LEVELS[0])], X), at(H[(c, *LEVELS[1])], X)
            v = two_level(qb, qf, cb, cf, t * 0.97, t * 1.03)
            eb = 100 * (qb / t - 1) if qb else float("nan"); ef = 100 * (qf / t - 1) if qf else float("nan")
            print(f" {X:8.3f} {Rt:8.1f} {t:.7f} | {eb:+8.2f} {ef:+9.2f} | "
                  f"{100 * (v['agree'] if v['agree'] is not None else np.nan):7.3f}% | {'Y' if cb and cf else 'N'}    | {v['status']}")
            rows.append(dict(set="rkein", col=c, station=f"X {X:g}", cls="Hd", err=ef, status=v["status"], ok=v["ok"],
                             calib="ns"))
    save("turbmom_r118_apg", rows)


if __name__ == "__main__":
    main()
