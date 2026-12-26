"""The S-shaped case against its known answer: true q(E) from the path without the hidden stirring, less c(E), gives turning points and zeros beforehand. usage: up_known.py <state of the plain path> <state of the hidden one>"""
import pickle, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize_scalar
a, b = (pickle.load(open(f, "rb")) for f in sys.argv[1:3]); g = lambda t, k: np.array([x[k] for x in t["track"]]); true = CubicSpline(np.log(g(a, "energy")), g(a, "q") / g(a, "energy")); c = lambda e: 6.5 * e * np.exp(-(np.log(e / 1.5) / .5)**2); q = lambda e: e * true(np.log(e)) - c(e)
E = g(b, "energy"); m = E <= g(a, "energy").max(); print("states of the hidden path: q off the known curve by at most %.1e of the largest" % (abs(g(b, "q")[m] - q(E[m])).max() / abs(g(b, "q")).max()))
z = [brentq(q, .8, 1.4), brentq(q, 1.5, 2.4)]; print("zeros known", np.round(z, 4), "found", [round(f["energy"], 4) for f in b["fives"]], "off by", ["%.1e" % abs(f["energy"] / k - 1) for f, k in zip(b["fives"], z)])
print("turning points known: largest at %.3f, smallest at %.3f" % (minimize_scalar(lambda e: -q(e), bounds=(.3, 1), method="bounded").x, minimize_scalar(q, bounds=(1, 2.2), method="bounded").x))
