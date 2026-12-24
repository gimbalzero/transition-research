"""Compute the turbmom progress bar from verified scorecard logs and keep the README in step.

    python tools/progress.py            # print the block
    python tools/progress.py --write    # rewrite the README block between the markers
    python tools/progress.py --check    # exit 1 if the README block is stale (run by the tests)

The definition lives in reports/turbmom_ops/progress_benchmark.json. The number is

    progress = (1/F) * sum over families f of  (rows passed by ONE rule in f) / (rows in f)

for the single rule with the highest progress. Families weigh the same, so 34 boundary-layer rows cannot drown
11 free-shear rows. Rows a rule cannot run, and values whose solver stop test was not met (*), count as failed.
A family with no benchmark rows yet scores 0 and still counts. Only logs recorded PASS in verification.md are read.
Standard library only, so it runs anywhere.

Calibration rows (benchmark v7): progress_benchmark.json "calibration" names each column's declaration of its calibration
rows; the never-seen passes (rows outside it) are printed beside the headline, from per-row marks rebuilt along the
committed chain and checked against the bracket reading (chain_marks, calibration_split).

Audited reading (benchmark v4, Result 109): if progress_benchmark.json names an "audited_reading" (a JSON written by
validation/turbmom_r109_rescore.py) AND verification.md records that script's log as PASS, the bar is read from it:
Result 106's strict labels applied to passes (reading S), only audited columns eligible, and the reading before the
numerics audit printed beside it. Without that PASS row the present (v3) reading is printed, unchanged.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "reports/turbmom_ops/progress_benchmark.json"
HISTORY = ROOT / "reports/turbmom_ops/progress_history.md"
VERIFY = ROOT / "reports/turbmom_ops/verification.md"
README = ROOT / "README.md"
BEGIN, END = "<!-- progress:begin -->", "<!-- progress:end -->"
WIDTH = 30


def verified(name, text):
    return any(name in ln and "| PASS |" in ln for ln in text.splitlines())


def read_table(log, column):
    """Rows of the markdown summary table in `log`: name -> (passed, starred) for the given column."""
    rows, col = {}, None
    for ln in (ROOT / log).read_text().splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if ln.startswith("| Row |"):
            col = cells.index(column) if column in cells else None
            continue
        if col is None or not ln.startswith("|") or ln.startswith("|---"):
            continue
        if "rows passed" in cells[0]:
            break
        cell = cells[col]
        m = re.search(r"\((\d+)/(\d+)\)", cell)
        rows[cells[0]] = (int(m.group(1)) if m else 0, "*" in cell)
    if not rows:
        raise SystemExit(f"progress: no column '{column}' in {log}")
    return rows


def row_marks(log, column, families):
    """Per-row table (scorecard_k format): {(family key, row, quantity): passed}. ✓ passes; * or † (or ✗, –) does not."""
    marks, col = {}, None
    for ln in (ROOT / log).read_text().splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if ln.startswith("| Row |"):
            col = cells.index(column) if column in cells else None
            continue
        if col is None or not ln.startswith("|") or ln.startswith("|---"):
            if col is not None and not ln.startswith("|"):
                break
            continue
        for f in families:
            if any(cells[0].startswith(pfx) for pfx in f.get("row_prefixes", [])):
                if any(x in cells[1] for x in f.get("exclude_quantities", [])):
                    break                # reported in the log, not counted by this benchmark version
                c = cells[col]
                marks[(f["key"], cells[0], cells[1])] = "✓" in c and "*" not in c and "†" not in c
                break
    if col is None:
        raise SystemExit(f"progress: no column '{column}' in {log}")
    return marks


def read_rows(log, column, families, extra=()):
    """Family key -> rows passed, from a per-row table. `extra` is a list of (log, column): a row that also appears
    there (same row name and quantity) is taken from the later log (a re-score of those rows at converged settings,
    or rows the main log cannot hold)."""
    marks = row_marks(log, column, families)
    for xlog, xcol in extra:
        marks.update(row_marks(xlog, xcol, families))
    got = {f["key"]: 0 for f in families}
    seen = {f["key"]: 0 for f in families}
    for (key, _, _), ok in marks.items():
        seen[key] += 1
        got[key] += int(ok)
    for f in families:
        if seen[f["key"]] == 0:          # no log has a row of this family: the rule cannot run it (failed)
            continue
        if seen[f["key"]] != sum(f["rows"].values()):
            raise SystemExit(f"progress: {log} has {seen[f['key']]} rows for family {f['key']}, "
                             f"benchmark has {sum(f['rows'].values())}")
    return got


def heldout(log):
    m = re.findall(r"held-out flags:.*\((\d+)/(\d+) pass\)", (ROOT / log).read_text())
    return (int(m[-1][0]), int(m[-1][1])) if m else None


def score(rule, families, vtext=None):
    if rule.get("format") == "rows":
        extra = [(x["log"], x["column"]) for x in rule.get("extra_logs", [])
                 if vtext is None or verified(x["verified_as"], vtext)]   # an unverified extra log is not read
        got = read_rows(rule["log"], rule["column"], families, extra)
        fam = [(f, got[f["key"]], sum(f["rows"].values())) for f in families]
        return sum(p / n if n else 0.0 for _, p, n in fam) / len(fam), fam
    table = read_table(rule["log"], rule["column"])
    fam = []
    for f in families:
        n = sum(f["rows"].values())
        p = 0
        for name, cap in f["rows"].items():
            got, star = table.get(name, (0, False))
            if star and cap == 1:  # a single-row value at the iteration cap is not a result
                got = 0
            p += min(got, cap)
        fam.append((f, p, n))
    total = sum(p / n if n else 0.0 for _, p, n in fam) / len(fam)
    return total, fam


def audited(spec, vtext):
    """The audited reading (R109) if the benchmark names one and verification.md records its log as PASS, else None."""
    name = spec.get("audited_reading")
    if not name or not verified(Path(name).stem, vtext):
        return None
    a = json.loads((ROOT / "validation" / name).read_text())
    if a.get("stops"):
        raise SystemExit(f"progress: audited reading {name} records a STOP")
    return a


def audited_view(spec, res, a):
    """Rows of the bar under reading S, built from the audited JSON; checks the JSON against the present reading."""
    fams = spec["families"]
    now = {r["rule"]["label"]: r for r in res}
    out = []
    for col, c in a["columns"].items():
        r = now.get(c["label"])
        if r is None or abs(r["total"] - c["totals"]["committed"]) > 1e-12 or any(
                p != c["counts"]["committed"][f["key"]] for f, p, _ in r["fam"]):
            raise SystemExit(f"progress: audited reading is stale for {c['label']} (committed counts differ)")
        fam = [(f, c["counts"]["S"][f["key"]], sum(f["rows"].values())) for f in fams]
        out.append(dict(rule=r["rule"], total=c["totals"]["S"], fam=fam, heldout=None))
    return out


def bracket(spec, vtext):
    """Benchmark v6 (Result 116): a per-column bracket reading, used only once verification.md records its log as PASS.
    The lower end (UNDECIDED and NOT TESTED cells counted as failed) is the headline; the upper end is printed beside
    it. Returned in the current-reading shape with the upper end added."""
    b = spec.get("bracket_reading")
    stem = Path(b["file"]).stem if b else None
    failed = b and any(stem in ln and "| FAIL |" in ln for ln in vtext.splitlines())
    if not b or failed or not (verified(stem, vtext) or b.get("owner_switch")):   # a failed replay ends the switch
        return None
    r = json.loads((ROOT / "validation" / b["file"]).read_text())
    scores = {k: {"new": v["lo"], "new_total": v["P_lo"], "hi": v["hi"], "hi_total": v["P_hi"]}
              for k, v in r["columns"].items()}
    return dict(scores=scores, label=b["label"], link=b["link"], version=spec["version"], bracket=True,
                pending=None if verified(Path(b["file"]).stem, vtext) else b.get("owner_switch"))


def current(spec, vtext):
    """The current reading (Result 113) if the benchmark names one and verification.md records its log as PASS."""
    c = bracket(spec, vtext)
    if c is not None:
        return c
    name = spec.get("current_reading")
    if not name or not verified(Path(name).stem, vtext):
        return None
    c = json.loads((ROOT / "validation" / name).read_text())
    c.update(label=spec["current_label"], link=spec["current_link"],
             version=spec.get("version_current_reading", spec["version"]))
    return c


# ------------------------------------------------------------------------------------------------ calibration (v7)
FREE_IDS = {("plane jet, self-similar", "spreading rate S"): "S:plane_jet",
            ("round jet, self-similar", "spreading rate S"): "S:round_jet",
            ("plane wake, self-similar", "spreading rate S"): "S:plane_wake",
            ("plane wake, marched in physical coordinates, y_1/2 15-30", "spreading rate S"): "S:wake_march",
            ("mixing layer, r = 0 (marched)", "spreading rate S"): "S:mix0",
            ("mixing layer, r = 0.6 (marched)", "spreading rate S"): "S:mix0.6",
            ("mixing layer, r = 0.9 (marched)", "spreading rate S"): "S:mix0.9",
            ("wall jet, marched", "spreading rate S"): "walljet:S",
            ("wall jet, marched", "y_m/y_1/2"): "walljet:ym_yh",
            ("ratio, self-similar", "S_wake / S_plane jet"): "ratio:wake_jet",
            ("ratio, self-similar", "S_round / S_plane"): "ratio:round_plane"}


def row_id(row, quantity):
    """The scorer's row id (the key of the R106-R116 cells) of a scorecard_k row; free-shear rows by FREE_IDS."""
    for pfx, tag in (("channel, Re_tau", "par:channel"), ("pipe, Re_tau", "par:pipe"),
                     ("open channel, Re_tau", "par:open_channel"), ("plane Couette, Re_tau", "par:couette")):
        if row.startswith(pfx):
            return tag + row.split()[-1]
    if row.startswith("Couette-Poiseuille (KKH)"):
        return f"kkh:{row.split()[-1]}:fixed"
    if row.startswith("ZPG boundary layer"):
        return "zpg:" + row.split()[-1]
    m = re.search(r"\), (\w+) x = (\d+)$", row)
    if row.startswith("APG boundary layer") and m:
        return f"apg:{m.group(1)}:{m.group(2)}"
    if (row, quantity) in FREE_IDS:
        return FREE_IDS[(row, quantity)]
    raise SystemExit(f"progress: no row id for '{row}' / '{quantity}'")


