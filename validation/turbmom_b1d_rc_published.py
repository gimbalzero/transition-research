"""S-A-RC against a published solution of an off-row case (baseline_rc.md section 7): rotating channel, Re 5800 on the
full width, Ro 0.5.  Screen-grade: the references are read off a raster figure (data/b1d_rc_published/).  No tolerance
is set.  Printed for S-A-RC with and without ft2 (the note's S-A has none) and for S-A without the correction."""
import csv

import numpy as np

from turbmom_b1d_rc_common import CASES, ROOT
from turbmom_b1d_solver_common import solver_tag
from turbmom import b1d, b1d_rc

CSV = ROOT / "data/b1d_rc_published/rotating_channel_re5800_ro05.csv"


def profile(case, ft2, rc):
    old = b1d.CT3
    b1d.CT3 = old if ft2 else 0.0
    try:
        if rc:
            with b1d_rc.corrected():
                sol = b1d.refine(b1d.setup(case), "sa", 800, n0=200)
                out = b1d.outputs(case, sol)
                fr = sol.prob.fr1(sol.F)
        else:
            sol = b1d.refine(b1d.setup(case, True), "sa", 800, n0=200)          # full width, baseline
            sol.prob.su.vort_shift = 0.0
            sol = b1d.refine(sol.prob.su, "sa", 800, n0=200)
            out = b1d.outputs(case, sol, True)
            fr = None
        _, mu, mut = sol.fields()
        return sol.converged, out, sol.prob.x / 2, sol.F["u"], mut / mu, fr
    finally:
        b1d.CT3 = old


def main():
    case = CASES["published"]
    with open(CSV) as fh:
        ref = list(csv.DictReader(fh))
    print("S-A-RC against published curves, rotating channel Re 5800, Ro 0.5 (screen-grade)" + solver_tag("b1d_rc"))
    for label, ft2, rc in (("S-A-RC", True, True), ("S-A-RC noft2", False, True), ("S-A, no correction", True, False)):
        ok, out, x, u, nut, fr = profile(case, ft2, rc)
        print(f"{label}: converged {ok}; " + ", ".join(f"{k} {v:.1f}" for k, v in out.items())
              + f"; peak nu_t/nu {nut.max():.2f} at y/H {x[np.argmax(nut)]:.3f}; peak U/Um {u.max():.3f} at y/H "
              + f"{x[np.argmax(u)]:.3f}")
        if fr is not None:
            zero = x[np.argmax(fr < 0)] if (fr < 0).any() else float("nan")
            print(f"  fr1 max {fr.max():.2f}, first negative at y/H {zero:.3f}")
        for q, mine in (("U_over_Um", u), ("nut_over_nu", nut)):
            for who in ("shur2000", "alletto"):
                d = [float(np.interp(float(r["y_over_H"]), x, mine)) - float(r[who]) for r in ref
                     if r["quantity"] == q and r[who] != "nan"]
                print(f"  {q:12s} minus {who:9s}: rms {np.sqrt(np.mean(np.square(d))):7.3f}  "
                      f"max {np.max(np.abs(d)):7.3f}  ({len(d)} stations)")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
