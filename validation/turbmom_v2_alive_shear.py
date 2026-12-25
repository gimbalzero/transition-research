"""Test 2 of 'does it stay alive': weak round turbulence in uniform shear S = 1, averages only, wave vectors moving with the shear, net put back every S t = 2.
Marks U1 to U4, P5 and P6, fixed first: reports/turbmom_ops/pieces/wall/alive_test.md.  Screen-grade; no simulation of the Navier-Stokes equations, no data read."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_alive import Box, Kept, Noise, Off, net, proj, step

def run(job, save=None, stop=None, states=None, every=False):
    """save: file for the progress, written after every S t = 2 and read at the start if it is there; stop: end after so many of these (for the resume check);
    states: list that gets the averages at every S t = 2, on the unsheared net"""
    name, K, nu, dt, age, E0, cycles = job
    k, tri, m = net(K); b = Box(k, tri, nu, 1.0); b.every = every
    on = (k * k).sum(1) <= 4 + 1e-9
    R = proj(k) * on[:, None, None] + 0j; R *= 2 * E0 / np.trace(R, axis1=1, axis2=2).real.sum()                     # kinetic energy E0
    f = {"none": Off, "seventh": lambda: Noise(np.r_[0, np.geomspace(.05, 6 / nu, 24)]), "eighth": lambda: Kept(int(round(age / dt)))}[name]()
    f.begin(b, dt); n = int(round(2 / dt)); out = []; dropped = 0.0; low = 0.0; t = 0.0
    start = None; work = 0.0
    first = 0
    if save and Path(save).exists():
        z = np.load(save)
        assert z["job"] == repr(job) + every * "every", "saved progress belongs to another case"
        R, t, dropped, low, start, first = z["R"], float(z["t"]), float(z["dropped"]), float(z["low"]), float(z["start"]), int(z["cycle"])
        out = [tuple(x) for x in z["out"]]
        if name == "eighth": f.T, f.first = z["T"], bool(z["fresh"])
    for cyc in range(first, cycles):
        if stop is not None and cyc >= stop: return None
        if states is not None: states.append(R.copy())
        for i in range(n):
            q = np.einsum("waa->a", R).real; uv = R[:, 0, 1].sum().real; k2 = (b.at(i * dt)**2).sum(1)
            loss = nu * (k2 * np.einsum("waa->w", R).real).sum()
            low = min(low, np.linalg.eigvalsh(R).min() / (q.sum() / b.W))
            out.append((t, *q, uv, loss, dropped))
            if start is None: start = q[1] + q[2]
            R, _ = step(b, f, R, i * dt, dt); t += dt
            if not np.isfinite(R).all() or np.abs(R).max() > 1e4: return job, None, start, low, "blew up at S t = %.1f" % t
        e = np.einsum("waa->", R).real / 2
        R = np.where(m["wave"][:, None, None] >= 0, R[m["wave"]], 0); dropped += e - np.einsum("waa->", R).real / 2
        f.remap(m)
        if save:
            part = str(save) + ".part.npz"
            np.savez(part, job=repr(job) + every * "every", R=R, t=t, dropped=dropped, low=low, start=start, cycle=cyc + 1, out=np.array(out), T=getattr(f, "T", 0), fresh=getattr(f, "first", False))
            Path(part).replace(save)
    o = np.array(out); return job, o, start, low, ""

def word(o, start):
    c = o[:, 2] + o[:, 3]; a, z = c[(o[:, 0] >= 10) & (o[:, 0] < 20)].mean(), c[o[:, 0] >= 20].mean()
    return ("alive" if z >= .9 * a and z > start else "dead" if z < .5 * a and z < start else "undecided"), a / start, z / start

JOBS = [("none", 2.5, .02, .1, 0), ("none", 3.0, .02, .1, 0), ("seventh", 3.0, .02, .1, 0), ("eighth", 3.0, .02, .1, 15), ("seventh", 2.5, .02, .1, 0), ("eighth", 2.5, .02, .1, 15),
        ("seventh", 2.5, .02, .05, 0), ("eighth", 2.5, .02, .05, 15), ("eighth", 2.5, .02, .1, 10), ("seventh", 2.5, .01, .1, 0), ("eighth", 2.5, .01, .1, 15)]
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool: res = list(pool.map(run, [j + (.01, 15) for j in JOBS], chunksize=1))
    print("form     net  1/visc  step  memory | cross-flow energy over its start, S t 10-20, 20-30 | word       | -uv/k  uu vv ww shares, 20-30 | lowest eigenvalue | budget miss")
    for (name, K, nu, dt, age, *_), o, start, low, err in res:
        head = f"{name:8s} {K:.1f}  {1/nu:4.0f}   {dt:.2f}  {age or '-':>4}  | "
        if o is None: print(head + err + f" | lowest eigenvalue {low:.1e}"); continue
        w, a, z = word(o, start); s = o[o[:, 0] >= 20]; q = s[:, 1:4].sum(1)
        E = o[:, 1:4].sum(1) / 2; work = np.trapezoid(-o[:, 4] - o[:, 5], o[:, 0]); miss = (E[-1] - E[0] - work + o[-1, 6]) / np.trapezoid(-o[:, 4], o[:, 0])
        sh = s[:, 1:4].mean(0) / q.mean()
        print(head + f"{a:10.3f} {z:10.3f} | {w:10s} | {-2 * s[:, 4].mean() / q.mean():.3f}  {sh[0]:.2f} {sh[1]:.2f} {sh[2]:.2f} | {low:9.1e} | {miss:8.1e}")
    print("\ncross-flow energy over its start at S t = 0, 2, ... 28, net 2.5, viscosity 1/50")
    for (name, K, nu, dt, age, *_), o, start, low, err in res:
        if o is not None and K == 2.5 and nu == .02 and dt == .1 and age in (0, 15): print(f"  {name:8s}" + " ".join(f"{x:.2f}" for x in ((o[:, 2] + o[:, 3]) / start)[::20]))
