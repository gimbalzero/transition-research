"""Result 59, post-hoc diagnostics of the APG rows (not the rule; disclosed as post hoc in R59.md).

For b2n and m18n at the frozen Lambda of turbmom_unify_front.json:
  (a) where W comes from at x = 2300: the share of int|tau| dy inside delta99, 1-1.3 delta99 and beyond;
  (b) variant D1: the turbulent region taken as sigma > 1e-3 sigma_max instead of 1e-12 (a thinner extent);
  (c) variant D2: W evaluated from the stress inside delta99 only.
    python validation/turbmom_unify_front_diag.py   -> .log
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parents[1] / "src"))
import turbmom_unify_front as T  # noqa: E402
from turbmom import sigma as SG  # noqa: E402

lam = json.loads(HERE.with_name("turbmom_unify_front.json").read_text())["lam"]
L = []
P = lambda s="": (print(s, flush=True), L.append(s))
P(f"Result 59 post-hoc APG diagnostics, Lambda = {lam}")
orig = SG.front_length
for case in ("b2n", "m18n"):
    cap = []

    def fl(y, tau, sig, *a, **k):
        r = orig(y, tau, sig, *a, **k); cap.append((y.copy(), tau.copy(), sig.copy())); return r
    SG.front_length = fl
    base = T.job_apg((case, lam))
    SG.front_length = orig
    y, tau, sig = cap[-1]
    d99 = base["outer"]["d99"]
    a = np.abs(tau); tot = np.trapezoid(a, y)
    share = lambda lo, hi: float(np.trapezoid(np.where((y >= lo) & (y < hi), a, 0), y) / tot)
    P(f"== {case}: rule C_f error x=600..2300: " + " ".join(f"{100 * e:+.1f}" for e in base["err"]) + f"   W/delta99 {base['W_d99']:.3f}")
    P(f"   (a) share of int|tau|: y < delta99 {share(0, d99):.3f}, 1-1.3 delta99 {share(d99, 1.3 * d99):.3f}, > 1.3 delta99 {share(1.3 * d99, np.inf):.3f};"
      f" max|tau| beyond 1.3 delta99 / tau_R {a[y > 1.3 * d99].max() / a.max():.3f}")
    SG.FRONT_THR = 1e-3
    d1 = T.job_apg((case, lam))
    SG.FRONT_THR = 1e-12
    P(f"   (b) D1 sigma > 1e-3 max: " + " ".join(f"{100 * e:+.1f}" for e in d1["err"]) + f"   W/delta99 {d1['W_d99']:.3f}")

    def fl2(y, tau, sig, *a, **k):
        # delta99 proxy from the stress: the outermost point where |tau| > 1% of its maximum
        keep = np.abs(tau) > 0.01 * np.abs(tau).max()
        yl = y[np.where(keep)[0].max()]
        return orig(y, np.where(y <= yl, tau, 0.0), sig, *a, **k)
    SG.front_length = fl2
    d2 = T.job_apg((case, lam))
    SG.front_length = orig
    P(f"   (c) D2 W from |tau| > 1% tau_R only: " + " ".join(f"{100 * e:+.1f}" for e in d2["err"]) + f"   W/delta99 {d2['W_d99']:.3f}")
HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
