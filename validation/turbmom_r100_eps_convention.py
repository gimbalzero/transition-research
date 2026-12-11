"""R100 follow-up (post-audit diagnostic, not frozen): sensitivity of R2 - R1 to the dissipation unit convention.

The judge's R100 audit (reports/turbmom_ops/judge/R100_audit.md, finding 1) noted that the frozen conversion of the
Hoyas-Oberlack budget dissipation to mean-file wall units, (Re_tau,budget/Re_tau,mean)^4 = 1.0789, is a convention the
files do not pin, and that R2 - R1 = +1.13 sits 0.37 point below the 1.5 NOT CONFIRMED/MIXED boundary.
This script repeats R100's Couette 1975 runs R1 and R2 (and ORA) under three conventions:
  raw      factor 1 (budget units as stored)
  frozen   (Re_tau,budget/Re_tau,mean)^4, as in R100
  prodmatch  budget P_k scaled to the mean-file -uv dU/dy (median ratio over y/h 0.2-0.8), same factor applied to eps
Everything else is R100's code imported unchanged. Diagnostic only: it does not change R100's frozen verdict.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r100_couette_tabulated as R100  # noqa: E402
from turbmom.data import load_all  # noqa: E402

R98, R99 = R100.R98, R100.R99
LINES = []


def out(s=""):
    print(s)
    LINES.append(s)


def case(mode):
    bud = {c: R100.load(R100.BUD / f"Cou2000.16pi6pi.{c}.txt") for c in ("uu", "vv", "ww")}
    yb, ypb = bud["uu"][:, 0], bud["uu"][:, 1]
    eps = -0.5 * sum(bud[c][:, 2] for c in bud)
    pk = 0.5 * sum(bud[c][:, 3] for c in bud)
    m = R100.load(R100.MEAN)
    ym, ypm, U, ur, vr, wr, uv, dU = m.T[:8]
    ret_b = float(np.interp(1.0, yb, ypb))
    ret_m = float(np.interp(1.0, ym, ypm))
    sel = (yb >= 0.2) & (yb <= 0.8)
    pm = np.interp(yb[sel], ym, np.abs(uv) * dU)
    ratio = float(np.median(pm / pk[sel]))
    fac = {"raw": 1.0, "frozen": (ret_b / ret_m) ** 4, "prodmatch": ratio}[mode]
    lower = yb <= 1.0 + 1e-12
    k = 0.5 * (ur**2 + vr**2 + wr**2)
    _, beta, lam, nut_h, ka, kb = R98.active_length(ym, ypm, k, np.abs(uv), dU, yb[lower], eps[lower] * fac)
    lam_u, lam_dns, _ = R98.oracle_from(beta, lam)
    p = {q.name: q for q in load_all()}["couette1975"]
    c = dict(geom="couette", retau=float(p.Re_tau), lam_u=lam_u, lam_dns=lam_dns, beta=beta, lam=lam, nut=nut_h,
             ka=ka, kd=kb, target=float(p.U[-1]), target_label="U_c+ (DNS last row)")
    return c, fac, ratio


def main():
    out("R100 post-audit diagnostic: R2 - R1 under three eps conventions (Couette 1975, n 800 and 1600)")
    for mode in ("raw", "frozen", "prodmatch"):
        c, fac, ratio = case(mode)
        st = np.array([0.5, 0.7, 0.9])
        rr = c["lam_dns"](st) / (R100.A_LEN * st)
        out(f"\n{mode:9s} eps factor {fac:.4f} (prodmatch median ratio {ratio:.4f}); "
            "Lam_DNS/(a y) at y/h 0.5/0.7/0.9: " + " ".join(f"{v:.3f}" for v in rr))
        res = {}
        for n in (800, 1600):
            for name in ("R1", "R2", "ORA"):
                s = R100.solve_named(c, name, n)
                res[(name, n)] = s
                out(f"  {name:4s} n {n:5d} err {s['err']:+7.3f}  converged {bool(s['r']['converged'])}")
        for n in (800, 1600):
            d = res[("R2", n)]["err"] - res[("R1", n)]["err"]
            o = res[("R2", n)]["err"] - res[("ORA", n)]["err"]
            band = "CONFIRMED" if d >= 2.4 else ("NOT CONFIRMED" if d < 1.5 else "MIXED")
            out(f"  n {n:5d}: R2 - R1 = {d:+.3f}  R2 - ORA = {o:+.3f}  -> {band} by the frozen R2 - R1 clause")
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
