#!/usr/bin/env python3
"""Constants registry: where every number in a rule comes from (goal of 2026-12-16: no fitted constants).

Each rule has a registry reports/turbmom_ops/constants/<rule>.json that lists every number and every structural
choice the rule uses, each with one class:

  exact      a pure number that algebra or geometry produces (2 in l^2, pi); needs a one-line justification
  derived    produced by a derivation from a condition that was committed BEFORE the value was known (goal.md
             conditions a-c): condition_commit (a strict ancestor of value_commit), value_commit (the commit whose
             diff adds the value), judge_report (a DERIVATION report under reports/turbmom_ops/judge/ that names
             the entry) and prediction (condition c: a prediction on a flow the value was not conditioned on)
  measured   a universal measured input (for example kappa taken from experiment), not tuned to our rows
  fitted     set by matching data, even once on one reference flow
  chosen     a convention or structural choice we picked that no derivation produced
  numerical  a guard, cap, grid or tolerance whose effect on the scored answer is shown negligible by a committed
             check or exact argument; needs a reason that cites it (in doubt: chosen)

What the check verifies for each registry (judge audit of 2026-12-16, required fixes 1-4):
  1. scope: every function named in the committed path trace (tools/constants_trace.py, the functions the
     scorecard actually executes for the rule) is either scanned or listed under not_scanned with a reason; every
     function called from scanned code (outside excluded branches) is scanned or not_scanned; every module-level
     name loaded by scanned code whose definition holds a number is scanned (module) or not_scanned;
  2. literals by location: every numeric literal (0 and 1 exempt) in the scanned code is matched to exactly one
     registered site, keyed by file, function, the text of its source line and its literal text (with an ordinal
     when the same pair repeats); an unregistered site or a registered site no longer in the code both fail, so a
     second 0.5 or a removed duplicate is caught.  Branches that belong only to other closures or to options the
     rule does not use are excluded only by a registered exclusion (an `if` test or a statement, with a reason);
  3. CONST values: each registered const reference is resolved at import time and must equal the entry's value,
     and every non-None key of the rule's CONST dicts must be claimed by an entry;
  4. derived entries: commit order, that value_commit's diff adds the value's literal, the judge report's place,
     mode and exact entry identifier in its JUDGE REPORT line (item=D77), that condition_commit is not older than
     the entry's first '## D77 ' heading in the derivation log, and that the prediction's result file exists.  Not
     machine-checked (stated as unchecked in constants.md): that the judge passed the derivation, that the condition
     was not picked to land on a known value, and that the prediction's flow was truly not used to set the value.
After the re-audit of 2026-12-16 (judge/registry_reaudit.md, fixes 1-7) the check also: scans the recorder
branches (live in the Result 106 runs); fails when a traced source file has changed since the committed trace
(source hashes); resolves imports made inside a function; fails on a call it cannot resolve (getattr, globals,
eval, a call through a subscript or a call result, a call of a parameter or local variable) unless it is
registered under dynamic_calls with the code it reaches; and scans the scorecard harness of path 'sigma' in its
own registry (constants/harness.json), following every call out of it.

Usage: python tools/constants.py --write | --check | --sites <rule>   (--sites prints every site found)
"""
from __future__ import annotations

import ast
import hashlib
import importlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "reports" / "turbmom_ops" / "constants"
OUT = ROOT / "reports" / "turbmom_ops" / "constants.md"
JUDGE_DIR = "reports/turbmom_ops/judge/"
DERIV_LOG = "reports/turbmom_derivations.md"
CLASSES = ("exact", "derived", "measured", "fitted", "chosen", "numerical")
EXEMPT = (0, 1)
DYNAMIC = ("getattr", "globals", "locals", "vars", "eval", "exec", "__import__")   # calls the check cannot follow
BUILTINS = set(dir(__builtins__)) if not isinstance(__builtins__, dict) else set(__builtins__)
NEEDS_REASON = ("exact", "numerical", "chosen")
_SRC_CACHE = {}
OVERRIDE = {}          # path -> source text used instead of the file (tests: scratch edits without touching src/)


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)


