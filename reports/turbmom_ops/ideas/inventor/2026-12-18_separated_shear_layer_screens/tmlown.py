import sys
sys.path.insert(0, "/tmp/claude-0/s/755704392552/scratchpad/referee_d86")
import numpy as np
from tml import sol, f99, solve, k
from scipy.optimize import brentq
for cp in (1.118, 2*1.118-1):
    zf = brentq(lambda s: f99(s, cp), 1.0+1e-6, cp-1e-9)
    z, F, Fp, hp = sol(cp, zf)
    # z in units of h (1% half-width), F' per unit z, time unit: dU=1, hp = dh/dt
    Fpm = Fp.max()
    zh = np.interp(0.5*Fpm, Fp[::-1], z[::-1])   # Fp decreasing in z>0
    dh = 2*zh                                     # strain FWHM in h units
    dom = 1/Fpm                                   # vorticity thickness in h units
    lc = k*cp/2                                   # centre length in h units: kappa*H(cp,cp)
    # l over lobe max is at centre
    print(f"cp {cp:.3f}: h'={hp:.5f}; delta_omega/h {dom:.4f}; strain FWHM/h {dh:.4f}; l_c/h {lc:.4f}; "
          f"l_c/delta_h {lc/dh:.4f}; l_c/delta_om {lc/dom:.4f}; dl_c/dt per dU G={lc*hp:.5f}; d delta_om/dt {dom*hp:.5f}")
    # also l at the stress peak = centre; sqrt(tau)/dU at centre = l_c*F'(0)*h... tau = (l F'_y)^2, F'_y = Fp/h
    print(f"   sqrt(tau_max)/dU = {lc*Fpm:.4f}")
