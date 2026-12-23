"""Step 2: my law against the card's script, at fixed Re_tau, on channel, pipe and plate; and the error at channel 5186 with the handed constant.
usage: compare.py card"""
import sys

import numpy as np

from common import ROOT, flows, laws, my_at_bulk, script_law, starter

card = int(sys.argv[1])
F = flows()


def at(y, S):
    return np.interp([5, 15, 40], y, S)


for kind, Re in (("channel", 150), ("channel", 750), ("channel", 5186), ("pipe", 181), ("pipe", 1000)):
    out = []
    for s, n in ((script_law(card, kind), 4000), (laws.law(card, kind), 4000), (laws.law(card, kind), 8000)):
        y, S, U, Ub = starter.solve(kind, Re, s, n)
        out.append((y, S, Ub))
    a, b, c = out
    dS = np.max(np.abs(np.interp(b[0], a[0], a[1]) - b[1]))
    print(f"CMP card {card} {kind} {Re}: maxdS {dS:.2e}; Ub script/mine-1 {a[2] / b[2] - 1:+.2e}; mine 2n/n-1 {c[2] / b[2] - 1:+.2e};"
          f" S at 5,15,40 mine", np.round(at(b[0], b[1]), 5), "script-mine", np.round(at(a[0], a[1]) - at(b[0], b[1]), 6))

for n in ("0670", "1000"):
    d = np.loadtxt(ROOT / f"data/bl_dns/vel_{n}_dns.prof", comments="%")
    y, tau = d[:, 1], d[:, 12] - d[:, 6]
    h = {"0670": 252.2550, "1000": 359.3794}[n]
    fine = np.unique(np.r_[y, np.linspace(0, y[-1], 6000)])
    tf = np.interp(fine, y, tau)
    a = np.asarray(script_law(card, "plate")(fine, tf, h))
    b = laws.law(card, "plate")(fine, tf, h)
    k = (fine >= 5) & (fine <= 100)
    print(f"CMP card {card} plate {n}: maxdS(5..100) {np.max(np.abs(a - b)[k]):.2e}; S at 10,20,40 mine",
          np.round(np.interp([10, 20, 40], fine, b), 5), "script", np.round(np.interp([10, 20, 40], fine, a), 5))

kind, Re, Ub, Reb = F["c5186"]
for who, s in (("mine", laws.law(card, "channel")), ("script", script_law(card, "channel"))):
    for n in (4000, 8000):
        r = my_at_bulk(kind, Reb, Re, 0.03, s, n)
        print(f"CAL card {card} {who} n={n}: state {r['state']} friction error at 5186", r.get("err"), r.get("err2"))
