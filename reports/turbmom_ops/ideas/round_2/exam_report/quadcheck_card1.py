"""Card 1 on the plate: the birth average by adaptive quadrature, a third method, against laws.py and the card script."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from common import ROOT, laws, script_law

for n, H in (("0670", 252.2550), ("1000", 359.3794)):
    d = np.loadtxt(ROOT / f"data/bl_dns/vel_{n}_dns.prof", comments="%")
    y, tau = d[:, 1], d[:, 12] - d[:, 6]
    fine = np.unique(np.r_[y, np.linspace(0, y[-1], 6000)])
    tf = np.interp(fine, y, tau)
    T = lambda h: float(np.interp(h, fine, tf, right=0.0))
    g = lambda h: 1 / (1 + 5.5 * (h / H) ** 6)
    h0 = brentq(lambda h: h * np.sqrt(T(h)) - 31.4, 20, 60)
    mine = laws.law(1, "plate")(fine, tf, H)
    theirs = script_law(1, "plate")(fine, tf, H)
    for yy in (10.0, 20.0, 40.0):
        M = max(yy, h0)
        cuts = [M] + [c for c in (60, 120, 200, y[-1], H) if M < c < 2 * H] + [2 * H]
        num = sum(quad(lambda h: g(h) * max(T(h), 0) * 2 / h**3, a, b, limit=400)[0] for a, b in zip(cuts, cuts[1:]))
        den = sum(quad(lambda h: g(h) * 2 / h**3, a, b, limit=400)[0] for a, b in zip(cuts, cuts[1:]))
        th = 0.41 * yy * (1 - np.exp(-yy / 31.4)) * np.sqrt(num / den)
        R = 1 - (1 + 1 / (1.5 * th)) ** -1.5
        S = float(laws.balance(T(yy), (1 - R) / R**2))
        print(f"Q plate {H:.0f} y+ {yy:.0f}: quad {S:.6f} mine {np.interp(yy, fine, mine):.6f} script {np.interp(yy, fine, theirs):.6f}")
