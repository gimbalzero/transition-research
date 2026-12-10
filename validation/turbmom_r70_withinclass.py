"""Result 70: within-class test. Does the origin-to-origin spread of the spreading rate follow phi = v'^2/k?

Rule (committed in R70.md, 7b4ff80): R66 Am. 1's law nu_t = C_v v'^2 k/eps (C_v = 0.2111, C = 1.2848), closed-form
integral similarity with the class's measured hats (R66 Am. 1 loaders, imported):
  S = F(phi) = x sqrt(x b^/(g^/C -+ x a^)), x = C_v phi C/m^.
Primary (decisive): S_pred,i = S_ref F(phi_i)/F(phi_ref), reference = the class's experiment (W&M, Bell & Mehta).
Secondary: absolute F(phi_i). Tertiary: S_i/S_ref = phi_i q_i/(phi_ref q_ref) (measured intensity).
phi = int v'^2 / int k over the profile, from digitised MRE fig. 5 and R&M fig. 14 (PCHIP), n = 400 and 800.

    .venv/bin/python validation/turbmom_r70_withinclass.py   -> .log and .json alongside
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r66_amend1 as A  # noqa: E402

LOG, OUT = [], {}
TOL = 0.15
# measured S (data READMEs): plane wake S = beta/2 (MRE README); mixing layer r (R&M README)
CLASSES = {
    "plane wake": dict(csv=ROOT / "data/plane_wake_moser1998/fig5_normal_stresses.csv", x="y_over_b",
                       span=(0.0, 1.5), ref="wm", sign=1,
                       S={"unf": 0.060, "wf": 0.105, "wm": 0.085}, S_alt={"wm": 0.090},
                       names={"unf": "DNS unforced", "wf": "DNS weakly forced", "wm": "Weygandt & Mehta"}),
    "mixing layer": dict(csv=ROOT / "data/mixing_layer_rogers_moser1994/fig14_normal_stresses.csv", x="xi",
                         span=(-5.0, 5.0), ref="BM", sign=-1,
                         S={"TBL": 0.014, "FTBL": 0.014, "GTBL": 0.017, "BM": 0.016}, S_alt={},
                         names={"TBL": "DNS TBL", "FTBL": "DNS FTBL", "GTBL": "DNS GTBL (approx. self-similar)",
                                "BM": "Bell & Mehta"}),
}


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def load(path, xname):
    d = {}
    with open(path) as f:
        rows = [r for r in csv.reader(l for l in f if not l.startswith("#"))]
    hdr, rows = rows[0], rows[1:]
    for c, case, x, v in rows:
        d.setdefault(case, {}).setdefault(c, []).append((float(x), float(v)))
    return d


def phi_case(comp, span, n):
    z = np.linspace(span[0], span[1], n)
    f = {}
    for c in ("u2", "v2", "w2"):
        p = np.array(sorted(comp[c]))
        f[c] = np.clip(PchipInterpolator(p[:, 0], p[:, 1], extrapolate=True)(z), 0, None)
    k = 0.5 * (f["u2"] + f["v2"] + f["w2"])
    return dict(phi_int=float(np.trapezoid(f["v2"], z) / np.trapezoid(k, z)),
                phi_peak=float(f["v2"].max() / k.max()), q=float(np.sqrt(k.max())),
                v2w2_int=float(np.trapezoid(f["v2"], z) / np.trapezoid(f["w2"], z)))


def run(n, nw, verbose):
    res0, _ = A.screen(nw, 400, False)
    Cv, C = res0["Cv"], res0["Cp"]
    F65 = A.R65.flows(nw, 400)
    hats = {"plane wake": F65["plane wake"][0]["hat"], "mixing layer": A.ml_hats(400)[0]}
    dm = res0["dm"]
    out = dict(Cv=Cv, C=C)
    if verbose:
        emit(f"C_v {Cv:.4f}, C {C:.4f} (R66 Am. 1, imported); mixing-layer delta_m,xi {dm:.4f}")
    for cl, spec in CLASSES.items():
        h, sg = hats[cl], spec["sign"]
        data = load(spec["csv"], spec["x"])
        ph = {c: phi_case(data[c], spec["span"], n) for c in spec["S"]}

        def Fabs(p):
            s = A.S_Cv(h, C, Cv * p, sg)[0]
            return 2 * s * dm if cl == "mixing layer" else s

        ref = spec["ref"]
        rows = {}
        for c in spec["S"]:
            p, pr = ph[c]["phi_int"], ph[ref]["phi_int"]
            Fi, Fr = Fabs(p), Fabs(pr)
            ratio = spec["S"][ref] * Fi / Fr
            ratio_pk = spec["S"][ref] * Fabs(ph[c]["phi_peak"]) / Fabs(ph[ref]["phi_peak"])
            tert = spec["S"][ref] * (p * ph[c]["q"]) / (pr * ph[ref]["q"])
            rows[c] = dict(ph[c], S_meas=spec["S"][c], S_ratio=ratio, S_ratio_peak=ratio_pk, S_abs=Fi,
                           S_tert=tert, err_ratio=ratio / spec["S"][c] - 1, err_abs=Fi / spec["S"][c] - 1,
                           err_tert=tert / spec["S"][c] - 1)
        out[cl] = rows
        if verbose:
            emit(f"\n[{cl}] n = {n}; reference = {spec['names'][ref]} (S_meas {spec['S'][ref]})")
            emit(f"{'case':34s} {'phi_int':>7s} {'phi_pk':>6s} {'v2/w2':>6s} {'q':>6s} {'S_meas':>7s} "
                 f"{'ratio':>7s} {'err':>6s} {'abs':>7s} {'err':>6s} {'tert':>7s} {'err':>6s} {'ratio_pk':>8s}")
            for c, r in rows.items():
                emit(f"{spec['names'][c]:34s} {r['phi_int']:7.4f} {r['phi_peak']:6.3f} {r['v2w2_int']:6.3f} "
                     f"{r['q']:6.4f} {r['S_meas']:7.4f} {r['S_ratio']:7.4f} {r['err_ratio']:+6.1%} "
                     f"{r['S_abs']:7.4f} {r['err_abs']:+6.1%} {r['S_tert']:7.4f} {r['err_tert']:+6.1%} "
                     f"{r['S_ratio_peak']:8.4f}")
            # implied exponent: measured d lnS / d ln phi against the closed form's
            for c in spec["S"]:
                if c == ref:
                    continue
                dS = np.log(spec["S"][c] / spec["S"][ref])
                dp = np.log(rows[c]["phi_int"] / rows[ref]["phi_int"])
                dF = np.log(rows[c]["S_ratio"] / spec["S"][ref])
                emit(f"  {spec['names'][c]:32s} ln-ratio: S_meas {dS:+.3f}, phi {dp:+.3f}, "
                     f"measured exponent {dS / dp if abs(dp) > 1e-9 else float('nan'):+.2f}, "
                     f"law exponent {dF / dp if abs(dp) > 1e-9 else float('nan'):+.2f}")
            for c, s in spec["S_alt"].items():
                emit(f"  alternative reference S for {spec['names'][c]} = {s}: ratio-form predictions x {s / spec['S'][c]:.3f}")
    return out


def main():
    emit("Result 70: within-class test of S vs phi = v'^2/k (rule committed in R70.md, 7b4ff80)")
    hi = run(800, 4001, True)
    lo = run(400, 2001, False)
    worst = 0.0
    for cl in CLASSES:
        for c, r in hi[cl].items():
            for key in ("phi_int", "S_ratio", "S_abs"):
                a, b = r[key], lo[cl][c][key]
                if np.isfinite(a) and np.isfinite(b):
                    worst = max(worst, abs(a / b - 1))
    emit(f"\nresolution check (n 800 vs 400, wake hats 4001 vs 2001): worst relative change {worst:.2e} (criterion 2%)")
    verdict = {}
    for cl, spec in CLASSES.items():
        rows = hi[cl]
        ok = all(abs(r["err_ratio"]) <= TOL for r in rows.values() if np.isfinite(r["err_ratio"]))
        fin = all(np.isfinite(r["err_ratio"]) for r in rows.values())
        order_S = sorted(rows, key=lambda c: rows[c]["S_meas"])
        order_p = sorted(rows, key=lambda c: rows[c]["phi_int"])
        verdict[cl] = dict(all_within=bool(ok and fin), ordering_same=order_S == order_p,
                           order_S=order_S, order_phi=order_p)
        emit(f"[{cl}] all cases within 15% (ratio form): {bool(ok and fin)}; S order {order_S}; phi order {order_p}")
    dec = any(v["all_within"] for v in verdict.values())
    emit(f"DECISIVE (one class with all >= 3 cases within 15%): {'PASS' if dec else 'FAIL'}")
    OUT.update(hi=hi, lo=lo, worst=worst, verdict=verdict, decisive=bool(dec))
    p = Path(__file__).with_suffix("")
    p.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    p.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
