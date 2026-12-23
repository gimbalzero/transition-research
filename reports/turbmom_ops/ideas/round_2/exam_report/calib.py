"""The channel constant that gives zero friction error at 5186 (U_b+ from the file's own integral).  usage: calib.py card"""
import sys

from scipy.optimize import brentq

from common import flows, laws, starter

card = int(sys.argv[1])
if card != 3:
    _, Re, Ub, Reb = flows()["c5186"]
    c0 = laws.HANDED[card]
    f = lambda c: starter.solve("channel", Re, laws.law(card, "channel", c), asked=Reb)[3] / Ub - 1
    c = brentq(f, 0.97 * c0, 1.03 * c0, xtol=1e-7)
    print(f"RESET card {card} {c:.5f} handed {c0} inside bracket {laws.BRACKET[card]}")
