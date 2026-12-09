"""Shared unified scorecard (src/turbmom/scorecard.py), full mode, six models on the same rows:
the current principle, Result 52 (unify), Result 53 (closure='carried'), Result 54 (engulf=True),
Result 56 (closure='region') and Wilcox k-omega 2006.  Writes one markdown table and checks each model's numbers against its published
result file (tolerance of tools/verify_logs.py: errors in % within 0.1 point or 1%; spreading rates,
y_m/y_1/2 and ratios within 1%).

(validation/turbmom_scorecard.py is the older principle-only scorecard; its log is parsed by
turbmom_figures.py and turbmom_reliability_map.py, so it is kept unchanged.)

    python validation/turbmom_scorecard_unified.py            -> .log, .json  (cached per job in .cache.json)
    UNIFY_FRESH=1 python validation/turbmom_scorecard_unified.py   (ignore the cache; about 1 hour on 4 cores)
"""
import json, os, re, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import scorecard as SC  # noqa: E402

HERE = Path(__file__).resolve()
V = HERE.parent
CACHE = HERE.with_suffix(".cache.json")
MODELS = ["principle", "r52", "r53", "r54", "r56", "komega"]
XS = [600, 900, 1200, 1500, 1800, 2100, 2300]          # stations of the published APG rows


# ------------------------------------------------------------------------------------------------
# published values, read from the result files (row key -> value in the row's units)
# ------------------------------------------------------------------------------------------------
def _apg_pick(err):
    return {x: 100 * e for x, e in zip(XS, err) if x in SC.APG_X}


def _sigma_family(rows, tag, col, zpg, apg, sim, mix, wj, wake):
    """Rows of turbmom_unify_*.json for one column (tag = job-key suffix, col = field of the job)."""
    P = {}
    for n in SC.PAR:
        q = rows.get(f"par_{n}_{tag}", {})
        if col in q:
            P[f"par:{n}"] = 100 * q[col]
    for c, (_, _, rf, rm, _) in SC.KKH.items():
        q = rows.get(f"kkh_{c}_{tag}", {}).get(col, {})
        if "Rf" in q:
            P[f"kkh:{c}:fixed"] = 100 * (q["Rf"] / rf - 1); P[f"kkh:{c}:moving"] = 100 * (q["Rm"] / rm - 1)
    for t, e in zip(SC.ZPG_RT, zpg or []):
        P[f"zpg:{t}"] = e
    for case in SC.APG:
        e = apg(case)
        if e:
            for x, v in _apg_pick(e).items():
                P[f"apg:{case}:{x}"] = v
    for k, v in sim.items():
        P[f"S:{k}"] = v
    for r, v in mix.items():
        P[f"S:mix{r:g}"] = v
    if wj:
        P["S:wall_jet"], P["ym:wall_jet"] = wj
    if wake is not None:
        P["S:wake_march"] = wake
    return P


def _log_row(path, label, after=None):
    """Numbers (percent) of the first log line starting with label (after a line containing 'after')."""
    txt = (V / path).read_text().splitlines()
    i0 = next(i for i, l in enumerate(txt) if after in l) if after else 0
    l = next(l for l in txt[i0:] if l.strip().startswith(label))
    return [float(v) for v in re.findall(r"([+-]\d+\.\d+)%", l)]


