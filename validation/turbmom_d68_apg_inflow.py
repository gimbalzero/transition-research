"""D68 diagnostic (ledger #84), local only, scorer untouched: the Principle and S-A on b1n and m18n, (i) inflow as
scored, (ii) inflow clipped to u <= U_e(x0) (the march's own free stream). dx_frac 0.02 and 0.01. C_f error vs LES at
x 600 / 1500 / 2300."""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402

XS = (600, 1500, 2300)
m = SC.MODELS["principle"]
for case in ("b1n", "m18n"):
    d, nu, x, x0, ue, ya, ua, sa, la, nut0 = SC._apg_inflow(case)
    ue0 = ue(0.0)
    for variant in ("scored", "clipped"):
        u_in = ua.copy() if variant == "scored" else np.minimum(ua, ue0)
        for dx in (0.02, 0.01):
            kw = dict(SC._sig_kw(m), **SC._inflow_kw(m, sa, la))
            h, _ = SG.march(ya, u_in, (max(XS) - x0) / nu, "wall", ue, dx_frac=dx, **kw)
            xm = x0 + np.array([r["x"] for r in h]) * nu
            cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
            ep = [100 * (float(np.interp(xx, xm, cf)) / float(np.interp(xx, x, d["Cf"])) - 1) for xx in XS]
            r = bl.march(u_in, nut0, ya, None, closure="sa", ue=ue, x_end=(max(XS) - x0) / nu, dx_frac=dx, nu_inf=3.0)
            xs_ = x0 + np.array(r["x"]) * nu; cfs = np.array(r["cf"])
            es = [100 * (float(np.interp(xx, xs_, cfs)) / float(np.interp(xx, x, d["Cf"])) - 1) for xx in XS]
            print(f"{case} {variant:7s} dx {dx}: Principle " + " ".join(f"x{xx} {e:+.2f}" for xx, e in zip(XS, ep)) +
                  " | S-A " + " ".join(f"x{xx} {e:+.2f}" for xx, e in zip(XS, es)) +
                  f" | inflow max u/U_e {float(u_in.max()) / ue0:.3f}")