def chain_marks(spec, column):
    """Benchmark v7: per-row marks of one column under the bracket reading, {row id: (family, lo, hi)}. Each row
    takes the last mark set along the committed chain (progress_benchmark.json calibration.chain): the per-row log,
    then R109 changed_cells (S), R113 moved (new_pass), R115 cells (r115_pass), R116 cells (lo, hi). Separated rows
    (no solver) fail. The marks must reproduce the bracket file's per-family lo and hi for the column, else this
    raises: the split is never printed from a chain that disagrees with the headline. Two row-level checks as well
    (judge/benchmark_v7_audit.md finding 4): every base mark must equal the committed mark that Result 106 recorded
    for that cell (calibration.row_check, cells[column][id].committed_pass), and every cell in the bracket file's
    per-row counts lists must carry its status (DECIDED IN: pass/pass; DECIDED OUT: fail/fail; UNDECIDED and NOT
    TESTED: fail/pass). Rows no per-row record covers (the wall jet; S-A's KKH rows) are held by the family totals."""
    cal, fams = spec["calibration"], spec["families"]
    m = {}
    for (fam, row, q), ok in row_marks(cal["base_log"], column, fams).items():
        m[row_id(row, q)] = [fam, ok, ok]
    rec = json.loads((ROOT / "validation" / cal["row_check"]).read_text())["cells"].get(column, {})
    bad = sorted(k for k, c in rec.items() if k in m and m[k][1] != c["committed_pass"])
    if bad:
        raise SystemExit(f"progress: base marks of {column} differ from {cal['row_check']} on rows {bad}")
    for f in fams:
        if f["key"] == "sep":
            for r in f["rows"]:
                m["sep:" + r] = ["sep", False, False]
    for name in cal["chain"]:
        d = json.loads((ROOT / "validation" / name).read_text())
        for c in d.get("changed_cells", []):
            if c["column"] == column:
                m[c["key"]][1:] = [c["S"], c["S"]]
        for c in d.get("moved", []):
            if c["column"] == column:
                m[c["key"]][1:] = [c["new_pass"], c["new_pass"]]
        for k, c in d.get("cells", {}).items():
            col, key = k.split("|", 1)
            if col != column:
                continue
            if "lo" in c:
                m[key][1:] = [c["lo"], c["hi"]]
            elif "r115_pass" in c:
                m[key][1:] = [c["r115_pass"], c["r115_pass"]]
    ref = json.loads((ROOT / "validation" / cal["chain"][-1]).read_text())["columns"][column]
    want = {"DECIDED IN": (True, True), "DECIDED OUT": (False, False), "UNDECIDED": (False, True),
            "NOT TESTED": (False, True)}
    bad = sorted(k for s, ks in ref["counts"].items() for k in ks if tuple(map(bool, m[k][1:])) != want[s])
    if bad:
        raise SystemExit(f"progress: per-row marks of {column} differ from the bracket reading's counts on rows {bad}")
    for f in fams:
        lo = sum(int(v[1]) for v in m.values() if v[0] == f["key"])
        hi = sum(int(v[2]) for v in m.values() if v[0] == f["key"])
        if (lo, hi) != (ref["lo"][f["key"]], ref["hi"][f["key"]]):
            raise SystemExit(f"progress: per-row chain for {column}/{f['key']} gives {lo}/{hi}, "
                             f"the bracket reading {ref['lo'][f['key']]}/{ref['hi'][f['key']]}")
    return {k: tuple(v) for k, v in m.items()}