# ------------------------------------------------------------------------------------------------
# source model: functions by dotted qualname ("march.geometry"), module-level assignments ("<module>.CONST")
# ------------------------------------------------------------------------------------------------
def _source(path):
    if path not in _SRC_CACHE:
        text = OVERRIDE[path] if path in OVERRIDE else (ROOT / path).read_text()
        tree = ast.parse(text)
        defs, assigns = {}, {}

        def visit(node, prefix):
            for ch in ast.iter_child_nodes(node):
                if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    q = f"{prefix}{ch.name}"
                    defs[q] = ch
                    visit(ch, q + ".")
                elif not isinstance(ch, (ast.Lambda,)):
                    visit(ch, prefix)
        visit(tree, "")
        for st in tree.body:
            if isinstance(st, ast.Assign):
                for t in st.targets:
                    if isinstance(t, ast.Name):
                        assigns[t.id] = st
            elif isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name):
                assigns[st.target.id] = st
        _SRC_CACHE[path] = (text, text.splitlines(), tree, defs, assigns)
    return _SRC_CACHE[path]


def _split(ref):
    path, _, q = ref.partition(":")
    return path, q


def _node_of(ref):
    path, q = _split(ref)
    text, lines, tree, defs, assigns = _source(path)
    if q.startswith("<module>."):
        node = assigns.get(q[len("<module>."):])
    else:
        node = defs.get(q)
    if node is None:
        raise KeyError(ref)
    return node


def _children(node, excl_ifs, excl_stmts):
    """Child nodes to walk inside one scanned unit: nested defs are separate units (not entered); the body of an
    excluded `if` and an excluded statement are skipped (the test and the else part are kept)."""
    for field, value in ast.iter_fields(node):
        items = value if isinstance(value, list) else [value]
        for ch in items:
            if not isinstance(ch, ast.AST):
                continue
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue                                 # a nested def is its own unit (with its defaults)
            if id(ch) in excl_stmts:
                continue
            if isinstance(node, ast.If) and field in excl_ifs.get(id(node), ()):
                continue
            yield ch


def _walk(node, excl_ifs, excl_stmts):
    stack = [node]
    while stack:
        n = stack.pop()
        yield n
        stack.extend(_children(n, excl_ifs, excl_stmts))


def _exclusion_nodes(ref, exclusions, errs, tag):
    """Excluded if-nodes ({id: 'body' | 'orelse'}) and statements (ids) in unit `ref`.  An exclusion names an `if`
    by the text of its test (ast.unparse) or a statement by the text of its first line; part 'else' excludes the
    else branch instead of the body; k picks one of several matches in source order, k 'all' takes every match.
    An exclusion that matches nothing, or several places without k, is an error (stale or ambiguous)."""
    path, q = _split(ref)
    text, lines, *_ = _source(path)
    unit = _node_of(ref)
    ifs, stmts = {}, set()
    own = list(_walk(unit, {}, set()))
    for ex in exclusions:
        if ex.get("in") != ref:
            continue
        if not ex.get("reason"):
            errs.append(f"{tag}: exclusion {ex} needs a reason")
        if "if" in ex:
            hits = [n for n in own if isinstance(n, ast.If) and ast.unparse(n.test) == ex["if"]]
        elif "stmt" in ex:
            hits = [n for n in own if isinstance(n, ast.stmt) and lines[n.lineno - 1].strip() == ex["stmt"]]
        else:
            errs.append(f"{tag}: exclusion {ex} needs 'if' or 'stmt'")
            continue
        hits.sort(key=lambda n: (n.lineno, n.col_offset))
        k = ex.get("k")
        part = "orelse" if ex.get("part") == "else" else "body"
        if k == "all" and hits:
            for h in hits:
                if "if" in ex:
                    ifs.setdefault(id(h), set()).add(part)
                else:
                    stmts.add(id(h))
            continue
        if k is None and len(hits) != 1:
            errs.append(f"{tag}: exclusion {ex.get('if', ex.get('stmt'))!r} in {ref} matches {len(hits)} places "
                        "(stale, or ambiguous: give k)")
            continue
        if k is not None and (k == "all" or k >= len(hits)):
            errs.append(f"{tag}: exclusion {ex.get('if', ex.get('stmt'))!r} #{k} in {ref} not found (stale)")
            continue
        h = hits[k or 0]
        if "if" in ex:
            ifs.setdefault(id(h), set()).add(part)
        else:
            stmts.add(id(h))
    return ifs, stmts


