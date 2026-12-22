"""ASBM reading R4: the test of reports/turbmom_ops/b1d/asbm_r4_test.md, committed before this was run.

Fig. 5.1 (homogeneous shear in a rotating frame, TF-85 eqs. 5.1-5.5 at equilibrium), then, for the forms that pass, the
fixed channel.  No frozen row is solved.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
from turbmom import b1d_asbm as B  # noqa: E402
from turbmom_b1d_asbm_published import at, channel  # noqa: E402

FORMS = {"A": dict(fexp=0.0, ct_with_f=False), "B1": dict(fexp=1.0 / 6.0, ct_with_f=True),
         "B2": dict(fexp=1.0, ct_with_f=True), "C": dict(fexp=1.0 / 6.0, ct_with_f=False),
         "D": dict(fexp=1.0, ct_with_f=False)}
FIG51 = ((0.3, 3.11), (0.6, 3.27), (0.8, 3.61), (1.0, 4.14))
TOL51 = 0.06


def equilibrium(ef, o):
    """all equilibria of eqs. 5.1-5.2 at unit shear: (P/eps, tau) with d(w2)/dt = 0 and tau = k/eps = 1/(F w)."""
    tau = np.concatenate((np.linspace(0.2, 20, 4000), np.linspace(20.05, 200, 2000)))
    s = B.closure(np.ones_like(tau), 1.0, ef, tau, 1.0)
    F = B.CEPS * np.clip(3 * s["fd"], 1e-12, None) ** o["fexp"]
    C0 = B.CT - 9 * s["rdf"] * B.CP
    if o["ct_with_f"]:
        C0 = C0 * F / B.CEPS
    g = s["f12"] * tau * F - C0
    out = []
    for i in np.nonzero(np.diff(np.sign(g)) != 0)[0]:
        t = tau[i] - g[i] * (tau[i + 1] - tau[i]) / (g[i + 1] - g[i])
        r12 = float(B.closure(1.0, 1.0, ef, t, 1.0)["r12"])
        out.append((-2 * r12 * t, t))
    return out


def main():
    print(f"1. fig. 5.1, P/eps at eta_f (tolerance {TOL51}); number of equilibria in brackets where not one")
    print("   report " + " ".join(f"{v:6.2f}" for _, v in FIG51))
    passed = []
    for name, o in FORMS.items():
        vals, ok = [], True
        for ef, rep in FIG51:
            roots = equilibrium(ef, o)
            v = roots[0][0] if roots else float("nan")
            vals.append(f"{v:6.2f}" + (f"[{len(roots)}]" if len(roots) != 1 else ""))
            ok = ok and bool(roots) and abs(v - rep) <= TOL51
        print(f"   {name:6s} " + " ".join(vals) + ("   pass" if ok else "   fail"))
        if ok:
            passed.append(name)
    print(f"2. fixed channel, forms that pass 1: {', '.join(passed) or 'none'}")
    final = []
    for name in passed:
        s590, _ = channel(590, opts=FORMS[name])
        s385, _ = channel(385, opts=FORMS[name])
        checks = []
        for y, vals in ((100, (1.71, 1.29, 1.075, 0.81)), (200, (1.50, 1.11, 0.935, 0.63)),
                        (300, (1.30, 0.995, 0.828, 0.475)), (400, (1.09, 0.892, 0.758, 0.31))):
            checks += [("fig 5.3", q, y, v, at(s590, q, y), 0.03) for q, v in zip(("u'", "w'", "v'", "-uv"), vals)]
        for y, vals in ((100, (0.504, 0.205, 0.292, -0.142)), (200, (0.496, 0.208, 0.298, -0.140)),
                        (306, (0.429, 0.244, 0.326, -0.100))):
            checks += [("fig 5.4a", q, y, v, at(s385, q, y), 0.015) for q, v in zip(("r11", "r22", "r33", "r12"), vals)]
        checks += [("fig 5.2", "U", y, v, at(s590, "U", y), 0.25) for y, v in ((30, 13.2), (100, 16.5))]
        bad = [c for c in checks if abs(c[4] - c[3]) > c[5]]
        print(f"   {name}: {len(checks) - len(bad)} of {len(checks)} stations within tolerance")
        for fig, q, y, v, got, tol in bad:
            print(f"      {fig} {q} y+ {y}: report {v:.3f} code {got:.3f} (tolerance {tol})")
        for fig in ("fig 5.3", "fig 5.4a", "fig 5.2"):
            d = max((abs(c[4] - c[3]), c[1], c[2]) for c in checks if c[0] == fig)
            print(f"      {fig}: largest difference {d[0]:.3f} ({d[1]} y+ {d[2]})")
        print(f"      U+ y+ 100 {at(s590, 'U', 100):.3f}")
        if not bad:
            final.append(name)
    print(f"3. forms that pass both: {', '.join(final) or 'none'}")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