def calibration_split(spec):
    """{column: dict(ns_lo, ns_hi, ns_n, cal_lo, cal_hi, cal_n, link)} from each column's declaration of calibration
    rows (benchmark v7). Never-seen rows are the benchmark rows outside the declaration; counts are of rows, not
    family-weighted. None when the benchmark declares no calibration rows."""
    cal = spec.get("calibration")
    if not cal:
        return None
    out = {}
    for column, path in cal["columns"].items():
        decl = json.loads((ROOT / path).read_text())
        marks = chain_marks(spec, column)
        ids = set(decl["calibration_row_ids"])
        if ids - set(marks):
            raise SystemExit(f"progress: {path} names rows the benchmark does not have: {sorted(ids - set(marks))}")
        cal_rows = [v for k, v in marks.items() if k in ids]
        ns = [v for k, v in marks.items() if k not in ids]
        out[column] = dict(ns_lo=sum(v[1] for v in ns), ns_hi=sum(v[2] for v in ns), ns_n=len(ns),
                           cal_lo=sum(v[1] for v in cal_rows), cal_hi=sum(v[2] for v in cal_rows),
                           cal_n=len(cal_rows), link=path, scope=decl.get("readme_scope", ""),
                           scope_short=decl.get("readme_scope_short", ""))
    return out