def published():
    J50 = json.loads((V / "turbmom_unify_sigma.json").read_text())["rows"]
    J53 = json.loads((V / "turbmom_unify_length.json").read_text()); a53 = J53["alpha"]; J53 = J53["rows"]
    J54 = json.loads((V / "turbmom_unify_engulf.json").read_text()); a54 = J54["alpha"]; J54 = J54["rows"]
    g = lambda d, k, f="S": d.get(k, {}).get(f)
    P, src = {}, {}
    # principle: Result 50's json (same solvers); mixing r = 0, 0.9 and the shelf-free wall jet from Result 53's json
    P["principle"] = _sigma_family(
        J50, "0.1", "principle", [100 * e for e in J50["zpg_principle_0.0_0.02"]["err"]],
        lambda c: J50.get(f"apg_{c}_principle_0.0", {}).get("err"),
        {k: g(J50, f"sim_{k}_principle_0.0_1001") for k in ("plane_jet", "round_jet", "plane_wake")},
        {0.0: g(J53, f"mix_principle_{a53}_0.0_801_0.01", "S_0.5"), 0.6: g(J50, "mix_principle_0.0_801_0.01", "S_0.5"),
         0.9: g(J53, f"mix_principle_{a53}_0.9_801_0.01", "S_0.5")},
        (g(J53, f"wj_principle_{a53}_0.005"), g(J53, f"wj_principle_{a53}_0.005", "ym")),
        g(J50, "wakemarch_principle_0.0", "S_15-30"))
    src["principle"] = "turbmom_unify_sigma.json (Result 50); mixing r = 0, 0.9 and wall jet: turbmom_unify_length.json"
    # k-omega 2006: Result 50's json
    P["komega"] = _sigma_family(
        J50, "0.1", "komega", [100 * e for e in J50["zpg_komega_0.0_0.02"]["err"]],
        lambda c: J50.get(f"apg_{c}_komega_0.0", {}).get("err"),
        {k: g(J50, f"sim_{k}_komega_0.0_1001") for k in ("plane_jet", "round_jet", "plane_wake")},
        {0.6: g(J50, "mix_komega_0.0_801_0.01", "S_0.5")},
        (g(J50, "wj_komega_0.0_0.005"), g(J50, "wj_komega_0.0_0.005", "ym")), None)
    src["komega"] = "turbmom_unify_sigma.json (Result 50)"
    # Results 53 and 54: their json (ZPG at dx 0.02 from the log, the json holds the dx/2 march)
    for lab, J, a, log, name in (("r53", J53, a53, "turbmom_unify_length.log", "Result 53"),
                                 ("r54", J54, a54, "turbmom_unify_engulf.log", "Result 54")):
        P[lab] = _sigma_family(
            J, str(a), "carried", _log_row(log, name, after="4. ZPG"),
            lambda c, J=J, a=a: J.get(f"apg_{c}_{a}", {}).get("err"),
            {k: g(J, f"sim_{k}_{a}_1001") for k in ("plane_jet", "round_jet", "plane_wake")},
            {r: g(J, f"mix_carried_{a}_{r}_801_0.01", "S_0.5") for r in SC.MIX_R},
            (g(J, f"wj_carried_{a}_0.005"), g(J, f"wj_carried_{a}_0.005", "ym")),
            g(J, f"wakemarch_carried_{a}", "S_15-30"))
        src[lab] = f"{log.replace('.log', '.json')}; ZPG from {log}"
    # Result 56: its json (ZPG at dx 0.02 from the log, the json holds the dx/2 march)
    J56 = json.loads((V / "turbmom_unify_region.json").read_text()); a56 = J56["lam"]; J56 = J56["rows"]
    L56 = {"plane_jet": 8.0, "round_jet": 20.0, "plane_wake": 8.0}
    P["r56"] = _sigma_family(
        J56, str(a56), "region", _log_row("turbmom_unify_region.log", "Result 56", after="4. ZPG"),
        lambda c: J56.get(f"apg_{c}_{a56}", {}).get("err"),
        {k: g(J56, f"sim_{k}_{a56}_1001_{L56[k]}") for k in L56},
        {r: g(J56, f"mix_{a56}_{r}_801_0.01", "S_0.5") for r in SC.MIX_R},
        (g(J56, f"wj_{a56}_0.005"), g(J56, f"wj_{a56}_0.005", "ym")),
        g(J56, f"wakemarch_{a56}", "S_15-30"))
    src["r56"] = "turbmom_unify_region.json; ZPG from turbmom_unify_region.log"
    # Result 52: its log
    L = (V / "turbmom_unify_boundary.log").read_text().splitlines()
    q = {}
    for l in L:
        m = re.match(r"^(\w+?\d+)\s+([+-][\d.]+)%\s+([+-][\d.]+)%\s+[+-][\d.]+e[+-]\d+$", l)
        if m and m.group(1) in SC.PAR:
            q[f"par:{m.group(1)}"] = float(m.group(3))
    i = next(i for i, l in enumerate(L) if l.startswith("ZPG BOUNDARY"))
    for l in L[i:i + 12]:
        m = re.match(r"^\s+(\d+)\s+([+-][\d.]+)%\s+([+-][\d.]+)%", l)
        if m:
            q[f"zpg:{m.group(1)}"] = float(m.group(3))
    case = None
    for l in L:
        m = re.match(r"^== (\w+)", l)
        if m:
            case = m.group(1)
        if case and l.strip().startswith("Result 52"):
            for x, v in zip(XS, re.findall(r"([+-]\d+\.\d+)%", l)):
                if x in SC.APG_X:
                    q[f"apg:{case}:{x}"] = float(v)
            case = None
    names = {"plane jet": "plane_jet", "round jet": "round_jet", "plane wake": "plane_wake",
             "mixing layer r=0": "mix0", "mixing layer r=0.6": "mix0.6", "mixing layer r=0.9": "mix0.9"}
    for l in L:
        m = re.match(r"^(plane jet|round jet|plane wake|mixing layer r=[\d.]+)\s+[\d.]+-[\d.]+\s+[\d.]+ \(\s*[+-]?\d+%\)\s+([\d.]+)", l)
        if m:
            q[f"S:{names[m.group(1)]}"] = float(m.group(2))
        m = re.match(r"^\s+ufloor 0.01 r52\s+dx=0.005\s+S ([\d.]+) .*y_m/y_1/2 ([\d.]+)", l)
        if m:
            q["S:wall_jet"], q["ym:wall_jet"] = float(m.group(1)), float(m.group(2))
    # KKH: "= principle" in Results 53/54 (no TNTI in a parallel flow); the identity is the published statement
    for k, v in P["principle"].items():
        if k.startswith("kkh") or k == "par:channel186":
            q[k] = v
    P["r52"] = q
    src["r52"] = ("turbmom_unify_boundary.log; KKH and channel Re_tau 186 = principle (identity stated in Results 52-54;"
                  " the R52 log's 'channel180' row is the Re_tau 180 file label, not the Re_tau 186 row)")
    for lab in P:                                    # ratios from the published S
        p = P[lab]
        if "S:plane_jet" in p and p["S:plane_jet"]:
            if p.get("S:plane_wake"):
                p["ratio:wake_jet"] = p["S:plane_wake"] / p["S:plane_jet"]
            if p.get("S:round_jet"):
                p["ratio:round_plane"] = p["S:round_jet"] / p["S:plane_jet"]
        P[lab] = {k: v for k, v in p.items() if v is not None}
    return P, src


