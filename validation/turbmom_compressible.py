"""Fluid-property axis: supersonic isothermal-wall channel (Modesti & Pirozzoli 2016) and pipe
(Modesti & Pirozzoli 2019) DNS, M_b = 1.5 and 3. The principle with local density and
viscosity (src/turbmom/compressible.py), constants frozen, solved at the DNS mass-flux
Reynolds number.
  A: density and viscosity profiles taken from the DNS -> velocity and drag
  B: fully predictive: temperature from the same principle for heat (Pr_t = 0.9), ideal gas,
     mu ~ T^omega with omega fitted to the DNS mu(T) (a fluid property, see log) -> velocity, temperature and drag
Drag: C_f = 2 tau_w / (rho_b u_b^2), u_b = mass-flux bulk velocity, computed the same way
from the DNS profiles. Also the constant-property principle (rho = mu = 1) for contrast.
    python validation/turbmom_compressible.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.data import _numeric_rows
from turbmom import compressible as C

D = Path(__file__).resolve().parents[1] / "data" / "compressible_dns"
CASES = [("supchan_CH15A", "channel", 1.5), ("supchan_CH15B", "channel", 1.5), ("supchan_CH15C", "channel", 1.5),
         ("supchan_CH3", "channel", 3.0), ("suppipe_P15A", "pipe", 1.5), ("suppipe_P15B", "pipe", 1.5),
         ("suppipe_P15C", "pipe", 1.5), ("suppipe_P3", "pipe", 3.0)]

def load(name, geo):
    a = _numeric_rows(D / f"{name}.dat")
    eta, U, T, mu = a[:, 0], a[:, 3], a[:, 11], a[:, 12]
    rho = a[:, 10] ** 2 if geo == "channel" else a[:, 10]
    e = np.r_[0.0, eta, 1.0] if eta[0] > 0 else np.r_[eta, 1.0]
    pad = lambda v, w0: (np.r_[w0, v, v[-1]] if eta[0] > 0 else np.r_[v, v[-1]])
    return e, pad(U, 0.0), pad(rho, 1.0), pad(mu, 1.0), pad(T, 1.0)

lines = []
# viscosity law exponent from the DNS (mu/mu_w vs T/T_w), all cases
allT, allmu = [], []
for name, geo, M in CASES:
    e, U, rho, mu, T = load(name, geo); k = T > 1.02
    allT.append(np.log(T[k])); allmu.append(np.log(mu[k]))
omega = float(np.polyfit(np.concatenate(allT), np.concatenate(allmu), 1)[0])
lines.append(f"viscosity power law fitted to the DNS mu(T): omega = {omega:.3f}")
lines.append("case           M_b  Re_b   Re_tau* | DNS Cf    rho_c/rho_w | A (DNS props): Cf err | B (predicted T): Cf err  T_c/T_w (DNS/model) | U+ rms err: B / const-property model")
for name, geo, M in CASES:
    e, U, rho, mu, T = load(name, geo)
    m, rb = C.bulk(e, U, rho, geo)
    Re_t = _numeric_rows(D / f"{name}.dat")[3, 1] / _numeric_rows(D / f"{name}.dat")[3, 0]
    Re_b = 2 * Re_t * m; ub = m / rb; cf_d = 2 / (rb * ub**2)
    A = C.solve_props(Re_b, e, rho, mu, geo)
    B = C.solve_full(Re_b, M * 1.0, geo, omega=omega) if True else None
    def urms(sol, Re):
        Um = np.interp(e, sol["eta"], sol["U"]); return float(np.sqrt(np.mean((Um - U) ** 2)))
    Kc = C.momentum(Re_t, C.grid(), np.ones(800), np.ones(800), geo)[0]
    ks = dict(eta=C.grid(), U=Kc)
    ret_star = Re_t * np.sqrt(rho[-1]) / mu[-1]
    lines.append(f"{name:14s} {M:3.1f} {Re_b:6.0f} {ret_star:6.0f}  | {cf_d:.5f}   {rho[-1]:.3f}      | {100*(A['Cf']/cf_d-1):+6.1f}%             | "
                 f"{100*(B['Cf']/cf_d-1):+6.1f}%   {T[-1]:.3f}/{B['T'][-1]:.3f}        | {urms(B, Re_t):.2f} / {urms(ks, Re_t):.2f}")
    print(lines[-1], flush=True)
print(lines[0])
lines.append('U+ rms err of the const-property model: principle with rho = mu = 1 at the DNS Re_tau (what ignoring the property variation gives)')
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