def render_current(spec, c):
    """The bar under the current reading only: the best rule of ours by family, then it beside the two standard models.
    No history and no other columns (owner instruction, 2026-12-15)."""
    fams = spec["families"]
    refs = set(spec.get("current_references", ()))
    cols = [(k, v["new"], v["new_total"]) for k, v in c["scores"].items()]
    ours = [x for x in cols if x[0] not in refs]
    best = max(ours, key=lambda x: x[2])
    pct = lambda x: f"{100 * x:3.0f}%"
    nfit = spec.get("fitted_constants", {}).get(best[0], "some")
    br = c.get("bracket", False)
    split = calibration_split(spec) if br else None
    upto = lambda lo, hi: f", up to {hi}" if hi != lo else ""
    ns = (lambda col: f"{split[col]['ns_lo']}/{split[col]['ns_n']}{upto(split[col]['ns_lo'], split[col]['ns_hi'])}"
          if split and col in split else "not declared")
    cs = (lambda col: f"{split[col]['cal_lo']}/{split[col]['cal_n']}{upto(split[col]['cal_lo'], split[col]['cal_hi'])}"
          if split and col in split else "not declared")
    L = [BEGIN,
         "<!-- Generated by tools/progress.py from verified logs. Do not edit by hand: run "
         "`python tools/progress.py --write`. -->",
         "",
         "**Goal: one governing equation for every flow, with no fitted or tuned number (since 2026-12-24); no such rule exists yet.** "
         f"Our best rule ({best[0]}, {nfit} fitted constants, frozen; how they were set: its calibration declaration below) "
         f"passes {100 * best[2]:.0f}%"
         + f" (" + (f"up to {100 * c['scores'][best[0]]['hi_total']:.0f}% if every undecided cell passes; " if br else "")
         + f"benchmark v{c['version']}, reading of [{c['label']}]({c['link']}))."
         + (f" On the rows its constants never saw it passes {ns(best[0])}"
            + (f" ({split[best[0]]['scope']})" if split.get(best[0], {}).get("scope") else "")
            + f"; on its calibration rows, {cs(best[0])}."
            if split else ""),
         "",
         "```text",
         f"{bar(best[2])}  {pct(best[2])}  {best[0]} ({nfit} frozen constants), every flow family"
         + (f"; never-seen rows {ns(best[0])}" + (f" ({split[best[0]]['scope_short']})"
            if split.get(best[0], {}).get("scope_short") else "") if split else ""),
         ""]
    for f in fams:
        n = sum(f["rows"].values()); p = best[1][f["key"]]; x = p / n if n else 0.0
        hi = c["scores"][best[0]]["hi"][f["key"]] if br else p
        L.append(f"  {f['name'][:44]:<44} {bar(x, 20)} {pct(x)}  {p}/{n} rows" + (f" (up to {hi})" if hi != p else ""))
    L.append("")
    L.append(f"  {'Ours, fitted: ' + best[0]:<44} {bar(best[2], 20)} {pct(best[2])}"
             + (f"  (up to {100 * c['scores'][best[0]]['hi_total']:.0f}%)" if br else ""))
    for name, _, tot in sorted((x for x in cols if x[0] in refs), key=lambda x: -x[2]):
        L.append(f"  {'Standard model, fitted: ' + spec['current_references'][name]:<44} {bar(tot, 20)} {pct(tot)}")
    if split:
        L.append("")
        L.append("  Rows outside each column's calibration rows (never seen by its constants), passed / rows.")
        L.append("  Each column's never-seen rows are a different set: read each line alone, not as a ranking.")
        L.append("  The standard models' never-seen counts are lower bounds, partly unverified (sources not read);")
        L.append("  the bound covers constants and unread sources, not benchmark conventions (see the declarations).")
        for name in [best[0]] + sorted((x[0] for x in cols if x[0] in refs), key=lambda n: -c["scores"][n]["new_total"]):
            label = spec["current_references"].get(name, name)
            L.append(f"  {label:<44} never-seen {ns(name):<12} calibration {cs(name)}")
    L.append("```")
    L.append("")
    L.append("**How the number is made.** Each flow family counts equally. A family's score is the share of its "
             "benchmark rows that one frozen rule gets inside the measured range, with every value numerically "
             "converged (a value that is not counts as failed). The same rule and constants are used for every family. "
             "The rule scored here uses a small set of constants fitted on declared calibration flows and frozen, which the goal of 2026-12-24 no longer allows for new rules "
             "([goal.md](reports/turbmom_ops/goal.md)); the standard models are the references. "
             "Rows no solver can run yet (separated flows) count as failed. The two standard models are scored by the "
             "same code and the same rules. "
             + ("Reading of Result 116: every value within 2% of a band edge was re-solved on three grids and "
                "decided by its discretisation uncertainty; the cells still undecided count as failed in the headline "
                "and as passed in the upper end. The pressure-gradient rows use the corrected inflow of Result 115 for "
                "the Principle, Result 61 and the two standard models (the K columns keep the Result 113 reading). " if br else "")
             + (f"{c['pending']} " if c.get("pending") else "")
             + ("Calibration rows (benchmark v7) are the rows whose data set a column's constants were fitted on, or "
                "chosen with in view; a row that cannot be excluded, or whose data are of the source's year or of "
                "mixed dates, counts as calibration. One data-set-level standard for every column. For the two "
                "standard models this rests partly on sources not read, so their never-seen counts are lower bounds, "
                "partly unverified; the bound covers their constants and the unread sources only, not benchmark "
                "conventions (the Result 116 F8 convention was chosen with every column's APG outcomes known). The "
                "same-year/mixed-date clause has not been judged; without it the standard models' counts would be "
                "higher. Never-seen rows are the rest, counted as rows, not weighted by family; they are a "
                "different set for each column, so the lines are not a ranking. Declarations: "
                + ", ".join(f"[{spec['current_references'].get(k, k)}]({v['link']})" for k, v in split.items())
                + ". " if split else "")
             + "Definition: "
             "[progress_benchmark.json](reports/turbmom_ops/progress_benchmark.json); "
             "history: [progress_history.md](reports/turbmom_ops/progress_history.md).")
    L.append(END)
    return "\n".join(L) + "\n", dict(total=best[2])


