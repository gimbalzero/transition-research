"""Result 113, fix F3: development log of sigma.mixing_layer_sim at r = 0.3 ONLY (not a benchmark row; R113.md R2.3
and condition C4: every development run is logged and committed with the freeze commit).  Each invocation appends one
line per run to validation/turbmom_r113_f3_dev.log (an append-only development record, not a verify_logs target).

    python validation/turbmom_r113_f3_dev.py CLOSURE N [ITERS] [NOTE...]
"""
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

cl, n = sys.argv[1], int(sys.argv[2])
iters = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
note = " ".join(sys.argv[4:])
sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
dirty = bool(subprocess.run(["git", "status", "--porcelain", "src/turbmom/sigma.py"], capture_output=True, text=True).stdout.strip())
t = time.time()
try:
    q = SG.mixing_layer_sim(cl, r=0.3, n=n, iters=iters)
    line = (f"r 0.3 {cl} n {n} iters {q['iters']} converged {q['converged']} res {q['res']:.3e} S {q['S']:.6f} "
            f"rm {q['rm']:.6f} S_last [{q['S_last_min']:.6f}, {q['S_last_max']:.6f}]")
except Exception as e:
    line = f"r 0.3 {cl} n {n} ERROR {type(e).__name__}: {e}"
line = f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} commit {sha}{'+dirty' if dirty else ''} {line} ({time.time() - t:.0f} s) {note}"
print(line)
with open(Path(__file__).with_suffix(".log"), "a") as f:
    f.write(line + "\n")
