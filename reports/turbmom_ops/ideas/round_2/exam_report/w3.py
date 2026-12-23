"""W3: the turbulent stress at a fixed physical height as the wall stress goes to zero, on the unbounded layer
tau = u_tau^2 + P y.  Units of u_p = (P nu)^(1/3).  eps = u_tau/u_p.  Printed: -uv/u_p^2 = eps^2 (tau+ - S+), and its bound tau/u_p^2.
No channel or pipe is solved.  Where a law needs a height h it is 1e9; a whole-profile quantity is what the card's own code takes from the column."""
import numpy as np

from common import laws

for card in range(1, 9):
    for yp in (10.0, 100.0):
        out = []
        for eps in (0.3, 0.1, 0.03):
            y = eps * np.r_[0, np.geomspace(1e-4, max(60.0, 4 * yp) / eps if card != 5 else max(60.0 / eps, yp), 4000), yp]
            y = np.unique(y)
            if card == 5:
                y = np.unique(np.r_[y, np.linspace(0, 45, 901)])
            tau = 1 + y / eps**3
            here = eps * yp
            h = 1e9
            try:
                with np.errstate(all="ignore"):
                    if card in (2, 7):     # wall-slope laws: the slope of tau at the wall is +1/eps^3
                        shear = laws.law(card, "forced")
                    elif card == 4:
                        shear = laws.law(card, "plate")
                        h = y[-1] / 1.6
                    else:
                        shear = laws.law(card, "plate") if card == 1 else laws.law(card, "forced")
                        h = 1e9
                    S = np.asarray(shear(y, tau, h), float)
                s = float(np.interp(here, y, S))
                t = 1 + here / eps**3
                out.append("no solution" if not np.isfinite(s) else f"{eps**2 * (t - s):.4g} (bound {eps**2 * t:.4g}, S+>=0 {s >= 0})")
            except Exception as e:
                out.append(f"not computed ({type(e).__name__})")
        print(f"W3 card {card} y_p {yp:.0f}: eps 0.3, 0.1, 0.03 ->", " | ".join(out))
