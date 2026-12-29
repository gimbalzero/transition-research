"""The runs of share_lines.md, 4 at a time. python share_launch.py DIR [--dry]. Called again: finished runs return at once, others go on.
Stops everything at CAP core hours, counted from the saved times; what isn't finished is then NOT RUN."""
import sys, os, glob, time, subprocess, numpy as np
CAP = 10.; T = 400; d = sys.argv[1]; os.makedirs(d, exist_ok=True); here = os.path.dirname(os.path.abspath(__file__))
J = [(n, "true", 1, s) for n in "ABC" for s in (1, 2)] + [("A", "true", 1, 1, "--h", .005)]
J += [("A", a, 16, s) for s in (1, 2) for a in ("all", "share", "own")] + [("A", a, 8, s) for s in (1, 2) for a in ("all", "share", "own")]
J += [("B", a, 8, s, *x) for s in (1, 2) for a, x in (("all", ()), ("share", ()), ("share", ("--border", 1)))] + [("C", a, 8, s) for s in (1, 2) for a in ("all", "share")]
J += [("A", a, 8, 1, "--h", .005) for a in ("all", "share")]
cmd = [[sys.executable, os.path.join(here, "share_run.py")] + [str(x) for x in (*j[:4], T, d, *j[4:])] for j in J]
if "--dry" in sys.argv: print("\n".join(" ".join(c[2:6] + c[8:]) for c in cmd)); print(len(cmd), "runs"); sys.exit()
def hours():
    h = 0
    for f in glob.glob(d + "/*_s?.npz") + glob.glob(d + "/*_h*.npz"):
        if ".tmp" not in f: h += float(np.load(f)["used"])/3600
    return h
e = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1"); on = []; bad = 0; stop = False
while (cmd and not stop) or on:
    while cmd and len(on) < 4 and not stop: on.append(subprocess.Popen(cmd.pop(0), env=e))
    time.sleep(5); bad += sum(p.poll() not in (None, 0) for p in on); on = [p for p in on if p.poll() is None]
    if not stop and hours() > CAP: stop = True; [p.terminate() for p in on]
print("SHARE %s: %.2f core hours, %d runs failed, %d not started" % ("STOPPED AT THE CAP" if stop else "DONE", hours(), bad, len(cmd)))
