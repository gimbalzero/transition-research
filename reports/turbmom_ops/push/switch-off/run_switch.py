"""Runs the plan's list.  python run_switch.py GRID OUTDIR WORKERS   (GRID A or B).  Resumes by itself; prints states only, never a flow number."""
import json, os, sys, time
from multiprocessing import Process
from pathlib import Path
import numpy as np
from switch_channel import *
sys.path.insert(0, str(HERE.parents[3] / "tools"))

RE, LX, LZ = 150.0, 1.2 * np.pi, 0.72 * np.pi
GRID = dict(A=dict(Kx=15, Kz=17, N=73, dt=0.003, skip=15, T=80, seed=1), B=dict(Kx=23, Kz=23, N=97, dt=0.002, skip=12, T=50, seed=2))
WW = ["like_long", "like_fine", "far_x", "far_c"]


def runs(grid):
    """name -> (class weights, dead groups, options), most important first."""
    r = {"all_0.7": ({"all": .7}, (), {}), "all_1.3": ({"all": 1.3}, (), {})}
    for c in CLASSES:
        for e in (0.7, 1.3): r[f"{c}_{e}"] = ({c: e}, (), {})
    for c in CLASSES: r[f"{c}_0"] = ({c: 0.0}, (), {})
    r["noWWW_0"] = ({c: 0.0 for c in WW}, (), {}); r["far_both_0"] = ({"far_x": 0., "far_c": 0.}, (), {}); r["cut_fine"] = ({}, (4,), {})
    if grid == "A":
        for c in ("like_long", "far_x"):
            for e in (0.7, 1.3): r[f"edges_{c}_{e}"] = ({c: e}, (), dict(edges=(210.0, 105.0, 52.5)))
        r["long_base"] = ({}, (), dict(long=2))
        for c in ("SS", "SWx"):
            for e in (0.7, 1.3): r[f"long_{c}_{e}"] = ({c: e}, (), dict(long=2))
    return r


def make(grid, o):
    g = GRID[grid]; L = o.get("long", 1)
    return Channel(RE, LX * L, LZ, g["Kx"] * L, g["Kz"], g["N"], g["dt"], shift=9.0, real="float", edges=o.get("edges", (140.0, 70.0, 35.0)))


def one(grid, out, name, w, dead, o, T, skip, start):
    """Blocks of one time unit (h/u_tau): mean of U, uu, vv, ww, uv and of uv by group, sampled every 10 steps.  start: state file or None (noise)."""
    f = out / f"{name}.npz"; g = GRID[grid]; c = make(grid, o); c.weights(w, dead); per = round(1 / g["dt"] / 10); B = []; done = 0; state = "running"
    if f.exists():
        z = np.load(f); B = list(z["B"]); done = int(z["done"]); state = str(z["state"]); c.set([z[k] for k in ("phi", "v", "g", "U", "W")])
        if state != "running": return state
    elif start is None: c.noise(0.03, g["seed"], 15.0)
    else:
        z = np.load(start); s = [z[k] for k in ("phi", "v", "g", "U", "W")]
        if o.get("long", 1) == 2:                                     # the short box twice in a row, plus a little noise that isn't periodic in it
            d = make(grid, o); d.noise(0.003, 7, 15.0); q = d.get(); K = 2 * g["Kz"] + 1
            for j in range(3):
                for i in range(g["Kx"] + 1): q[j][2 * i * K:(2 * i + 1) * K] += s[j][i * K:(i + 1) * K]
            s = q[:3] + s[3:]
        c.set(s)
    m = c.group >= 0; h = c.herm[:, None]; t0 = time.time()
    while done < skip + T and state == "running":
        a = np.zeros((10, c.N))
        for _ in range(per):
            c.steps(10); u = c.vel(); uv = h * (u[0].conj() * u[1]).real; e = [(h * abs(q) ** 2)[m].sum(0) for q in u]
            a += np.stack([u[0, ~m][0].real + 9.0, *e, uv[m].sum(0), *[uv[c.group == q].sum(0) for q in range(5)]]) / per
        done += 1; B.append(a)
        if not np.isfinite(a).all(): state = "blew up"
        elif (a[1:4].sum(0) * c.wq).sum() / 4 < 0.02: state = "died"
        elif done >= skip + T: state = "done"
        s = c.get(); tmp = f.with_suffix(".tmp.npz"); np.savez(tmp, B=np.array(B), done=done, state=state, skip=skip, phi=s[0], v=s[1], g=s[2], U=s[3], W=s[4], y=c.y); os.replace(tmp, f)
    print(f"{time.strftime('%H:%M')} {grid} {name}: {state} after {done} units, {(time.time() - t0) / 60:.0f} min this launch", flush=True); return state


def work(grid, out, k, n):
    todo = list(runs(grid).items()); g = GRID[grid]
    for name, (w, dead, o) in todo:
        lock = out / f"{name}.lock"
        try: fd = os.open(lock, os.O_CREAT | os.O_EXCL)
        except FileExistsError: continue
        os.close(fd); one(grid, out, name, w, dead, o, g["T"], g["skip"], out / "spin.npz")


if __name__ == "__main__":
    grid, out, n = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]); out.mkdir(parents=True, exist_ok=True); g = GRID[grid]
    from b1d_row_guard import RowGuard
    gd = RowGuard("switch-off"); print("row guard, plane channel at 150:", gd.check("plane", Re_tau=150.0), "(None: it can only tell with a bulk speed; nearest row by Re_tau is 19.5% off)"); gd.close()
    for l in out.glob("*.lock"): l.unlink()                            # only one launcher at a time (tools/run_resumable.sh sees to it)
    lib("float")
    if one(grid, out, "spin", {}, (), {}, 0, 40, None) != "done": sys.exit("start-up run failed")
    P = [Process(target=one, args=(grid, out, "base", {}, (), {}, 2 * g["T"], g["skip"], out / "spin.npz"))] + [Process(target=work, args=(grid, out, k, n)) for k in range(n - 1)]
    for p in P: p.start()
    P[0].join(); q = Process(target=work, args=(grid, out, n, n)); q.start()    # the base run's core joins the queue afterwards
    for p in P[1:] + [q]: p.join()
    sys.exit(any(p.exitcode for p in P + [q]))