def unit_scan(ref, exclusions=(), errs=None, tag=""):
    """(sites, calls, names) of one unit outside its excluded parts.
    sites: list of site keys 'path:qual | line text | literal[ #k]' for numeric literals (0 and 1 exempt);
    calls: dotted names of called functions (f, mod.f); names: module-level names loaded."""
    errs = [] if errs is None else errs
    path, q = _split(ref)
    text, lines, *_ = _source(path)
    unit = _node_of(ref)
    ifs, stmts = _exclusion_nodes(ref, exclusions, errs, tag)
    found, calls, names = [], set(), set()
    roots = [unit] if q.startswith("<module>.") else (
        list(unit.args.defaults) + [d for d in unit.args.kw_defaults if d is not None] + list(unit.body)
        if isinstance(unit, (ast.FunctionDef, ast.AsyncFunctionDef)) else list(unit.body))
    roots = [r for r in roots if not isinstance(r, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
    for r in roots:
        if id(r) in stmts:
            continue
        for n in _walk(r, ifs, stmts):
            if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
                if n.value in EXEMPT:
                    continue
                found.append((n.lineno, n.col_offset, lines[n.lineno - 1].strip(), ast.get_source_segment(text, n)))
            elif isinstance(n, ast.Call):
                f = n.func
                if isinstance(f, ast.Name):
                    calls.add(f.id)
                    if f.id in DYNAMIC:
                        calls.add(f"<dynamic {f.id}>")
                elif isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
                    calls.add(f"{f.value.id}.{f.attr}")
                elif not isinstance(f, ast.Attribute):           # f()(...), d["f"](...), (a or b)(...)
                    calls.add(f"<dynamic {type(f).__name__}>")
            elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
                names.add(n.id)
    found.sort()
    seen, sites = {}, []
    for _, _, ln, lit in found:
        k = seen.get((ln, lit), 0)
        seen[(ln, lit)] = k + 1
        sites.append(f"{ref} | {ln} | {lit}" + (f" #{k}" if k else ""))
    return sites, calls, names


def _local_imports(path, qual):
    """Relative imports made inside the unit or an enclosing function (judge re-audit fix 3): {local name: (module,
    imported name or None for a module)}, innermost scope last so that it wins."""
    text, lines, tree, defs, assigns = _source(path)
    parts = qual.split(".")
    out = {}
    for i in range(1, len(parts) + 1):
        node = defs.get(".".join(parts[:i]))
        if node is None:
            continue
        for n in ast.walk(node):
            if isinstance(n, ast.ImportFrom) and n.level == 1:
                for a in n.names:
                    out[a.asname or a.name] = (n.module, a.name) if n.module else (a.name, None)
    return out


def _bound_names(path, qual):
    """Parameters and assigned names of the unit and its enclosing functions, without names bound to a lambda
    (a lambda's body is scanned inline with its unit)."""
    text, lines, tree, defs, assigns = _source(path)
    parts = qual.split(".")
    out = set()
    for i in range(1, len(parts) + 1):
        node = defs.get(".".join(parts[:i]))
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        a = node.args
        out |= {x.arg for x in a.args + a.kwonlyargs + a.posonlyargs} | {x.arg for x in (a.vararg, a.kwarg) if x}
        for n in ast.walk(node):
            if isinstance(n, ast.Assign) and not isinstance(n.value, ast.Lambda):
                out |= {t.id for t in n.targets if isinstance(t, ast.Name)}
    return out


def _lambda_names(path, qual):
    """Names bound to a lambda in the unit or an enclosing function: the lambda body is scanned inline."""
    text, lines, tree, defs, assigns = _source(path)
    parts = qual.split(".")
    out = set()
    for i in range(1, len(parts) + 1):
        node = defs.get(".".join(parts[:i]))
        if node is None:
            continue
        for n in ast.walk(node):
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Lambda):
                out |= {t.id for t in n.targets if isinstance(t, ast.Name)}
    return out


def _library_names(path):
    """Names bound at module level by imports from outside src/turbmom (numpy, scipy, the standard library)."""
    text, lines, tree, defs, assigns = _source(path)
    out = set()
    for st in tree.body:
        if isinstance(st, ast.Import):
            out |= {(a.asname or a.name).split(".")[0] for a in st.names}
        elif isinstance(st, ast.ImportFrom) and st.level == 0:
            out |= {a.asname or a.name for a in st.names}
    return out


def _resolve_call(path, qual, call):
    """Map a call name seen in unit (path, qual) to a 'path:qual' ref inside src/turbmom, or None (library)."""
    text, lines, tree, defs, assigns = _source(path)
    parts = qual.split(".")
    loc = _local_imports(path, qual) if qual and not qual.startswith("<module>.") else {}
    head = call.split(".", 1)[0]
    if head in loc:
        mod, name = loc[head]
        if "." not in call and name is not None:
            return f"src/turbmom/{mod}.py:{name}"
        if "." in call and name is None:
            return f"src/turbmom/{mod}.py:{call.split('.', 1)[1]}"
    if "." not in call:
        for i in range(len(parts), -1, -1):          # innermost enclosing scope first, then module level
            cand = ".".join(parts[:i] + [call])
            if cand in defs:
                return f"{path}:{cand}"
        # imported by name: from .x import f
        for st in tree.body:
            if isinstance(st, ast.ImportFrom) and st.level == 1:
                for a in st.names:
                    if (a.asname or a.name) == call:
                        return f"src/turbmom/{st.module}.py:{a.name}"
        return None
    mod, f = call.split(".", 1)
    for st in tree.body:
        if isinstance(st, ast.ImportFrom) and st.level == 1 and st.module is None:
            for a in st.names:
                if (a.asname or a.name) == mod:
                    return f"src/turbmom/{a.name}.py:{f}"
    return None


# ------------------------------------------------------------------------------------------------
# checks
# ------------------------------------------------------------------------------------------------
def _check_entry(e, name, errs):
    tag = f"{name}: {e.get('name', '?')}"
    if e.get("class") not in CLASSES:
        errs.append(f"{tag}: class must be one of {CLASSES}")
        return
    if not e.get("source"):
        errs.append(f"{tag}: source is required")
    if e["class"] in NEEDS_REASON and not e.get("reason"):
        errs.append(f"{tag}: a {e['class']} entry needs a reason")
    if e["class"] == "derived":
        _check_derived(e, tag, errs)


def _check_derived(e, tag, errs):
    cc, vc, jr, pr = e.get("condition_commit"), e.get("value_commit"), e.get("judge_report"), e.get("prediction")
    if not (cc and vc and jr and pr):
        errs.append(f"{tag}: derived needs condition_commit, value_commit, judge_report and prediction")
        return
    if cc == vc or git("merge-base", "--is-ancestor", cc, vc).returncode != 0:
        errs.append(f"{tag}: condition_commit must be a strict ancestor of value_commit")
    # value_commit must be the commit whose diff adds the value's literal in one of the entry's site files
    lit = e.get("literal") or (repr(e["value"]) if isinstance(e.get("value"), (int, float)) else None)
    files = sorted({_split(s.split(" | ")[0])[0] for s in e.get("sites", [])})
    if not lit or not files:
        errs.append(f"{tag}: derived needs a literal (or numeric value) and at least one site to locate value_commit")
    else:
        d = git("show", "--format=", "-U0", vc, "--", *files)
        added = [ln for ln in d.stdout.splitlines() if ln.startswith("+") and not ln.startswith("+++")]
        if d.returncode != 0 or not any(lit in ln for ln in added):
            errs.append(f"{tag}: value_commit {vc} does not add the literal {lit} in {', '.join(files)}")
    # judge re-audit fix 6: an exact derivation identifier, named in the report's own header, and a condition
    # commit that is not older than the derivation entry's first appearance in the derivation log
    did = e.get("derivation")
    if not did or not re.fullmatch(r"D\d+[a-z]?", str(did)):
        errs.append(f"{tag}: derived needs 'derivation', the exact entry identifier (for example D77)")
        did = None
    if not jr.startswith(JUDGE_DIR) or not (ROOT / jr).is_file():
        errs.append(f"{tag}: judge report must be a file under {JUDGE_DIR} (got {jr})")
    else:
        t = (ROOT / jr).read_text()
        head = next((ln for ln in t.splitlines() if ln.startswith("JUDGE REPORT")), "")
        if not re.search(r"\bmode=DERIVATION\b", head):
            errs.append(f"{tag}: judge report {jr} does not state mode=DERIVATION in its JUDGE REPORT line")
        if did and not re.search(rf"\bitem={re.escape(did)}\b", head):
            errs.append(f"{tag}: judge report {jr} does not name the entry {did} as item={did} in its JUDGE REPORT "
                        "line (a mention elsewhere in the text is not enough)")
    if did:
        first = git("log", "--reverse", "--format=%H", "-G", rf"^## {did} ", "--", DERIV_LOG).stdout.split()
        if not first:
            errs.append(f"{tag}: derivation {did} has no '## {did} ' heading in the history of {DERIV_LOG}")
        elif git("merge-base", "--is-ancestor", first[0], cc).returncode != 0:
            errs.append(f"{tag}: condition_commit {cc[:12]} is older than the first appearance of {did} in "
                        f"{DERIV_LOG} ({first[0][:12]}); the condition must be committed with or after the entry")
    if not isinstance(pr, dict) or not pr.get("result") or not pr.get("flow"):
        errs.append(f"{tag}: prediction needs result and flow (goal.md condition c)")
    elif not (ROOT / pr["result"]).is_file():
        errs.append(f"{tag}: prediction result {pr['result']} not found")


def _const_value(spec):
    mod, _, rest = spec.partition(":")
    attr, _, key = rest.partition(".")
    sys.path.insert(0, str(ROOT / "src"))
    try:
        return getattr(importlib.import_module(mod), attr)[key]
    finally:
        sys.path.pop(0)


def _check_consts(reg, name, entries, errs):
    claimed = set()
    for e in entries:
        for spec in e.get("const", []):
            claimed.add(spec)
            try:
                v = _const_value(spec)
            except (ImportError, AttributeError, KeyError) as x:
                errs.append(f"{name}: {e['name']}: const {spec} not found ({x!r})")
                continue
            if v != e.get("value"):
                errs.append(f"{name}: {e['name']}: {spec} = {v} but the registry says {e.get('value')}")
    for mod, attr in reg.get("const_dicts", []):
        sys.path.insert(0, str(ROOT / "src"))
        try:
            d = getattr(importlib.import_module(mod), attr)
        finally:
            sys.path.pop(0)
        for k, v in d.items():
            if v is not None and f"{mod}:{attr}.{k}" not in claimed:
                errs.append(f"{name}: {mod}.{attr}['{k}'] = {v} is not registered")


def collect_sites(reg, errs=None, name=""):
    """Every literal site, call and loaded name in the scanned units, with scope errors appended to errs."""
    errs = [] if errs is None else errs
    excl = reg.get("exclusions", [])
    sites, scope_calls, scope_names = [], {}, {}
    for ref in reg.get("scan", []):
        try:
            s, c, n = unit_scan(ref, excl, errs, name)
        except KeyError:
            errs.append(f"{name}: scanned unit {ref} not found in the source")
            continue
        sites += s
        scope_calls[ref], scope_names[ref] = c, n
    for ex in excl:
        if ex.get("in") not in reg.get("scan", []):
            errs.append(f"{name}: exclusion in {ex.get('in')} is not in a scanned unit")
    return sites, scope_calls, scope_names


def _check_scope(reg, name, scope_calls, scope_names, errs):
    scan = set(reg.get("scan", []))
    ns = {x["ref"]: x for x in reg.get("not_scanned", [])}
    for ref, x in ns.items():
        if not x.get("reason"):
            errs.append(f"{name}: not_scanned {ref} needs a reason")
        if ref in scan:
            errs.append(f"{name}: {ref} is both scanned and not_scanned")
    covered = scan | set(ns)
    tr = reg.get("path", {}).get("trace_file")
    if not tr or not (ROOT / tr).is_file():
        errs.append(f"{name}: path.trace_file is required (tools/constants_trace.py writes it)")
    else:
        tj = json.loads((ROOT / tr).read_text())
        errs.extend(trace_stale(tj, name, tr))
        traced = tj["functions"]
        for ref in traced:
            if ref not in covered:
                errs.append(f"{name}: {ref} runs on the scored path (trace) but is neither scanned nor not_scanned")
    dyn = {}
    for d in reg.get("dynamic_calls", []):
        dyn[(d.get("in"), d.get("call"))] = d
        if not d.get("reason"):
            errs.append(f"{name}: dynamic call {d.get('call')} in {d.get('in')} needs a reason")
    used = set()
    for ref, calls in scope_calls.items():
        path, q = _split(ref)
        if q.startswith("<module>."):
            continue
        lib = _library_names(path)
        for c in sorted(calls):
            tgt = None if c.startswith("<dynamic") else _resolve_call(path, q, c)
            if tgt is not None:
                if tgt not in covered:
                    errs.append(f"{name}: {ref} calls {tgt} (outside excluded branches), neither scanned nor not_scanned")
                continue
            if not c.startswith("<dynamic") and ("." in c or c in BUILTINS or c in lib or c in _lambda_names(path, q)):
                continue                         # a library function, or a method of an object (stated limit)
            # a call the check cannot follow (judge re-audit fix 3): getattr / globals / eval, a call through a
            # subscript or call result, or a call of a parameter or local variable; it must be registered
            if (ref, c) in dyn:
                used.add((ref, c))
            else:
                errs.append(f"{name}: {ref} makes a call the check cannot resolve: {c} (register it under "
                            "dynamic_calls with the code it reaches, or remove it)")
    for k in dyn:
        if k not in used and k[0] in scope_calls:
            errs.append(f"{name}: registered dynamic call {k[1]} in {k[0]} not found (stale)")
    for ref, names in scope_names.items():
        path, q = _split(ref)
        text, lines, tree, defs, assigns = _source(path)
        for nm in sorted(names):
            st = assigns.get(nm)
            if st is None:
                continue
            has_num = any(isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool)
                          and n.value not in EXEMPT for n in ast.walk(st))
            mref = f"{path}:<module>.{nm}"
            if has_num and mref not in covered:
                errs.append(f"{name}: {ref} reads {mref}, which holds numbers; neither scanned nor not_scanned")


