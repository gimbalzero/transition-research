"""Machine check of the claims files: what each derivation proves, assumes and predicts, tied to evidence.

  python tools/check_claims.py            # check every reports/turbmom_ops/claims/*.json; exit 1 on any failure
  python tools/check_claims.py --write    # also rewrite reports/turbmom_ops/claims/index.md (a derived file)
  python tools/check_claims.py --lean     # also compile every Lean file a claim cites (needs `lean` on PATH)

Design: reports/turbmom_ops/claims/README.md. A claims file lists every load-bearing statement of one derivation or
note, each with a kind:

  exact        follows from the governing equations with no modelling. `proof` says how it is checked:
                 lean      a theorem in a committed .lean file (no sorry, no axiom); compiled with --lean and in CI
                 symbolic  a committed script's log line (a symbolic residual or identity)
                 numeric   a committed script's log line (a numerical witness; supports, does not prove)
                 paper     a written proof only; counted as NOT machine-checked
  assumption   a closure assumption or a calibrated constant. Never carries evidence of truth; it is listed so that
               nothing assumed can be read as proved.
  observation  a fact read from committed data through a committed log line.
  prediction   a number frozen at a commit before the test, with a pass band and an outcome. The checker confirms
               that the freeze commit is an ancestor of HEAD, that the frozen text was in the named file at that
               commit, and that the outcome agrees with the logged number and the band.

Evidence is a list of {log, match, ...}: `match` is a regular expression with a group named v; every match in the
log must satisfy the bounds given (min, max, equals with tol, or text for a non-numeric group). `count` fixes the
number of matches; otherwise at least one is required. The log must have a tracked script beside it, so that
tools/verify_logs.py or the directory's own replay reproduces it.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAIMS = ROOT / "reports" / "turbmom_ops" / "claims"
KINDS = {"exact", "assumption", "observation", "prediction"}
PROOFS = {"lean", "symbolic", "numeric", "paper"}
OUTCOMES = {"pass", "fail", "untested", "withdrawn"}
NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"


def git(*args, root=ROOT):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def check_evidence(ev, root):
    """Return (errors, values). values are the numbers matched (floats) or strings."""
    errs, vals = [], []
    log = ev.get("log")
    if not log or "match" not in ev:
        return ["evidence needs `log` and `match`"], vals
    p = root / log
    if not p.is_file():
        return [f"{log}: log not found"], vals
    if not p.with_suffix(".py").is_file():
        errs.append(f"{log}: no script beside the log")
    try:
        rx = re.compile(ev["match"].replace("{NUM}", NUM))
    except re.error as e:
        return [f"bad regular expression: {e}"], vals
    if "v" not in rx.groupindex:
        return ["`match` needs a group named v"], vals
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
        vals.append(x)
        if "min" in ev and not x >= ev["min"]:
            errs.append(f"{log}: {x} < min {ev['min']}")
        if "max" in ev and not x <= ev["max"]:
            errs.append(f"{log}: {x} > max {ev['max']}")
        if "equals" in ev and not abs(x - ev["equals"]) <= ev.get("tol", 0.0):
            errs.append(f"{log}: {x} != {ev['equals']} (tol {ev.get('tol', 0.0)})")
    if not any(k in ev for k in ("min", "max", "equals", "text")):
        errs.append("evidence needs a bound: min, max, equals or text")
    return errs, vals


def check_lean(spec, root):
    """A cited theorem must exist; its file has no sorry, axiom or admit. `native_decide` (which trusts the compiler,
    not the kernel) is allowed in a theorem's own proof only when the claim declares "trust": "compiler"."""
    errs = []
    f, th = spec.get("file"), spec.get("theorem")
    if not f or not th:
        return ["`lean` needs `file` and `theorem`"]
    p = root / f
    if not p.is_file():
        return [f"{f}: Lean file not found"]
    src = re.sub(r"/-.*?-/", "", p.read_text(), flags=re.S)
    src = re.sub(r"--.*", "", src)
    m = re.search(rf"^\s*(?:theorem|lemma)\s+{re.escape(th)}\b", src, re.M)
    if not m:
        return [f"{f}: no theorem named {th}"]
    for word in ("sorry", "axiom", "admit"):
        if re.search(rf"\b{word}\b", src):
            errs.append(f"{f}: contains `{word}`")
    nxt = re.search(r"^\s*(?:theorem|lemma|def|abbrev|instance|structure|inductive|namespace|end)\b", src[m.end():], re.M)
    body = src[m.start(): m.end() + nxt.start()] if nxt else src[m.start():]
    native = bool(re.search(r"\bnative_decide\b", body))
    declared = spec.get("trust") == "compiler"
    if native and not declared:
        errs.append(f"{f}: {th} uses native_decide; declare \"trust\": \"compiler\" in the claim's `lean` entry")
    if declared and not native:
        errs.append(f"{f}: {th} declares compiler trust but does not use native_decide")
    return errs


