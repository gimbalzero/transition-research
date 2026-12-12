"""Check the claims files: what each derivation states as exact, conditional, assumed, observed and predicted.

  python tools/check_claims.py            # check every reports/turbmom_ops/claims/*.json; exit 1 on any failure
  python tools/check_claims.py --write    # also rewrite reports/turbmom_ops/claims/index.md (a derived file)
  python tools/check_claims.py --lean     # also compile each cited Lean file and read each theorem's axioms

Design and limits: reports/turbmom_ops/claims/README.md. The kinds are DECLARED by the author of the file. This tool
checks that the declared evidence exists and has the declared form; it cannot tell whether a statement in words says
what its evidence shows, or whether a Lean statement is the one the derivation needs. That is the judge's job
(judge audit of this tool: reports/turbmom_ops/judge/claims_layer_audit.md).

  exact        follows from the governing equations with no modelling. `proof`:
                 lean      a theorem in a committed .lean file; with --lean its axioms are read from Lean itself
                 symbolic  an exact residual or identity printed by a committed script (text evidence only)
                 numeric   a numerical witness; supports, does not prove
                 paper     a written proof only
  conditional  follows exactly from the assumptions named in `under` (claim ids of kind assumption). Same `proof`.
  assumption   a closure assumption or a calibrated constant. Carries no evidence.
  observation  a number read from committed data: `data` names the data files, `evidence` the log line.
  prediction   a number frozen before the test: freeze commit, the file and text frozen, a finite pass band and an
               outcome. The freeze commit must be a strict ancestor of the commit that last changed each evidence
               log, and the frozen text must be in the named file at the freeze commit.
"""
import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAIMS = ROOT / "reports" / "turbmom_ops" / "claims"
KINDS = {"exact", "conditional", "assumption", "observation", "prediction"}
PROOFS = {"lean", "symbolic", "numeric", "paper"}
OUTCOMES = {"pass", "fail", "untested", "withdrawn"}
COVERAGE = {"partial", "full"}
NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
CORE_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
COMPILER_AXIOMS = {"Lean.ofReduceBool", "Lean.trustCompiler"}
BIG = 1e12


def git(*args, root=ROOT):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and abs(x) < BIG


def check_evidence(ev, root, text_only=False):
    """Return (errors, values). values are the numbers matched (floats) or strings."""
    errs, vals = [], []
    log = ev.get("log")
    if not log or "match" not in ev:
        return ["evidence needs `log` and `match`"], vals
    p = root / log
    if not p.is_file():
        return [f"{log}: log not found"], vals
    script = p.with_suffix(".py")
    if not script.is_file() or not script.read_text().strip():
        errs.append(f"{log}: no script beside the log")
    try:
        rx = re.compile(ev["match"].replace("{NUM}", NUM))
    except re.error as e:
        return [f"bad regular expression: {e}"], vals
    if "v" not in rx.groupindex:
        return ["`match` needs a group named v"], vals
    literal = re.sub(r"\(\?P<v>.*?\)|\{NUM\}|\\.|[\[\](){}.*+?|^$]", "", ev["match"])
    if len(re.sub(r"\s", "", literal)) < 4:
        errs.append("`match` must anchor on at least four literal characters of the log line")
    bounds = [k for k in ("min", "max", "equals") if k in ev]
    for k in bounds + (["tol"] if "tol" in ev else []):
        if not finite(ev[k]):
            errs.append(f"bound `{k}` must be a finite number below {BIG:g} in size")
    if "text" in ev and bounds:
        errs.append("give either `text` or numeric bounds, not both")
    if "text" not in ev and not bounds:
        errs.append("evidence needs a bound: min, max, equals or text")
    if text_only and "text" not in ev:
        errs.append("a symbolic proof takes `text` evidence only (an exact residual or identity, not a number in a band)")
    found = [m.group("v") for m in rx.finditer(p.read_text())]
    want = ev.get("count")
    if want is not None and len(found) != want:
        errs.append(f"{log}: {len(found)} matches, expected {want}")
    if not found:
        errs.append(f"{log}: no match for /{ev['match']}/")
    for s in found:
        if "text" in ev:
            vals.append(s)
            if s != ev["text"]:
                errs.append(f"{log}: found {s!r}, expected {ev['text']!r}")
            continue
        try:
            x = float(s)
        except ValueError:
            errs.append(f"{log}: {s!r} is not a number (use `text` for a non-numeric check)")
            continue
        if not math.isfinite(x):
            errs.append(f"{log}: {s!r} is not finite")
            continue
        vals.append(x)
        if "min" in ev and not x >= ev["min"]:
            errs.append(f"{log}: {x} < min {ev['min']}")
        if "max" in ev and not x <= ev["max"]:
            errs.append(f"{log}: {x} > max {ev['max']}")
        if "equals" in ev and not abs(x - ev["equals"]) <= ev.get("tol", 0.0):
            errs.append(f"{log}: {x} != {ev['equals']} (tol {ev.get('tol', 0.0)})")
    return errs, vals