def _sha16(path):
    data = OVERRIDE[path].encode() if path in OVERRIDE else (ROOT / path).read_bytes()
    return hashlib.sha256(data).hexdigest()[:16]


def trace_stale(tj, name, tr):
    """Judge re-audit fix 2: the trace is valid only for the sources it was made from; any traced file whose content
    differs now (the working tree, i.e. HEAD in a clean checkout) fails the check until the trace is re-run."""
    out = []
    shas = tj.get("source_sha256_16") or {}
    if not shas:
        out.append(f"{name}: trace {tr} records no source hashes (re-run tools/constants_trace.py)")
    for f, h in sorted(shas.items()):
        cur = _sha16(f) if (f in OVERRIDE or (ROOT / f).is_file()) else None
        if cur != h:
            out.append(f"{name}: trace {tr} is stale: {f} changed since it was traced at {tj.get('traced_at', '?')[:12]} "
                       f"(sha {h} then, {cur} now; re-run python tools/constants_trace.py {tj.get('rule', name)})")
    return out


def check_one(reg, name):
    errs = []
    entries = reg.get("entries", [])
    for e in entries:
        _check_entry(e, name, errs)
    _check_consts(reg, name, entries, errs)
    sites, calls, names = collect_sites(reg, errs, name)
    if reg.get("scan"):
        _check_scope(reg, name, calls, names, errs)
    registered = {}
    for e in entries:
        for s in e.get("sites", []):
            if s in registered:
                errs.append(f"{name}: site registered twice ({registered[s]} and {e['name']}): {s}")
            registered[s] = e["name"]
    found = set(sites)
    for s in sites:
        if s not in registered:
            errs.append(f"{name}: literal not registered: {s}")
    for s, en in registered.items():
        if s not in found:
            errs.append(f"{name}: registered site of '{en}' not found in the scanned code (removed or moved): {s}")
    return errs