def check_freeze(c, root):
    errs, notes = [], []
    sha = c.get("frozen_at", "")
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        return ["prediction needs `frozen_at`, a full 40-character commit"], notes
    if git("rev-parse", "--is-shallow-repository", root=root).stdout.strip() == "true":
        return errs, ["shallow clone: freeze commit not checked"]
    if git("merge-base", "--is-ancestor", sha, "HEAD", root=root).returncode != 0:
        return [f"freeze commit {sha[:9]} is not an ancestor of HEAD"], notes
    ff, text = c.get("frozen_file"), c.get("frozen_contains")
    if not ff or not text:
        return ["prediction needs `frozen_file` and `frozen_contains`"], notes
    out = git("show", f"{sha}:{ff}", root=root)
    if out.returncode != 0:
        errs.append(f"{ff} does not exist at {sha[:9]}")
    elif text not in out.stdout:
        errs.append(f"{ff} at {sha[:9]} does not contain the frozen text {text!r}")
    return errs, notes


def check_claim(c, root):
    """Return (errors, notes, machine) where machine is True if a machine checks the claim itself."""
    errs, notes = [], []
    kind = c.get("kind")
    if kind not in KINDS:
        return [f"kind {kind!r} not in {sorted(KINDS)}"], notes, False
    if not c.get("statement"):
        errs.append("no statement")
    evs = c.get("evidence", [])
    vals = []
    for ev in evs:
        e, v = check_evidence(ev, root)
        errs += e
        vals += v
    machine = False
    if kind == "assumption":
        if evs or "proof" in c or "lean" in c:
            errs.append("an assumption carries no evidence or proof (state support as a separate observation)")
    elif kind == "observation":
        if not evs:
            errs.append("an observation needs evidence")
        machine = bool(evs)
    elif kind == "exact":
        proof = c.get("proof")
        if proof not in PROOFS:
            errs.append(f"proof {proof!r} not in {sorted(PROOFS)}")
        elif proof == "lean":
            errs += check_lean(c.get("lean", {}), root)
            machine = True
        elif proof == "paper":
            if evs:
                errs.append("a paper proof carries no evidence here (add a numeric witness as its own claim)")
        else:
            if not evs:
                errs.append(f"proof `{proof}` needs evidence")
            machine = proof == "symbolic" and bool(evs)
    else:
        e, n = check_freeze(c, root)
        errs += e
        notes += n
        out = c.get("outcome")
        band = c.get("pass", {})
        if out not in OUTCOMES:
            errs.append(f"outcome {out!r} not in {sorted(OUTCOMES)}")
        if "min" not in band and "max" not in band:
            errs.append("prediction needs a `pass` band (min and/or max)")
        if out in ("pass", "fail"):
            nums = [v for v in vals if isinstance(v, float)]
            if not nums:
                errs.append("a tested prediction needs evidence with a numeric match")
            else:
                ok = all(band.get("min", float("-inf")) <= x <= band.get("max", float("inf")) for x in nums)
                if ok != (out == "pass"):
                    errs.append(f"outcome `{out}` disagrees with the logged value(s) {nums} and the band {band}")
            machine = True
        elif evs:
            errs.append(f"an `{out}` prediction carries no evidence")
    return errs, notes, machine