def check_lean_text(spec, root):
    """Offline check: the file and the theorem exist. `theorem` is the fully qualified name (Namespace.name)."""
    f, th = spec.get("file"), spec.get("theorem")
    if not f or not th:
        return ["`lean` needs `file` and `theorem`"]
    p = root / f
    if not p.is_file():
        return [f"{f}: Lean file not found"]
    if spec.get("trust") not in (None, "compiler"):
        return [f"{f}: `trust` may only be \"compiler\""]
    short = th.rsplit(".", 1)[-1]
    if not re.search(rf"^\s*(?:private\s+|protected\s+)?(?:theorem|lemma)\s+{re.escape(short)}(?![\w.'!?])", p.read_text(), re.M):
        return [f"{f}: no theorem named {short}"]
    return []


def lean_axioms(file, theorems, root, exe):
    """Compile `file` with `#print axioms` appended for each theorem. Return (error or None, {theorem: set of axioms})."""
    src = (root / file).read_text()
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp) / "Check.lean"
        t.write_text(src + "\n" + "".join(f"#print axioms {th}\n" for th in theorems))
        r = subprocess.run([exe, str(t)], cwd=root, capture_output=True, text=True)
    out = r.stdout + r.stderr
    if r.returncode != 0:
        return out.strip()[:600], {}
    if re.search(r"declaration uses 'sorry'|\bsorryAx\b", out):
        return "uses sorry", {}
    got = {}
    for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])", out):
        got[m.group(1)] = set(x.strip() for x in (m.group(3) or "").replace("\n", " ").split(",") if x.strip())
    return None, got


def check_lean_compiled(specs, root, exe):
    """specs: list of (claim id, lean spec). Lean itself reports each theorem's axioms; nothing is read from text."""
    errs, by_file = [], {}
    for cid, sp in specs:
        by_file.setdefault(sp["file"], []).append((cid, sp))
    for f, items in sorted(by_file.items()):
        err, got = lean_axioms(f, [sp["theorem"] for _, sp in items], root, exe)
        print(f"lean {f}: {'FAIL' if err else 'ok'} ({len(items)} theorems)")
        if err:
            errs.append(f"lean {f}: {err}")
            continue
        for cid, sp in items:
            th = sp["theorem"]
            if th not in got:
                errs.append(f"{cid}: Lean did not report axioms for {th} (give the fully qualified name)")
                continue
            extra = got[th] - CORE_AXIOMS - COMPILER_AXIOMS
            compiler = bool(got[th] & COMPILER_AXIOMS)
            if extra:
                errs.append(f"{cid}: {th} depends on axioms {sorted(extra)}")
            if compiler and sp.get("trust") != "compiler":
                errs.append(f"{cid}: {th} trusts the compiler ({sorted(got[th] & COMPILER_AXIOMS)}); declare \"trust\": \"compiler\"")
            if not compiler and sp.get("trust") == "compiler":
                errs.append(f"{cid}: {th} declares compiler trust but Lean reports none")
    return errs


def check_freeze(c, root):
    errs = []
    sha = c.get("frozen_at", "")
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        return ["prediction needs `frozen_at`, a full 40-character commit"]
    if git("rev-parse", "--is-shallow-repository", root=root).stdout.strip() != "false":
        return ["shallow clone or no repository: the freeze commit cannot be checked (fetch the full history)"]
    if git("merge-base", "--is-ancestor", sha, "HEAD", root=root).returncode != 0:
        return [f"freeze commit {sha[:9]} is not an ancestor of HEAD"]
    ff, text = c.get("frozen_file"), c.get("frozen_contains")
    if not ff or not text:
        return ["prediction needs `frozen_file` and `frozen_contains`"]
    if len(text) < 20 or not re.search(r"\d", text):
        errs.append("`frozen_contains` must be at least 20 characters and include the frozen number")
    out = git("show", f"{sha}:{ff}", root=root)
    if out.returncode != 0:
        errs.append(f"{ff} does not exist at {sha[:9]}")
    elif text not in out.stdout:
        errs.append(f"{ff} at {sha[:9]} does not contain the frozen text {text!r}")
    for ev in c.get("evidence", []):
        log = ev.get("log", "")
        last = git("log", "-1", "--format=%H", "--", log, root=root).stdout.strip()
        if not last:
            errs.append(f"{log}: not committed, so it cannot be dated against the freeze")
        elif last == sha or git("merge-base", "--is-ancestor", sha, last, root=root).returncode != 0:
            errs.append(f"{log}: last changed at {last[:9]}, which is not after the freeze commit {sha[:9]}")
    return errs


