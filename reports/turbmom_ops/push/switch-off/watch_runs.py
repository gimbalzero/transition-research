"""Watches the production: every 30 minutes a status line and the averages of finished runs (unread) are pushed.  Ends when something needs a look.
python watch_runs.py OUTDIR HOURS.  Prints states only.  blocks/GRID_NAME.npz: 5-unit averages after the thrown-away part (order as in run_switch.one)."""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np
import run_switch as r
out = Path(sys.argv[1]); end = time.time() + 3600 * float(sys.argv[2]); seen_f = out / "seen.json"; seen = json.loads(seen_f.read_text()) if seen_f.exists() else {}; bl = r.HERE / "blocks"; bl.mkdir(exist_ok=True); last = time.time()
M = set(r.marked())


def scan():
    S = {}
    for g, n, _ in r.QUEUE:
        f = out / g / f"{n}.npz"
        if not f.exists(): S[g, n] = "waits"; continue
        z = np.load(f); s = str(z["state"]); S[g, n] = s if s != "running" else f"running {int(z['done'])}"
        t = bl / f"{g}_{n}.npz"
        if s == "done" and not t.exists(): B = z["B"][int(z["skip"]):]; k = len(B) // 5; np.savez_compressed(t, B=B[:5 * k].reshape(k, 5, *B.shape[1:]).mean(1), state=s, y=z["y"])
    return S


while True:
    S = scan(); why = []; fin = {g: sum(S[g, n] == "done" for n in M) for g in "AB"}
    for (g, n), s in S.items():
        if s in ("died", "blew up") and f"{g}{n}" not in seen: seen[f"{g}{n}"] = s; why.append(f"{g} {n}: {s}")
    for g in "AB":
        if all(S[g, n] in ("done", "died", "blew up") for n in M) and g not in seen: seen[g] = 1; why.append(f"marked runs of grid {g} all ended")
    if "DONE exit" in (out / "prod.log").read_text(): why.append("production ended: " + (out / "prod.log").read_text().splitlines()[-1])
    seen_f.write_text(json.dumps(seen)); line = f"marked runs done: A {fin['A']} of 17, B {fin['B']} of 17; controls and removals on A {sum(S['A', n] == 'done' for g, n in S if g == 'A' and n not in M)} of 19"
    if why or time.time() - last > 1700 or time.time() > end:
        last = time.time(); p = r.HERE / "status.md"; L = p.read_text().splitlines(); L[0] = f"**How far ({time.strftime('%d %b %H:%M', time.gmtime())} UTC):** plan frozen with E1 to E5, production running; {line}. Nothing read before a grid's marked runs are all done."; p.write_text("\n".join(L) + "\n")
        q = subprocess.run([str(r.HERE.parents[3] / ".claude/skills/turbmom-ship/ship.sh"), "claude/push-switch-off", "Switching runs: progress saved"], cwd=r.HERE, capture_output=True, text=True); print(line, "|", (q.stdout.splitlines() or ["?"])[-1], flush=True)
        if why or time.time() > end: print("\n".join(why) or "time to look"); print({f"{g} {n}": s for (g, n), s in S.items() if s.startswith("running")}); break
    time.sleep(60)
