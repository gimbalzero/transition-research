"""TMR backward-facing step with SA on TMR levels 4, 3 and 2 with the fast linear solver (rans2d_fast), and the
three-grid convergence of the reattachment length. Infrastructure; no new physics.

Same set-up, closure, iteration recipe and stopping rule as validation/turbmom_rans2d_backstep.py (whose run() is
reused); only the linear solver differs: rans2d_fast.install(eta=1e-3), i.e. GMRES on each linear system with
reused nested-dissection LU factors, stopped when the residual of the system has dropped 1000-fold from its value at
the current state. Level 2 (424x224 cells) was out of reach with the default path (about 5 s per outer iteration).
Agreement of the two paths on levels 4 and 3: validation/turbmom_rans2d_fast.py.

Long run (about 25 min on one core: level 2 alone about 20 min); run alone: python validation/turbmom_rans2d_backstep_l2.py
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import turbmom_rans2d_backstep as B  # noqa: E402

FAST = dict(eta=1e-3)
CFL = float(os.environ.get("RANS2D_CFL", 200.0))


def main():
    levels = sys.argv[1:] or ["4", "3", "2"]
    ref = np.loadtxt(os.path.join(B.DATA, "backstep_cfl3d_cf_sa.dat"), comments=("#", "v", "z"))
    xr_c = max(x for x in B.zeros(ref[:, 0], ref[:, 1]) if 0.5 < x < 30)
    cf_c4 = float(np.interp(-4.0, ref[:, 0], ref[:, 1]))
    print("TMR backward-facing step, SA-noft2, Re_H = 36000, rans2d.py with rans2d_fast (eta 1e-3)")
    print(f"reference: CFL3D C_f file (second-finest TMR grid): x_r/H = {xr_c:.3f}, C_f(-4) = {cf_c4:.6f}")
    rows = []
    for lv in levels:
        r = B.run(lv, fast=FAST, cfl=CFL, verbose=100 if os.environ.get("RANS2D_VERBOSE") else False)
        rows.append(r)
        print(f"  [level {lv}: {r['n']} cells, {r['it']} outer iterations, {r['wall']:.0f} s]", file=sys.stderr)
    print(f"{'level':>5} {'cells':>8} {'iters':>5} {'x_r/H':>8} {'vs CFL3D':>8} {'C_f(-4)':>9} {'U_c(-4)':>7}"
          f" {'C_f/U_c^2':>9} {'vs CFL3D':>8} {'min C_f':>10} {'sep x/H':>7} {'final dvel':>10} {'dturb':>8}")
    for lv, r in zip(levels, rows):
        cfl = r['cfm4'] / r['ucore'] ** 2
        print(f"{lv:>5} {r['n']:>8} {r['it']:5d} {r['xr']:8.4f} {r['xr'] / xr_c - 1:+8.4f} {r['cfm4']:9.6f}"
              f" {r['ucore']:7.4f} {cfl:9.6f} {cfl / cf_c4 - 1:+8.4f} {r['cfmin']:10.7f} {r['zeros'][0]:7.3f}"
              f" {r['res'][0]:10.1e} {r['res'][1]:8.1e}")
    for (la, a), (lb, b) in zip(zip(levels, rows), zip(levels[1:], rows[1:])):
        print(f"levels {la} -> {lb}: x_r {b['xr'] / a['xr'] - 1:+.4f}, C_f(-4) {b['cfm4'] / a['cfm4'] - 1:+.4f},"
              f" C_f/U_c^2 {(b['cfm4'] / b['ucore'] ** 2) / (a['cfm4'] / a['ucore'] ** 2) - 1:+.4f},"
              f" min C_f {b['cfmin'] / a['cfmin'] - 1:+.4f}")
    if len(rows) == 3:
        # grid refinement ratio 2 in each direction between TMR levels
        for key, name in (("xr", "x_r/H"), ("cfmin", "min C_f")):
            f1, f2, f3 = (r[key] for r in rows)          # coarse, medium, fine
            e21, e32 = f2 - f1, f3 - f2
            if e21 * e32 > 0 and abs(e32) < abs(e21):
                p = math.log(e21 / e32) / math.log(2.0)
                fx = f3 + e32 / (2.0 ** p - 1)
                gci = 1.25 * abs(e32 / f3) / (2.0 ** p - 1)
                extra = f" vs CFL3D {fx / xr_c - 1:+.4f}" if key == "xr" else ""
                print(f"three-grid {name}: observed order {p:.2f}, Richardson extrapolation {fx:.6g}{extra},"
                      f" GCI(fine) {gci:.4f}")
            else:
                print(f"three-grid {name}: not monotone or not converging (changes {e21:+.5f}, {e32:+.5f});"
                      f" no extrapolation")


if __name__ == "__main__":
    main()
