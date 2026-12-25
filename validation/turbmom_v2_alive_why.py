"""Checks E1 to E5 on the seventh form's life in the box, and the exact resume of saved progress.
Predictions pushed first: reports/turbmom_ops/pieces/wall/alive_questions.md.  Screen-grade; averages only, no data read."""
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_alive_shear import run
from turbmom.v2_alive import Box, Noise, net, proj

def alive(nu):
    st = []; r = run(("seventh", 2.5, nu, .05, 0, 1.0, 15), states=st)
    return r, np.array(st)

def resume(name):
    job = (name, 2.0, .02, .1, 5 if name == "eighth" else 0, .5, 4)
    with tempfile.TemporaryDirectory() as d:
        a = run(job); run(job, save=f"{d}/x.npz", stop=2); b = run(job, save=f"{d}/x.npz")
    return bool(np.array_equal(a[1], b[1]) and a[2:4] == b[2:4])

def spacing(d):
    k, tri, _ = net(3.0, (d, d, d)); b = Box(k, tri, .02); k2 = (k * k).sum(1)
    R = (d**3 * k2 * np.exp(-1.5 * k2))[:, None, None] * proj(k) + 0j
    f = Noise(np.r_[0, np.geomspace(.05, 100, 20)]); f.begin(b, 0)
    N = np.einsum("waa->w", f.exchange(R, k)).real / d**3
    q2 = ((k[:, None] + k[None])**2).sum(-1); b.iq2 = np.where(b.pair, 1 / np.where(b.pair, q2, 1), 0.)
    F = b.fading(k, R) / 1.0; one = np.isclose(k2, 1); sh = (k2 > .81 - 1e-9) & (k2 < 1.21 + 1e-9)
    return b.W, len(tri), np.einsum("waa->w", proj(k) @ F).real[one].mean() / 2, N[sh].mean()

if __name__ == "__main__":
    for n in ("seventh", "eighth"): print(f"progress saved and picked up again gives identical numbers, {n}: {'holds' if resume(n) else 'FAILS'}")
    k, tri, _ = net(2.5); b = Box(k, tri, 0.0); f = Noise(np.r_[0, np.geomspace(.05, 100, 20)]); f.begin(b, 0)
    P = proj(k) + 0j; rng = np.random.default_rng(1); a = rng.normal(size=(b.W, 3, 3)); Q = P @ (a @ np.swapaxes(a, 1, 2)) @ P; Q = (Q + Q[b.mirror].conj()) / 2
    print(f"E1 exchange of an even state over that of a random one: {np.abs(f.exchange(P, k)).max() / np.abs(f.exchange(Q, k)).max():.1e}")
    with ProcessPoolExecutor(4) as pool:
        A = pool.map(alive, (.01, .02, .04)); S = list(pool.map(spacing, (1.0,)))
        A = list(A)
    k2 = (k * k).sum(1); edges = [0, .8, 1.3, 1.8, 2.2, 2.51]
    print("\nseventh form, net 2.5, start energy 1, averages over S t 20 to 30")
    for (job, o, start, low, err), st in A:
        nu = job[2]
        if o is None: print(f"viscosity 1/{1/nu:.0f}: {err}"); continue
        s = o[o[:, 0] >= 20]; q = s[:, 1:4].mean(0); T = s[-1, 0] - s[0, 0]
        inn, vis, out = -s[:, 4].mean(), s[:, 5].mean(), (s[-1, 6] - s[0, 6]) / T
        e = np.einsum("twaa->w", st[10:]).real / len(st[10:]); r = np.sqrt(k2)
        shell = [e[(r > a) & (r <= z)].mean() for a, z in zip(edges, edges[1:])]
        print(f"viscosity 1/{1/nu:.0f}: k {q.sum()/2:.3g}, uu vv ww {q[0]/q.sum():.2f} {q[1]/q.sum():.2f} {q[2]/q.sum():.2f}, -uv/k {2*inn/q.sum():.3f}, cross-flow S t 20-30 over 10-20: {(s[:,2]+s[:,3]).mean() / (o[(o[:,0]>=10)&(o[:,0]<20)][:, 2:4].sum(1)).mean():.2f}")
        print(f"   E3 energy in {inn:.3g}; out by viscosity {vis/inn:.2f}, by dropped waves {out/inn:.2f} of it")
        print("   E2 mean energy per wave, shells of |k| up to " + ", ".join(map(str, edges[1:])) + ": " + " ".join(f"{x/shell[1]:.2f}" for x in shell) + f";  around 1 over edge: {shell[1]/shell[-1]:.2f}")
    S.append(spacing(.5))
    print("\nE5 spacing 1 and 0.5: waves, triads, instantaneous fading rate at k = 1, energy received near k = 1")
    for x in S: print("   %d %d %.5f %.6f" % x)
    print(f"   ratios {S[0][2]/S[1][2]:.3f} {S[0][3]/S[1][3]:.3f}")