def check_file(path, root):
    """Return (errors, rows); rows are (id, kind, how, machine, statement)."""
    try:
        d = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        return [f"{path.name}: invalid JSON: {e}"], []
    errs, rows, seen = [], [], set()
    for key in ("id", "source", "claims"):
        if key not in d:
            errs.append(f"{path.name}: missing `{key}`")
    if d.get("id") and d["id"] != path.stem:
        errs.append(f"{path.name}: id {d['id']!r} does not match the file name")
    src = str(d.get("source", "")).split("#")[0]
    if src and not (root / src).is_file():
        errs.append(f"{path.name}: source {src} not found")
    for c in d.get("claims", []):
        cid = c.get("id", "?")
        if cid in seen:
            errs.append(f"{path.name}: duplicate claim id {cid}")
        seen.add(cid)
        e, notes, machine = check_claim(c, root)
        errs += [f"{path.name} {cid}: {x}" for x in e]
        for n in notes:
            print(f"note: {path.name} {cid}: {n}")
        how = c.get("proof") if c.get("kind") == "exact" else c.get("outcome", "") if c.get("kind") == "prediction" else ""
        if how == "lean" and c.get("lean", {}).get("trust") == "compiler":
            how = "lean (compiler-trusted)"
        rows.append((cid, c.get("kind", "?"), how or "", machine, c.get("statement", "")))
    if not d.get("claims"):
        errs.append(f"{path.name}: no claims")
    return errs, rows


def index_text(tables):
    out = ["# Claims index", "",
           "Generated by `python tools/check_claims.py --write`; do not edit. Design: [README.md](README.md).", "",
           "\"Machine\" means a machine checks the statement itself: a Lean theorem, a symbolic identity, a data",
           "reading, or a frozen prediction scored against its band. A numeric witness supports an exact statement",
           "but does not prove it; a paper proof is checked by the judge only. Assumptions are never evidence.", "",
           "| File | Exact: Lean | Exact: symbolic | Exact: numeric witness | Exact: paper only | Assumptions | "
           "Observations | Predictions (pass / fail / untested or withdrawn) |", "|---|---|---|---|---|---|---|---|"]
    for name, rows in tables:
        n = lambda kind, how=None: sum(1 for r in rows if r[1] == kind and (how is None or r[2] in how))
        out.append(f"| [{name}]({name}.json) | {n('exact', ('lean', 'lean (compiler-trusted)'))} | {n('exact', ('symbolic',))} | "
                   f"{n('exact', ('numeric',))} | {n('exact', ('paper',))} | {n('assumption')} | {n('observation')} | "
                   f"{n('prediction', ('pass',))} / {n('prediction', ('fail',))} / "
                   f"{n('prediction', ('untested', 'withdrawn'))} |")
    for name, rows in tables:
        out += ["", f"## {name}", "", "| Claim | Kind | How | Machine | Statement |", "|---|---|---|---|---|"]
        for cid, kind, how, machine, st in rows:
            out.append(f"| {cid} | {kind} | {how} | {'yes' if machine else 'no'} | {st.replace('|', '/')} |")
    return "\n".join(out) + "\n"


def lean_files(root=ROOT, claims=CLAIMS):
    files = set()
    for p in sorted(claims.glob("*.json")):
        for c in json.loads(p.read_text()).get("claims", []):
            if c.get("proof") == "lean" and c.get("lean", {}).get("file"):
                files.add(c["lean"]["file"])
    return sorted(files)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="rewrite claims/index.md")
    ap.add_argument("--lean", action="store_true", help="compile every cited Lean file")
    a = ap.parse_args(argv)
    errs, tables = [], []
    for p in sorted(CLAIMS.glob("*.json")):
        e, rows = check_file(p, ROOT)
        errs += e
        tables.append((p.stem, rows))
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
            for f in lean_files():
                r = subprocess.run([exe, f], cwd=ROOT, capture_output=True, text=True)
                bad = r.returncode != 0 or "sorry" in r.stdout + r.stderr
                print(f"lean {f}: {'FAIL' if bad else 'ok'}")
                if bad:
                    errs.append(f"lean {f}: {(r.stdout + r.stderr).strip()[:400]}")
    for e in errs:
        print("FAIL", e)
    total = sum(len(r) for _, r in tables)
    mach = sum(1 for _, r in tables for x in r if x[3])
    print(f"claims: {len(tables)} files, {total} claims, {mach} machine-checked, {len(errs)} failures")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
