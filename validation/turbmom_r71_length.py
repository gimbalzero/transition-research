"""Result 71: is the carried memory an eddy length? One length, one constant, within class and across classes.

Rule (committed in R71.md, 329b6be): nu_t = C sqrt(k) L (or C v' L), L/width universal, constant on the plane wake.
Candidates L_nu = nu_t/sqrt(k) (R64's M), L_nu' = nu_t/v' = M/sqrt(phi), L_eps = k^1.5/eps (constant C_mu).
(i)  within class (R70's digitised MRE fig. 5 and R&M fig. 14, equal mean shape): S_pred = S_ref q_i/q_ref (L_nu),
     S_ref v'_i/v'_ref (L_nu'); reference = the class's experiment.
(ii) across classes: S_pred/S_meas = (len/L_w)_pw/(len/L_w)_i; mixing-layer width delta_omega/2 (and y75-y25).
Two resolutions: (n 400, wake 2001, jets/ML 400) and (n 800, wake 4001, jets/ML 800).

    python3 validation/turbmom_r71_length.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r65_cmu_state as R65  # noqa: E402
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_r70_withinclass as R70  # noqa: E402
import turbmom_round_wake_budget as R64  # noqa: E402

LOG, OUT = [], {}
TOL = 0.15
trap = R66.trap


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def scales(comp, span, n):
    z = np.linspace(span[0], span[1], n)
    f = {c: np.clip(PchipInterpolator(*np.array(sorted(comp[c])).T, extrapolate=True)(z), 0, None)
         for c in ("u2", "v2", "w2")}
    k = 0.5 * (f["u2"] + f["v2"] + f["w2"])
    L = span[1] - span[0]
    return dict(q_pk=float(np.sqrt(k.max())), q_int=float(np.sqrt(trap(k, z) / L)),
                v_pk=float(np.sqrt(f["v2"].max())), v_int=float(np.sqrt(trap(f["v2"], z) / L)))


def within(n):
    out = {}
    for cl, spec in R70.CLASSES.items():
        data = R70.load(spec["csv"], spec["x"])
        sc = {c: scales(data[c], spec["span"], n) for c in spec["S"]}
        ref, S = spec["ref"], spec["S"]
        rows = {}
        for c in S:
            r = dict(sc[c], S_meas=S[c])
            for key in ("q_pk", "q_int", "v_pk", "v_int"):
                p = S[ref] * sc[c][key] / sc[ref][key]
                r["S_" + key], r["err_" + key] = p, p / S[c] - 1
                r["Lw_" + key] = S[c] / sc[c][key]          # len/L_w up to the class's shape factor m^
            rows[c] = r
        out[cl] = rows
    return out


def ml_metrics(n):
    z, U, dU, uv, k, v2 = R66.mixing_layer(n)
    ad = np.abs(dU)
    nut = uv / np.maximum(ad, 1e-12)
    m = uv >= R64.MASK * uv.max()
    Lw = 0.5 / ad.max()                                       # delta_omega/2
    Uc = np.clip(U, 0, 1)
    i = np.argsort(Uc)
    Lw2 = abs(float(np.interp(0.75, Uc[i], z[i]) - np.interp(0.25, Uc[i], z[i])))
    P = trap(uv * ad, z)
    dm = trap(Uc * (1 - Uc), z)
    A = R66.R_BM * (1 - R66.LAM) / (0.5 * (1 + R66.LAM)) / dm * trap((R66.LAM / (1 - R66.LAM) + U) * k, z)
    eps = P - A
    Mraw = float(np.median((nut / np.sqrt(np.maximum(k, 1e-12)))[m]))
    Le = trap(k ** 1.5, z) / eps
    phi = trap(v2, z) / trap(k, z)
    return dict(Lw=Lw, Lw2=Lw2, M=Mraw / Lw, M2=Mraw / Lw2, Leps=Le / Lw, Leps2=Le / Lw2, phi=phi, P_eps=P / eps)


def across(nw, nj):
    F = R65.flows(nw, nj)
    ph = {fl: R66.free_shear(nw, nj)[fl]["v2k_int"] for fl in ("plane wake", "plane jet", "round jet", "mixing layer")}
    rows = {}
    for fl in ("plane wake", "plane jet", "round jet"):
        mt = F[fl][0]
        rows[fl] = dict(M=mt["M"], Leps=mt["Leps_over_L"], phi=ph[fl], P_eps=mt["P_over_eps"])
    ml = ml_metrics(nj)
    rows["mixing layer (delta_w/2)"] = dict(M=ml["M"], Leps=ml["Leps"], phi=ml["phi"], P_eps=ml["P_eps"])
    rows["mixing layer (y75-y25)"] = dict(M=ml["M2"], Leps=ml["Leps2"], phi=ml["phi"], P_eps=ml["P_eps"])
    for ck in (1.0, 1.25, 1.5):
        Fr = R65.flows(nw, nj, ck)
        for nm in ("round wake disk", "round wake DNS"):
            mt = Fr[nm][0]
            rows[f"{nm} k/u'2={ck}"] = dict(M=mt["M"], Leps=mt["Leps_over_L"], phi=float("nan"),
                                             P_eps=mt["P_over_eps"])
    for r in rows.values():
        r["Lnu"] = r["M"]
        r["Lnup"] = r["M"] / np.sqrt(r["phi"])
        r["Cmu"] = r["M"] / r["Leps"]                        # nu_t eps/k^2: L_eps closure holds it fixed
    pw = rows["plane wake"]
    for r in rows.values():
        r["err_Lnu"] = pw["Lnu"] / r["Lnu"] - 1                 # S_pred/S_meas - 1
        r["err_Lnup"] = pw["Lnup"] / r["Lnup"] - 1
        r["err_Leps"] = pw["Cmu"] / r["Cmu"] - 1
    return rows


def main():
    emit("Result 71: one eddy length, one constant (rule committed in R71.md, 329b6be)")
    W = {res: within(n) for res, n in (("hi", 800), ("lo", 400))}
    X = {res: across(nw, nj) for res, nw, nj in (("hi", 4001, 800), ("lo", 2001, 400))}
    worst = 0.0
    for cl in W["hi"]:
        for c, r in W["hi"][cl].items():
            for kk, v in r.items():
                if kk.startswith(("S_", "q_", "v_")):
                    worst = max(worst, abs(v / W["lo"][cl][c][kk] - 1))
    for fl, r in X["hi"].items():
        for kk in ("Lnu", "Lnup", "Leps", "Cmu"):
            if np.isfinite(r[kk]):
                worst = max(worst, abs(r[kk] / X["lo"][fl][kk] - 1))
    w, x = W["hi"], X["hi"]

    emit("\n== (i) Within class (R70's digitised cases; equal mean shape assumed: no uv per case) ==")
    emit("S_pred = S_ref x scale_i/scale_ref: q = sqrt(k) (L_nu fixed), v' (L_nu' fixed); pk = peak, int = profile mean")
    within_pass = {}
    for cl, rows in w.items():
        names = R70.CLASSES[cl]["names"]
        emit(f"\n[{cl}] reference {names[R70.CLASSES[cl]['ref']]}")
        emit(f"{'case':34s} {'S_meas':>6s} {'q_pk':>6s} {'v_pk':>6s} {'S(q_pk)':>8s} {'err':>6s} {'S(q_int)':>8s} "
             f"{'err':>6s} {'S(v_pk)':>8s} {'err':>6s} {'S(v_int)':>8s} {'err':>6s}")
        for c, r in rows.items():
            emit(f"{names[c]:34s} {r['S_meas']:6.4f} {r['q_pk']:6.4f} {r['v_pk']:6.4f} "
                 + " ".join(f"{r['S_' + k]:8.4f} {r['err_' + k]:+6.1%}" for k in ("q_pk", "q_int", "v_pk", "v_int")))
        for key in ("q_pk", "q_int", "v_pk", "v_int"):
            within_pass[(cl, key)] = all(abs(r["err_" + key]) <= TOL for r in rows.values())
        sp = lambda f: max(f(r) for r in rows.values()) / min(f(r) for r in rows.values())
        emit(f"  spread (max/min) across cases: S {sp(lambda r: r['S_meas']):.3f}; sqrt(k) pk {sp(lambda r: r['q_pk']):.3f}"
             f" int {sp(lambda r: r['q_int']):.3f}; v' pk {sp(lambda r: r['v_pk']):.3f} int {sp(lambda r: r['v_int']):.3f}")
        emit(f"  -> length L_nu/L_w ~ S/sqrt(k): pk {sp(lambda r: r['Lw_q_pk']):.3f}, int {sp(lambda r: r['Lw_q_int']):.3f};"
             f"  L_nu'/L_w ~ S/v': pk {sp(lambda r: r['Lw_v_pk']):.3f}, int {sp(lambda r: r['Lw_v_int']):.3f}")
    emit("\nwithin-class pass (every case of the class within 15%):")
    for (cl, key), v in within_pass.items():
        emit(f"  {cl:13s} {key:6s} {v}")
    wi = {"Lnu": all(within_pass[(cl, "q_pk")] for cl in w), "Lnup": all(within_pass[(cl, "v_pk")] for cl in w),
          "Leps": None}

    emit("\n== (ii) Across classes (constant fixed on the plane wake; S_pred/S_meas - 1) ==")
    emit(f"{'flow':34s} {'L_nu/Lw':>7s} {'err':>7s} {'L_nu`/Lw':>8s} {'err':>7s} {'Leps/Lw':>7s} {'Cmu':>6s} {'err':>7s} {'P/eps':>6s}")
    for fl, r in x.items():
        emit(f"{fl:34s} {r['Lnu']:7.4f} {r['err_Lnu']:+7.1%} {r['Lnup']:8.4f} {r['err_Lnup']:+7.1%} "
             f"{r['Leps']:7.4f} {r['Cmu']:6.4f} {r['err_Leps']:+7.1%} {r['P_eps']:6.3f}")
    counted = ("plane jet", "round jet", "mixing layer (delta_w/2)")
    xi = {k: all(abs(x[fl]["err_" + k]) <= TOL for fl in counted) for k in ("Lnu", "Lnup", "Leps")}
    emit(f"\nacross-class pass (plane jet, round jet, mixing layer delta_w/2 within 15%): {xi}")
    emit(f"within-class pass (both classes, peak scales): {wi}")
    dec = {k: bool(xi[k] and wi[k]) for k in xi}
    emit(f"\nresolution check (n 800/400; wake 4001/2001; jets/ML 800/400): worst relative change {worst:.2e} "
         f"(criterion 2%) -> {'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")
    emit(f"DECISIVE (one length passes (i) AND (ii)): {'PASS' if any(dec.values()) else 'FAIL'}  per length {dec}")
    OUT.update(within=W, across=X, worst=worst, within_pass={f"{a}|{b}": v for (a, b), v in within_pass.items()},
               across_pass=xi, decisive=dec)
    p = Path(__file__).with_suffix("")
    p.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    p.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
