"""POST-HOC DIAGNOSTIC for T11 (requested by the coordinator with the GO): how much of T11's spread D in
G_eps = eps h/u_tau^3 is carried by the outer production G_P = P h/u_tau^3 and how much by P/eps, since
G_eps = G_P / (P/eps). Screen-grade; not a frozen test."""
import os
import numpy as np
import cs_data as cd

YD = [0.2, 0.3, 0.4, 0.5, 0.6, 0.8]


def hj(re):
    kb = cd._num(os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}.bal.kbal"), 10)
    return dict(yd=kb[:, 0], Re=kb[-1, 1] / kb[-1, 0], eps=np.abs(kb[:, 2]), P=kb[:, 3])


def lm(re):
    d = cd.lm_channel(re)
    return dict(yd=d["yd"], Re=d["yp"][-1] / d["yd"][-1], eps=d["eps"], P=d["P"])


def spread(a):
    a = np.array(a)
    return (a.max() - a.min()) / a.mean()


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC DIAGNOSTIC, SCREEN-GRADE"))
    cs = [hj(550), hj(950), lm(1000), hj(2000), lm(5200)]
    for yd in YD:
        Ge = [np.interp(yd, c["yd"], c["eps"]) * c["Re"] for c in cs]
        Gp = [np.interp(yd, c["yd"], c["P"]) * c["Re"] for c in cs]
        r = [p / e for p, e in zip(Gp, Ge)]
        print(f"y/h={yd}: D(G_eps)={spread(Ge):.4f}  D(G_P)={spread(Gp):.4f}  D(P/eps)={spread(r):.4f}  "
              f"corr(ln G_P, ln P/eps)={np.corrcoef(np.log(Gp), np.log(r))[0, 1]:+.2f}  P/eps " +
              " ".join(f"{x:.3f}" for x in r))


if __name__ == "__main__":
    main()