def load():
    return {p.stem: json.loads(p.read_text()) for p in sorted(DIR.glob("*.json")) if not p.stem.endswith("_path")}


# ------------------------------------------------------------------------------------------------
# summary
# ------------------------------------------------------------------------------------------------
UNCHECKED = ("Not machine-checked, for every registry: (i) that a class label is true (a 'measured' or 'chosen' "
             "number could in fact have been tuned; the check only records the claim and its reason); (ii) for "
             "derived entries, that the judge passed the derivation (the check reads the report's place, mode and "
             "entry name, not its verdict), that the condition was not picked to land on a known value, and that the "
             "prediction's flow was not used to set the value, that the cited derivation is about this constant, and that "
             "the cited prediction file holds a prediction (a derived label always needs the judge's ruling on that "
             "entry); (iii) that the path trace is current: it is re-run by "
             "hand (`python tools/constants_trace.py <rule>`) after a change to the scored code, and between re-runs "
             "the static call check is the only guard, but the check fails whenever a traced file has changed since "
             "the trace (source hashes); the trace runs the FAST configuration with the recorder on, not the FULL "
             "configuration or the cap multipliers of Result 106 (the same functions with other grid sizes and caps: "
             "an argument, not a trace); (iv) the data readers, grid generators and target comparison (data.py, "
             "rans1d.grid/compare, bl.make_grid), and the validation/ post-processing that turns grid levels into the "
             "bar's values (Result 106/113: Vf = R2y + R2x - B, the 2% and 0.1% thresholds) with the run settings of "
             "the validation scripts; (v) the literals 0 and 1, which are exempt; (vi) a number built without a "
             "literal: 1 + 1, x / (1 + 1), float('0.5'), np.log(np.e), np.sqrt(np.pi), or a default in "
             "k.get('x', 1), is not caught; (vii) a method call on an object (x.f() where x is not a module) is not "
             "followed statically, only through the trace; (viii) in a shallow clone, the first appearance of a "
             "derivation entry is the earliest commit available. So the registry covers every numeric literal "
             "other than 0 and 1 in the scanned units, not every number the rule uses.")


