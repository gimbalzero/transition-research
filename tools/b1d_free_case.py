"""Run single cases of the free-shear replays in their own processes and compare each with the committed log, showing no
value: per case "identical", or "different, n lines, largest relative difference", or how the process died.

    python tools/b1d_free_case.py --dir DIR [--jobs N] CASE ...
    CASE: spec:FLOW|MODEL  (both starts)   compare:FLOW|MODEL|J|START   roundwake:INDEX

The committed scripts' own case functions solve; their own main() formats the lines (the other entries of its list are
filled with copies, and only this case's lines are read).  Entries go to DIR (they hold values: never commit or print).
"""
import argparse
import contextlib
import io
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "validation"), str(ROOT / "src")]


def module(name):
    return __import__(f"turbmom_b1d_solver_free_{name}")


def parts(case):
    """the solves a case needs: [(script, job)]."""
    name, key = case.split(":", 1)
    if name == "spec":
        flow, model = key.split("|")
        return [(name, f"{flow}|{model}|{m}") for m in (1.0, 10.0)]
    return [(name, key)]


def solve_one(name, key, out):
    """child process: one solve, its entry written to `out`.  Nothing reaches the screen."""
    mod = module(name)
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1)
    os.dup2(null, 2)
    if name == "spec":
        flow, model, mult = key.split("|")
        res = mod.one_start((flow, model, float(mult)))[1]
    elif name == "compare":
        flow, model, level, start = key.split("|")
        res = mod.one((flow, model, int(level), int(start)))[1]
    else:
        res = mod.one(mod.JOBS[int(key)])[1]
    part = Path(out).with_suffix(".part")
    part.write_text(json.dumps(dict(res, made=mod.MADE)))
    part.rename(out)


def entry_path(folder, name, key):
    return Path(folder) / f"{name}_{key.replace('|', '_')}.json"


def block(lines, name, key):
    """this case's lines in a printed log."""
    if name == "spec":
        flow, model, _ = key.split("|")
        head = f"{flow:11s} {model:3s} "
        i = next(i for i, x in enumerate(lines) if x.startswith(head))
        j = i + 1
        while j < len(lines) and lines[j].startswith(" "):
            j += 1
        return lines[i:j]
    if name == "compare":
        flow, model, level, start = key.split("|")
        head = f"{flow:11s} {model:3s} j={level} start {start} "
    else:
        mod = module(name)
        code, model, m = mod.JOBS[int(key)]
        head = f"{model:3s} m = {m:<4g} {code:6s} "
    return [next(x for x in lines if x.startswith(head))]


def compare(case, folder):
    """(n differing lines, largest relative difference of a number in them)."""
    import verify_logs as V  # noqa: PLC0415
    name = case.split(":", 1)[0]
    mod = module(name)
    entries = {key: json.loads(entry_path(folder, name, key).read_text()) for _, key in parts(case)}
    some = next(iter(entries.values()))
    key_of = lambda j: "|".join(map(str, j))  # noqa: E731
    if name == "roundwake":
        text = mod.line(mod.JOBS[int(parts(case)[0][1])], some)
        new = [text]
    else:
        if name == "spec":
            jobs = [(f, m, mult) for f in mod.free.FLOWS if f != "mixing_r03" for m in mod.MODELS for mult in (1.0, 10.0)]
        else:
            jobs = [(f, m, j, s) for f in mod.FLOWS for m in ("sa", "kw", "sst") for j in (3, 4) for s in (1, 2)]
        full = {key_of(j): entries.get(key_of(j), some) for j in jobs}
        cache = Path(folder) / f"format_{os.getpid()}_{abs(hash(case))}.json"
        cache.write_text(json.dumps(full))
        mod.CACHE = cache
        os.environ.pop("UNIFY_FRESH", None)
        shown = io.StringIO()
        with contextlib.redirect_stdout(shown), contextlib.redirect_stderr(io.StringIO()):
            mod.main([]) if name == "spec" else mod.main()
        cache.unlink()
        new = block(shown.getvalue().splitlines(), name, parts(case)[0][1])
    old = (ROOT / "validation" / f"turbmom_b1d_solver_free_{name}.log").read_text().splitlines()
    old = block(old, name, parts(case)[0][1])
    a, b = V.norm("\n".join(old)), V.norm("\n".join(new))
    bad = V.differing(a, b)
    largest = 0.0
    for x, y in bad:
        for p, q in zip(V.NUM.findall(x), V.NUM.findall(y)):
            p, q = float(p), float(q)
            if p != q:
                largest = max(largest, abs(p - q) / max(abs(p), abs(q)))
    words = lambda t: re.findall(r"\b(?:turbulent|laminar|not unique|unconverged|cannot run|converged|PASS|FAIL|"
                                 r"not compared|failed|accepted|label)\b", "\n".join(t))  # noqa: E731
    return len(bad) + abs(len(a) - len(b)), largest, words(a) != words(b)


def solve(part, folder):
    """run one solve in its own process unless its entry is there; "" or how the process ended."""
    name, key = part
    out = entry_path(folder, name, key)
    if out.exists():
        return ""
    r = subprocess.run([sys.executable, __file__, "--solve", name, key, str(out)], capture_output=True)
    return f"{key}: process ended with {r.returncode}" if r.returncode or not out.exists() else ""


def report(case, folder, died):
    if died:
        return f"{case}: DIED, {'; '.join(died)}"
    r = subprocess.run([sys.executable, __file__, "--compare", case, str(folder)], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else f"{case}: solved; comparison ended with {r.returncode}"


def main(argv):
    if argv[:1] == ["--solve"]:
        return solve_one(*argv[1:4])
    if argv[:1] == ["--compare"]:
        n, largest, moved = compare(argv[1], argv[2])
        print(f"{argv[1]}: " + ("identical" if n == 0 else
                                f"different, {n} lines, largest relative difference {largest:.1e}, status words "
                                + ("CHANGED" if moved else "the same")))
        return 0
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dir", required=True)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("cases", nargs="+")
    a = ap.parse_args(argv)
    Path(a.dir).mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(a.jobs) as pool:          # every solve of every case shares the --jobs slots
        solves = {c: [pool.submit(solve, p, a.dir) for p in parts(c)] for c in a.cases}
        of = {f: c for c, fs in solves.items() for f in fs}
        for f in as_completed(of):
            case = of[f]
            if case in solves and all(x.done() for x in solves[case]):
                died = [x.result() for x in solves.pop(case) if x.result()]
                print(report(case, a.dir, died), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
