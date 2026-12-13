"""fp20: assumption test for statement F2 of RESET_first_principles.md, shear-stress budget only (the component
budgets are not in the repository). In the logarithmic layer F2 says the pressure-strain term cancels the production
of -uv, with dissipation and transport negligible. No model. Diagnostic: rows of the Re 2000 file had been looked at
before this script was written. Hoyas & Jimenez channel budgets."""
import os
import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "channel_dns")
print("window: y+ >= 100 and y/h <= 0.2; terms as fractions of the production of -uv (file normalisation)")
print("Re_tau  rows  pressure-strain  dissipation  pressure-diffusion  turbulent-diffusion   at the outer end of the window")
for re in (550, 950, 2000):
    a = np.loadtxt(os.path.join(D, f"hoyas_jimenez_Re{re}.bal.uv"), comments="%")
    w = a[(a[:, 1] >= 100) & (a[:, 0] <= 0.2)]
    prod = -w[:, 3]
    f = lambda c: float(np.mean(w[:, c] / prod))
    e = w[-1]
    print(f"{re:6d} {len(w):5d} {f(4):12.3f} {f(2):13.3f} {f(5):15.3f} {f(6):18.3f}"
          f"        ps {e[4] / -e[3]:.3f}, diss {e[2] / -e[3]:.3f}")
print("F2 predicts 1, 0, 0, 0 in the limit of a long logarithmic layer.")