def check_claim(c, root, kinds_by_id=None):
    """Return (errors, checked): checked is True when the tool checked the declared evidence itself."""
    errs = []
    kind = c.get("kind")
    if kind not in KINDS:
        return [f"kind {kind!r} not in {sorted(KINDS)}"], False
    if not c.get("statement"):
        errs.append("no statement")
    proof = c.get("proof")
    evs = c.get("evidence", [])
    vals = []
    for ev in evs:
        e, v = check_evidence(ev, root, text_only=kind in ("exact", "conditional") and proof == "symbolic")
        errs += e
        vals += v
    checked = False
    if kind == "assumption":
        if evs or "proof" in c or "lean" in c:
            errs.append("an assumption carries no evidence or proof (state support as a separate observation)")
    elif kind == "observation":
        data = c.get("data", [])
        if not evs:
            errs.append("an observation needs evidence")
        if not data:
            errs.append("an observation names its `data` files (paths under data/)")
        for d in data:
            if not str(d).startswith("data/") or not (root / d).exists():
                errs.append(f"data path {d!r} is not an existing path under data/")
        checked = bool(evs and data)
    elif kind in ("exact", "conditional"):
        if kind == "conditional":
            under = c.get("under", [])
            if not under:
                errs.append("a conditional claim names the assumptions it rests on in `under`")
            for u in under:
                if kinds_by_id is not None and kinds_by_id.get(u) != "assumption":
                    errs.append(f"`under` names {u!r}, which is not an assumption in this file")
        elif "under" in c:
            errs.append("an exact claim has no `under`; a statement that rests on assumptions is `conditional`")
        if proof not in PROOFS:
            errs.append(f"proof {proof!r} not in {sorted(PROOFS)}")
        elif proof == "lean":
            errs += check_lean_text(c.get("lean", {}), root)
            if evs:
                errs.append("a Lean proof carries no log evidence")
            checked = True
        elif proof == "paper":
            if evs:
                errs.append("a paper proof carries no evidence here (add a numeric witness as its own claim)")
        else:
            if not evs:
                errs.append(f"proof `{proof}` needs evidence")
            checked = proof == "symbolic" and bool(evs)
    else:
        errs += check_freeze(c, root)
        out = c.get("outcome")
        band = c.get("pass", {})
        if out not in OUTCOMES:
            errs.append(f"outcome {out!r} not in {sorted(OUTCOMES)}")
        if not any(k in band for k in ("min", "max")) or not all(finite(band[k]) for k in band) or set(band) - {"min", "max"}:
            errs.append("prediction needs a finite `pass` band (min and/or max)")
            band = {}
        if out in ("pass", "fail"):
            nums = [v for v in vals if isinstance(v, float)]
            if not nums:
                errs.append("a tested prediction needs evidence with a numeric match")
            elif band:
                ok = all(band.get("min", -math.inf) <= x <= band.get("max", math.inf) for x in nums)
                if ok != (out == "pass"):
                    errs.append(f"outcome `{out}` disagrees with the logged value(s) {nums} and the band {band}")
            checked = True
        elif evs:
            errs.append(f"an `{out}` prediction carries no evidence")
    return errs, checked


def check_file(path, root):
    """Return (errors, meta, rows, lean specs); rows are (id, kind, how, checked, statement)."""
    try:
        d = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        return [f"{path.name}: invalid JSON: {e}"], {}, [], []
    errs, rows, lean, seen = [], [], [], set()
    for key in ("id", "source", "claims", "coverage"):
        if key not in d:
            errs.append(f"{path.name}: missing `{key}`")
    if d.get("id") and d["id"] != path.stem:
        errs.append(f"{path.name}: id {d['id']!r} does not match the file name")
    cov = d.get("coverage", {})
    if not isinstance(cov, dict) or cov.get("status") not in COVERAGE:
        errs.append(f"{path.name}: coverage.status must be one of {sorted(COVERAGE)}")
    elif cov["status"] == "full" and not (cov.get("judge") and (root / cov["judge"]).is_file()):
        errs.append(f"{path.name}: coverage `full` needs `judge`, the report that confirmed nothing load-bearing is missing")
    elif cov["status"] == "partial" and not cov.get("missing"):
        errs.append(f"{path.name}: coverage `partial` says what is `missing`")
    src = str(d.get("source", "")).split("#")[0]
    if src and not (root / src).is_file():
        errs.append(f"{path.name}: source {src} not found")
    claims = d.get("claims", [])
    kinds_by_id = {c.get("id"): c.get("kind") for c in claims}
    for c in claims:
        cid = c.get("id", "?")
        if cid in seen:
            errs.append(f"{path.name}: duplicate claim id {cid}")
        seen.add(cid)
        e, checked = check_claim(c, root, kinds_by_id)
        errs += [f"{path.name} {cid}: {x}" for x in e]
        kind = c.get("kind", "?")
        how = c.get("proof", "") if kind in ("exact", "conditional") else c.get("outcome", "") if kind == "prediction" else ""
        if how == "lean":
            sp = c.get("lean", {})
            if not e:
                lean.append((f"{path.name} {cid}", sp))
            if sp.get("trust") == "compiler":
                how = "lean (compiler-trusted)"
        rows.append((cid, kind, how or "", checked, c.get("statement", "")))
    if not claims:
        errs.append(f"{path.name}: no claims")
    return errs, d, rows, lean


