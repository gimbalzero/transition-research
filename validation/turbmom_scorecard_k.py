"""Scorecard of the K-series with baselines on every row (infra task reports/turbmom_ops/infra_scorecard_baselines.md).

Models (src/turbmom/scorecard.py; nothing new in the physics, no constant changed):
  baselines  the principle, Wilcox k-omega 2006, Spalart-Allmaras (sa.solve, bl.march 'sa', sigma.march/similarity 'sa')
  K-series   Result 74 constants (free shear as Result 74; walls D7), K1 (Result 96), K2 (Result 97) with its outer
             cap Lambda_c = c x width as an explicit parameter (none adopted): c 1.0 and 1.65 (Phi from the undamped
             Lambda, primary) and c 1.0 (Phi from the damped Lambda, reading B)
Rows: every row of scorecard.ROWS (full mode, the published grids) plus scorecard.ROWS_K: the high-Re boundary
layer at Re_theta 15000/27000/50000 against Result 95's target (C_f +-1.5%, H +-2%) and the co-flow mixing layers'
r_m (0.014-0.022).  Each model is run twice: the primary configuration and a coarse one (every grid/step about
halved); a number is grid-converged if the two agree within 2% (error rows: on 1 + error, i.e. on C_f, Re_tau...).
'discriminating' marks the rows k-omega 2006 fails (outside the band, or no value).

    python validation/turbmom_scorecard_k.py [--jobs 2]   -> .log, .json   (UNIFY_FRESH caches are not used)
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import scorecard as SC  # noqa: E402

HERE = Path(__file__).resolve()
V = HERE.parent
MODELS = {"Principle": "principle", "k-w 2006": "komega", "S-A": "sa", "R74 consts": "r74", "K1": "k1",
          "K2 c1.0": SC.k2(1.0), "K2 c1.65": SC.k2(1.65), "K2B c1.0": SC.k2(1.0, damped=True)}
BASE = ("Principle", "k-w 2006", "S-A")
ROWS = SC.ROWS_ALL
FLAGS = dict(zpghi=True, mix_rm=True)
PRIMARY = dict(SC.KL_CFG, **FLAGS)
COARSE = dict(FLAGS, par_n=200, kkh_n=601, zpg_dx=0.04, apg_dx=0.04, sim_n=501, mix_n=401, mix_dx=0.02, wj_dx=0.01,
              wm_dx=0.02, kl_n=800, kl_sim_n=1001, kl_mix=(1201, 2401), zhi_n=320, zhi_dx=0.02)
CONV = 0.02


def spec(m):
    return SC.MODELS[m] if isinstance(m, str) else m


def grid_ok(row, a, b):
    if a is None or b is None or not (np.isfinite(a) and np.isfinite(b)):
        return None
    if "error %" in row.quantity:
        return abs((1 + a / 100) / (1 + b / 100) - 1) <= CONV
    return abs(a / b - 1) <= CONV


def cell(row, t, ok):
    if t["value"] is None:
        return "–"
    s = SC._fmt(row, t["value"]) + ("*" if t["note"] else "") + ("" if ok is not False else "†")
    return s + (" ✓" if t["passed"] else " ✗")


# ------------------------------------------------------------------------------------------------
# published K-series numbers (Results 74, 96, 97 json) mapped onto row keys, in the row's units
# ------------------------------------------------------------------------------------------------
def _ub_to_drag(e_ub):
    return 100 * ((1 + e_ub / 100) ** -2 - 1)


def published():
    J = lambda n: json.loads((V / f"{n}.json").read_text())
    P = {k: {} for k in MODELS}
    d96 = J("turbmom_r96_ducts")
    for nm, r in d96["rows"].items():
        if nm != "channel180":                                   # the scorecard's channel row is Re_tau 186
            P["K1"][f"par:{nm}"] = _ub_to_drag(r["err"])
    for nm, (e1, _) in d96["couette"].items():
        P["K1"][f"par:{nm}"] = _ub_to_drag(e1)
    f96 = J("turbmom_r96_freeshear")
    for k in ("plane_jet", "round_jet", "plane_wake"):
        P["K1"][f"S:{k}"] = f96[k]["S"]
    for r, q in J("turbmom_r96_mixing").items():
        P["K1"][f"rm:mix{float(r):g}"] = q["rm"]
    for t, q in J("turbmom_r96_bl").items():
        if int(t) in SC.BHI_RT:
            P["K1"][f"bhi:cf:{t}"], P["K1"][f"bhi:H:{t}"] = q["cf"], q["H"]
    f97 = J("turbmom_r97_freeshear"); m97 = J("turbmom_r97_mixing"); d97 = J("turbmom_r97_ducts")
    for lab in ("K2 c1.0", "K2 c1.65", "K2B c1.0"):
        for k in ("plane_jet", "round_jet", "plane_wake"):
            P[lab][f"S:{k}"] = f97[k]["S"]
        for r, q in m97.items():
            P[lab][f"rm:mix{float(r):g}"] = q["rm"]
    for key, r in d97.items():                                   # caps 1.0 1.5 2.0 2.5: the c 1.0 entry
        if ":" in key and isinstance(r, dict) and "err" in r:
            rd, nm = key.split(":")
            P["K2 c1.0" if rd == "primary" else "K2B c1.0"][f"par:{nm}"] = _ub_to_drag(r["err"][0])
    for lab, name in (("K2 c1.0", "turbmom_r97_bl"), ("K2B c1.0", "turbmom_r97_bl_b")):
        q = J(name)["c1.0"]
        for i, t in enumerate((4000, 8000, 15000, 27000, 50000)):
            if t in SC.BHI_RT:
                P[lab][f"bhi:cf:{t}"], P[lab][f"bhi:H:{t}"] = q["cf"][i], q["H"][i]
    r74 = J("turbmom_r74_kwidth")
    P["R74 consts"].update({"S:plane_jet": r74["S"]["plane jet"], "S:round_jet": r74["S"]["round jet"],
                            "S:plane_wake": r74["S"]["plane wake (cal.)"]})
    for r, q in r74["ML"].items():
        P["R74 consts"][f"rm:mix{float(r):g}"] = q["rm"]
        P["R74 consts"][f"S:mix{float(r):g}"] = q["S"]
    return P


def same(a, b):
    return abs(a - b) <= max(0.1, 0.01 * max(abs(a), abs(b))) + 1e-9      # tools/verify_logs.py tolerance


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    models = {lab: (m if isinstance(m, str) else dict(m)) for lab, m in MODELS.items()}
    res = SC.score_many(models, mode="full", processes=a.jobs, cfg=PRIMARY, rows=ROWS)
    crs = SC.score_many(models, mode="full", processes=a.jobs, cfg=COARSE, rows=ROWS)
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    labs = list(MODELS)
    T = {lab: {t["row"].key: t for t in res[lab]["table"]} for lab in labs}
    Tc = {lab: {t["row"].key: t for t in crs[lab]["table"]} for lab in labs}
    G = {lab: {r.key: grid_ok(r, T[lab][r.key]["value"], Tc[lab][r.key]["value"]) for r in ROWS} for lab in labs}
    disc = {r.key: not T["k-w 2006"][r.key]["passed"] for r in ROWS}
    P("K-series scorecard with baselines (src/turbmom/scorecard.py): the same rows, data and targets for every model")
    for lab in labs:
        P(f"  {lab:10s} = {spec(MODELS[lab])}")
    P("primary configuration: scorecard full mode (the published grids) + " + json.dumps(PRIMARY, sort_keys=True))
    P("coarse configuration (grid check): full mode + " + json.dumps(COARSE, sort_keys=True))
    P(f"pass: inside the band; DNS +-{SC.TOL_DNS:g}% and LES +-{SC.TOL_LES:g}% are harness tolerances; high-Re BL C_f +-1.5%, H +-2% (Result 95)")
    P("cell: value, * = a solver stop test was not met, † = primary and coarse differ by more than 2%, ✓/✗ = inside/outside;"
      " – = no solver on this path (see notes)")
    P("discriminating = k-w 2006 fails the row (outside the band or no value)")
    P("")
    P("1. Every row (primary configuration)")
    P("")
    P("| Row | Quantity | Target | discriminating | " + " | ".join(labs) + " |")
    P("|---|---|---|---|" + "---|" * len(labs))
    for r in ROWS:
        tgt = r.target if r.target not in ("DNS", "LES", "oil film", "H fit") else f"{r.target} (±{r.hi:g}%)"
        P(f"| {r.flow}, {r.case} | {r.quantity} | {tgt} | {'yes' if disc[r.key] else 'no'} | "
          + " | ".join(cell(r, T[lab][r.key], G[lab][r.key]) for lab in labs) + " |")
    P("")
    P("2. Counts: rows passed / rows scored; the same on the discriminating rows; rows passed that are also grid-converged")
    P("")
    P("| Model | passed / scored | discriminating: passed / scored | passed and grid-converged | rows not grid-converged |")
    P("|---|---|---|---|---|")
    out = {}
    for lab in labs:
        sc = [k for k in T[lab] if T[lab][k]["value"] is not None]
        ps = [k for k in sc if T[lab][k]["passed"]]
        dsc = [k for k in sc if disc[k]]; dps = [k for k in ps if disc[k]]
        pg = [k for k in ps if G[lab][k]]
        ng = [k for k in sc if G[lab][k] is False]
        P(f"| {lab} | {len(ps)}/{len(sc)} | {len(dps)}/{len(dsc)} | {len(pg)} | {len(ng)} |")
        out[lab] = dict(spec=spec(MODELS[lab]), passed=len(ps), scored=len(sc), disc_passed=len(dps), disc_scored=len(dsc),
                        passed_grid_ok=len(pg), not_grid_ok=ng,
                        values={k: T[lab][k]["value"] for k in sc}, coarse={k: Tc[lab][k]["value"] for k in sc},
                        passed_rows=ps)
    P("")
    P("3. Discriminating rows passed per model (rows k-w 2006 fails)")
    for lab in labs:
        if lab == "k-w 2006":
            continue
        P(f"   {lab:10s} " + (", ".join(k for k in T[lab] if disc[k] and T[lab][k]["passed"]) or "none"))
    P("")
    P("4. Grid check: rows whose primary and coarse values differ by more than 2% (primary / coarse)")
    for lab in labs:
        bad = [r for r in ROWS if G[lab][r.key] is False]
        P(f"   {lab:10s} " + ("; ".join(f"{r.key} {SC._fmt(r, T[lab][r.key]['value'])} / {SC._fmt(r, Tc[lab][r.key]['value'])}"
                                     for r in bad) or "none"))
    P("")
    P("5. Reproduction")
    U = json.loads((V / "turbmom_scorecard_unified.json").read_text())
    for lab, ul in (("Principle", "Principle"), ("k-w 2006", "k-w 2006")):
        uv = U[ul]["values"]
        keys = [k for k in uv if k in T[lab] and T[lab][k]["value"] is not None]
        nb = [k for k in keys if not (np.isnan(uv[k]) and np.isnan(T[lab][k]["value"])) and uv[k] != T[lab][k]["value"]]
        nt = [k for k in nb if not (np.isfinite(uv[k]) and same(T[lab][k]["value"], uv[k]))]
        P(f"   {lab:10s} against turbmom_scorecard_unified.json: bit-identical on {len(keys) - len(nb)}/{len(keys)} existing rows,"
          f" within the verify_logs tolerance on {len(keys) - len(nt)}/{len(keys)}"
          + ("" if not nt else "; differ: " + "; ".join(f"{k} {T[lab][k]['value']:.5g} vs {uv[k]:.5g}" for k in nt)))
    PUB = published()
    P("   K-series against the published json (Results 74, 96, 97; verify_logs tolerance 0.1 point or 1%;"
      " U_b errors converted to drag errors, (1 + e)^-2 - 1):")
    for lab in labs:
        pub = PUB.get(lab) or {}
        if not pub:
            continue
        keys = [k for k in pub if k in T[lab] and T[lab][k]["value"] is not None and np.isfinite(T[lab][k]["value"])]
        bad = [k for k in keys if not same(T[lab][k]["value"], pub[k])]
        P(f"   {lab:10s} {len(keys) - len(bad)}/{len(keys)} rows agree"
          + ("" if not bad else "; differ: " + "; ".join(f"{k} scorecard {T[lab][k]['value']:.5g}, published {pub[k]:.5g}" for k in bad)))
    P("")
    P("6. Notes")
    P("   K-series recipes are Results 95-97's: ducts klwidth form d7 (grid 1600), Couette and Couette-Poiseuille cpflow cap W,"
      " boundary layer klbl wall='klwidth' from the Re_theta 670 DNS (Result 95 grid C), free shear similarity 'kl' (n 2001),"
      " mixing layer mixing_layer_kl at n 2401/4801 with Richardson (2b - a).")
    P("   No solver on main for: K-series APG boundary layer, marched plane wake and wall jet (no k-L closure in sigma.march"
      " or walljet.march); K2 Couette and Couette-Poiseuille (cpflow has no share option); S-A Couette-Poiseuille (no two-wall"
      " S-A solver) and wall jet (sigma.march 'sa' is free-shear only). Those cells are '–'.")
    P("   S-A boundary layers use bl.march closure 'sa' (as Result 77), which Result 77 found not grid-converged in C_f.")
    P("   Low-Re ZPG rows: K-series marched from the Re_theta 670 DNS (Result 88/95 inflow), the other paths from 677.")
    errs = [(lab, k, r["error"]) for lab in labs for R in (res, crs) for k, r in R[lab]["raw"].items() if r and "error" in r]
    if errs:
        P("")
        P("ERRORS: " + "; ".join(f"{lab} {k}: {e}" for lab, k, e in errs))
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(dict(models=out, discriminating=[k for k in disc if disc[k]],
                                                         primary=PRIMARY, coarse=COARSE), indent=1, default=float) + "\n")


if __name__ == "__main__":
    main()
