"""cleanslate T13 (row A28 in its k-based form: eps = C k^{3/2}/l with l = a fixed fraction of the outer length and
one C), frozen in amendment 25. Screen-grade. SEMI-BLIND for the channel (T11 printed C = eps h/k^1.5 ungraded:
-18 to -24% over Re_tau 550-5200); BLIND for the pipe (no pipe k or eps value has been looked at).

Statistic: C = eps h / k^{3/2} in wall units (eps+ Re_tau / k+^{3/2}), h = channel half-height or pipe radius, at
y/h in {0.2, 0.3, 0.4, 0.5, 0.6, 0.8}. Within each geometry, D = (max - min)/mean across Reynolds numbers.
Channel: Re_tau 550, 950, 2000 (Hoyas & Jimenez .prof + .bal.kbal), 1000, 5200 (Lee & Moser).
Pipe: Re_tau 360, 550, 1000 (El Khoury et al., data/wall_budget_dns/pipe_el_khoury, k from the three rms columns,
eps = -(D_RR + D_TT + D_ZZ)/2); Re_tau 180 reported ungraded (low Re).
Couette: only Re_tau ~ 500 has eps committed directly (Lee & Moser 2018), so no Re drift can be measured; not graded.
Grade per geometry: PASS if D <= 0.10 at every point; FAIL if D >= 0.20 at any point; else PARTIAL.
Also reported, ungraded: the slope d ln C / d ln Re_tau (least squares) at each point, per geometry.
Resolution: every other source point; any C changing by > 2% -> that geometry inconclusive.
"""
import os
import numpy as np
import cs_data as cd

YD = [0.2, 0.3, 0.4, 0.5, 0.6, 0.8]


def hj(re):
    b = os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}")
    kb = cd._num(b + ".bal.kbal", 10)
    p = cd._num(b + ".prof", 17)
    return dict(yd=p[:, 0], Re=kb[-1, 1] / kb[-1, 0], k=0.5 * (p[:, 3] ** 2 + p[:, 4] ** 2 + p[:, 5] ** 2),
                yde=kb[:, 0], eps=np.abs(kb[:, 2]))


def lm(re):
    d = cd.lm_channel(re)
    return dict(yd=d["yd"], Re=d["yp"][-1] / d["yd"][-1], k=d["k"], yde=d["yd"], eps=d["eps"])


def ek(re):
    a = cd._num(os.path.join(cd.D, "wall_budget_dns", "pipe_el_khoury", f"pipe_{re}.dat"), 10)
    return dict(yd=a[:, 0], Re=a[-1, 1] / a[-1, 0], k=0.5 * (a[:, 2] ** 2 + a[:, 3] ** 2 + a[:, 4] ** 2),
                yde=a[:, 0], eps=-(a[:, 7] + a[:, 8] + a[:, 9]) / 2)


def C(d, yd):
    return np.interp(yd, d["yde"], d["eps"]) * d["Re"] / np.interp(yd, d["yd"], d["k"]) ** 1.5


def thin(d):
    return {k: (v[::2] if isinstance(v, np.ndarray) else v) for k, v in d.items()}


def run(name, cases, extra=None):
    order = sorted(cases, key=lambda n: cases[n]["Re"])
    print(f"{name}: Re_tau " + ", ".join(f"{n} {cases[n]['Re']:.0f}" for n in order))
    okp, fl, unres = True, False, []
    for yd in YD:
        c = np.array([C(cases[n], yd) for n in order])
        for n in order:
            if abs(C(thin(cases[n]), yd) / C(cases[n], yd) - 1) > 0.02:
                unres.append(f"{n}@{yd}")
        D = (c.max() - c.min()) / c.mean()
        slope = np.polyfit(np.log([cases[n]["Re"] for n in order]), np.log(c), 1)[0]
        okp &= D <= 0.10
        fl |= D >= 0.20
        ex = ""
        if extra:
            ex = "  (ungraded " + ", ".join(f"{n} {C(d, yd):.3f}" for n, d in extra.items()) + ")"
        print(f"  y/h={yd:.1f} D={D:.3f} slope dlnC/dlnRe={slope:+.3f}  C " + " ".join(f"{n}={v:.3f}" for n, v in zip(order, c)) + ex)
    if unres:
        return "INCONCLUSIVE (resolution: " + ", ".join(unres) + ")"
    return "PASS" if okp else ("FAIL" if fl else "PARTIAL")


def main():
    print(cd.header())
    print("# T13: is eps h/k^1.5 independent of Re at fixed y/h? (A28, k-based form); channel semi-blind, pipe blind")
    vc = run("channel", {"hj550": hj(550), "hj950": hj(950), "lm1000": lm(1000), "hj2000": hj(2000), "lm5200": lm(5200)})
    vp = run("pipe", {"ek360": ek(360), "ek550": ek(550), "ek1000": ek(1000)}, extra={"ek180": ek(180)})
    print(f"VERDICT T13 channel (screen-grade, semi-blind): {vc}")
    print(f"VERDICT T13 pipe (screen-grade, blind): {vp}")
    print("T13 Couette: NOT GRADED (one Reynolds number with eps committed)")


if __name__ == "__main__":
    main()