def index_text(tables):
    out = ["# Claims index", "",
           "Generated by `python tools/check_claims.py --write`; do not edit. Design and limits: [README.md](README.md).", "",
           "**How to read it.** The kinds are declared by each file's author and reviewed by the judge. The tool checks",
           "that the declared evidence exists and has the declared form. The counts below are counts of rows, not a",
           "measure of how much of a derivation is proved: a main theorem can be one `paper` row beside many small Lean",
           "lemmas. Read the `paper` column and the coverage column first.", "",
           "| File | Coverage | Lean | Symbolic | Numeric witness | Paper only | Assumptions | Observations | "
           "Predictions (pass / fail / untested or withdrawn) |", "|---|---|---|---|---|---|---|---|---|"]
    proofish = ("exact", "conditional")
    for name, meta, rows in tables:
        n = lambda kinds, how=None: sum(1 for r in rows if r[1] in kinds and (how is None or r[2] in how))
        cov = meta.get("coverage", {})
        covtxt = cov.get("status", "?") + (f": missing {cov['missing']}" if cov.get("status") == "partial" else "")
        out.append(f"| [{name}]({name}.json) | {covtxt.replace('|', '/')} | "
                   f"{n(proofish, ('lean', 'lean (compiler-trusted)'))} | {n(proofish, ('symbolic',))} | "
                   f"{n(proofish, ('numeric',))} | {n(proofish, ('paper',))} | {n(('assumption',))} | "
                   f"{n(('observation',))} | {n(('prediction',), ('pass',))} / {n(('prediction',), ('fail',))} / "
                   f"{n(('prediction',), ('untested', 'withdrawn'))} |")
    for name, meta, rows in tables:
        out += ["", f"## {name}", "", "| Claim | Kind | How | Evidence checked by the tool | Statement |", "|---|---|---|---|---|"]
        for cid, kind, how, checked, st in rows:
            out.append(f"| {cid} | {kind} | {how} | {'yes' if checked else 'no'} | {st.replace('|', '/')} |")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="rewrite claims/index.md")
    ap.add_argument("--lean", action="store_true", help="compile cited Lean files and read each theorem's axioms")
    a = ap.parse_args(argv)
    errs, tables, lean = [], [], []
    for p in sorted(CLAIMS.glob("*.json")):
        e, meta, rows, sp = check_file(p, ROOT)
        errs += e
        lean += sp
        tables.append((p.stem, meta, rows))
    text = index_text(tables)
    idx = CLAIMS / "index.md"
    if a.write:
        idx.write_text(text)
    elif not idx.is_file() or idx.read_text() != text:
        errs.append("reports/turbmom_ops/claims/index.md is stale: run python tools/check_claims.py --write")
    if a.lean:
        exe = shutil.which("lean")
        if not exe:
            errs.append("--lean: `lean` is not on PATH")
        else:
            errs += check_lean_compiled(lean, ROOT, exe)
    for e in errs:
        print("FAIL", e)
    rows = [r for _, _, rr in tables for r in rr]
    count = lambda f: sum(1 for r in rows if f(r))
    print(f"claims: {len(tables)} files, {len(rows)} rows: "
          f"{count(lambda r: r[2].startswith('lean'))} Lean ({'compiled' if a.lean else 'NOT compiled in this run'}), "
          f"{count(lambda r: r[2] == 'symbolic')} symbolic, {count(lambda r: r[2] == 'numeric')} numeric witnesses, "
          f"{count(lambda r: r[2] == 'paper')} paper only, {count(lambda r: r[1] == 'assumption')} assumptions, "
          f"{count(lambda r: r[1] == 'observation')} observations, {count(lambda r: r[1] == 'prediction')} predictions; "
          f"{len(errs)} failures")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
