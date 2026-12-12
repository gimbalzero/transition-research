"""cleanslate T11 (row A28: dissipation set by the large scales, independent of nu), frozen in amendment 21.
Screen-grade. Values partly seen: T2 and the T9 diagnostic printed eps+ at a few heights for LM 1000/5200, HJ 950
and the ZPG layers; the outer-scaled spread across Re_tau has not been computed.

Consequence tested: if eps is set by the large scales and is independent of nu at fixed geometry, then in the plane
channel G_eps = eps h/u_tau^3 = eps+ x Re_tau is a function of y/h alone (no Re_tau dependence).
Data: channels Re_tau 550, 950, 2000 (Hoyas & Jimenez .bal.kbal, |dissip| col 3; Re_tau from y+/(y/h)) and 1000, 5200
(Lee & Moser RSTE_k col 8). Points y/h in {0.2, 0.3, 0.4, 0.5, 0.6, 0.8}. D = (max - min)/mean across the five.
Pass: D <= 0.10 at every point. Fail: D >= 0.30 at any point. Partial otherwise.
Also reported, ungraded: the trend of G_eps with Re_tau at each point; C = eps h / k^{3/2} (k from the profiles),
which mixes in the k scaling of T3.
Resolution: every other source point; any case's G_eps changing by > 2% -> inconclusive.
"""
import os
import numpy as np
import cs_data as cd

YD = [0.2, 0.3, 0.4, 0.5, 0.6, 0.8]


def hj(re):
    b = os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}")
    kb = cd._num(b + ".bal.kbal", 10)
    p = cd._num(b + ".prof", 17)
    k = 0.5 * (p[:, 3] ** 2 + p[:, 4] ** 2 + p[:, 5] ** 2)
    return dict(yd=kb[:, 0], Re=kb[-1, 1] / kb[-1, 0], eps=np.abs(kb[:, 2]), ydk=p[:, 0], k=k)


def lm(re):
    d = cd.lm_channel(re)
    return dict(yd=d["yd"], Re=d["yp"][-1] / d["yd"][-1], eps=d["eps"], ydk=d["yd"], k=d["k"])


def vals(d, yd):
    e = np.interp(yd, d["yd"], d["eps"])
    k = np.interp(yd, d["ydk"], d["k"])
    return e * d["Re"], e * d["Re"] / k ** 1.5


def thin(d):
    return {k: (v[::2] if isinstance(v, np.ndarray) else v) for k, v in d.items()}


def main():
    print(cd.header())
    print("# T11: is eps h/u_tau^3 independent of Re_tau at fixed y/h? (A28)")
    cases = {"hj550": hj(550), "hj950": hj(950), "lm1000": lm(1000), "hj2000": hj(2000), "lm5200": lm(5200)}
    order = sorted(cases, key=lambda n: cases[n]["Re"])
    print("Re_tau: " + ", ".join(f"{n} {cases[n]['Re']:.0f}" for n in order))
    okpass, fail, unres, worst = True, False, [], 0
    for yd in YD:
        G = {n: vals(cases[n], yd)[0] for n in order}
        C = {n: vals(cases[n], yd)[1] for n in order}
        for n in order:
            gt = vals(thin(cases[n]), yd)[0]
            if abs(gt - G[n]) / G[n] > 0.02:
                unres.append(f"{n}@{yd}")
        a = np.array(list(G.values()))
        D = (a.max() - a.min()) / a.mean()
        okpass &= D <= 0.10
        fail |= D >= 0.30
        worst = max(worst, D)
        mono = np.all(np.diff(a) >= 0) or np.all(np.diff(a) <= 0)
        print(f"y/h={yd:.1f} D={D:.4f} monotone in Re: {bool(mono)}  G_eps " + " ".join(f"{n}={G[n]:.4f}" for n in order)
              + "   (ungraded C = eps h/k^1.5: " + " ".join(f"{C[n]:.3f}" for n in order) + ")")
    if unres:
        v = "INCONCLUSIVE (resolution: " + ", ".join(unres) + ")"
    else:
        v = "PASS" if okpass else ("FAIL" if fail else "PARTIAL")
    print(f"VERDICT T11 (screen-grade): {v}  (max D = {worst:.4f})")


if __name__ == "__main__":
    main()
