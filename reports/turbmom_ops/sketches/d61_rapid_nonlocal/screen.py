"""D61 sketch screen (SCREEN-GRADE), committed with P-D61 before the run. rho at the stress peak:
rho = int U'(y') exp(-|y-y'|/L) dy' / (U'(y) int exp(-|y-y'|/L) dy'), over the whole line (both sides of an axis).
a1 relative to the mixing layer: sqrt((1 - 0.6 rho)/(1 - 0.6 rho_ML)). L in units of y_1/2 (ML: in delta_omega)."""
import numpy as np
from scipy.special import erf

y = np.linspace(-12, 12, 240001)
al = np.arcsinh(1.0)
CD = 0.8371
cases = {
    # name: (U'(y) on the line, stress-peak position, L_k in the same units)
    "plane jet (sech^2)": (lambda y: -2 * al * np.tanh(al * y) / np.cosh(al * y) ** 2, 0.747, 1.450 / CD),
    "round jet (HCG fit, diameter)": (lambda y: -4 * 0.414 * y * (1 + 0.414 * y**2) ** -3, 0.65, 1.170 / CD),
    "wake unforced (Gaussian)": (lambda y: 2 * np.log(2) * y * np.exp(-np.log(2) * y**2), 0.849, 0.847 / CD),
    "wake W-M (Gaussian)": (lambda y: 2 * np.log(2) * y * np.exp(-np.log(2) * y**2), 0.849, 1.008 / CD),
    # erf profile U = erf(sqrt(pi) y/delta_w)/2: U' = exp(-pi y^2) in delta_omega units; peak at 0; Lam/T 0.68 (T = delta_w)
    "mixing layer (erf)": (lambda y: np.exp(-np.pi * y**2), 0.0, 0.680 / CD),
}


def rho(Up, y0, L):
    w = np.exp(-np.abs(y - y0) / L)
    return float(np.trapezoid(Up(y) * w, y) / (Up(np.array([y0]))[0] * np.trapezoid(w, y)))


for fac in (0.5, 1.0, 2.0):
    out = {name: rho(Up, y0, fac * L) for name, (Up, y0, L) in cases.items()}
    rml = out["mixing layer (erf)"]
    print(f"[screen] L = {fac} x L_k:")
    for name, r in out.items():
        rel = np.sqrt(max(1 - 0.6 * r, 1e-9) / (1 - 0.6 * rml))
        print(f"[screen]   {name:32s} rho {r:+.3f}   a1/a1_ML {rel:.3f}")
r = {name: rho(Up, y0, L) for name, (Up, y0, L) in cases.items()}
ok = all(np.sqrt((1 - 0.6 * r[j]) / (1 - 0.6 * r["mixing layer (erf)"])) < 1 for j in ("plane jet (sech^2)", "round jet (HCG fit, diameter)"))
print(f"[screen] decisive (L = L_k): jets' a1 below the mixing layer's: {'YES (hypothesis survives)' if ok else 'NO (hypothesis fails)'}")
