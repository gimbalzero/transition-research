"""Sketch S1 (screen-grade): marginality under a uniform scalar eddy viscosity on free shear (declared in STATE.md).

Re_c of each similarity profile (temporal, parallel), converted to a spreading rate through the exact similarity
relation S = k / R_T of the uniform-nu_T solution, and compared with the public bands.
"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import os_solver as S

LN2 = np.log(2.0)
sech2 = (lambda y: 1 / np.cosh(y) ** 2, lambda y: -2 * np.sinh(y) / np.cosh(y) ** 3)
schl = (lambda r: (1 + r * r) ** -2, lambda r: -4 * r * (1 + r * r) ** -3)
gauss = (lambda y: -np.exp(-LN2 * y * y), lambda y: 2 * LN2 * y * np.exp(-LN2 * y * y))
tanh = (lambda y: np.tanh(np.clip(y, -300, 300)), lambda y: 1 / np.cosh(np.clip(y, -300, 300)) ** 2)

def crit(name, growth, lo, hi, alo, ahi):
    Rec, ac = S.critical(growth, lo, hi, alo, ahi)
    print(f"{name:32s} Re_c = {Rec:8.3f}   alpha_c = {ac:6.3f}")
    return Rec

print("validation: Bickley jet sinuous about 4.0 (Tatsumi & Kakutani); round jet n=1 37.6 (Lessen & Singh)")
for N in (80, 120):
    print(f"-- N = {N}")
    pj = crit("plane jet sinuous [b, U_c]", lambda a, Re: S.growth_plane(*sech2, a, Re, N=N), 2, 20, 0.05, 1.0)
    pjv = crit("plane jet varicose [b, U_c]", lambda a, Re: S.growth_plane(*sech2, a, Re, sym="varicose", N=N), 5, 400, 0.05, 1.5)
    rj1 = crit("round jet n=1 [r0, U_c]", lambda a, Re: S.growth_round(*schl, a, Re, n=1, N=N), 20, 80, 0.1, 1.0)
    pw = crit("plane wake sinuous [y1/2, U_s]", lambda a, Re: S.growth_plane(*gauss, a, Re, N=N), 1, 40, 0.05, 1.5)
    pwv = crit("plane wake varicose [y1/2, U_s]", lambda a, Re: S.growth_plane(*gauss, a, Re, sym="varicose", N=N), 5, 800, 0.05, 1.5)
for n in (0, 2):
    g = [S.growth_round(*schl, a, 2000.0, n=n, N=100) for a in (0.2, 0.5, 1.0, 1.5)]
    print(f"round jet n={n} at Re 2000: max growth over alpha in (0.2..1.5) = {max(g):.4f}")
print("mixing layer tanh, full domain: growth at small alpha as Re falls (Re_c = 0 if it stays positive)")
for Re in (2.0, 0.5, 0.1, 0.02):
    best = max((S.growth_plane(*tanh, a, Re, sym="full", N=160, H=40 / a, yi=3.0), a) for a in
               (Re / 40, Re / 20, Re / 10, Re / 5))
    print(f"  Re = {Re:5.2f}: max growth = {best[0]:.3e} at alpha = {best[1]:.4f}")

print("\nspreading rates implied by marginality (uniform nu_T similarity relations)")
rows = [("plane jet", 3.5255 / pj, 0.100, 0.110, 3.5255),
        ("round jet", 8 * np.sqrt(np.sqrt(2) - 1) / rj1, 0.086, 0.102, 8 * np.sqrt(np.sqrt(2) - 1)),
        ("plane wake", 2 * LN2 / pw, 0.060, 0.105, 2 * LN2)]
for name, Sp, lo, hi, k in rows:
    Rc = k / Sp
    print(f"{name:11s} S_marginal = {Sp:6.3f}  band {lo:.3f}-{hi:.3f}  margin R_T(band)/Re_c = {k/hi/Rc:5.2f}-{k/lo/Rc:5.2f}")
print(f"ratio round/plane: marginal {rows[1][1]/rows[0][1]:.3f}; bands give {0.086/0.110:.2f}-{0.102/0.100:.2f}")
print(f"ratio wake/jet:    marginal {rows[2][1]/rows[0][1]:.3f}; bands give {0.060/0.110:.2f}-{0.105/0.100:.2f}")
