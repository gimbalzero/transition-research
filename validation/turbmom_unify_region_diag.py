"""Result 56, POST-HOC diagnostics of the failing APG rows (not the rule; labelled as diagnostics).
Two variants on the frozen Lambda, for b2n and m18n, marched as in turbmom_unify_region.py:
  V1  the LES inflow above its delta99 replaced by U_e(x0) (removes the irrotational outer shear that the
      front-free rule turns into turbulence);
  V2  V1 and tau_hat = 1 in the wall branch (removes the forcing-set stress rise of amendment 1).
    python validation/turbmom_unify_region_diag.py -> .log
"""
import json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import sigma as SG, bl  # noqa: E402

LAM = json.loads(HERE.with_name("turbmom_unify_region.json").read_text())["lam"]
XS = [600, 900, 1200, 1500, 1800, 2100, 2300]


def run(args):
    case, var = args
    if var == "V2":
        orig = SG.region_nut
        def patched(*a, **k):
            if k.get("tau_hat") is not None:
                k["tau_hat"] = np.ones_like(k["tau_hat"])
            return orig(*a, **k)
        SG.region_nut = patched
    d = np.load(HERE.parents[1] / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - 347.0))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    ue = lambda xs: float(np.interp(x0 + xs * nu, x, d["Ue"]))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    ua[ya > d["delta99"][i0] / nu] = ue(0.0)
    h, f = SG.march(ya, ua, (2300 - x0) / nu, "wall", ue, closure="region", lam=LAM, dx_frac=0.02)
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    u = f["u"]; y = f["y"]; U = ue((2300 - x0) / nu); k = int(np.argmax(u >= 0.99 * U))
    return dict(err=[float(np.interp(xx, xm, cf) / np.interp(xx, x, d["Cf"]) - 1) for xx in XS],
                W_d99=h[-1]["W"] / y[k], umax=float(u.max() / U))


if __name__ == "__main__":
    jobs = [(c, v) for c in ("b2n", "m18n") for v in ("V1", "V2")]
    with Pool(4) as p:
        R = p.map(run, jobs)
    L = [f"POST-HOC APG diagnostics (Lambda = {LAM}, frozen); C_f error vs LES at x = " + " ".join(map(str, XS))]
    for (c, v), r in zip(jobs, R):
        L.append(f"  {c:5s} {v}: " + " ".join(f"{100 * e:+6.1f}%" for e in r["err"])
                 + f"   x = 2300: W/delta99 {r['W_d99']:.3f}, max u/U_e {r['umax']:.3f}")
    print("\n".join(L)); HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
