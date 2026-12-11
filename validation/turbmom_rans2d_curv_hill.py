"""Periodic hill (ERCOFTAC UFR 3-30), Re_h 10595, SA-noft2 on the curvilinear 2-D RANS solver: capability and grid
convergence (two grids, the finer starting from the coarser solution).

No solver-vs-solver reference is committed for this case, so this is a capability and grid-convergence check, not
a code verification. The resolved-simulation values (DNS x_reat/h 4.51, LES 4.69, x_sep/h 0.19;
data/periodic_hill_breuer2009) are printed for orientation only: they are targets for a closure, and SA is not
expected to meet them. Set-up: validation/turbmom_rans2d_curv_hill_common.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turbmom_rans2d_curv_hill_common as H  # noqa: E402

GRIDS = ((96, 64, 2e-3), (192, 128, 1e-3))


def main():
    print(f"Periodic hill Re_h {H.RE:g}, SA-noft2, rans2d_curv.py (algebraic body-fitted grid, periodic in x)")
    res, prev = [], None
    for nx, ny, dy1 in GRIDS:
        s, it, dt = H.run(nx, ny, dy1, start=prev)
        r = H.results(s)
        res.append(r)
        prev = s
        print(f"  grid {nx}x{ny} (first cell {dy1:g} h): U_b {r['ub']:.6f}, body force {r['fx']:.6f},"
              f" final change dvel {r['hist'][0]:.1e}, nu~ {r['hist'][1]:.1e}")
        print(f"    separation x/h {r['sep']:.4f}, reattachment x/h {r['reat']:.4f};"
              f" all wall-shear zeros: {' '.join(f'{z:.3f}' for z in r['zeros'])}")
    a, b = res
    print(f"\n  grid change: separation {b['sep'] / a['sep'] - 1:+.2%}, reattachment {b['reat'] / a['reat'] - 1:+.2%},"
          f" body force {b['fx'] / a['fx'] - 1:+.2%}")
    print("  for orientation (closure targets, not code references): DNS x_sep/h 0.19, x_reat/h 4.51;"
          " LES 0.19, 4.69")


if __name__ == "__main__":
    main()
