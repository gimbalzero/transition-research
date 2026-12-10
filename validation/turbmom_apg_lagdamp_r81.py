"""Result 81, decisive solve: Kays-Moffat lagged Kays-Crawford damping (const Bp_adv 20.59, Cp_lag 4000) against the
principle and Result 73's linear form on the five APG layers, sigma path (tau_hat = momentum-balance flux / tau_w),
C_f = 2 tau_w / U_e^2 against the LES C_f at the same x, on the step-converged pair dx 0.005 / 0.0025.
Then (only if the decisive criterion passes) the bit-identity of the parallel / ZPG / KKH wall rows.
Run: python3 validation/turbmom_apg_lagdamp_r81.py   (writes .log and .json alongside)
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC        # noqa: E402

LOG = []
MODELS = {"principle": dict(closure="principle"),
          "r73": dict(closure="principle", const={"Bp_adv": 20.59}),
          "r81": dict(closure="principle", const={"Bp_adv": 20.59, "Cp_lag": 4000.0})}
DXS = (0.005, 0.0025)


def out(s=""):
    print(s, flush=True); LOG.append(s)


def vals(r):
    return {k: (v[0] if isinstance(v, (tuple, list)) else v) for k, v in r["values"].items()}


def cfg(**kw):
    c = dict(SC.FULL, sim=(), mix=(), walljet=False, wake_march=False)
    c.update(kw)
    return c


def main():
    t0 = time.time()
    res = {}
    for dx in DXS:
        R = SC.score_many(MODELS, mode="full", processes=4, cfg=cfg(par=(), kkh=(), zpg=False, apg_dx=dx))
        for nm in MODELS:
            res[f"{nm}_dx{dx}"] = vals(R[nm])
        out(f"APG rows at dx {dx} done ({time.time() - t0:.0f} s)")
    keys = [k for k in res[f"principle_dx{DXS[0]}"] if k.startswith("apg:")]
    out()
    out("C_f error % (sigma path; LES +-5%). Columns per model: dx 0.005, dx 0.0025, pass (both within 5% and pair within 2%)")
    cnt = {nm: 0 for nm in MODELS}
    worse = []
    for k in keys:
        row = f"  {k:<16s}"
        for nm in MODELS:
            a, b = res[f"{nm}_dx{DXS[0]}"][k], res[f"{nm}_dx{DXS[1]}"][k]
            conv = abs((1 + b / 100) / (1 + a / 100) - 1) < 0.02
            ok = abs(a) <= 5 and abs(b) <= 5 and conv
            if not k.endswith(":600"):
                cnt[nm] += ok
            row += f" | {nm} {a:+7.2f} {b:+7.2f} {'Y' if ok else 'N'}"
        p, r = res[f"principle_dx{DXS[1]}"][k], res[f"r81_dx{DXS[1]}"][k]
        if not k.endswith(":600") and abs(r) - abs(p) > 2.0:
            worse.append(f"{k} ({p:+.2f} -> {r:+.2f})")
        out(row)
    out()
    out("x 1500-2300 rows passing (20): " + ", ".join(f"{nm} {cnt[nm]}/20" for nm in MODELS))
    out(f"rows where R81 |err| exceeds the principle's by > 2 points (dx 0.0025): {worse if worse else 'none'}")
    ok = cnt["r81"] >= 16 and not worse
    out(f"DECISIVE (i): {'PASS' if ok else 'FAIL'} (need >= 16/20 and no row worse than the principle by > 2 points)")
    out(f"elapsed {time.time() - t0:.0f} s")
    Path(__file__).with_suffix(".json").write_text(json.dumps(res, indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
