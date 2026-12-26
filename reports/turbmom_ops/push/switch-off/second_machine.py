"""Grid A's 19 controls and removals on a second machine (Ada's decision, second_machine.md).  Same program, settings, order and stop as run_switch.py; only the queue is split.
python second_machine.py make | check | run OUTDIR WORKERS | watch OUTDIR HOURS | join OUTDIR_FROM_BLOCKS.   Prints states only, never a flow number."""
import hashlib, json, os, shutil, subprocess, sys, tempfile, time
from multiprocessing import Process
from pathlib import Path
import numpy as np
import run_switch as r
START, FIRST = r.HERE / "second_start_A.npz", r.HERE / "second_first_unit.npz"; SHA = "e3f666fceedb8910d28985d9898c22385b31ce7c02eff5c689855aa40c20cc4c"
ALL = r.QUEUE; r.QUEUE = [q for q in ALL if q[0] == "A" and q[1] not in r.marked()]; assert len(r.QUEUE) == 19
CASES = {"base": r.marked()["base"], **{k: v for _, k, v in r.QUEUE if k in ("edges_like_long_0.7", "long_SS_0.7", "cut_fine")}}; LIMIT = 1e-5
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()


def first_units():
    """the first time unit of four runs from the start state: base (also in the finished production run), other band edges, long box, cut band."""
    d = Path(tempfile.mkdtemp()); r.lib("float"); P = [Process(target=r.one, args=("A", d, k, *v, 1, 0, START)) for k, v in CASES.items()]
    for p in P: p.start()
    for p in P: p.join()
    q = {k: np.load(d / f"{k}.npz")["B"][0] for k in CASES}; shutil.rmtree(d); return q


def off(a, b): return max(abs(a[i] - b[i]).max() / abs(b[i]).max() for i in range(5))      # U, uu, vv, ww, uv, each over its own largest value


def check():
    good = sha(START) == SHA; print("start state's hash:", "right" if good else "WRONG"); q, z = first_units(), np.load(FIRST)
    for k in CASES: e = off(q[k], z[k]); good &= bool(e < LIMIT); print(f"first unit of {k}: differs by {e:.1e} of its largest value (limit {LIMIT:.0e})", "identical" if np.array_equal(q[k], z[k]) else "", "ok" if e < LIMIT else "FAIL")
    print("ALL PASS" if good else "FAILED: start nothing"); return good


def run(out, n):
    d = out / "A"; d.mkdir(parents=True, exist_ok=True)
    if not (d / "spin.npz").exists(): shutil.copy(START, d / "spin.npz")
    assert sha(d / "spin.npz") == SHA, "wrong start state"
    for l in d.glob("*.lock"): l.unlink()                                                # one launcher at a time (run_resumable.sh)
    P = [Process(target=r.work, args=(out,)) for _ in range(n)]
    for p in P: p.start()
    for p in P: p.join()
    return not any(p.exitcode for p in P)


def watch(out, hours):
    """every 30 minutes: status line and 5-unit averages of finished runs, pushed unread to this machine's own branch."""
    end = time.time() + 3600 * hours; last = 0; bl = r.HERE / "blocks"; told = out / "told.json"; old = set(json.loads(told.read_text())) if told.exists() else set()
    while True:
        S = {}
        for _, n, _o in r.QUEUE:
            f = out / "A" / f"{n}.npz"
            if not f.exists(): S[n] = "waits"; continue
            z = np.load(f); s = str(z["state"]); S[n] = s if s != "running" else f"running {int(z['done'])}"; t = bl / f"A_{n}.npz"
            if s == "done" and not t.exists(): B = z["B"][int(z["skip"]):]; k = len(B) // 5; np.savez_compressed(t, B=B[:5 * k].reshape(k, 5, *B.shape[1:]).mean(1), state=s, y=z["y"])
        bad = {n for n, s in S.items() if s in ("died", "blew up")}; ended = "DONE exit" in (out / "prod.log").read_text(); why = bad - old or ended or time.time() > end
        if why or time.time() - last > 1700:
            last = time.time(); done = sum(s == "done" for s in S.values())
            text = f"**How far ({time.strftime('%d %b %H:%M', time.gmtime())} UTC):** {done} of 19 done; running: {', '.join(f'{n} {s[8:]} of 95' for n, s in S.items() if s.startswith('running')) or 'none'}; died or blew up: {', '.join(sorted(bad)) or 'none'}. Nothing read."
            f = r.HERE / "second_status.md"; L = f.read_text().splitlines() if f.exists() else ["", "**Expected end:** about 5 h after the start; hard stop 27 December 05:00 UTC.", "**Odd:** nothing."]; L[0] = text; f.write_text("\n".join(L) + "\n")
            q = subprocess.run([str(r.HERE.parents[3] / ".claude/skills/turbmom-ship/ship.sh"), "claude/push-switch-off-second", "Second machine for the switching runs: progress saved"], cwd=r.HERE, capture_output=True, text=True); print(text, "|", (q.stdout.splitlines() or ["?"])[-1], flush=True)
        if why: told.write_text(json.dumps(sorted(bad | old))); print("production ended" if ended else "died or blew up: " + ", ".join(sorted(bad - old)) if bad - old else "time to look"); return True
        time.sleep(60)


def join(out):
    """pushed averages -> files read_switch.py takes: each 5-unit average five times over, nothing thrown away, which gives the same 5-unit averages."""
    clear = {q.split()[1].rstrip(":") for q in (r.HERE / "blowup.log").read_text().splitlines() if q.endswith("may be read")}      # B4: only removals whose energy was checked
    for _, n, _o in r.QUEUE:
        if n in r.removals() and n not in clear: print("not read:", n); continue
        t, f = r.HERE / "blocks" / f"A_{n}.npz", out / "A" / f"{n}.npz"
        if t.exists() and not f.exists(): z = np.load(t); np.savez(f, B=np.repeat(z["B"], 5, 0), done=95, skip=0, state=z["state"], y=z["y"]); print("joined", n)
    return True


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "make": q = first_units(); np.savez_compressed(FIRST, **q); print("identical to the production run's first unit:", np.array_equal(q["base"], np.load(Path.home() / "switch_out/A/base.npz")["B"][0])); ok = True
    else: ok = check() if a[1] == "check" else run(Path(a[2]), int(a[3])) if a[1] == "run" else watch(Path(a[2]), float(a[3])) if a[1] == "watch" else join(Path(a[2]))
    sys.exit(not ok)
