"""A long run of the homogeneous shear driver, killed twice without warning and resumed, against an uninterrupted one:
state and every sample must be bit-identical (the condition for tools/run_resumable.sh)."""
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ARGS = ["--grid", "48", "48", "48", "--box", "6", "4", "2", "--re-z", "300", "--energy", "0.1", "--k-peak", "5", "--R",
        "0", "--every", "0.25", "--t-end", "30", "--save-minutes", "0.03", "--workers", "1"]


def start(ckpt):
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    return subprocess.Popen([sys.executable, str(ROOT / "tools" / "hst_dns_run.py"), "--ckpt", str(ckpt)] + ARGS,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env)


def main():
    with tempfile.TemporaryDirectory() as d:
        whole, cut = Path(d) / "whole.npz", Path(d) / "cut.npz"
        p = start(whole)
        p.communicate()
        kills = 0
        while kills < 2:
            p = start(cut)
            before = cut.stat().st_mtime_ns if cut.exists() else 0
            while p.poll() is None and (not cut.exists() or cut.stat().st_mtime_ns == before):
                time.sleep(0.2)
            time.sleep(1.0)                                  # past the save: the steps since it are lost by the kill
            if p.poll() is not None:
                raise SystemExit("the run ended before it could be killed: make it longer")
            p.send_signal(signal.SIGKILL)
            p.wait()
            kills += 1
        p = start(cut)
        out = p.communicate()[0]
        with np.load(whole) as a, np.load(cut) as b:
            same = all(np.array_equal(a[k], b[k]) for k in a.files) and sorted(a.files) == sorted(b.files)
            steps, samples, remeshes, t = int(a["steps"]), len(a["series"]), int(a["remeshes"]), float(a["t"])
        print(f"resume check, 48^3, S t {t:.0f}, {steps} steps, {remeshes} remeshes, {samples} samples; killed {kills} "
              f"times by SIGKILL and resumed (said so: {'resumed from' in out}): state and samples "
              f"{'bit-identical' if same else 'DIFFER'}")


if __name__ == "__main__":
    main()
