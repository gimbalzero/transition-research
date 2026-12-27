"""The S-shaped case against its known answer: true q(E) from the path without the hidden stirring, less c(E), gives turning points and zeros beforehand. usage: up_known.py <state of the plain path> <state of the hidden one> [A, 6.5 if not said]   or   up_known.py <state of the plain path> dip <wanted smallest q>: the A that gives it"""
import pickle, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize_scalar
dip = sys.argv[2] == "dip"; a = pickle.load(open(sys.argv[1], "rb")); b = None if dip else pickle.load(open(sys.argv[2], "rb")); A = float(sys.argv[3]) if len(sys.argv) > 3 and not dip else 6.5; g = lambda t, k: np.array([x[k] for x in t["track"]]); true = CubicSpline(np.log(g(a, "energy")), g(a, "q") / g(a, "energy")); c = lambda e, A=A: A * e * np.exp(-(np.log(e / 1.5) / .5)**2); q = lambda e: e * true(np.log(e)) - c(e)
low = lambda A: minimize_scalar(lambda e: e * true(np.log(e)) - c(e, A), bounds=(1, 2.2), method="bounded")
if dip: A = brentq(lambda A: low(A).fun - float(sys.argv[3]), 3, 6); print("A = %.5f: smallest q %.4f at E = %.4f" % (A, low(A).fun, low(A).x)); raise SystemExit
E = g(b, "energy"); m = E <= g(a, "energy").max(); print("states of the hidden path: q off the known curve by at most %.1e of the largest" % (abs(g(b, "q")[m] - q(E[m])).max() / abs(g(b, "q")).max()))
m0 = low(A).x; z = [brentq(q, .5, m0), brentq(q, m0, 2.4)] if q(m0) < 0 else []; b.setdefault("fives", b.get("returns")); print("zeros known", np.round(z, 4), "found", [round(f["energy"], 4) for f in b["fives"]], "off by", ["%.1e" % abs(f["energy"] / k - 1) for f, k in zip(b["fives"], z)])
print("turning points known: largest at %.3f, smallest at %.3f" % (minimize_scalar(lambda e: -q(e), bounds=(.3, 1), method="bounded").x, minimize_scalar(q, bounds=(1, 2.2), method="bounded").x))
