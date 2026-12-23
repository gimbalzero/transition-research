"""W4 for one card, two codes; the data side by the file's shear column and by differentiating its mean velocity.  usage: w4.py card [constant|handed]"""
import sys

import numpy as np

from common import ROOT, flows, laws, script_law, starter

card = int(sys.argv[1])
const = None if len(sys.argv) < 3 or sys.argv[2] == "handed" else float(sys.argv[2])
_, R, _, _ = flows()["c5186"]
lm = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
H = {"0670": 252.2550, "1000": 359.3794}


def mean_ln(yz, a_y, a, b_y, b):
    return float(np.mean(np.log(np.interp(yz, a_y, a) / np.interp(yz, b_y, b))))


variants = [("mine", {}), ("script", {})] + ([("mine", dict(upper="H"))] if card == 1 else [])
for who, mv in variants:
    make = (lambda g: laws.law(card, g, const, **mv)) if who == "mine" else (lambda g: script_law(card, g, const))
    yc, Sc, _, _ = starter.solve("channel", R, make("channel"))
    for n, h in H.items():
        d = np.loadtxt(ROOT / f"data/bl_dns/vel_{n}_dns.prof", comments="%")
        y, U, tau, Sd = d[:, 1], d[:, 2], d[:, 12] - d[:, 6], d[:, 12]
        out = []
        for points, fine_n in ((31, 6000), (301, 6000), (31, 12000)):
            yz = np.linspace(10, 40, points)
            fine = np.unique(np.r_[y, np.linspace(0, y[-1], fine_n)])
            Sm = np.asarray(make("plate")(fine, np.interp(fine, y, tau), h))
            model = mean_ln(yz, fine, Sm, yc, Sc)
            data = mean_ln(yz, y, Sd, lm[:, 1], lm[:, 3])
            dU = mean_ln(yz, y, np.gradient(U, y), lm[:, 1], np.gradient(lm[:, 2], lm[:, 1]))
            out.append((model - data, model - dU, model, data))
        miss = out[0][0]
        state = "dead" if abs(miss) > 0.051 else "held" if abs(miss) < 0.017 else "undecided"
        print(f"W4 card {card} {who} {mv or ''} const {const or 'handed'} plate {H[n]:.0f}: miss {miss:+.5f} {state};"
              f" model {out[0][2]:+.5f} data {out[0][3]:+.5f}; 301 points {out[1][0]:+.5f}; finer grid {out[2][0]:+.5f};"
              f" data from dU/dy {out[0][1]:+.5f}")
