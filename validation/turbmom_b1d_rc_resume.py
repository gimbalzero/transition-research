"""SST-VRC side column: does a part killed with SIGKILL and restarted give the record of an uninterrupted one?

The runner itself, tools/b1d_rc_rows.py of a clean clone at the repeat's commit, on an off-row stand-in (no
--run-rows), with its own saved-solve cache.  Three fresh directories: (a) uninterrupted; (b) killed right after the
third solve is saved, before the next does any work; (c) killed in the middle of the solve after the third (at its fifth
linear solve).  (b) and (c) are then restarted with the plain command of (a).  The kill is sent by the process to itself,
from a wrapper round the runner, so that the place is the same every time.  Records are compared entry by entry.
PASS, fixed before the run: both restarted records equal (a) in everything but run.start, run.end, run.attempt, run.out
(the directory's own id) and run.machine, at least three solves were saved before each kill and no saved file was
written again by the restart
(seen by watching the files while it runs: a finished part deletes them)."""
import json
import os
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "723cddba93f4dafcc69b566947f172838fdfd35a"
MODEL, INDEX = "sst_vrc", 2                                   # the runner's trial list: an off-row curved channel
LEFT_OUT = ("start", "end", "attempt", "out", "machine")
SAVED = 3


def child(clone, more, argv):
    """the runner, killing itself `more` linear solves after its third saved solve."""
    sys.path[:0] = [f"{clone}/tools", f"{clone}/src"]
    import b1d_rc_rows as tool
    from turbmom import b1d_rc
    saved, calls, replace, splu = [0], [0], os.replace, b1d_rc._splu

    def counted_replace(a, b):
        replace(a, b)
        if str(b).endswith(".pkl"):
            saved[0] += 1
            if saved[0] == SAVED and more == 0:
                os.kill(os.getpid(), signal.SIGKILL)

    def counted_splu(*args, **kw):
        if saved[0] >= SAVED:
            calls[0] += 1
            if calls[0] == more:
                os.kill(os.getpid(), signal.SIGKILL)
        return splu(*args, **kw)

    os.replace, b1d_rc._splu = counted_replace, counted_splu
    sys.exit(tool.main(argv))


def pickles(out):
    out_ = {}
    for p in Path(out).glob("solves/*/*.pkl"):
        try:
            out_[p.name] = p.stat().st_mtime_ns
        except FileNotFoundError:                             # the finished part deletes its saved solves
            pass
    return out_


def differences(a, b, where=""):
    if isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b):
        return [d for k in a for d in differences(a[k], b[k], f"{where}.{k}")]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in differences(x, y, f"{where}[{i}]")]
    return [] if json.dumps(a) == json.dumps(b) else [where]


def leaves(x):
    if isinstance(x, (dict, list)):
        return sum(leaves(v) for v in (x.values() if isinstance(x, dict) else x))
    return 1


def main():
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    good = True
    print(f"kill and restart of {MODEL} trial part {INDEX}, runner and solver of {COMMIT[:8]}")
    with tempfile.TemporaryDirectory() as tmp:
        clone = f"{tmp}/clone"
        subprocess.run(["git", "clone", "-q", str(ROOT), clone], check=True)
        subprocess.run(["git", "-C", clone, "checkout", "-q", "--detach", COMMIT], check=True)
        part = ["part", "--model", MODEL, "--index", str(INDEX)]
        plain = [sys.executable, f"{clone}/tools/b1d_rc_rows.py", *part]
        record = lambda out: json.loads(Path(f"{out}/side_records/{MODEL}_{INDEX:03d}.json").read_text())
        quiet = dict(env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run([*plain, "--out", f"{tmp}/a"], check=True, **quiet)
        base = record(f"{tmp}/a")
        rows = list(base["rows"])
        print(f"(a) uninterrupted: record written, rows {rows}, commit {base['provenance']['commit'][:8]}")
        for name, more, words in (("b", 0, "between solves"), ("c", 5, "in the middle of a solve")):
            out = f"{tmp}/{name}"
            code = subprocess.run([sys.executable, str(Path(__file__).resolve()), "child", clone, str(more),
                                   *part, "--out", out], **quiet).returncode
            before = pickles(out)
            written = Path(f"{out}/side_records").exists() and any(Path(f"{out}/side_records").iterdir())
            # keep the cache's modification times: a solve done again would write its file again
            proc = subprocess.Popen([*plain, "--out", out], **quiet)
            after = {}
            while proc.poll() is None:
                after.update(pickles(out))
            again = [k for k in before if k in after and after[k] != before[k]]
            new = record(out)
            attempt = new["run"]["attempt"]
            for r in (base, new):
                r["run"] = {k: v for k, v in r["run"].items()}
            strip = lambda r: dict(r, run={k: v for k, v in r["run"].items() if k not in LEFT_OUT})
            diff = differences(strip(base), strip(new))
            ok = (code == -signal.SIGKILL and len(before) >= SAVED and not written and not again and proc.returncode == 0
                  and not diff and attempt == 2)
            good &= ok
            print(f"({name}) killed {words}: exit {code}, solves saved before the kill {len(before)}, record before "
                  f"the restart {written}, saved files written again {len(again)}, restart exit {proc.returncode}, "
                  f"attempt {attempt}, entries compared {leaves(strip(new))}, different {len(diff)} {diff[:10]} "
                  f"{'identical' if ok else 'NOT identical'}")
    print(f"left out of the comparison: {', '.join('run.' + k for k in LEFT_OUT)}")
    print("PASS" if good else "FAIL")
    return 0 if good else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["child"]:
        child(sys.argv[2], int(sys.argv[3]), sys.argv[4:])
    sys.exit(main())
