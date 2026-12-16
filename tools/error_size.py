"""Error size beside the pass/fail bar: how far outside its band each model's value lies, from verified logs only.

    python tools/error_size.py            # print the table
    python tools/error_size.py --write    # rewrite reports/turbmom_ops/error_size.md and error_size.json
    python tools/error_size.py --check    # exit 1 if either file is stale

The pass/fail bar (tools/progress.py) counts a row as passed or failed. A rule that misses every band by a hair
scores the same as one that misses by a factor of ten. This tool measures the size of the miss. It does not change
the bar, and it runs no solver: it reads the same sources as the current reading of tools/progress.py (Result 113).

For each benchmark row and each scored model (Principle, S-A, k-omega 2006), with the band [lo, hi]:

    z = 0                      if lo <= value <= hi
    z = (value - hi) / h       if value > hi          h = (hi - lo) / 2, the band half-width
    z = (value - lo) / h       if value < lo          (negative)
    e = value / 100            if the quantity is an error in % against the reference (its band is centred on 0)
    e = (value - c) / c        otherwise, with c = (lo + hi) / 2 the band centre

A row with no value (no solver), a value that is not converged under the current reading, or a row whose band is
not printed in a verified log, gets no z; such rows are counted per reason and listed. The main statistics leave them
out; two further statistics do not (rows all models share; rows without a model value penalised as |z| = inf).

The definition is versioned (SCORE_VERSION, DEFINITION below, with every free choice named). Changing any of them is a
new version, recorded in DEFINITION["history"].

Sources (each must be recorded PASS in reports/turbmom_ops/verification.md, matched as a whole name in its row):
  validation/turbmom_scorecard_k.log     rows, families, bands (the Target column), committed cells
  validation/turbmom_r113_rescore.json   the current reading: touched cells and moved cells (Result 113)
  validation/turbmom_r106_verdict.json   refined values and convergence labels of untouched cells (an input of the
                                         Result 113 reading; this tool re-derives Result 113's per-family pass
                                         counts from it and stops if they differ)
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "reports/turbmom_ops/progress_benchmark.json"
VERIFY = ROOT / "reports/turbmom_ops/verification.md"
LOG = "validation/turbmom_scorecard_k.log"
R113 = "validation/turbmom_r113_rescore.json"
R106 = "validation/turbmom_r106_verdict.json"
OUT_MD = ROOT / "reports/turbmom_ops/error_size.md"
OUT_JSON = ROOT / "reports/turbmom_ops/error_size.json"
# (log name, ledger row label or None): None = the name is a whole token of the row's second cell and the status cell
# is PASS; a label = the row whose first cell starts with it, status starting with PASS, naming the log as a whole word
NEEDS = (("turbmom_scorecard_k", None), ("turbmom_r113_rescore", None), ("verdict", "R106 ("))
SCORE_VERSION = 1
DEFINITION = dict(
    version=SCORE_VERSION, frozen="2026-12-16",
    z="0 inside [lo, hi]; (v - hi)/h above; (v - lo)/h below; h = (hi - lo)/2",
    e="v/100 for error-% quantities, else (v - c)/c with c = (lo + hi)/2",
    free_choices=[
        "normalisation by the band half-width h (wall and BL bands are harness tolerances, free-shear bands measured "
        "ranges, so one relative error weighs differently by row)",
        "linear distance beyond the nearest edge (not squared, not log)",
        "summaries: median and 75th percentile of |z|",
        "quantile rule: midpoint (Hazen), linear between points",
        "families weigh the same: each row weighs 1 / rows with z in its family; a family with no z is left out",
        "drop rule (main statistic): rows without z are left out",
        "shared statistic: only rows where every model has z",
        "penalised statistic: rows without a model value (no solver, not converged, not audited) count as |z| = inf; "
        "rows without a printed band are left out for every model; families where no model has a value are left out",
        "e for error-% rows is value / 100 (the reference is the band centre)"],
    not_a_ranking="no statistic here ranks the models; the median is 0 whenever half the weighted rows pass",
    provenance=("Version 1's free choices were fixed on 2026-12-16 in the same commit as its first numbers, AFTER the "
                "judge's recomputation (judge/error_size_and_registry_audit.md) had shown which choices favour which "
                "model. They are therefore not blind: read them as one labelled reading among the alternatives the "
                "judge listed, not as a definition chosen before the numbers were known"),
    history=["1 (2026-12-16): first version, after the judge audit reports/turbmom_ops/judge/"
             "error_size_and_registry_audit.md (fixes 5-9)",
             "1, implementation fix (2026-12-16, judge/ladder_and_error_size_v1_audit.md B1): rows without a printed "
             "band are now left out for every model as the definition states (S-A's three KKH fixed-wall rows had "
             "been counted as 'no solver', |z| = inf, in its penalised statistic); the definition is unchanged"])
MODELS = {"Principle": "Principle", "S-A": "Spalart–Allmaras", "k-w 2006": "k-ω (2006)"}

NO_SOLVER = "no solver"
NOT_CONVERGED = "not converged"
NOT_AUDITED = "not in the audited reading"
NO_BAND = "band not printed"


# ------------------------------------------------------------------------------------------------ pure functions
def zscore(v, lo, hi):
    """Distance beyond the nearest band edge in units of the band half-width; 0 inside; None without a value."""
    if v is None or lo is None or hi is None or v != v:
        return None
    h = 0.5 * (hi - lo)
    if h <= 0:
        raise ValueError(f"empty band [{lo}, {hi}]")
    if v > hi:
        return (v - hi) / h
    if v < lo:
        return (v - lo) / h
    return 0.0


def rel_error(v, lo, hi, error_pct):
    """Signed relative error against the band centre (error-% quantities are already relative to the reference)."""
    if v is None or lo is None or hi is None or v != v:
        return None
    if error_pct:
        return v / 100.0
    c = 0.5 * (lo + hi)
    return (v - c) / c


def quantile(values, q, weights=None):
    """Weighted quantile, midpoint (Hazen) rule: point i sits at (cumulative weight - w_i/2) / total; linear between
    points, clamped at the ends. With equal weights the median is the ordinary median."""
    if not values:
        return None
    w = [1.0] * len(values) if weights is None else list(weights)
    pts = sorted(zip(values, w))
    tot = sum(x for _, x in pts)
    pos, c = [], 0.0
    for _, x in pts:
        pos.append((c + 0.5 * x) / tot)
        c += x
    if q <= pos[0]:
        return pts[0][0]
    if q >= pos[-1]:
        return pts[-1][0]
    for i in range(1, len(pts)):
        if q <= pos[i]:
            a, b = pos[i - 1], pos[i]
            if pts[i][0] == float("inf"):
                return float("inf")
            return pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * (q - a) / (b - a)
    return pts[-1][0]


def summarize(cells):
    """cells: list of dicts with 'z' (None when there is no z). Median and 75th percentile of |z|."""
    zs = [abs(c["z"]) for c in cells if c["z"] is not None]
    return dict(n_value=len(zs), n_none=len(cells) - len(zs),
                median=quantile(zs, 0.5), p75=quantile(zs, 0.75))


def band_of(target):
    """Band from the Target column of the scorecard log: '(±3%)' -> (-3, 3); '0.100-0.110' -> (0.1, 0.11)."""
    m = re.search(r"\(±([\d.]+)%\)", target)
    if m:
        x = float(m.group(1))
        return -x, x
    m = re.fullmatch(r"\s*([\d.]+)\s*-\s*([\d.]+)\s*", target)
    if m:
        return float(m.group(1)), float(m.group(2))
    return None, None


def band_kind(target):
    """'tolerance' for harness tolerances around a reference (DNS ±3%, LES ±5%, oil film, H fit); 'measured range' for
    the spread across experiments (free shear); 'not printed' otherwise."""
    if re.search(r"\(±[\d.]+%\)", target):
        return "tolerance"
    lo, _ = band_of(target)
    return "measured range" if lo is not None else "not printed"


def row_key(label, quantity):
    """Scorecard row key (src/turbmom/scorecard.py ROWS) from the printed row label and quantity."""
    m = re.fullmatch(r"(channel|pipe|open channel|plane Couette), Re_tau (\d+)", label)
    if m:
        g = {"channel": "channel", "pipe": "pipe", "open channel": "open_channel", "plane Couette": "couette"}[m.group(1)]
        return f"par:{g}{m.group(2)}"
    m = re.fullmatch(r"Couette-Poiseuille \(KKH\), (CP\d)", label)
    if m:
        return f"kkh:{m.group(1)}:" + ("fixed" if "fixed" in quantity else "moving")
    m = re.fullmatch(r"ZPG boundary layer \(marched from Re_theta 677\), Re_theta (\d+)", label)
    if m:
        return f"zpg:{m.group(1)}"
    m = re.fullmatch(r"APG boundary layer \(marched from x = 347\), (\w+) x = (\d+)", label)
    if m:
        return f"apg:{m.group(1)}:{m.group(2)}"
    m = re.fullmatch(r"mixing layer, r = ([\d.]+) \(marched\)", label)
    if m:
        return f"S:mix{float(m.group(1)):g}"
    fixed = {("plane jet, self-similar", "spreading rate S"): "S:plane_jet",
             ("round jet, self-similar", "spreading rate S"): "S:round_jet",
             ("plane wake, self-similar", "spreading rate S"): "S:plane_wake",
             ("wall jet, marched", "spreading rate S"): "S:wall_jet",
             ("wall jet, marched", "y_m/y_1/2"): "ym:wall_jet",
             ("ratio, self-similar", "S_wake / S_plane jet"): "ratio:wake_jet",
             ("ratio, self-similar", "S_round / S_plane"): "ratio:round_plane"}
    if label.startswith("plane wake, marched"):
        return "S:wake_march"
    return fixed.get((label, quantity))


# ------------------------------------------------------------------------------------------------ sources
def verified(name, text, label=None):
    """True if verification.md records `name` as PASS (whole-name match; '_r61' does not satisfy the plain name)."""
    word = re.compile(r"(?<![\w])" + re.escape(name) + r"(?![\w])")
    for ln in text.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if not ln.startswith("|") or len(cells) < 3:
            continue
        if label is None:
            if cells[2] == "PASS" and name in re.split(r"[;,\s]+", cells[1]):
                return True
        elif cells[0].startswith(label) and cells[2].startswith("PASS") and word.search(ln):
            return True
    return False


def log_rows(spec):
    """Benchmark rows of the scorecard log in printed order: dicts(family, label, quantity, target, key, lo, hi, cells)."""
    fams = spec["families"]
    rows, cols = [], None
    for ln in (ROOT / LOG).read_text().splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if ln.startswith("| Row |"):
            cols = cells
            continue
        if cols is None or ln.startswith("|---"):
            continue
        if not ln.startswith("|"):
            break
        for f in fams:
            if any(cells[0].startswith(p) for p in f.get("row_prefixes", [])):
                if any(x in cells[1] for x in f.get("exclude_quantities", [])):
                    break
                lo, hi = band_of(cells[2])
                rows.append(dict(family=f["key"], label=cells[0], quantity=cells[1], target=cells[2],
                                 key=row_key(cells[0], cells[1]), lo=lo, hi=hi,
                                 cells={m: cells[cols.index(m)] for m in MODELS}))
                break
    if cols is None:
        raise SystemExit(f"error_size: no row table in {LOG}")
    for r in rows:
        if r["key"] is None:
            raise SystemExit(f"error_size: cannot name the row '{r['label']}' / '{r['quantity']}' in {LOG}")
    return rows


def current_cell(col, key, verdict, r113):
    """(value, converged, pass under Result 113, note) for one audited cell; None if the cell is not in the audit."""
    v = verdict.get(col, {}).get(key)
    if v is None:
        return None
    moved = {(m["column"], m["key"]): m for m in r113["moved"]}.get((col, key))
    touched = r113["touched"].get(f"{col}|{key}")
    if touched is not None and not key.startswith("ratio"):
        tags = touched["tags"]
        return touched["value"], not tags, moved["new_pass"] if moved else None, \
            f"Result 113 {touched['src']}" + (f" ({','.join(tags)})" if tags else "")
    if moved is not None:
        why = moved["why"]
        if why.startswith("members"):
            parts = why.split(" ")
            tags = parts[2].split(",") if len(parts) > 2 else []
            return moved["new_value"], not tags, moved["new_pass"], "Result 113 ratio of re-read members" + \
                (f" ({','.join(tags)})" if tags else "")
        if why.startswith("F5"):
            return moved["new_value"], v["label"] == "CONVERGED", moved["new_pass"], "Result 113 F5 (stall stop flag)"
        raise SystemExit(f"error_size: moved cell {col} {key} with an unknown reason '{why}'")
    conv = v["label"] == "CONVERGED"
    return v["Vf"], conv, bool(conv and v["new_pass"]), "Result 106 " + v["label"].lower() + \
        (f" ({','.join(v['tags'])})" if v["tags"] else "")


def build():
    spec = json.loads(SPEC.read_text())
    vtext = VERIFY.read_text()
    missing = [n for n, lab in NEEDS if not verified(n, vtext, lab)]
    if missing:
        raise SystemExit(f"error_size: not recorded PASS in verification.md: {', '.join(missing)}")
    r113 = json.loads((ROOT / R113).read_text())
    if r113.get("stops"):
        raise SystemExit("error_size: Result 113 records a STOP")
    verdict = json.loads((ROOT / R106).read_text())["cells"]
    rows = log_rows(spec)
    fams = spec["families"]
    nfam = {f["key"]: sum(f["rows"].values()) for f in fams}
    sep = next(f for f in fams if f["key"] == "sep")
    out = []
    for r in rows:
        err_pct = "error %" in r["quantity"]
        for col in MODELS:
            cur = current_cell(col, r["key"], verdict, r113)
            cell = dict(family=r["family"], key=r["key"], row=r["label"], quantity=r["quantity"], model=col,
                        band_kind=band_kind(r["target"]),
                        lo=r["lo"], hi=r["hi"], value=None, z=None, e=None, passed=False, reason=None, note="")
            if cur is None:
                committed = r["cells"][col]
                cell["reason"] = NO_SOLVER if committed.startswith("–") else NOT_AUDITED
                cell["note"] = "no solver on this path (log '–')" if cell["reason"] == NO_SOLVER else \
                    f"committed {committed}; left out of the numerics audit (Result 105), counted as failed"
                if r["lo"] is None:             # the stated rule: rows without a printed band are left out for
                    cell["reason"] = NO_BAND    # every model, whatever else holds (judge finding B1, 2026-12-16)
                    cell["note"] += "; band not printed, so left out like every model's cell on this row"
            else:
                val, conv, ok, note = cur
                cell.update(value=val, note=note)
                if r["lo"] is None:
                    cell["reason"] = NO_BAND
                elif not conv:
                    cell["reason"] = NOT_CONVERGED
                else:
                    cell["z"] = zscore(val, r["lo"], r["hi"])
                    cell["e"] = rel_error(val, r["lo"], r["hi"], err_pct)
                cell["passed"] = bool(ok)
                mine = conv and r["lo"] is not None and cell["z"] == 0.0
                if r["lo"] is not None and mine != bool(ok):
                    raise SystemExit(f"error_size: {col} {r['key']}: pass {ok} under Result 113 but z = {cell['z']}")
                if r["lo"] is None:             # no band to test the pass against: check it against the scorecard log
                    vc = verdict[col][r["key"]]
                    logpass = "✓" in r["cells"][col] and "*" not in r["cells"][col] and "†" not in r["cells"][col]
                    if not (vc["committed"] == r["cells"][col] and vc["committed_pass"] == logpass
                            and vc["new_pass"] == vc["committed_pass"] and bool(ok) == (conv and logpass)):
                        raise SystemExit(f"error_size: {col} {r['key']}: band-less pass {ok} does not match the "
                                         f"scorecard log cell '{r['cells'][col]}'")
                    cell["note"] += "; pass checked against the scorecard log mark (band not printed)"
            out.append(cell)
    for t in sep["targets"]:                            # not in any scored log: no solver, band from the benchmark
        for col in MODELS:
            lo, hi = t["band"]
            out.append(dict(family="sep", key=t["row"], row=t["row"], quantity=t["quantity"], model=col,
                            band_kind="benchmark band (progress_benchmark.json)", lo=lo, hi=hi,
                            value=None, z=None, e=None, passed=False, reason=NO_SOLVER,
                            note="no row in the scored logs (no solver path); counted as failed"))
    for col in MODELS:                                  # pass counts must reproduce Result 113 exactly
        for f in fams:
            got = [c for c in out if c["model"] == col and c["family"] == f["key"]]
            if len(got) != nfam[f["key"]]:
                raise SystemExit(f"error_size: {col} {f['key']}: {len(got)} rows, benchmark has {nfam[f['key']]}")
            want = r113["scores"][col]["new"][f["key"]]
            have = sum(c["passed"] for c in got)
            if have != want:
                raise SystemExit(f"error_size: {col} {f['key']}: {have} passes, Result 113 has {want}")
    return spec, out


PENALISED = (NO_SOLVER, NOT_CONVERGED, NOT_AUDITED)


def overall(spec, rows_by_family):
    """Equal-family weighted median and p75 of |z|; rows_by_family: {family: [|z|, ...]} (families without rows left out)."""
    zs, ws = [], []
    for f in spec["families"]:
        v = rows_by_family.get(f["key"], [])
        zs += v
        ws += [1.0 / len(v)] * len(v) if v else []
    return quantile(zs, 0.5, ws), quantile(zs, 0.75, ws)


def stats(spec, cells):
    fams = spec["families"]
    rows = sorted({(c["family"], c["key"], c["quantity"]) for c in cells})
    shared = {r for r in rows if all(c["z"] is not None for c in cells if (c["family"], c["key"], c["quantity"]) == r)}
    has_value = {f["key"] for f in fams if any(c["z"] is not None for c in cells if c["family"] == f["key"])}
    res = {}
    for col in MODELS:
        mine = [c for c in cells if c["model"] == col]
        per = {}
        for f in fams:
            fc = [c for c in mine if c["family"] == f["key"]]
            s = summarize(fc)
            s["passed"] = sum(c["passed"] for c in fc)
            s["rows"] = len(fc)
            s["inside_band"] = sum(1 for c in fc if c["z"] == 0.0)
            s["none_by_reason"] = {k: sum(1 for c in fc if c["reason"] == k)
                                   for k in (NO_SOLVER, NOT_CONVERGED, NOT_AUDITED, NO_BAND)}
            es = [abs(c["e"]) for c in fc if c["e"] is not None]
            s["median_abs_e"] = quantile(es, 0.5)
            per[f["key"]] = s
        main = {f["key"]: [abs(c["z"]) for c in mine if c["family"] == f["key"] and c["z"] is not None] for f in fams}
        sh = {f["key"]: [abs(c["z"]) for c in mine if c["family"] == f["key"]
                         and (c["family"], c["key"], c["quantity"]) in shared] for f in fams}
        pen = {f["key"]: [abs(c["z"]) if c["z"] is not None else float("inf") for c in mine
                          if c["family"] == f["key"] and c["family"] in has_value
                          and (c["z"] is not None or c["reason"] in PENALISED)] for f in fams}
        none = [c for c in mine if c["z"] is None]
        o = {}
        for name, d in (("dropped", main), ("shared", sh), ("penalised", pen)):
            m, p = overall(spec, d)
            o[name] = dict(median=m, p75=p, n_rows=sum(len(v) for v in d.values()),
                           n_inf=sum(1 for v in d.values() for x in v if x == float("inf")),
                           families_counted=[k for k, v in d.items() if v])
        o["n_value"] = len(mine) - len(none)
        o["n_none"] = len(none)
        o["none_by_reason"] = {k: sum(1 for c in none if c["reason"] == k)
                               for k in (NO_SOLVER, NOT_CONVERGED, NOT_AUDITED, NO_BAND)}
        o["passed"] = sum(c["passed"] for c in mine)
        o["inside_band"] = sum(1 for c in mine if c["z"] == 0.0)
        o["families_without_value"] = [f["key"] for f in fams if f["key"] not in has_value]
        res[col] = dict(families=per, overall=o)
    return res


# ------------------------------------------------------------------------------------------------ output
def fz(x, p=2):
    return "–" if x is None else ("inf" if x == float("inf") else f"{x:.{p}f}")


def reasons(d):
    return ", ".join(f"{v} {k}" for k, v in d.items() if v) or "none"


def render(spec, cells, st):
    fams = spec["families"]
    fname = {f["key"]: f["name"] for f in fams}
    nfit = spec.get("fitted_constants", {}).get("Principle")
    nfit_txt = f"the Principle {nfit}" if nfit is not None else "the Principle: count not recorded"
    L = ["<!-- Generated by tools/error_size.py from verified logs. Do not edit by hand: run "
         "`python tools/error_size.py --write`. -->",
         "",
         "# Error size beside the pass/fail bar",
         "",
         f"Score definition version {SCORE_VERSION} (frozen {DEFINITION['frozen']}). The bar in the README counts rows "
         "inside their band. It does not say how far outside a failed row is: a rule that misses every band by a hair "
         "scores the same as one that misses by a factor of ten. This page measures the size of the miss for the same "
         "rows, models and values as the bar's current reading "
         f"([{spec['current_label']}](../../{spec['current_link']})). It is a diagnostic beside the bar; the bar is "
         "unchanged. **It is not a ranking of the models**: every statistic below is shown with its row counts and "
         "the pass count, and the medians are 0 whenever half the weighted rows pass, so they then only restate the "
         "bar.",
         "",
         "**How it is made.** For a row with band [lo, hi] and half-width h = (hi − lo)/2, z = 0 inside the band; "
         "above it z = (value − hi)/h, below it z = (value − lo)/h. So |z| = 1 means one half-width beyond the nearest "
         "edge. **The bands are of two kinds**: the wall-flow and boundary-layer bands are harness tolerances around a "
         "reference (±3% of DNS, ±5% of LES, ±1.5% oil film, ±2% H fit), while the free-shear bands are measured "
         "ranges across experiments (half-widths from 0.005 for the plane jet to 0.025 for the mixing layer). One "
         "relative error therefore gives very different z on different rows, and the two ratio rows reuse the misses "
         "of the jets and the wake. e is the signed relative error against the band centre (for drag and C_f rows, "
         "which are already errors against the reference, e = value / 100). Quantiles use the midpoint rule; "
         "\"overall\" weights the families equally (each row weighs 1 / the rows counted in its family), and a family "
         "with no value for any model is left out and named. All three models use fitted constants "
         f"({nfit_txt}); they are references for a constant-free rule.",
         "",
         "**Three statistics, because rows without z change the answer.** Rows without z (no solver, not converged "
         "under the current reading, outside the numerics audit, or no band printed in a verified log) are listed "
         "below. They are treated three ways: *dropped* (left out), *shared* (only rows where all three models have "
         "z), *penalised* (a row without a model value counts as |z| = inf; rows without a printed band are left out "
         "for every model, since the gap is in the log, not in the model). Dropping favours a model that fails to "
         "converge on its worst rows; the penalised figure removes that route.",
         "",
         "## Overall (families equal)",
         "",
         "| Model | rows | passed | inside band (z = 0) | with z | without z (reasons) | dropped: median / p75 \\|z\\| "
         "| shared: rows, median / p75 | penalised: rows (inf), median / p75 |",
         "|---|---|---|---|---|---|---|---|---|"]
    for col, lab in MODELS.items():
        o = st[col]["overall"]
        d, sh, pe = o["dropped"], o["shared"], o["penalised"]
        L.append(f"| {lab} | {o['n_value'] + o['n_none']} | {o['passed']} | {o['inside_band']} | {o['n_value']} | "
                 f"{o['n_none']} ({reasons(o['none_by_reason'])}) | {fz(d['median'])} / {fz(d['p75'])} | "
                 f"{sh['n_rows']}, {fz(sh['median'])} / {fz(sh['p75'])} | "
                 f"{pe['n_rows']} ({pe['n_inf']}), {fz(pe['median'])} / {fz(pe['p75'])} |")
    L.append("")
    left = sorted({fname[k] for col in MODELS for k in st[col]["overall"]["families_without_value"]})
    L.append("Families without any value, left out of every overall figure: " + ("; ".join(left) or "none") + ".")
    L.append("")
    L.append("## By family (rows without z dropped)")
    L.append("")
    L.append("| Family | band kind | Model | rows | passed | inside band | with z | without z (reasons) | "
             "median \\|z\\| | 75th pct \\|z\\| | median \\|e\\| |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for f in fams:
        kinds = sorted({c["band_kind"] for c in cells if c["family"] == f["key"]})
        for col, lab in MODELS.items():
            s = st[col]["families"][f["key"]]
            L.append(f"| {fname[f['key']]} | {', '.join(kinds)} | {lab} | {s['rows']} | {s['passed']} | "
                     f"{s['inside_band']} | {s['n_value']} | {s['n_none']} ({reasons(s['none_by_reason'])}) | "
                     f"{fz(s['median'])} | {fz(s['p75'])} | {fz(s['median_abs_e'], 3)} |")
    L.append("")
    L.append("## Rows without z")
    L.append("")
    L.append("| Model | Family | Row | Quantity | Reason | Detail |")
    L.append("|---|---|---|---|---|---|")
    for c in cells:
        if c["z"] is None:
            val = "" if c["value"] is None else f"value {c['value']:.4g}; "
            L.append(f"| {MODELS[c['model']]} | {c['family']} | {c['row']} | {c['quantity']} | {c['reason']} | "
                     f"{val}{c['note']} |")
    L.append("")
    L.append("## What the committed logs lack")
    L.append("")
    nb = sorted({(c["row"], c["quantity"]) for c in cells if c["reason"] == NO_BAND})
    ns = sorted({c["row"] for c in cells if c["family"] == "sep"})
    L.append(f"- **Band not printed** ({len(nb)} rows: " + "; ".join(f"{r} ({q})" for r, q in nb) + "). "
             "The Target column of `validation/turbmom_scorecard_k.log` prints the DNS value (\"Re_tau 148\") and "
             "not the band. `validation/turbmom_scorecard_k.py` would have to print the band (for example "
             "\"DNS (±3%)\", as it does for the other DNS rows); this tool does not assume it. Their passes are "
             "checked against the log's own ✓ marks instead."
             if nb else "- Every scored row has its band printed in a verified log.")
    L.append(f"- **No model value** for the {len(ns)} separated-flow rows (" + "; ".join(ns) + "), for every model. "
             "No scored log has them; their bands are in `progress_benchmark.json`. `validation/turbmom_scorecard_k.py` "
             "(and the Result 113 re-read) would have to print a value per model; no solver path exists in that "
             "harness yet.")
    L.append("- **Wall jet, Principle and k-ω**: the scorecard log prints values, but Result 105 left the wall-jet "
             "march out of the numerics audit (the march does not converge), so the current reading has no audited "
             "value. A re-read with a converged `walljet.march` would have to print them.")
    L.append("")
    L.append(f"## Definition, version {SCORE_VERSION}: the free choices")
    L.append("")
    L.append("None of these follows from the benchmark; each was chosen. Changing one makes a new version.")
    L.append("")
    for x in DEFINITION["free_choices"]:
        L.append(f"- {x}")
    L.append("")
    L.append("History: " + "; ".join(DEFINITION["history"]) + ".")
    L.append("")
    L.append("**When the choices were fixed.** " + DEFINITION["provenance"] + ".")
    L.append("")
    L.append("## Every row")
    L.append("")
    L.append("z per row and model; \"–\" = no z (see above). Values are in the units of the quantity "
             "(drag and C_f rows: error in %).")
    L.append("")
    L.append("| Family | Row | Quantity | band | kind | " + " | ".join(f"{lab} value | z" for lab in MODELS.values()) + " |")
    L.append("|---|---|---|---|---|" + "---|---|" * len(MODELS))
    seen = []
    for c in cells:
        if (c["family"], c["row"], c["quantity"]) not in seen:
            seen.append((c["family"], c["row"], c["quantity"]))
    for fam, row, q in seen:
        cs = {c["model"]: c for c in cells if (c["family"], c["row"], c["quantity"]) == (fam, row, q)}
        any_c = next(iter(cs.values()))
        band = "not printed" if any_c["lo"] is None else f"{any_c['lo']:g} to {any_c['hi']:g}"
        parts = []
        for col in MODELS:
            c = cs[col]
            parts.append(("–" if c["value"] is None else f"{c['value']:.4g}") + " | " +
                         (fz(c["z"]) if c["z"] is not None else f"– ({c['reason']})"))
        L.append(f"| {fam} | {row} | {q} | {band} | {any_c['band_kind']} | " + " | ".join(parts) + " |")
    return "\n".join(L) + "\n"


def payload(spec, cells, st):
    return dict(
        generated_by="tools/error_size.py", reading=spec["current_label"],
        sources=[LOG, R113, R106, "reports/turbmom_ops/progress_benchmark.json"],
        definition=DEFINITION,
        models=MODELS, summary=st, cells=cells)


def finite(x):
    """JSON has no infinity: a penalised |z| = inf is written as the string "inf"."""
    if isinstance(x, float) and x == float("inf"):
        return "inf"
    if isinstance(x, dict):
        return {k: finite(v) for k, v in x.items()}
    if isinstance(x, list):
        return [finite(v) for v in x]
    return x


def main(argv):
    spec, cells = build()
    st = stats(spec, cells)
    md = render(spec, cells, st)
    js = json.dumps(finite(payload(spec, cells, st)), indent=1, ensure_ascii=False, allow_nan=False) + "\n"
    if "--write" in argv:
        OUT_MD.write_text(md)
        OUT_JSON.write_text(js)
        print(f"written {OUT_MD.relative_to(ROOT)} and {OUT_JSON.relative_to(ROOT)}")
        return 0
    if "--check" in argv:
        stale = [p.relative_to(ROOT).as_posix() for p, t in ((OUT_MD, md), (OUT_JSON, js))
                 if not p.exists() or p.read_text() != t]
        if stale:
            print("error_size: stale " + ", ".join(stale) + ": run `python tools/error_size.py --write`")
            return 1
        print("error_size files are current")
        return 0
    sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