def render(regs):
    L = ["# Where the numbers come from",
         "",
         "<!-- Generated by tools/constants.py from reports/turbmom_ops/constants/*.json. Do not edit by hand: "
         "run `python tools/constants.py --write`. -->",
         "",
         "The goal ([goal.md](goal.md), 2026-12-24) allows no fitted, tuned or measured number; version 1, kept as the comparison, carries a small set fitted once on declared "
         "calibration flows and then frozen. Each rule lists every number and every structural choice it uses, "
         "with its class, so the fitted count is always visible; fewer is better and a derived number is preferred "
         "to a fitted one. A rule is constant-free when the fitted count is zero. The measured count (universal "
         "inputs taken from experiment) and the chosen count (conventions and structural choices that no "
         "derivation produced) are shown beside it.",
         "",
         "What `tools/constants.py --check` verifies (after the judge audit of 2026-12-16, "
         "[report](judge/error_size_and_registry_audit.md), required fixes 1-4, and the re-audit the same day, "
         "[report](judge/registry_reaudit.md), fixes 1-7): every function the scorecard executes for the rule in "
         "the committed path trace (made with the loop recorder on, and failing the check once any traced file "
         "changes) is scanned or explicitly not scanned with a reason; every call out of scanned code is followed "
         "(imports inside functions included), and a getattr or globals call it cannot resolve fails unless registered "
         "with the code it reaches (a call made on the result of another call, such as importlib.import_module(...).f(), "
         "is not flagged statically; only the trace hash stops it); the scorecard harness of path 'sigma' is scanned in its own registry (harness, below), whose "
         "counts are not any rule's counts; every "
         "numeric literal in the scanned code is registered by location (file, function, source line, literal), "
         "so an added or removed literal fails even when its value is already registered; branches of other "
         "closures and unused options are left out only by a registered exclusion; CONST values must equal the "
         "registered values; a derived entry needs the commit order, a value commit that adds the value, a "
         "DERIVATION judge report under `judge/` whose JUDGE REPORT line names the exact entry (item=D77), a "
         "condition commit not older than that entry's first appearance in the derivation log, and a prediction "
         "(goal.md condition c).",
         "",
         UNCHECKED,
         "",
         "| Rule | Fitted | Measured | Chosen | Derived | Exact | Numerical | Literal sites | Constant-free |",
         "|---|---|---|---|---|---|---|---|---|"]
    for name, reg in regs.items():
        n = {c: sum(1 for e in reg["entries"] if e["class"] == c) for c in CLASSES}
        ns = sum(len(e.get("sites", [])) for e in reg["entries"])
        L.append(f"| {reg.get('label', name)} | {n['fitted']} | {n['measured']} | {n['chosen']} | {n['derived']} | "
                 f"{n['exact']} | {n['numerical']} | {ns} | "
                 f"{('n/a (not a rule)' if reg.get('is_rule') is False else ('yes' if n['fitted'] == 0 else 'no'))} |")
    for name, reg in regs.items():
        L += ["", f"## {reg.get('label', name)}", ""]
        if reg.get("note"):
            L += [reg["note"], ""]
        p = reg.get("path", {})
        if p:
            L += ["**How the scanned path was established.** " + p.get("method", ""), ""]
        for c in CLASSES:
            es = [e for e in reg["entries"] if e["class"] == c]
            if not es:
                continue
            L += [f"### {c} ({len(es)})", "", "| Name | Value | Sites | Where it comes from | Reason / check |",
                  "|---|---|---|---|---|"]
            for e in es:
                v = e.get("value", "–")
                extra = e.get("reason", "")
                if c == "derived":
                    pr = e.get("prediction", {})
                    extra = (f"condition {e.get('condition_commit')}, value {e.get('value_commit')}, judge "
                             f"{e.get('judge_report')}, prediction {pr.get('flow')} ({pr.get('result')}); "
                             "unchecked: verdict, blindness of the prediction")
                L.append(f"| {e['name']} | {v} | {len(e.get('sites', []))} | {e['source']} | {extra} |")
            L.append("")
        if reg.get("scan"):
            L += ["### Scanned code", "", ", ".join(f"`{r}`" for r in reg["scan"]), ""]
        if reg.get("exclusions"):
            L += ["### Excluded branches", "", "| In | Branch | Reason |", "|---|---|---|"]
            for ex in reg["exclusions"]:
                b = f"`if {ex['if']}:`" if "if" in ex else f"`{ex['stmt']}`"
                if ex.get("k"):
                    b += f" (#{ex['k']})"
                L.append(f"| `{ex['in']}` | {b.replace('|', '&#124;')} | {ex['reason']} |")
            L.append("")
        if reg.get("dynamic_calls"):
            L += ["### Calls the static check cannot follow (registered)", "", "| In | Call | What it reaches |",
                  "|---|---|---|"]
            for x in reg["dynamic_calls"]:
                L.append(f"| `{x['in']}` | `{x['call']}` | {x['reason']} |")
            L.append("")
        if reg.get("not_scanned"):
            L += ["### Not scanned", "", "| Function | Reason |", "|---|---|"]
            for x in reg["not_scanned"]:
                L.append(f"| `{x['ref']}` | {x['reason']} |")
            L.append("")
    return "\n".join(L).rstrip() + "\n"


def main(argv):
    regs = load()
    if "--sites" in argv:
        name = argv[argv.index("--sites") + 1]
        errs = []
        sites, _, _ = collect_sites(regs[name], errs, name)
        print("\n".join(sites + errs))
        return
    errs = [x for name, reg in regs.items() for x in check_one(reg, name)]
    if errs:
        print("\n".join(errs))
        raise SystemExit(1)
    text = render(regs)
    if "--write" in argv:
        OUT.write_text(text)
        print(f"wrote {OUT.relative_to(ROOT)}")
    elif "--check" in argv:
        if not OUT.is_file() or OUT.read_text() != text:
            print("constants.md is stale: run python tools/constants.py --write")
            raise SystemExit(1)
        print("constants.md is current")
    else:
        print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
