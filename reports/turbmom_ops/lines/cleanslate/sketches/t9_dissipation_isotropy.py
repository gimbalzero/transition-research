"""cleanslate T9 (row A30, small-scale isotropy of the dissipation tensor), frozen in amendment 17. Screen-grade.
Blind to values: only file structure and column meanings (headers, data READMEs) were looked at.

Statement tested: eps_ij = (2/3) eps delta_ij, read in the form local isotropy needs: the dissipation anisotropy is
small compared with the stress anisotropy.  d_ij = eps_ij/(2 eps) - delta_ij/3,  b_ij = <u_i u_j>/(2k) - delta_ij/3,
eps = eps_kk/2.  Statistic per point and component: rho = |d_ij| / |b_ij|.
Data:
 - plane channel Re_tau 550, 950, 2000 (data/channel_dns/hoyas_jimenez_Re*.{prof,bal.kbal,bal.uv}): component 12;
   eps from the k budget 'dissip' (col 3), eps_12 from the u'v' budget 'dissip' (col 3) (signs: absolute values,
   rho is sign-free); b_12 from uv'+ (col 11) and k from u', v', w' (cols 4-6).
 - ZPG boundary layer Re_theta 4000, 6500 (data/wall_budget_dns/zpg_sillero/Re_theta.*.{prof,bal.uu,bal.vv,bal.ww}):
   components 11, 22, 33; eps_aa = -col 7 of each budget (README), eps = half their sum; b_aa from urms, vrms, wrms
   (cols 3-5 of .prof, 28 columns). Budget and profile on their own y/d99 grids (README: slightly different averaging windows).
Points (graded): y/delta in {0.1, 0.2, 0.3, 0.5} kept where y+ >= 30 (delta = h or d99). Ungraded: y+ = 5, 15.
Pass (A30 holds in the graded region): every rho <= 0.20. Fail: any rho >= 0.60. Otherwise partial.
Resolution: every other source point; any rho changing by > 0.02 absolute -> inconclusive.
Structure checks printed first: sign of each dissipation column over the graded range (must be one-signed).
"""
import os
import numpy as np
import cs_data as cd

YD = [0.1, 0.2, 0.3, 0.5]
YP_UNGRADED = [5, 15]


def num(path, ncol):
    return cd._num(path, ncol)


def channel(re):
    b = os.path.join(cd.D, "channel_dns", f"hoyas_jimenez_Re{re}")
    p = num(b + ".prof", 17)
    kb = num(b + ".bal.kbal", 10)
    ub = num(b + ".bal.uv", 10)
    k = 0.5 * (p[:, 3] ** 2 + p[:, 4] ** 2 + p[:, 5] ** 2)
    return {"12": dict(yd_s=p[:, 0], yp_s=p[:, 1], b=np.abs(p[:, 10]) / (2 * k),
                       yd_e=kb[:, 0], yp_e=kb[:, 1], eps=np.abs(kb[:, 2]), yd_c=ub[:, 0], ec=np.abs(ub[:, 2]),
                       sign_eps=kb[:, 2], sign_ec=ub[:, 2])}


def zpg(tag):
    b = os.path.join(cd.D, "wall_budget_dns", "zpg_sillero", f"Re_theta.{tag}")
    p = num(b + ".prof", 28)
    bal = {c: num(b + f".bal.{c}", 14) for c in ("uu", "vv", "ww")}
    for c in bal:
        assert np.allclose(bal[c][:, 0], bal["uu"][:, 0])
    eaa = {c: -bal[c][:, 6] for c in bal}
    eps = 0.5 * (eaa["uu"] + eaa["vv"] + eaa["ww"])
    k = 0.5 * (p[:, 2] ** 2 + p[:, 3] ** 2 + p[:, 4] ** 2)
    out = {}
    for comp, col, rc in (("11", "uu", 2), ("22", "vv", 3), ("33", "ww", 4)):
        out[comp] = dict(yd_s=p[:, 0], yp_s=p[:, 1], b=p[:, rc] ** 2 / (2 * k) - 1 / 3,
                         yd_e=bal["uu"][:, 0], yp_e=bal["uu"][:, 1], eps=eps, ec=eaa[col] / 2 - eps / 3,
                         yd_c=bal["uu"][:, 0], sign_eps=-eaa[col], sign_ec=-eaa[col])
    return out


def rho(d, at_yd):
    """|d|/|b|. Off-diagonal (channel 12): d = eps_12/(2 eps). Diagonal (ZPG): ec already holds eps_aa/2 - eps/3, so
    d = ec/eps = eps_aa/(2 eps) - 1/3."""
    bb = abs(np.interp(at_yd, d["yd_s"], d["b"]))
    ec = np.interp(at_yd, d["yd_c"], d["ec"])
    e = np.interp(at_yd, d["yd_e"], d["eps"])
    dd = abs(ec / (2 * e)) if d.get("is12") else abs(ec / e)
    return dd / bb, dd, bb


def thin(d):
    t = {}
    for key, v in d.items():
        t[key] = v[::2] if isinstance(v, np.ndarray) else v
    return t


def main():
    np.seterr(divide="ignore", invalid="ignore")  # wall point k = 0; not used
    print(cd.header())
    print("# T9: is the dissipation tensor isotropic compared with the stresses? (A30)")
    flows = {}
    for re in (550, 950, 2000):
        c = channel(re)
        c["12"]["is12"] = True
        flows[f"ch{re}"] = c
    for tag in ("4000", "6500"):
        flows[f"zpg{tag}"] = zpg(tag)
    ok, fail, unres = True, False, []
    for name, comps in flows.items():
        for comp, d in comps.items():
            g = (d["yd_e"] >= 0.05) & (d["yd_e"] <= 0.55)
            s1 = np.sign(d["sign_eps"][g])
            gc = (d["yd_c"] >= 0.05) & (d["yd_c"] <= 0.55)
            s2 = np.sign(d["sign_ec"][gc])
            print(f"structure {name} {comp}: dissipation column one-signed over 0.05-0.55: "
                  f"{bool(np.all(s1 == s1[0]))}, {bool(np.all(s2 == s2[0]))}")
            for yd in YD:
                yp = float(np.interp(yd, d["yd_s"], d["yp_s"]))
                if yp < 30:
                    print(f"  {name} {comp} y/delta={yd} y+={yp:.1f} < 30: dropped")
                    continue
                r, dd, bb = rho(d, yd)
                rt = rho(thin(d), yd)[0]
                print(f"  {name} {comp} y/delta={yd:.2f} y+={yp:7.1f}: |d|={dd:.4f} |b|={bb:.4f} rho={r:.3f} "
                      f"(thinned {rt:.3f})")
                ok &= r <= 0.20
                fail |= r >= 0.60
                if abs(rt - r) > 0.02:
                    unres.append(f"{name} {comp} {yd}")
            for ypq in YP_UNGRADED:
                ydq = float(np.interp(ypq, d["yp_s"], d["yd_s"]))
                r, dd, bb = rho(d, ydq)
                print(f"  {name} {comp} y+={ypq} (ungraded): |d|={dd:.4f} |b|={bb:.4f} rho={r:.3f}")
    if unres:
        v = "INCONCLUSIVE (resolution: " + ", ".join(unres) + ")"
    else:
        v = "PASS" if ok else ("FAIL" if fail else "PARTIAL")
    print(f"VERDICT T9 (screen-grade): {v}")


if __name__ == "__main__":
    main()