def same(key, a, b):
    if "%" in SC.ROW[key].quantity:
        return abs(a - b) <= max(0.1, 0.01 * max(abs(a), abs(b))) + 1e-9
    return abs(a - b) <= max(1e-4, 0.01 * max(abs(a), abs(b)))


# Explanations of differences that are known before the run (printed only where a row differs)
EXPLAIN = {
    ("komega", "S:wall_jet"): "published k-w wall jet (Result 50) used the old inertia floor 1e-6; the harness uses the shelf-free march (1e-2, Result 52) for every model",
    ("komega", "ym:wall_jet"): "published k-w wall jet (Result 50) used the old inertia floor 1e-6; the harness uses the shelf-free march (1e-2) for every model (S agrees within 1%)",
    ("r53", "S:wall_jet"): "machine-dependent: Result 53's own job_walljet, and the sigma.py of Result 53's commit, give the same 0.1354 here"
                           " (front 1.75 y_1/2, momentum drift -4.08%: the 'second machine' values of R53's reproducibility note);"
                           " this march is not step-converged here: S 0.138 / 0.135 / 0.088 at dx 0.01 / 0.005 / 0.0025",
    ("r53", "ym:wall_jet"): "same cause as Result 53's wall-jet S (y_m/y_1/2 0.067 / 0.069 / 0.097 at dx 0.01 / 0.005 / 0.0025)",
}


def main():
    cache = {} if os.environ.get("UNIFY_FRESH") == "1" or not CACHE.exists() else json.loads(CACHE.read_text())
    res = SC.score_many({m: m for m in MODELS}, mode="full", cache=cache)
    CACHE.write_text(json.dumps(cache))
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    lab = {m: SC.LABEL[m] for m in MODELS}
    out = {lab[m]: res[m] for m in MODELS}
    P("Unified scorecard (src/turbmom/scorecard.py), full mode: the same rows, data and targets for every model")
    P("models: " + "; ".join(f"{lab[m]} = {SC.MODELS[m]}" for m in MODELS))
    P(f"pass: free shear inside the measured range; errors within +-{SC.TOL_DNS:g}% (DNS) or +-{SC.TOL_LES:g}% (LES), harness tolerances")
    P("* = a solver stop test was not met (value at the iteration cap)")
    P("")
    P("1. Summary (value or range over the group's rows; rows passed / rows scored)")
    P("")
    for l in SC.markdown(out).splitlines():
        P(l)
    P("")
    P("2. Every row")
    P("")
    for l in SC.markdown(out, detail=True).splitlines():
        P(l)
    P("")
    PUB, SRC = published()
    P("3. Reproduction of the published result files (tolerance: errors in % within 0.1 point or 1%; S, y_m/y_1/2, ratios within 1%)")
    check = {}
    for m in MODELS:
        Vm = res[m]["values"]; pub = PUB[m]
        n = ok = 0; bad = []
        for key, pv in pub.items():
            if key not in Vm or not np.isfinite(Vm[key][0]):
                continue
            n += 1
            if same(key, Vm[key][0], pv):
                ok += 1
            else:
                bad.append((key, Vm[key][0], pv))
        check[m] = dict(compared=n, agree=ok, differ=[dict(row=k, harness=a, published=b, why=EXPLAIN.get((m, k), "")) for k, a, b in bad])
        P(f"   {lab[m]:10s} {ok}/{n} rows agree with {SRC[m]}")
        for k, a, b in bad:
            row = SC.ROW[k]
            P(f"      DIFFERS {k}: harness {SC._fmt(row, a)}, published {SC._fmt(row, b)}"
              + (f"  -- {EXPLAIN[(m, k)]}" if (m, k) in EXPLAIN else ""))
    P("")
    P("4. Rows with no published value (new on the shared rows): " + "; ".join(
        f"{lab[m]}: " + ", ".join(k for k in res[m]["values"] if k not in PUB[m]) for m in MODELS))
    errs = [(m, k, r["error"]) for m in MODELS for k, r in res[m]["raw"].items() if r and "error" in r]
    if errs:
        P("")
        P("ERRORS: " + "; ".join(f"{m} {k}: {e}" for m, k, e in errs))
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    js = {lab[m]: dict(spec=SC.MODELS[m], values={k: v[0] for k, v in res[m]["values"].items()},
                       passed=res[m]["passed"], scored=res[m]["scored"], raw=res[m]["raw"], published=PUB[m],
                       check=check[m]) for m in MODELS}
    HERE.with_suffix(".json").write_text(json.dumps(js, indent=1, default=float))


if __name__ == "__main__":
    main()
