"""Default-path (direct SuperLU) reference values of the TMR backward step with SA on TMR level 3, printed to more
digits than validation/turbmom_rans2d_backstep.log, for the agreement check in validation/turbmom_rans2d_fast.py.
About 13 min on one core. Same run() as turbmom_rans2d_backstep.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import turbmom_rans2d_backstep as B  # noqa: E402

r = B.run("3")
print("TMR backward step, SA, level 3, default direct solver (rans2d.py without rans2d_fast)")
print(f"cells {r['n']}  iters {r['it']}  x_r/H {r['xr']:.5f}  C_f(-4) {r['cfm4']:.7f}  min C_f {r['cfmin']:.7f}"
      f"  U_c(-4) {r['ucore']:.6f}  final dvel {r['res'][0]:.1e}  dturb {r['res'][1]:.1e}")
