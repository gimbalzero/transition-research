"""D67 revision 1, a-posteriori diagnostic (tests ledger #83). The Principle's own APG marches, built exactly as the
scorecard builds them (scorecard._apg_inflow, MODELS['principle'], FULL apg_dx 0.02), with profiles recorded at
x 1500/1800/2100/2300, against the Bobke LES at the nearest profile station. Prints, in each run's own wall units:
C_f error; the U_e+ difference split into accumulation over y+ < 30, 30 <= y+ and eta < 0.2, and eta >= 0.2; the
solved and measured -uv+ peaks; and the solved/measured l_m by region."""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, scorecard as SC  # noqa: E402

m = SC.MODELS["principle"]
XS = (1500, 1800, 2100, 2300)
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d, nu, x, x0, ue, ya, ua, sa, la, nut0 = SC._apg_inflow(case)
    kw = dict(SC._sig_kw(m), **SC._inflow_kw(m, sa, la))
    h, fin = SG.march(ya, ua, (max(XS) - x0) / nu, "wall", ue, dx_frac=SC.FULL["apg_dx"],
                      record_x=[(xx - x0) / nu for xx in XS], **kw)
    rec = fin["xrec"]
    for xx in XS:
        xs = (xx - x0) / nu
        key = min(rec, key=lambda k: abs(k - xs))
        r = rec[key]
        y, u, nut = r["y"], r["u"], r["nut"]
        Ue = ue(xs); tw = r["tw"]; ut = np.sqrt(tw)
        # LES at the nearest profile station
        j = int(np.argmin(np.abs(d["x"][d["idx"]] - xx))); i = int(d["idx"][j])
        yl = d["y"][j] / nu; Ul = d["U"][j]; uvl = d["uv"][j]; utl = float(d["ut"][i]); d99 = float(d["delta99"][i]) / nu
        cf_s = 2 * tw / Ue**2; cf_l = float(d["Cf"][i])
        # U+ accumulation by region (each in its own wall units); y in solver units = LES y / nu
        def acc(yy, UU, uu_t, lim):
            yp = yy * uu_t; Up = UU / uu_t
            out = []
            for a, b in lim:
                mm = (yy >= a) & (yy <= b)
                out.append(float(np.interp(b, yy, Up) - np.interp(a, yy, Up)))
            return out
        lims = [(0.0, 30 / ut), (30 / ut, 0.2 * d99), (0.2 * d99, d99)]
        lims_l = [(0.0, 30 / utl), (30 / utl, 0.2 * d99), (0.2 * d99, d99)]
        a_s = acc(y, u, ut, lims); a_l = acc(yl, Ul, utl, lims_l)
        S = np.gradient(u, y); uv_s = nut * S / ut**2
        Sl = np.gradient(Ul, yl); uv_l = -uvl / utl**2
        lm_s = np.sqrt(np.maximum(nut * np.abs(S), 0)) / np.maximum(np.abs(S), 1e-30)
        lm_l = np.sqrt(np.maximum(-uvl, 0)) / np.maximum(np.abs(Sl), 1e-30)
        def regl(yy, lm, uu_t):
            out = []
            for a, b in ((30 / uu_t, 0.1 * d99), (0.1 * d99, 0.3 * d99), (0.3 * d99, 0.7 * d99)):
                mm = (yy >= a) & (yy <= b)
                out.append(float(np.mean(lm[mm])) if mm.any() else np.nan)
            return out
        Ls, Ll = regl(y, lm_s, ut), regl(yl, lm_l, utl)
        # closing term (judge rev-1 finding 1): from the LES delta99 to the edge, U_e+ - U+(delta99), per profile
        top_s = Ue / ut - float(np.interp(d99, y, u)) / ut
        top_l = float(d["Ue"][i]) / utl - float(np.interp(d99, yl, Ul)) / utl
        print(f"{case}:{xx}: closed outer (eta 0.2 to edge) solved-LES {a_s[2] - a_l[2] + top_s - top_l:+.2f} "
              f"(above-delta99 term {top_s - top_l:+.2f}); max u/U_e solved {float(np.max(u)) / Ue:.3f}")
        print(f"{case}:{xx}: Cf err {100 * (cf_s / cf_l - 1):+.1f}%  U_e+ solved {Ue / ut:.2f} LES {float(d['Ue'][i]) / utl:.2f}; "
              f"dU+ by region (inner/log/outer) solved-LES {a_s[0] - a_l[0]:+.2f} {a_s[1] - a_l[1]:+.2f} {a_s[2] - a_l[2]:+.2f}; "
              f"-uv+ peak solved {uv_s.max():.2f} LES {uv_l.max():.2f}; l_m solved/LES inner {Ls[0] / Ll[0]:.2f} "
              f"middle {Ls[1] / Ll[1]:.2f} outer {Ls[2] / Ll[2]:.2f}")
