"""fp35 (algebra checks, seconds): numbers in the outside derivation, reply 2.
(a) its closed form (33) for f(v) = int_{-1}^{1} dz/2 (1-z^2)^2/(1+v^2-2vz) against quadrature;
(b) the symmetry f(1/v) = v^2 f(v) used in (32);
(c) I_Gamma,A (32) and I_Gamma,B (35);
(d) I_Pi from our own EDQNM run (fp28: lam -> K_o) through C = lam sqrt(3 K_o/4) = K_o^2 I_Pi;
(e) K_o^(A), K_o^(B) = I_Gamma^(1/3) I_Pi^(-2/3), (34) and (36);
(f) the spectrum prefactor sqrt(pi) Gamma(7/3)/(2 Gamma(17/6)) of (64), and its derivation from isotropy."""
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
import sympy as sp

def f_quad(v):
    return quad(lambda z: 0.5 * (1 - z * z) ** 2 / (1 + v * v - 2 * v * z), -1, 1)[0]

def f_gem(v):
    a = (1 + v * v) / (2 * v)
    return 1 / (2 * v) * ((a * a - 1) ** 2 * np.log((1 + v) / (1 - v)) - a * (a * a - 5 / 3))

print("fp35 (a) f(v): quadrature vs reply's closed form (33)")
for v in [0.1, 0.3, 0.5, 0.8, 0.95]:
    print(f"     v={v:4.2f}  quad {f_quad(v):.6f}  reply {f_gem(v):.6f}")
print("     (b) f(1/v)/(v^2 f(v)) at v=0.4:", round(f_quad(1 / 0.4) / (0.4**2 * f_quad(0.4)), 6))
IA = quad(lambda v: v ** (-1 / 3) * f_quad(v), 0, 1, limit=200)[0] + quad(lambda v: v ** (-1 / 3) * f_quad(v), 1, np.inf, limit=200)[0]
IB = quad(lambda v: v ** (1 / 3) / (1 + v ** (2 / 3)) * f_quad(v), 0, 1, limit=200)[0] + quad(lambda v: v ** (1 / 3) / (1 + v ** (2 / 3)) * f_quad(v), 1, np.inf, limit=200)[0]
print(f"     (c) I_Gamma,A = {IA:.4f} (reply 1.054);  I_Gamma,B over (0,inf) = {IB:.4f} (reply 0.34)")
IB01 = quad(lambda v: (v ** (1 / 3) + v) / (1 + v ** (2 / 3)) * f_quad(v), 0, 1, limit=200)[0]
print(f"         reply's folded form of (35) on (0,1) = {IB01:.4f}")
IPi = [lam * np.sqrt(0.75 * Ko) / Ko**2 for lam, Ko in [(0.36, 1.397), (0.4918, 1.72)]]
print("     (d) I_Pi from fp28 points:", [round(x, 4) for x in IPi], "(reply 0.188)")
Ip = np.mean(IPi)
print(f"     (e) K_o^(A) = {IA ** (1 / 3) * Ip ** (-2 / 3):.3f} (reply 3.10);  K_o^(B) = {IB ** (1 / 3) * Ip ** (-2 / 3):.3f} (reply 2.13)")
kh, t, C = sp.symbols("k_h t C", positive=True)
inner = sp.integrate((kh**2 + t**2) ** sp.Rational(-17, 6), (t, -sp.oo, sp.oo))
pref = sp.simplify(inner * kh ** sp.Rational(14, 3) / 2)
print("     (f) (1/2) int (k_h^2+k_y^2)^(-17/6) dk_y * k_h^(14/3) =", pref, "=", float(pref),
      " reply 0.6114:", round(float(np.sqrt(np.pi) * gamma(7 / 3) / (2 * gamma(17 / 6))), 4))