def bar(x, width=WIDTH):
    full = round(x * width)
    return "█" * full + "░" * (width - full)


def compute():
    spec = json.loads(SPEC.read_text())
    vtext = VERIFY.read_text()
    out = []
    ok = {r["label"] for r in spec["rules"] if verified(r["verified_as"], vtext) and "fallback_for" not in r}
    for rule in spec["rules"]:
        if not verified(rule["verified_as"], vtext):
            continue
        if rule.get("fallback_for") in ok:  # a fallback is read only while its primary log is unverified
            continue
        total, fam = score(rule, spec["families"], vtext)
        ho = None
        if rule.get("heldout_log") and verified(rule["heldout_verified_as"], vtext):
            ho = heldout(rule["heldout_log"])
        out.append(dict(rule=rule, total=total, fam=fam, heldout=ho))
    return spec, out


def render(vtext=None):
    spec0 = json.loads(SPEC.read_text())
    c = current(spec0, VERIFY.read_text() if vtext is None else vtext)
    if c is not None:
        return render_current(spec0, c)
    spec, res = compute()
    a = audited(spec, VERIFY.read_text() if vtext is None else vtext)
    before = res
    if a is not None:
        res = audited_view(spec, res, a)
        version = spec.get("version_audited_reading", spec["version"])
    else:
        version = spec.get("version_without_audited_reading", spec["version"])
    ours = [r for r in res if not r["rule"].get("reference")]
    best = max(ours, key=lambda r: r["total"])
    default = next(r for r in ours if "default" in r["rule"]["label"] or "fallback" in r["rule"]["label"])
    ref = [r for r in res if r["rule"].get("reference")]
    pct = lambda x: f"{100 * x:3.0f}%"
    L = [BEGIN,
         "<!-- Generated by tools/progress.py from verified logs. Do not edit by hand: run "
         "`python tools/progress.py --write`. -->",
         "",
         f"**Progress toward one rule for every flow: {100 * best['total']:.0f}%** "
         f"(benchmark v{version}, " + ("audited reading of Result 109, " if a is not None else "")
         + f"best single rule: {best['rule']['label']})",
         "",
         "```text",
         f"{bar(best['total'])}  {pct(best['total'])}  one rule, one constant set, every flow family",
         ""]
    for f, p, n in best["fam"]:
        x = p / n if n else 0.0
        tail = f"{p}/{n} rows" if n else "no benchmark yet"
        L.append(f"  {f['name'][:44]:<44} {bar(x, 20)} {pct(x)}  {tail}")
    if a is not None:                    # rule 5 of R109: the held-out line is not re-read
        ho = next((r for r in before if r["heldout"] and r["rule"]["label"] == a["heldout"]["shown"]), None)
        if ho:
            hp, hn = ho["heldout"]
            lead = "" if best["rule"].get("heldout_log") else "; leading column: no held-out log"
            L.append(f"  {'Blind held-out checks (never tuned on)':<44} {bar(hp / hn, 20)} {pct(hp / hn)}  "
                     f"{hp}/{hn} checks ({ho['rule']['label']}, not audited{lead})")
    elif best["heldout"]:
        hp, hn = best["heldout"]
        L.append(f"  {'Blind held-out checks (never tuned on)':<44} {bar(hp / hn, 20)} {pct(hp / hn)}  {hp}/{hn} checks")
    L.append("")
    L.append(f"  {'Default rule (' + default['rule']['label'].split(' (')[0] + ')':<44} "
             f"{bar(default['total'], 20)} {pct(default['total'])}")
    for r in ref:
        L.append(f"  {'Reference: ' + r['rule']['label'].split(', reference')[0]:<44} {bar(r['total'], 20)} "
                 f"{pct(r['total'])}")
    if a is not None:
        b0 = max((r for r in before if not r["rule"].get("reference")), key=lambda r: r["total"])
        L.append("")
        L.append(f"  {'Before the numerics audit (v' + str(spec.get('version_without_audited_reading', '')) + ')':<44} "
                 f"{bar(b0['total'], 20)} {pct(b0['total'])}  {b0['rule']['label']}")
        cols = {c["label"] for c in a["columns"].values()}
        for r in before:                 # rule 4: every column the audit did not score, including any added later
            if r["rule"]["label"] not in cols:
                L.append(f"  {'Not audited: ' + r['rule']['label']:<44} {bar(r['total'], 20)} {pct(r['total'])}  "
                         "not eligible")
    L.append("```")
    if a is not None:
        L.append("")
        L.append("**Audited reading ([Result 109](reports/turbmom_results/R109.md)).** A cell that the numerics audit "
                 "([Result 106](reports/turbmom_results/R106.md)) labelled NOT CONVERGED counts as failed, and a "
                 "CONVERGED cell is scored on its refined value. Columns the audit did not cover are not eligible for "
                 "the bar. The held-out line is not re-read. The line \"before the numerics audit\" is the previous "
                 "reading.")
    if best["rule"].get("no_grid_check"):
        L.append("")
        L.append(f"Caveat: {best['rule']['label']}'s scorecard log has no per-row grid check, so values whose two grids "
                 "differ by more than 2% cannot be excluded for it as they are for the models in "
                 "[scorecard_k](reports/turbmom_results/scorecard_k.md). Its number may be optimistic.")
    L.append("")
    L.append("**How the number is made.** Each flow family counts equally. A family's score is the share of its "
             "benchmark rows that one frozen rule gets inside the measured range (±3% of DNS or ±5% of LES for drag; "
             "the spread across experiments for spreading rates). The same rule and constants must be used for every "
             "family: taking the best rule per family is not allowed. Rows the rule cannot run, and values whose "
             "solver did not converge, count as failures. Rows no solver can run yet (separated flows) count as failed, "
             "so the bar cannot reach 100% by ignoring them. Only logs recorded as PASS in "
             "[verification.md](reports/turbmom_ops/verification.md) are read. The bar can go down: adding a hard "
             "family, or a failed re-check, lowers it. Definition: "
             "[progress_benchmark.json](reports/turbmom_ops/progress_benchmark.json); "
             "history: [progress_history.md](reports/turbmom_ops/progress_history.md).")
    L.append("")
    L.append("**What it does not measure.** It counts outcomes, not understanding: a rule can pass rows for the "
             "wrong reason, which is why held-out checks are shown separately and every result is audited. 100% "
             "on this benchmark would mean the stated families are covered, not that turbulence is solved.")
    L.append(END)
    return "\n".join(L) + "\n", best


def readme_block():
    t = README.read_text()
    i, j = t.find(BEGIN), t.find(END)
    if i < 0 or j < 0:
        return t, None, None
    return t, i, j + len(END) + 1


def main(argv):
    block, best = render()
    if "--write" in argv:
        t, i, j = readme_block()
        if i is None:
            raise SystemExit("progress: README has no progress markers")
        README.write_text(t[:i] + block + t[j:])
        print(f"README progress block written: {100 * best['total']:.1f}%")
        return 0
    if "--check" in argv:
        t, i, j = readme_block()
        if i is None or t[i:j] != block:
            print("README progress block is stale: run `python tools/progress.py --write`")
            return 1
        print("README progress block is current")
        return 0
    sys.stdout.write(block)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
