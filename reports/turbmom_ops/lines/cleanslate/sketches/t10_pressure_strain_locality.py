"""cleanslate T10 (row A32: pressure-strain as a local function of the stress and the mean gradient), frozen in
amendment 19. Screen-grade. Blind to values: only file structure was looked at.

Class tested: Pi_12/eps = G(b_11, b_22, b_12, eta) with eta = S k/eps (S = dU/dy), any function G (no form assumed).
A counterexample is two states with matched inputs and different Pi_12/eps.
Data: plane channel Re_tau 550, 950, 2000 (data/channel_dns/hoyas_jimenez_Re*): .prof (u', v', w' cols 4-6, uv col 11),
.bal.kbal (dissip col 3, produc col 4), .bal.uv (p-strain col 5). b_ij = <u_i u_j>/(2k) - delta_ij/3 with signs as
in the files; eps = |dissip|; S = P/(-uv) with P = produc (positive); pi = Pi_12/eps with the file's sign.
Points: every source point with 30 <= y+ and y/h <= 0.8 and |pi| >= 0.05 (graded set); y+ >= 5 reported (ungraded).
Matching: all four inputs agree within 5% relative (|a1 - a2| <= 0.05 x mean |a|). A pair counts only if it joins
different Re_tau, or the same Re_tau with y+ differing by a factor >= 2 (not neighbours).
Statistic per pair: delta = |pi1 - pi2| / mean(|pi1|, |pi2|). M = max over pairs; n_bad = pairs with delta >= 0.50.
Pass (no counterexample): >= 10 matched pairs and M <= 0.20. Fail: n_bad >= 3. Fewer than 10 pairs: NOT EVALUATED.
Otherwise partial. Resolution: same with every other source point; a changed verdict -> inconclusive.
"""
import os
import numpy as np
import cs_data as cd

TOL = 0.05


def flow(re, step=1):
    b = os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}")
    p = cd._num(b + ".prof", 17)[::step]
    kb = cd._num(b + ".bal.kbal", 10)[::step]
    ub = cd._num(b + ".bal.uv", 10)[::step]
    assert np.allclose(p[:, 0], kb[:, 0]) and np.allclose(p[:, 0], ub[:, 0])  # same y/h grid (y+ differs by ~0.04%)
    with np.errstate(divide="ignore", invalid="ignore"):
        uu, vv, ww, uv = p[:, 3] ** 2, p[:, 4] ** 2, p[:, 5] ** 2, p[:, 10]
        k = 0.5 * (uu + vv + ww)
        eps = np.abs(kb[:, 2])
        P = kb[:, 3]
        S = P / (-uv)
        X = np.c_[uu / (2 * k) - 1 / 3, vv / (2 * k) - 1 / 3, uv / (2 * k), S * k / eps]
        pi = ub[:, 4] / eps
    return dict(yd=p[:, 0], yp=p[:, 1], X=X, pi=pi, re=re)


def pairs(flows, yp_min):
    pts = []
    for f in flows:
        for i in range(len(f["yp"])):
            if f["yp"][i] >= yp_min and f["yd"][i] <= 0.8 and np.isfinite(f["pi"][i]) and abs(f["pi"][i]) >= 0.05 \
                    and np.all(np.isfinite(f["X"][i])):
                pts.append((f["re"], f["yp"][i], f["X"][i], f["pi"][i]))
    out = []
    for a in range(len(pts)):
        for c in range(a + 1, len(pts)):
            ra, ya, Xa, pa = pts[a]
            rc, yc, Xc, pc = pts[c]
            if ra == rc and max(ya, yc) / min(ya, yc) < 2:
                continue
            m = 0.5 * (np.abs(Xa) + np.abs(Xc))
            if np.all(np.abs(Xa - Xc) <= TOL * m):
                d = abs(pa - pc) / (0.5 * (abs(pa) + abs(pc)))
                out.append((d, ra, ya, rc, yc, pa, pc, Xa, Xc))
    return sorted(out, key=lambda t: -t[0])


def grade(P):
    if len(P) < 10:
        return "NOT EVALUATED (fewer than 10 matched pairs)"
    M = P[0][0]
    nbad = sum(1 for t in P if t[0] >= 0.50)
    if nbad >= 3:
        return "FAIL"
    return "PASS" if M <= 0.20 else "PARTIAL"


def main():
    print(cd.header())
    print("# T10: is Pi_12/eps a single-valued function of (b11, b22, b12, S k/eps)? counterexample hunt (A32)")
    res = {}
    for step in (1, 2):
        flows = [flow(re, step) for re in (550, 950, 2000)]
        for label, ymin in (("graded y+>=30", 30), ("ungraded y+>=5", 5)):
            P = pairs(flows, ymin)
            res[(step, label)] = grade(P)
            if step == 1:
                nbad = sum(1 for t in P if t[0] >= 0.50)
                print(f"{label}: matched pairs {len(P)}; M = {P[0][0] if P else float('nan'):.3f}; pairs with delta >= 0.5: {nbad}")
                for t in P[:8]:
                    d, ra, ya, rc, yc, pa, pc, Xa, Xc = t
                    print(f"   delta={d:.3f}  Re{ra} y+={ya:.1f} pi={pa:.4f}  |  Re{rc} y+={yc:.1f} pi={pc:.4f}  "
                          f"inputs {np.round(Xa, 4)} vs {np.round(Xc, 4)}")
            print(f"   step {step}: {label}: grade {res[(step, label)]}")
    v = res[(1, "graded y+>=30")]
    if res[(2, "graded y+>=30")] != v:
        v = f"INCONCLUSIVE (resolution: {v} vs {res[(2, 'graded y+>=30')]} on the thinned grid)"
    print(f"VERDICT T10 (screen-grade): {v}")
    print(f"ungraded y+>=5: {res[(1, 'ungraded y+>=5')]}")


if __name__ == "__main__":
    main()
