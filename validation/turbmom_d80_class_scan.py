"""D80 class scan (frozen at D80 section 0 before this script ran): can any k-omega-class member get both channel
Re_tau 2000 and plane Couette Re_tau 1975 outer-layer drag inside +/-3% with the inner layer held fixed?

    python validation/turbmom_d80_class_scan.py     # -> turbmom_d80_class_scan.log

Class, box, quantity and outcome rule: reports/turbmom_derivations.md, D80 section 0.  beta from the log-layer
relation kappa^2 = (beta/beta* - alpha) sqrt(beta*) / sigma with kappa = 1/sqrt(2 pi).  Composite construction as in
validation/turbmom_oracle_baumert_inner.py (inner y+ <= 100: plane Couette DNS Re_tau 500, Lee & Moser 2018).
No member is selected or proposed: a pass only says the class is not excluded.
"""
import itertools
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[1] / "src"))
import turbmom_oracle_baumert_inner as O  # noqa: E402
from turbmom import komega, rans1d  # noqa: E402

KAPPA = 1.0 / np.sqrt(2.0 * np.pi)
CAP = 40000
BOX = dict(a=(0.3, 0.4, 0.5, 0.6, 0.7), bs=(0.05, 0.07, 0.09, 1.0 / np.pi**2, 0.12), s=(0.4, 0.6, 0.8, 1.0, 1.3),
           ss=(0.4, 0.6, 0.8, 1.0, 1.3), sd=(0.0, 0.125, 0.25))
ROWS = ("channel2000", "couette1975")


def member(a, bs, s, ss, sd):
    b = bs * (a + KAPPA**2 * s / np.sqrt(bs))
    return dict(a=a, b=b, bs=bs, s=s, ss=ss, sd=sd)


def errs(c, P, yo, Uo, n, y1):
    komega.W06.clear(); komega.W06.update(c)
    out = []
    for name in ROWS:
        p = P[name]
        s = komega.solve(p.geometry, p.Re_tau, model="2006", yp=rans1d.grid(p.Re_tau, n=n, yp_first=y1), iters=CAP)
        if s["iters"] >= CAP or not np.all(np.isfinite(s["U"])):
            return None
        s["geometry"], s["Re_tau"] = p.geometry, p.Re_tau
        out.append(100.0 * rans1d.compare(p, O.composite(s, yo, Uo))["Cf_err"])
    return tuple(out)


def main():
    Lg = []

    def P_(x=""):
        print(x, flush=True); Lg.append(x)

    P = O.profiles()
    yo, Uo = O.couette_oracle()
    P_("D80 class scan. Section 0 of D80 (reports/turbmom_derivations.md) was committed before this script ran.")
    P_(f"box: {dict((k, [round(v, 4) for v in vs]) for k, vs in BOX.items())}; beta from kappa = 1/sqrt(2 pi)")
    P_("quantity: composite drag error % (inner y+ <= 100 from Couette DNS Re_tau 500), rows channel2000 and couette1975")
    P_("")
    res = []
    nfail = 0
    for a, bs, s, ss, sd in itertools.product(*BOX.values()):
        c = member(a, bs, s, ss, sd)
        e = errs(c, P, yo, Uo, 600, 0.05)
        if e is None:
            nfail += 1
            continue
        res.append((c, e))
    P_(f"members: {len(res) + nfail}; converged on both rows: {len(res)}; not converged or non-finite: {nfail}")
    both = [(c, e) for c, e in res if abs(e[0]) <= 3 and abs(e[1]) <= 3]
    P_(f"members with both rows inside +/-3% on the primary grid: {len(both)}")
    # ranked at the printed resolution (0.01 points), ties broken by the member's parameters: the raw key ties at
    # about 6.53% for many members and its order flipped between machine classes (2026-12-20)
    near = sorted(res, key=lambda r: (round(max(abs(r[1][0]), abs(r[1][1])), 2), tuple(sorted(r[0].items()))))[:20]
    P_("")
    P_("20 members nearest to passing (smallest max |error|), rechecked on the second grid (n 1200, first y+ 0.025):")
    P_("| alpha | beta* | sigma | sigma* | sigma_d | beta | channel % (n600 / n1200) | Couette % (n600 / n1200) | both in band on both grids |")
    P_("|---|---|---|---|---|---|---|---|---|")
    npass2 = 0
    for c, e in near:
        e2 = errs(c, P, yo, Uo, 1200, 0.025)
        ok = e2 is not None and all(abs(x) <= 3 for x in e + e2)
        npass2 += ok
        s2 = ("%+.2f" % e2[0], "%+.2f" % e2[1]) if e2 else ("n.c.", "n.c.")
        P_(f"| {c['a']} | {c['bs']:.4f} | {c['s']} | {c['ss']} | {c['sd']} | {c['b']:.4f} | {e[0]:+.2f} / {s2[0]} | "
           f"{e[1]:+.2f} / {s2[1]} | {'yes' if ok else 'no'} |")
    P_("")
    P_("Trade-off: best attainable |Couette error| at each channel error bin (primary grid):")
    P_("| channel error bin % | members | best |Couette error| % | Couette error range % |")
    P_("|---|---|---|---|")
    E = np.array([e for _, e in res])
    for lo in range(-12, 13, 2):
        m = (E[:, 0] >= lo) & (E[:, 0] < lo + 2)
        if m.any():
            P_(f"| [{lo}, {lo + 2}) | {int(m.sum())} | {np.min(np.abs(E[m, 1])):.2f} | {E[m, 1].min():+.2f} to {E[m, 1].max():+.2f} |")
    P_("")
    P_("Direction of each coefficient (mean change of each error per box step, other coefficients averaged):")
    keys = list(BOX)
    C = np.array([[c[k] for k in keys] for c, _ in res])
    for j, k in enumerate(keys):
        vals = sorted(set(C[:, j]))
        mc = [E[C[:, j] == v].mean(axis=0) for v in vals]
        d = (mc[-1] - mc[0]) / (len(vals) - 1)
        P_(f"  {k:3s}: channel {d[0]:+.2f} per step, Couette {d[1]:+.2f} per step "
           f"({'one flat' if min(abs(d[0]), abs(d[1])) < 0.005 else 'opposite directions' if d[0] * d[1] < 0 else 'same directions'})")
        # a slope below the printed resolution has no sign to compare (it flipped -0.00/+0.00 between machine classes, 2026-12-20)
    P_("")
    verdict = ("(Y) NOT EXCLUDED: members pass both rows on both grids (listed above); none is selected or proposed."
               if npass2 else "(N) CLASS STATEMENT (scoped to the box): no member puts both rows inside +/-3%.")
    P_("OUTCOME: " + verdict)
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
