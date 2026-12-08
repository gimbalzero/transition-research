"""Concentric annulus: transverse curvature between the channel (eps -> inf) and the pipe
(eps -> 0), at fixed Re_b = U_b delta / nu = 3000 (delta = half gap, eps = R_i / delta).
Reference: compressible DNS at M_b = 0.4 (negligible density change) by Zhao, Wang & Lyu,
arXiv:2601.04590 (2026), Table 1: Re_tau at the inner and outer walls.
    eps   Re_tau inner, outer
    inf   188, 188
    2     193, 183
    1     198, 183
    0.2   230, 182
Axial flow, exact balance tau(r) = -G r / 2 + C / r (two unknowns from U(r_o) = 0 and the area
bulk velocity = 1). Principle on each side of the zero-stress radius with the distance to that
wall and t = |tau| / tau_w of that wall; the axis factor (r / r_o)^q, r from the annulus axis,
recovers the pipe as eps -> 0 and the channel as eps -> inf. Constants frozen.
    python validation/turbmom_annulus.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST

K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
Q = 0.352
DNS = {np.inf: (188, 188), 2.0: (193, 183), 1.0: (198, 183), 0.2: (230, 182)}


def solve(eps, Re_b=3000.0, q=Q, n=4000, own_wall=False):
    nu = 1.0 / Re_b
    ri = eps if np.isfinite(eps) else 1e6
    ro = ri + 2.0
    y = 1 - np.cos(np.linspace(0, np.pi, n))                      # 0..2, clustered at both walls
    r = ri + y
    w = r / ro

    def profile(G, C):
        tau = -0.5 * G * r + C / r                                 # tau = (nu + nu_t) dU/dr
        twi, two = abs(tau[0]), abs(tau[-1])
        j0 = np.argmin(np.abs(tau))
        near_i = np.arange(n) <= j0
        d = np.where(near_i, y, 2 - y)
        tw = np.where(near_i, twi, two)
        t = np.maximum(np.abs(tau) / np.maximum(tw, 1e-30), 1e-12)
        ww = np.where(near_i, r / ri, r / ro) if own_wall else w
        l = K * d * (1 - np.exp(-d * np.sqrt(tw) / nu * np.sqrt(t) / A)) * t**P * ww**q
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        U = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(r))])
        return U, tau, r[j0]

    def res(x):
        U, _, _ = profile(*x)
        return [U[-1] * 100, np.trapezoid(U * r, r) / np.trapezoid(r, r) - 1.0]

    tw0 = (188 / Re_b) ** 2
    rm0 = ri + 1.0
    G0 = 2 * tw0 * 1.0                                             # channel: G delta = tau_w (two walls)
    G0 = 2 * tw0 / 1.0
    x0 = [G0, 0.5 * G0 * rm0**2]
    sol, info, ier, msg = fsolve(res, x0, full_output=True, xtol=1e-13)
    U, tau, rm = profile(*sol)
    rmax = r[np.argmax(U)]
    return dict(Ri=np.sqrt(abs(tau[0])) * Re_b, Ro=np.sqrt(abs(tau[-1])) * Re_b, ok=ier == 1,
                y_tau0=rm - ri, y_umax=rmax - ri)


lines = ["eps  | Re_tau inner: DNS model err | outer: DNS model err | tau_i/tau_o DNS model | y(tau=0), y(Umax) [delta]"]
for q, ow, lab in ((Q, False, "pipe axis factor (r/r_o)^q everywhere [pre-registered]"), (0.0, False, "no axis factor"),
                   (Q, True, "circumference ratio to each eddy's own wall, (r/r_wall)^q [chosen after the two above]")):
    lines.append(f"-- {lab}")
    for eps, (Di, Do) in DNS.items():
        m = solve(eps, q=q, own_wall=ow)
        lines.append(f"{eps:4.1f} | {Di} {m['Ri']:6.1f} {100*(m['Ri']/Di-1):+5.1f}% | {Do} {m['Ro']:6.1f} {100*(m['Ro']/Do-1):+5.1f}% | "
                     f"{(Di/Do)**2:.3f} {(m['Ri']/m['Ro'])**2:.3f} | {m['y_tau0']:.3f} {m['y_umax']:.3f}" + ("" if m["ok"] else " (not converged)"))
        print(lines[-1], flush=True)
lines.append("(Re_tau errors at Re_tau ~ 190 include the known low-Re bias of Result 23: about +5% in Re_tau, +10% in drag.)")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")


# --- held-out: Orlandi, Soldati & Pirozzoli (2025), 16 axial annuli at R_b = u_b gap / nu ~ 5000,
# r_i / gap from 0.025 to 95.5 (data/annulus_dns/orlandi2025_axial.dat). None used for any choice above.
from turbmom.data import _numeric_rows
T = _numeric_rows(Path(__file__).resolve().parents[1] / "data" / "annulus_dns" / "orlandi2025_axial.dat")
lines.append("")
lines.append("HELD-OUT: Orlandi, Soldati & Pirozzoli 2025 (C_f = 2 tau_w / rho u_b^2; gap units)")
lines.append("r_i/gap |  Cf_i DNS   model err  |  Cf_o DNS  model err  | Cf_i/Cf_o DNS model | ratio err")
for q, ow, lab in ((Q, True, "circumference ratio to own wall (r/r_wall)^q"), (0.0, False, "no transverse factor"),
                   (Q, False, "pipe factor (r/r_o)^q everywhere")):
    lines.append(f"-- {lab}")
    errs = []
    for ri, al, Rb, Ci, Co in T:
        m = solve(2 * ri, Re_b=Rb / 2, q=q, own_wall=ow)
        ci = 2 * (m["Ri"] / (Rb / 2)) ** 2; co = 2 * (m["Ro"] / (Rb / 2)) ** 2
        errs.append((ci / Ci - 1, co / Co - 1, (ci / co) / (Ci / Co) - 1))
        lines.append(f"{ri:7.3f} | {Ci:.5f} {ci:.5f} {100*(ci/Ci-1):+6.1f}% | {Co:.5f} {co:.5f} {100*(co/Co-1):+6.1f}% | "
                     f"{Ci/Co:.3f} {ci/co:.3f} | {100*((ci/co)/(Ci/Co)-1):+6.1f}%" + ("" if m["ok"] else " (nc)"))
        print(lines[-1], flush=True)
    e = np.array(errs) * 100
    lines.append(f"   range: Cf_i {e[:,0].min():+.1f}..{e[:,0].max():+.1f}%  Cf_o {e[:,1].min():+.1f}..{e[:,1].max():+.1f}%  ratio {e[:,2].min():+.1f}..{e[:,2].max():+.1f}%")
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
