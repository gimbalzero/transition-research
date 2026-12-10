"""Derivation D2 (reports/turbmom_derivations.md), POST HOC check, not a committed test.
Closure of Result 74 (nu_t = C sqrt(k) W, eps = C_D k^1.5 / L_eps, transported k, constants fixed on the plane wake:
C 0.1374, C_D 0.8371, S 0.085, k_max/u_s^2 0.144).  W is the stress-weighted width of one half-layer, which for
Gaussian and error-function profiles equals the shear thickness l_omega = U_ex/|dU/dy|_max of D1.
Result 74 used L_eps = W in every flow.  D2: L_eps is the stress-weighted width of the whole region of one-signed
mean vorticity: one side of a jet or wake (L_eps = W, unchanged), but both halves of a mixing layer (L_eps = 2 W,
i.e. C_D -> C_D/2 in sigma.mixing_layer_kl, whose W is the half-layer width)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from turbmom import sigma as SG

C, CD, R = 0.1374, 0.8371, 0.6
dU = 1.0 - R
print("mixing layer r = 0.6; targets: temporal DNS (Rogers & Moser TBL/FTBL) r_m 0.014, k_max/dU^2 0.028-0.029;")
print("spatial experiments (Bell & Mehta, Mehta r 0.5-0.7) r_m 0.016-0.018, k_max/dU^2 0.035-0.037")
print("rule | n | r_m | k_max/dU^2 | k_max/U_ex^2 (wake calibration 0.144)")
for name, cd in (("L_eps = W (Result 74)", CD), ("L_eps = 2 W (D2)", CD / 2)):
    vals = []
    for n in (2401, 4801):
        o = SG.mixing_layer_kl(dict(C=C, CD=cd, sk=1.0), r=R, n=n)
        km = float(np.max(o["K"])) / dU**2
        vals.append((o["rm"], km))
        print(f"{name} | {n} | {o['rm']:.5f} | {km:.4f} | {4 * km:.3f}")
    print(f"  change n 2401 -> 4801: r_m {100 * (vals[1][0] / vals[0][0] - 1):+.2f}%, k {100 * (vals[1][1] / vals[0][1] - 1):+.2f}%")
