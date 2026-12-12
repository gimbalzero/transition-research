"""cleanslate T5b (rows A16 with declared non-local inputs u_tau and h, A23): re-freeze of the defective T5
(amendment 7). Screen-grade.

As T5, but dU+/dy+ is TABULATED: Lee & Moser mean file column 4; Hoyas & Jimenez column 7 (-Om_z+, the mean
spanwise vorticity with reversed sign, = dU+/dy+ in a parallel flow; sign normalised to positive). The
balance-derived value (1 - y/h) - (-u'v'+) and the balance residual are printed beside it, for information only.
G = nu_t/(u_tau h) = (-u'v'+)/(dU+/dy+)/Re_tau at y/h in {0.2,...,0.8}. D = (max-min)/mean over the five channels.
Pass D <= 0.10 at every point; fail D >= 0.30 at any point. Resolution: every other source point, > 2% change of
any case's G -> inconclusive.
"""
import numpy as np
import cs_data as cd

YD = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]


def hj(re):
    a = cd._num(cd.os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}.prof"), 17)
    uv, S = a[:, 10], a[:, 6]
    mid = (a[:, 0] > 0.1) & (a[:, 0] < 0.9)
    if np.median(uv[mid]) < 0:
        uv = -uv
    if np.median(S[mid]) < 0:
        S = -S
    return dict(yd=a[:, 0], yp=a[:, 1], uv=uv, S=S)


def lm(re):
    d = cd.lm_channel(re)
    return dict(yd=d["yd"], yp=d["yp"], uv=d["uv"], S=d["S"])


def G(d, yd):
    Re = d["yp"][-1] / d["yd"][-1]
    uv = np.interp(yd, d["yd"], d["uv"])
    S = np.interp(yd, d["yd"], d["S"])
    return uv / S / Re, S, (1 - yd) - uv


def main():
    cases = {"hj550": hj(550), "hj950": hj(950), "lm1000": lm(1000), "hj2000": hj(2000), "lm5200": lm(5200)}
    print(cd.header())
    print("# T5b: nu_t/(u_tau h) a function of y/h alone across Re_tau 550-5200? tabulated dU/dy (A16 non-local, A23)")
    worst, unres, okpass, fail = 0, [], True, False
    for yd in YD:
        g, info = {}, []
        for n, c in cases.items():
            g[n], S, Sb = G(c, yd)
            gt = G(cd.thin(c), yd)[0]
            if abs(gt - g[n]) / abs(g[n]) > 0.02:
                unres.append(f"{n}@{yd}")
            info.append(f"{n}: S_tab={S:.4g} S_bal={Sb:.4g}")
        a = np.array(list(g.values()))
        D = (a.max() - a.min()) / a.mean()
        okpass &= D <= 0.10
        fail |= D >= 0.30
        worst = max(worst, D)
        print(f"y/h={yd:.1f} D={D:.4f}  " + "  ".join(f"{n}={v:.5f}" for n, v in g.items()))
        print("      info " + "; ".join(info))
    if unres:
        v = "INCONCLUSIVE (unresolved: " + ", ".join(unres) + ")"
    else:
        v = "PASS" if okpass else ("FAIL" if fail else "PARTIAL")
    print(f"VERDICT T5b (screen-grade): {v}  (max D = {worst:.4f})")


if __name__ == "__main__":
    main()
