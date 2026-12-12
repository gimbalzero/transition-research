# UNFINISHED (2026-12-12): not a validation script and it has no committed log. The 113x33 run stops at its
# iteration cap without converging (final velocity change about 1e-2), so its forces differ between machines.
# See reports/turbmom_ops/rans2d_curv.md.
"""NASA TMR NACA 4412 near maximum lift (case 2DN44), SA-noft2, curvilinear 2-D RANS (rans2d_curv.py with the C-grid
options of rans2d_airfoil.py): CAPABILITY RUN on the coarsest TMR level 113x33 only. NOT grid-converged and NOT a
verification: the 225x65 and 449x129 levels were not completed (225x65 diverged at the trailing edge; see
reports/turbmom_ops/rans2d_curv.md). No project closure is run.

Two far-field variants on the same grid: point-vortex corrected far field (main) and uniform free stream (domain
sensitivity of a 100-chord domain). Reference for orientation only: CFL3D SA on 897x257 (TMR page: C_L 1.7210,
C_D 0.02861; x_sep/c = 0.7892 from the TMR upper-surface C_f file). Set-up and numerics:
tools/unfinished/rans2d_curv_naca4412_common.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rans2d_curv_naca4412_common as N  # noqa: E402


def main():
    ref = N.cfl3d()
    print("NACA 4412, alpha 13.87 deg, Re_c 1.52e6, SA-noft2, rans2d_curv.py C-grid, coarsest TMR level only")
    print("  NOT grid-converged, NOT a verification (one grid level; the reference is on 897x257)")
    print(f"  CFL3D 897x257: C_L {N.REF['CL']:.4f}, C_D {N.REF['CD']:.5f}, x_sep/c {ref['xsep']:.4f}")
    res = {}
    for vortex in (True, False):
        print(f"\n  far field: {'free stream + point vortex' if vortex else 'uniform free stream (no vortex)'}")
        af, its, dt, hist = N.run("113x33", vortex=vortex)
        res[vortex] = N.results(af, hist)
        N.report("113x33", res[vortex], ref, its)
    a, b = res[True], res[False]
    print("\n  far-field sensitivity (no vortex vs vortex), 113x33:"
          f" C_L {b['f']['CL'] / a['f']['CL'] - 1:+.2%}, C_D {b['f']['CD'] / a['f']['CD'] - 1:+.2%},"
          f" x_sep {b['xsep'] / a['xsep'] - 1:+.2%}")


if __name__ == "__main__":
    main()
