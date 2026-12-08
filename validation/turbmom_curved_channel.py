"""Where does the principle stop? Channels curved in the streamwise direction (Porpora et al.
2026, newton.dma.uniroma1.it/curved_channel): the convex wall stabilises and the concave
wall destabilises the turbulence, physics the principle does not contain.

Azimuthal flow between r_i = Rc - H/2 and r_o = Rc + H/2 (H = 1, U_b = 1, nu = 1/Re_b):
    total stress  tau(r) = a r + b / r^2       (azimuthal momentum, constant d p/d theta)
    tau = (nu + l^2 |g|) g,   g = dU/dr - U/r   (strain rate)
    l = principle length with the distance to the nearest wall and, on each side of the
        zero-stress radius, tau / tau_w of that wall (no streamwise-curvature term)
a, b are found from U(r_o) = 0 and the bulk velocity = 1. Predicted friction at both walls is
compared with the DNS. Constants frozen (src/turbmom/principle.py).

    python validation/turbmom_curved_channel.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows

D = Path(__file__).resolve().parents[1] / "data" / "curved_channel_dns"
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]


def solve(Rc, Re_b, n=3000):
    nu = 1.0 / Re_b
    ri, ro = Rc - 0.5, Rc + 0.5
    y = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n)))           # clustered at both walls
    r = ri + y

    def profile(a, b):
        tau = a * r + b / r**2
        twi, two = abs(tau[0]), abs(tau[-1])
        # region of each wall: up to the zero-stress radius
        j0 = np.argmin(np.abs(tau)) if np.any(np.sign(tau) != np.sign(tau[0])) else (n - 1 if twi > two else 0)
        near_i = np.arange(n) <= j0
        d = np.where(near_i, y, 1 - y)
        tw = np.where(near_i, twi, two)
        t = np.abs(tau) / np.maximum(tw, 1e-30)
        dp = d * np.sqrt(tw) / nu
        l = K * d * (1 - np.exp(-dp * np.sqrt(np.maximum(t, 1e-12)) / A)) * np.maximum(t, 1e-12) ** P
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        # d(U/r)/dr = g / r
        ur = np.concatenate([[0], np.cumsum(0.5 * (g[1:] / r[1:] + g[:-1] / r[:-1]) * np.diff(r))])
        return r * ur, tau

    def res(x):
        U, _ = profile(*x)
        return [U[-1], np.trapezoid(U, y) - 1.0]

    # initial guess: straight channel, Cf ~ 0.073 Re_b^-0.25 on 2h -> tau_w ~ Cf/2
    tw0 = 0.5 * 0.073 * (Re_b / 2) ** -0.25 * 4 / 4
    x0 = [-2 * tw0 / Rc * 0 - 2 * tw0, 2 * tw0 * Rc**3 / Rc * Rc * 0 + 2 * tw0 * Rc**3 * (1.0 / Rc)]
    # parametrise via tau(ri) = +tw, tau(ro) = -tw: a ri + b/ri^2 = tw, a ro + b/ro^2 = -tw
    M = np.array([[ri, 1 / ri**2], [ro, 1 / ro**2]])
    x0 = np.linalg.solve(M, [tw0, -tw0])
    sol, info, ier, msg = fsolve(res, x0, full_output=True, xtol=1e-12)
    U, tau = profile(*sol)
    return dict(tw_i=abs(tau[0]), tw_o=abs(tau[-1]), ok=ier == 1, y=y, U=U)


lines = ["Rc/H  Re_b   | convex wall tau_w: DNS  model  err | concave wall: DNS  model  err | mean err | concave/convex DNS model | U_peak y: DNS model"]
for R in (40, 20, 10, 6, 3):
    for Re in (10000, 20000, 40000, 87000):
        a = _numeric_rows(D / f"R{R}_Re{Re}_stats_out.dat")
        Rc = 40.5 if R == 40 else float(R)
        twi, two = abs(a[0, 9]) / Re, abs(a[-1, 9]) / Re         # column 10: Re_b u_tau^2 at the walls (signed)
        m = solve(Rc, Re)
        yp_dns = a[np.argmax(a[:, 2]), 1]; yp_mod = m["y"][np.argmax(m["U"])]
        lines.append(f"{Rc:5.1f} {Re:6d} | {twi:.3e} {m['tw_i']:.3e} {100*(m['tw_i']/twi-1):+6.1f}% | "
                     f"{two:.3e} {m['tw_o']:.3e} {100*(m['tw_o']/two-1):+6.1f}% | {100*((m['tw_i']+m['tw_o'])/(twi+two)-1):+5.1f}% | "
                     f"{two/twi:.2f} {m['tw_o']/m['tw_i']:.2f} | {yp_dns:.3f} {yp_mod:.3f}"
                     + ("" if m["ok"] else "  (solver not converged)"))
        print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
