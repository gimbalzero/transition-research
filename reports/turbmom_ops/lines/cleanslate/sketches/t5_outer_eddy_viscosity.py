"""cleanslate T5 (rows A16 with declared non-local inputs u_tau and h, A23), frozen in amendment 3. Screen-grade.

Plane channels Re_tau 550, 950, 2000 (Hoyas & Jimenez) and 1000, 5200 (Lee & Moser). G = nu_t/(u_tau h)
= N/Re_tau with N = -u'v'+ / (dU+/dy+), and dU+/dy+ taken from the exact momentum balance (row A13):
dU+/dy+ = (1 - y/h) - (-u'v'+). Points y/h in {0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8}. Spread D = (max-min)/mean.
Pass D <= 0.10 at every point; fail D >= 0.30 at any point. Resolution: every other source point, > 2% change of
any case's G -> inconclusive.
"""
import numpy as np
import cs_data as cd

YD = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]


def hj(re):
    a = cd._num(cd.os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}.prof"), 17)
    uv = a[:, 10]
    if np.median(uv[(a[:, 0] > 0.1) & (a[:, 0] < 0.9)]) < 0:
        uv = -uv
    return dict(yd=a[:, 0], yp=a[:, 1], uv=uv)


def G(d, yd):
    Re = d["yp"][-1] / d["yd"][-1]
    uv = np.interp(yd, d["yd"], d["uv"])
    S = (1 - yd) - uv
    return uv / S / Re, Re


def main():
    cases = {"hj550": hj(550), "hj950": hj(950), "lm1000": cd.lm_channel(1000), "hj2000": hj(2000),
             "lm5200": cd.lm_channel(5200)}
    print(cd.header())
    print("# T5: nu_t/(u_tau h) a function of y/h alone across Re_tau 550-5200? (A16 non-local inputs, A23)")
    worst, unres, okpass, fail = 0, [], True, False
    for yd in YD:
        g, gt = {}, {}
        for n, c in cases.items():
            g[n], Re = G(c, yd)
            gt[n], _ = G(cd.thin(c), yd)
            if abs(gt[n] - g[n]) / abs(g[n]) > 0.02:
                unres.append(f"{n}@{yd}")
        a = np.array(list(g.values()))
        D = (a.max() - a.min()) / a.mean()
        okpass &= D <= 0.10
        fail |= D >= 0.30
        worst = max(worst, D)
        print(f"y/h={yd:.1f} D={D:.4f}  " + "  ".join(f"{n}={v:.5f}" for n, v in g.items()))
    # information: LM direct derivative vs momentum-balance derivative
    for n in ("lm1000", "lm5200"):
        c = cases[n]
        Sd = np.interp(0.5, c["yd"], c["S"])
        Sm = (1 - 0.5) - np.interp(0.5, c["yd"], c["uv"])
        print(f"info {n}: dU+/dy+ at y/h=0.5 from file {Sd:.6g}, from momentum balance {Sm:.6g}")
    if unres:
        v = "INCONCLUSIVE (unresolved: " + ", ".join(unres) + ")"
    else:
        v = "PASS" if okpass else ("FAIL" if fail else "PARTIAL")
    print(f"VERDICT T5 (screen-grade): {v}  (max D = {worst:.4f})")


if __name__ == "__main__":
    main()
