"""Result 73, step 3: the principle with adverse-gradient damping (const Bp_adv = 20.59, Kays & Crawford 1980) on the
wall rows of the shared scorecard (full-mode grids), at two march steps for the APG layers.
Run: python3 validation/turbmom_apg_damping_r73.py   (writes .log and .json alongside; about 10 min on 4 cores)
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC        # noqa: E402

BADV = 7.1 * 2.9
LOG = []


def out(s=""):
    print(s, flush=True); LOG.append(s)


def vals(r):
    return {k: (v[0] if isinstance(v, (tuple, list)) else v) for k, v in r["values"].items()}


def wall_cfg(**kw):
    c = dict(SC.FULL, sim=(), mix=(), walljet=False, wake_march=False)
    c.update(kw)
    return c


def main():
    t0 = time.time()
    models = {"principle": dict(closure="principle"),
              "r73": dict(closure="principle", const={"Bp_adv": BADV})}
    res = {}
    for name, m in models.items():
        res[name] = vals(SC.score(m, mode="full", cfg=wall_cfg()))
        out(f"{name}: wall rows at full-mode grids done ({time.time() - t0:.0f} s)")
    # second resolution for the APG rows (half the march step)
    res["r73_dx01"] = vals(SC.score(models["r73"], mode="full",
                               cfg=wall_cfg(par=(), kkh=(), zpg=False, apg_dx=0.01)))
    out(f"r73 APG at dx 0.01 done ({time.time() - t0:.0f} s)")
    out()
    out(f"B_adv = {BADV:.2f}. Wall rows: error % (principle -> R73).  'same' = bit-identical")
    keys = [k for k in res["principle"] if k.startswith(("par:", "kkh:", "zpg:", "apg:"))]
    regress, ident, napg, pas_apg = [], 0, 0, 0
    for k in keys:
        a, b = res["principle"][k], res["r73"][k]
        tol = 5.0 if k.startswith("apg:") else 3.0
        line = f"  {k:<22s} {a:+8.2f} -> {b:+8.2f}"
        if a == b:
            ident += 1; line += "  same"
        if k.startswith("apg:"):
            c = res["r73_dx01"][k]
            conv = abs((1 + c / 100) / (1 + b / 100) - 1) < 0.02
            ok = abs(b) <= tol and abs(c) <= tol and conv
            line += f" | dx0.01 {c:+7.2f} conv {'Y' if conv else 'N'} pass {'Y' if ok else 'N'}"
            if not k.endswith(":600"):
                napg += 1; pas_apg += ok
        if abs(a) <= tol and abs(b) - abs(a) > 0.5:
            regress.append(k)
        out(line)
    out()
    nonapg = [k for k in keys if not k.startswith("apg:")]
    same_nonapg = sum(res["principle"][k] == res["r73"][k] for k in nonapg)
    out(f"non-APG wall rows bit-identical: {same_nonapg}/{len(nonapg)}")
    out(f"DECISIVE: APG x 1500-2300 rows passing (+-5%, both steps, converged within 2%): {pas_apg}/{napg} (need >= 12)")
    out(f"criterion 2 (no passing wall row regresses > 0.5 pt): {'met' if not regress else 'MISSED: ' + ', '.join(regress)}")
    # convergence check of the decisive count (disclosed after the committed criterion was evaluated): dx 0.005
    res["r73_dx005"] = vals(SC.score(models["r73"], mode="full",
                                cfg=wall_cfg(par=(), kkh=(), zpg=False, apg_dx=0.005)))
    out()
    out("Step-convergence check (added after the decisive count): R73 APG error % at dx 0.02 / 0.01 / 0.005")
    n2 = 0
    for k in keys:
        if not k.startswith("apg:"):
            continue
        b, c, d = res["r73"][k], res["r73_dx01"][k], res["r73_dx005"][k]
        conv = abs((1 + d / 100) / (1 + c / 100) - 1) < 0.02
        ok = abs(c) <= 5 and abs(d) <= 5 and conv
        if not k.endswith(":600"):
            n2 += ok
        out(f"  {k:<22s} {b:+7.2f} {c:+7.2f} {d:+7.2f}  conv(0.01/0.005) {'Y' if conv else 'N'} pass {'Y' if ok else 'N'}")
    out(f"APG x 1500-2300 rows passing on the dx 0.01/0.005 pair: {n2}/{napg}")
    res["principle_dx01"] = vals(SC.score(models["principle"], mode="full",
                                     cfg=wall_cfg(par=(), kkh=(), zpg=False, apg_dx=0.01)))
    res["principle_dx005"] = vals(SC.score(models["principle"], mode="full",
                                      cfg=wall_cfg(par=(), kkh=(), zpg=False, apg_dx=0.005)))
    n0 = 0
    out("Baseline at the same steps: principle APG error % at dx 0.01 / 0.005")
    for k in keys:
        if k.startswith("apg:"):
            c, d = res["principle_dx01"][k], res["principle_dx005"][k]
            ok = abs(c) <= 5 and abs(d) <= 5 and abs((1 + d / 100) / (1 + c / 100) - 1) < 0.02
            n0 += ok and not k.endswith(":600")
            out(f"  {k:<22s} {c:+7.2f} {d:+7.2f} pass {'Y' if ok else 'N'}")
    out(f"principle APG x 1500-2300 rows passing on the dx 0.01/0.005 pair: {n0}/{napg}")
    # amendment 2 (parent's numerics warning): step-converged pair dx 0.005 / 0.0025, both models, same path
    # (sigma.march, principle closure, tau_hat = momentum-balance flux / tau_w)
    out()
    out("Amendment 2: dx 0.005 / 0.0025 pair (sigma path, tau_hat from the momentum-balance flux), both models")
    cnt = {}
    for nm in ("principle", "r73"):
        res[nm + "_dx0025"] = vals(SC.score(models[nm], mode="full",
                                          cfg=wall_cfg(par=(), kkh=(), zpg=False, apg_dx=0.0025)))
    for k in keys:
        if not k.startswith("apg:"):
            continue
        row = f"  {k:<22s}"
        for nm in ("principle", "r73"):
            c, d = res[nm + "_dx005"][k], res[nm + "_dx0025"][k]
            conv = abs((1 + d / 100) / (1 + c / 100) - 1) < 0.02
            ok = abs(c) <= 5 and abs(d) <= 5 and conv
            cnt[nm] = cnt.get(nm, 0) + (ok and not k.endswith(":600"))
            row += f" | {nm} {c:+7.2f} {d:+7.2f} {'Y' if ok else 'N'}"
        out(row)
    out(f"x 1500-2300 rows passing on dx 0.005/0.0025: principle {cnt['principle']}/{napg}, R73 {cnt['r73']}/{napg}")
    out(f"elapsed {time.time() - t0:.0f} s")
    Path(__file__).with_suffix(".json").write_text(json.dumps(res, indent=1))
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
