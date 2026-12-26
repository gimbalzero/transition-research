"""Check of rounds.py: the box constant of Kaneda's theory (published 1.72) and the skewness of the velocity slope (about -0.61 to -0.66 with viscosity), at a long range."""
from count_rounds import *
for nu, pd in ((1e-6, 8), (1e-5, 12)):
    m = Round(nu, pd); lr, e, n = converged(Round(8e-5, pd)); m0 = Round(8e-5, pd); s0, s = np.log(m0.k), np.log(m.k)
    kd0, kd = 8e-5**-.75, nu**-.75; r0 = np.exp(lr); E = 1.8 * m.k**(-5 / 3) * np.exp(-5 * m.k / kd); guess = np.where(m.k < 3, np.interp(s, s0, lr), np.log(E / (4 * np.pi * m.k**2)))
    m.evals = 0; box = {}
    def done(q, e): box["e"] = abs(e).max(); return box["e"] < 1e-5
    lr = run(m, guess, "together", done, 60); g, b = m.parts(lr); r = np.exp(lr); k = m.k; E = 4 * np.pi * k**2 * r; eps = 2 * nu * (m.wl * k**3 * E).sum(); T = 4 * np.pi * k**2 * (g - b * r); x = k * nu**.75 / eps**.25
    W, Z = (m.wl * k * k**2 * T).sum(), (m.wl * k * k**2 * E).sum()
    print(f"nu {nu}, {pd} a decade: residual {box['e']:.0e}, dissipation {eps:.4f}; E k^5/3 eps^-2/3 by k eta:", {round(float(a), 5): round(float(c), 3) for a, c in zip(x, E * k**(5/3) * eps**(-2/3)) if 1e-4 < a < .05}, "skewness %.3f" % (-(3 * 30**.5 / 14) * W / Z**1.5), flush=True)
