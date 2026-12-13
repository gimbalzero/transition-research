"""fp22: model-free check of statement F2 as frozen in F2_CHECK_FREEZE.md (1f5597e): in the logarithmic layer the
pressure-strain terms are -(4/3), +(2/3), +(2/3) of the dissipation of k. Hoyas & Jimenez channel budgets.
Exits non-zero if the frozen criterion is not met."""
import os
import sys
import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "channel_dns")
LIM = {"uu": -4 / 3, "vv": 2 / 3, "ww": 2 / 3}
out = {}
for re in (550, 950, 2000):
    b = {c: np.loadtxt(os.path.join(D, f"hoyas_jimenez_Re{re}.bal.{c}"), comments="%") for c in LIM}
    y = b["uu"]
    w = (y[:, 1] >= 100) & (y[:, 0] <= 0.2)
    diss = {c: -b[c][w, 2] if np.mean(b[c][w, 2]) < 0 else b[c][w, 2] for c in LIM}   # positive dissipation
    eps = 0.5 * (diss["uu"] + diss["vv"] + diss["ww"])
    r = {c: float(np.mean(b[c][w, 4] / eps)) for c in LIM}
    an = {c: float(np.mean(diss[c] / (2 * eps / 3))) for c in LIM}
    tr = {c: float(np.mean((b[c][w, 5] + b[c][w, 6] + b[c][w, 7]) / (b["uu"][w, 3] if c == "uu" else eps))) for c in LIM}
    pe = float(np.mean(b["uu"][w, 3] / (2 * eps)))
    out[re] = r
    print(f"Re_tau {re}, {int(w.sum())} rows in the window y+ >= 100, y/h <= 0.2")
    print("   pressure-strain over eps:      uu {uu:+.3f} (limit -1.333)   vv {vv:+.3f} (limit +0.667)   ww {ww:+.3f} (limit +0.667)".format(**r))
    print("   dissipation over isotropic:    uu {uu:.3f}   vv {vv:.3f}   ww {ww:.3f}   (limit 1, 1, 1)".format(**an))
    print("   transport: uu over production {uu:+.3f}; vv over eps {vv:+.3f}; ww over eps {ww:+.3f}   (limit 0)".format(**tr))
    print(f"   production of k over dissipation of k: {pe:.3f}   (limit 1)")
ok = True
for c, lim in LIM.items():
    e = [abs(out[re][c] / lim - 1) for re in (550, 950, 2000)]
    good = e[2] <= 0.15 and e[0] > e[1] > e[2]
    ok &= good
    print(f"{c}: distance from the limit {e[0]:.1%}, {e[1]:.1%}, {e[2]:.1%} at 550, 950, 2000: {'PASS' if good else 'FAIL'}")
print("F2 at leading order in these simulations: " + ("HOLDS" if ok else "NOT YET"))
sys.exit(0 if ok else 1)
