"""POST-HOC DIAGNOSTIC for T9 (not a frozen test; requested by the coordinator after the GO). Checks the dissipation
normalisation from data where the committed files allow it. Screen-grade.
(a) Sillero ZPG: no same-run k budget is committed, so half the sum of the three diagonal 'Dissip' columns is compared
    with the k-budget dissipation of a different DNS at a nearby Reynolds number (Schlatter & Orlu, Re_theta 4060,
    data/wall_budget_dns/zpg/bud_4060_dns_k.prof, column 5 reversed) at the same y/d99, in wall units. A factor-2
    convention error would show as a ratio near 2 or 0.5.
(b) Hoyas-Jimenez channel: no diagonal budgets are committed; the k-budget dissipation is compared with Lee & Moser
    Re_tau 1000 (column 8 of LM_Channel_1000_RSTE_k_prof.dat) for Re_tau 950 at the same y+. The u'v' budget's factor
    cannot be checked from committed data.
"""
import os
import numpy as np
import cs_data as cd


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC DIAGNOSTIC, SCREEN-GRADE"))
    b = os.path.join(cd.D, "wall_budget_dns", "zpg_sillero", "Re_theta.4000")
    bal = {c: cd._num(b + f".bal.{c}", 14) for c in ("uu", "vv", "ww")}
    eps_s = -0.5 * (bal["uu"][:, 6] + bal["vv"][:, 6] + bal["ww"][:, 6])
    z = cd.zpg_bl("4060")
    for yd in (0.1, 0.2, 0.3, 0.5):
        a = np.interp(yd, bal["uu"][:, 0], eps_s)
        r = np.interp(yd, z["yd"], z["eps"])
        print(f"(a) y/d99={yd}: Sillero 4000 half-trace eps+ {a:.5f}; Schlatter 4060 k-budget eps+ {r:.5f}; ratio {a/r:.3f}")
    hj = cd._num(os.path.join(cd.D, "channel_dns", "hoyas_jimenez_Re950.bal.kbal"), 10)
    lm = cd.lm_channel(1000)
    for yp in (30, 100, 200, 400):
        a = abs(np.interp(yp, hj[:, 1], hj[:, 2]))
        r = np.interp(yp, lm["yp"], lm["eps"])
        print(f"(b) y+={yp}: HJ 950 k-budget |dissip| {a:.5f}; LM 1000 eps+ {r:.5f}; ratio {a/r:.3f}")


if __name__ == "__main__":
    main()
