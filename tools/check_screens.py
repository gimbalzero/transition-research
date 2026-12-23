"""Screen scripts must keep their wall-flow solves away from the scored rows (tools/b1d_row_guard.py).  Part of tools/check_repo.py.

  python tools/check_screens.py          # what is wrong, one line each
  python tools/check_screens.py --old    # the scripts of this checkout that fail, as lines for the list of old ones

A script under reports/turbmom_ops/b1d/screens/ or reports/turbmom_ops/ideas/ fails if it
  1. calls a wall-flow solver of src/turbmom without using RowGuard;
  2. calls the guard for a pipe, an annulus, rotation or curvature (named in the call) without own_term=True or False;
  3. never closes its guard;
  4. has a switch that turns a guard off (guard=False, no_guard=True, as an argument or a default).
Scripts from before this check are in tools/row_guard_old_scripts.txt, each with its sha256: NOT CHECKED, which doesn't mean fine.  An edited or
copied script is no longer exempt.  The list only gets shorter.

A PASS IS NO PROOF that a script stayed away from the rows.  It reads the text and nothing else, and can't see
  a. an integrator written in the script itself (low_re_above30, low_re_driver_damping, low_re_eddy_damping and low_re_where have one, without
     the guard; a warning for such scripts was tried on 155 and dropped: half of its ten hits only read data);
  b. a solve beside a guard that is used for other solves (54 solves on 2026-12-23);
  c. a problem's name kept in a variable; a solver that comes in by a star import; a guard with limit=0; an uncommitted script;
  d. which guard is closed, where the script beside it closes one of the same name.
It refuses wrongly a guard that a function makes and hands out, unless a script beside it closes it.
"""
import ast
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("reports/turbmom_ops/b1d/screens/", "reports/turbmom_ops/ideas/")
OLD = ROOT / "tools/row_guard_old_scripts.txt"
OLD_MOST = 10                 # entries of the list; lower it when one goes, never raise it
WALL_SOLVERS = re.compile(r"^(b1d|b1d_(v1|v1r|rough|rc|rsm|rsm_screen|rows_map|ke|ke_second|second|ssglrr\w*)|rans1d|komega|sa|cpflow|klwidth|scorecard)$")
OWN_NAMES = {"b1d_rough": {"channel", "pipe", "couette", "annulus", "two_walls", "roughness_function"}, "scorecard": {"score", "score_many"}}
NOT_WALL = re.compile(r"free|_shear$")
SOLVES = re.compile(r"solve|march|attempt|region_shear|run_case|run_point|two_starts|^Solver$|^_(channel|driven|couette|cp_\w+|annular|compressible|sink|one_wall)$")
ROUND = {"pipe", "annulus", "rotating_channel", "rotating_pipe", "curved_channel"}
SWITCH = re.compile(r"guard", re.I)


def _solves(module, name):
    return name in OWN_NAMES[module] or name == "solve" if module in OWN_NAMES else bool(SOLVES.search(name))


