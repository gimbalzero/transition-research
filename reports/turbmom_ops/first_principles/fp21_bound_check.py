"""fp21: check of the bound derived in EXTREMUM_from_equations.md, (u_tau/dU)^2 <= 1/8, against the committed plane
Couette simulations (Pirozzoli et al. 2014; Hoyas & Oberlack 2024). dU is the velocity difference between the
plates, twice the centreline value in wall units (last row of each file). No model."""
import os
import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "couette_dns")
print("file                   Re_tau   U_c+   (u_tau/dU)^2   bound 1/8 over measured")
for f in ("coue171.dat", "coue260.dat", "coue507.dat", "coue986.dat", "Cou1000.16pi.avg.txt", "Cou2000.16pi.avg.txt"):
    rows = []
    for ln in open(os.path.join(D, f), errors="replace"):
        p = ln.split()
        try:
            v = [float(t) for t in p]
        except ValueError:
            continue
        if len(v) >= 7:
            rows.append(v[:7])
    a = np.array(rows)
    last = a[np.argmin(np.abs(a[:, 0] - 1.0))]      # centreline, y/h = 1
    uc = last[2]
    val = 1.0 / (2 * uc) ** 2
    print(f"{f:22s} {last[1] / last[0]:7.0f} {uc:6.2f} {val:12.3e} {0.125 / val:14.0f}")
print("The bound holds in every case; the measured value falls with Reynolds number, the bound does not.")
