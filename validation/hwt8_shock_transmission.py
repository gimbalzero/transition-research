"""Transmission of plane slow acoustic waves through the HWT-8 cone shock vs incidence angle.

Linear Rankine-Hugoniot interaction with a plane oblique shock at the Schuabb et al. (2025)
shock angle (10.27 deg, M1 = 8.08). For each wavevector angle psi to the cone axis (psi = 0:
the planar forcing of their Sec. 2.3; psi > 0 tilted away from the body), prints the
transmitted acoustic pressure ratio, whether that wave propagates or is evanescent (with
its decay length from the shock), and its trace phase speed along the cone surface over
the edge velocity. Mode S near the tip travels at about 1 - 1/M_e.
Comparison: Sec. 3.2 reports (p'rms)_inf,2 / (p'rms)_inf,1 ~ 2 for the tunnel noise.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from hyptran.gas import PerfectGas  # noqa: E402
from hyptran.shock_transmission import transmit  # noqa: E402
from hyptran.taylor_maccoll import cone_edge  # noqa: E402

M1, P1, T1, HALF = 8.08, 448.80, 43.90, 7.0
gas = PerfectGas()
edge = cone_edge(M1, P1, T1, HALF, gas)
beta = np.radians(edge.shock_angle_deg)
es = np.array([np.cos(np.radians(HALF)), np.sin(np.radians(HALF))])
print(f"shock {edge.shock_angle_deg:.2f} deg; cone edge U = {edge.U:.1f} m/s, M = {edge.M:.3f}; "
      f"1 - 1/M_e = {1 - 1 / edge.M:.3f}")
print(" psi(deg)  |p2/p1|  acoustic wave       c_surface/U_e  entropy rho'c2^2/p1'  vorticity rho2 c2 u'/p1'")
for psi in [-70, -50, -30, -20, -10, -5, -2, -1, 0, 1, 2, 5, 10, 20, 30, 40, 50, 60, 70, 80]:
    tr = transmit(M1, P1, T1, beta, np.radians(psi), 300e3, gas)
    d = tr.down
    im = np.imag(tr.k_ac @ tr.n)
    kind = f"evanescent {1e3 / im:5.2f} mm" if im > 0 else "propagating     "
    cs = tr.omega / np.real(tr.k_ac @ es) / edge.U
    print(f"{psi:6d}   {abs(tr.p_ac):7.3f}   {kind}   {cs:7.3f}        {abs(tr.s_rho) * d.c**2:7.3f}"
          f"              {abs(tr.vort) * d.rho * d.c:7.3f}")