def problems(text, beside=""):
    """what is wrong with one script, as a list of sentences; beside: the text of the other scripts of its folder, which may close its guard"""
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return [f"can't be read as Python ({e.msg}, line {e.lineno})"]
    modules, functions, bad = {}, {}, []
    for n in ast.walk(tree):
        if isinstance(n, ast.ImportFrom) and n.module:
            for a in n.names:
                if n.module == "turbmom" and WALL_SOLVERS.match(a.name) and not NOT_WALL.search(a.name):
                    modules[a.asname or a.name] = a.name
                last = n.module.split(".")[-1]
                if n.module.startswith("turbmom.") and WALL_SOLVERS.match(last) and not NOT_WALL.search(last) and _solves(last, a.name):
                    functions[a.asname or a.name] = f"{last}.{a.name}"
        elif isinstance(n, ast.Import):
            for a in n.names:
                last = a.name.split(".")[-1]
                if a.name.startswith("turbmom.") and WALL_SOLVERS.match(last) and not NOT_WALL.search(last):
                    modules[a.asname or a.name] = last
    guarded = any(isinstance(n, (ast.Name, ast.Attribute)) and getattr(n, "id", getattr(n, "attr", "")) == "RowGuard" for n in ast.walk(tree))
    for n in ast.walk(tree):
        name = None                                # a solver named anywhere, called or handed on (pool.map(b1d.solve, ...), f = b1d.solve)
        if isinstance(n, ast.Attribute) and ast.unparse(n.value) in modules:
            m = modules[ast.unparse(n.value)]
            name = f"{m}.{n.attr}" if _solves(m, n.attr) else None
        elif isinstance(n, ast.Name) and n.id in functions:
            name = functions[n.id]
        if name and not guarded:
            bad.append(f"line {n.lineno}: {name} is used and RowGuard is not")
        if isinstance(n, ast.Call):
            f = n.func
            name = isinstance(f, ast.Attribute) and ast.unparse(f.value) in modules
            if isinstance(f, ast.Attribute) and f.attr in ("solve", "each", "case", "run") and n.args and guarded and not name:
                named = {c.value for c in ast.walk(n.args[0]) if isinstance(c, ast.Constant) and isinstance(c.value, str)}
                stated = any(k.arg in ("own_term", None) for k in n.keywords)       # None: **settings, not readable here
                if named & ROUND and not stated:
                    bad.append(f"line {n.lineno}: the guard is called for a {' or '.join(sorted(named & ROUND))}: say own_term=True or False")
            for k in n.keywords:
                if k.arg and SWITCH.search(k.arg) and isinstance(k.value, ast.Constant) and isinstance(k.value.value, bool):
                    bad.append(f"line {n.lineno}: {k.arg}={k.value.value} switches a guard")
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            args = n.args.posonlyargs + n.args.args
            pairs = list(zip(args[len(args) - len(n.args.defaults):], n.args.defaults)) + list(zip(n.args.kwonlyargs, n.args.kw_defaults))
            for a, d in pairs:
                if SWITCH.search(a.arg) and isinstance(d, ast.Constant) and isinstance(d.value, bool):
                    bad.append(f"line {n.lineno}: an option {a.arg} that can switch a guard off")
    if guarded:
        made = {ast.unparse(t) for n in ast.walk(tree) if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call)
                and ast.unparse(n.value.func).split(".")[-1] == "RowGuard" for t in n.targets}
        closed = {ast.unparse(n.value) for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "close"}       # also atexit.register(g.close)
        closed |= made if re.search(r"\bclosing\(", text) else set()
        names = "|".join(re.escape(m.split(".")[-1]) for m in made | {"guard()"})
        if ((made and not made & closed) or not (made or closed)) and not re.search(rf"(?<![\w.])(\w+\.)?({names})\.close\(", beside):
            bad.append("the guard is never closed: close() is what shows a swallowed stop")
    return bad


def old_scripts():
    """{path: sha256}"""
    return dict(ln.split("#")[0].split() for ln in OLD.read_text().splitlines() if ln.split("#")[0].strip()) if OLD.exists() else {}


def check(files, root=ROOT, old=None, most=None):
    old = old_scripts() if old is None else old
    most = OLD_MOST if most is None else most
    bad = [f"{OLD.name} has {len(old)} entries, at most {most} allowed: a new script goes through the guard, not on the list"] if len(old) > most else []
    for f in files:
        if f.endswith(".py") and f.startswith(FOLDERS) and (root / f).is_file():
            if old.get(f) == hashlib.sha256((root / f).read_bytes()).hexdigest():
                continue
            beside = "\n".join(p.read_text(errors="replace") for p in sorted((root / f).parent.glob("*.py")) if p.name != Path(f).name)
            bad += [f"{f}, {p} (tools/b1d_row_guard.py)" for p in problems((root / f).read_text(errors="replace"), beside)[:3]]
    return bad


if __name__ == "__main__":
    tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True, text=True).stdout.split("\0")
    found = check(tracked, old={} if "--old" in sys.argv else None)
    print("\n".join(sorted({x.split(", ")[0] for x in found}) if "--old" in sys.argv else found))
    sys.exit(bool(found) and "--old" not in sys.argv)
