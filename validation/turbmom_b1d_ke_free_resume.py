#!/usr/bin/env python3
"""A free-shear part of tools/b1d_ke_rows.py stopped and started again gives the same record, bit for bit.  Off the rows:
the mixing layer r = 0.3 (published model) and the jets and wake of the ALTERED model.  A child process is killed
(os._exit) as soon as it has saved its k-th solve: k = 1, half of them, all but one; then the part is run again.
Compared: the JSON of the record's rows (everything but times and machine).  Needs committed sources."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_ke_rows as T  # noqa: E402

CASES = (("mixing_r03", False, 0), ("altered plane_jet", True, 0), ("altered round_jet", True, 1),
         ("altered plane_wake", True, 2))


def child(out, index, altered, stop):
    """run one part; with stop > 0 die right after the stop-th solve is on disk."""
    saves = [0]
    plain = os.replace

    def replace(a, b):
        plain(a, b)
        if str(b).endswith(".npz"):
            saves[0] += 1
            if saves[0] == stop:
                sys.stdout.flush()                          # os._exit drops what is still buffered
                sys.stderr.flush()
                os._exit(9)

    os.replace = replace
    a = type("A", (), dict(out=out, free=True, altered=altered, run_rows=False, ledger=str(ROOT / T.LEDGER),
                           repeat_of=None, reason=None))()
    T.run_part(a, index)
    print(saves[0])


def run(out, index, altered, stop):
    cmd = [sys.executable, __file__, "--child", out, str(index), str(int(altered)), str(stop)]
    return subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS="1"))


def rows_of(out, index):
    return json.dumps(json.loads(T.part_path(out, index, "free").read_text())["rows"], sort_keys=True)


def case(job):
    name, altered, index = job
    lines = []
    with tempfile.TemporaryDirectory() as tmp:
        whole = run(f"{tmp}/whole", index, altered, 0)
        if whole.returncode:
            return [f"{name}: the uninterrupted part failed: {whole.stderr.strip()[-200:]}"]
        total, want = int(whole.stdout.split()[-1]), rows_of(f"{tmp}/whole", index)
        for stop in (1, total // 2, total - 1):
            out = f"{tmp}/stop{stop}"
            killed = run(out, index, altered, stop)
            kept = len(list(Path(out).glob("solves/*/*.npz")))
            again = run(out, index, altered, 0)
            if again.returncode:
                lines.append(f"{name}: after a stop at solve {stop} the part failed: {again.stderr.strip()[-200:]}")
                continue
            new = int(again.stdout.split()[-1])
            lines.append(f"{name}: {total} solves; killed after {stop} (exit {killed.returncode}, {kept} on disk), "
                         f"{new} solved on the second call ({'none repeated' if new == total - stop else 'REPEATED'}); "
                         f"record rows "
                         f"{'IDENTICAL' if rows_of(out, index) == want else 'DIFFERENT'}")
            shutil.rmtree(out)
    return lines


def main():
    hashes = {f: T.R.committed(ROOT, f)[:16] for f in ("src/turbmom/b1d_free.py", T.OWN_FREE, T.OWN_TOOL)}
    print("Launder-Sharma free shear: stopped and resumed parts "
          "[solver " + "; ".join(f"{f} sha256:{h}" for f, h in hashes.items()) + "]", flush=True)
    with Pool(4) as pool:
        for lines in pool.map(case, CASES, chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--child"]:
        child(sys.argv[2], int(sys.argv[3]), bool(int(sys.argv[4])), int(sys.argv[5]))
    else:
        main()
