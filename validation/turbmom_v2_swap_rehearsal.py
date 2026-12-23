"""Rehearsal of Test 1 on made-up data (reports/turbmom_ops/b1d/v2_broken_assumption.md, section 3): right-name and wrong-name rates.
Second and last version of the rule: a name counts only if both papers give it. First version: b1d/screens/swap_rehearsal_first.txt.
No measured value is read. Times, shear numbers and errors as in turbmom_v2_tid_madeup.py; the acceptance line was written before the run."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.interpolate import PchipInterpolator
from turbmom_v2_broken_assumption import linear_theory, needed
from turbmom_v2_swap_common import exact, lump, march, rapid, read
from turbmom_v2_tid_common import HALF, LRR, NOISE, SP, SR, SSG, TAU, WANDER, Problem, equilibrium
from turbmom_v2_tid_madeup import MID, RUNS, STEADY

WORLDS = {"none": "not decided", "rapid": "rapid", "lump, fast runs only": "lump", "lump, all runs": "lump", "papers differ": "not decided"}
FAST = {"lee": "HOM25-like", "Brethouwer +0.0 A": "Brethouwer-like", "Brethouwer +0.0 B": "Brethouwer-like"}
ST = np.array([0., .5, 1, 2, 3, 4, 6, 8, 12, 16])
DRIFT = None                                           # g3s, g4, g5 of linear theory at ST


def make(world, seed, drift):
    rng = np.random.default_rng(seed)
    base = LRR if seed % 2 == 0 else MID
    out, eff, share = [], {}, {}
    trend = rng.normal(0, 1, 3) * .02
    for name, group, t, sk, Re, _, noise, b0 in RUNS:
        fast = name in FAST
        def R(s, b):
            g = base
            if world == "rapid" and fast:
                g = np.array([base[0], 0., *[np.interp(s, ST, drift[:, j]) for j in range(3)]])
            return rapid(b, g)
        k12 = 3. if world == "lump, fast runs only" and fast else 2. if world == "lump, all runs" else 1.
        L = lambda x, b: lump(b, x, base) * np.array([1., 1., k12])
        # the law: b, ln k, ln eps/k together
        h, n = .05, int(round(t[-1] / .05))
        y, path = np.append(np.array(b0, float), [0., -np.log(sk)]), []
        def d(s, y):
            x, b, p = np.exp(y[4]), y[:3], -2 * y[2]
            return np.append((exact(b, x) + R(s, b) + L(x, b)) / 2, [p - x, .53 * p - .83 * x])
        path.append(y)
        for i in range(n):
            s = i * h
            k1 = d(s, y); k2 = d(s + h / 2, y + h / 2 * k1); k3 = d(s + h / 2, y + h / 2 * k2); k4 = d(s + h, y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            path.append(y)
        q = np.array([np.interp(t, np.arange(n + 1) * h, c) for c in np.array(path).T]).T
        x, Rl = np.exp(q[:, 4]), Re * np.sqrt(np.exp(q[:, 3]) / np.exp(q[:, 4]) / sk)
        grow = 1 - np.exp(-t / HALF)
        size = 3. if world == "papers differ" and fast else 1.
        rigid = eff.setdefault(group, rng.normal(0, SP) * np.sqrt(1 - WANDER))
        wander = np.linalg.cholesky(np.exp(-abs(t[:, None] - t) / TAU) + 1e-9 * np.eye(len(t))) @ rng.normal(0, 1, (len(t), 3)) * SP * np.sqrt(WANDER)
        own = size * grow[:, None] * (rigid + rng.normal(0, SR, 3) + wander) + np.outer(grow * 32 / Rl, trend)
        true = q[:, :3] + own                          # the run's real stresses: its own drift is a force, shared between R and L
        run = dict(name=name, group=group, t=t, Re=Rl, R=0., noise=noise)
        if fast:
            u = share.setdefault(group, rng.uniform())
            B, X = PchipInterpolator(t, true), PchipInterpolator(t, np.log(x))
            dB = B.derivative()
            force = np.array([2 * dB(s) - exact(B(s), np.exp(X(s))) - R(s, B(s)) - L(np.exp(X(s)), B(s)) for s in t])
            run["rapid"] = np.array([R(s, B(s)) for s in t]) + u * force + rng.normal(0, .004, (len(t), 3))
        seen = true + rng.normal(0, noise, (len(t), 3))
        seen[0] = true[0]
        run.update(b=seen, x=x * np.exp(rng.normal(0, .03, len(t))))
        out.append(run)
    k12 = 2. if world == "lump, all runs" else 1.
    for name, group, pe, Re in STEADY:
        b = steady(base, pe, k12)
        rigid = eff.setdefault(group, rng.normal(0, SP) * np.sqrt(1 - WANDER))
        out.append(dict(name=name, group=group, b=b + rigid + rng.normal(0, np.sqrt(SR**2 + NOISE**2 + WANDER * SP**2)) + trend * 32 / Re, pe=pe, Re=Re, noise=NOISE))
    return out


def steady(g, pe, k12):
    b = equilibrium(np.append(g, 0)[:, None, None], np.array([pe]))[:, 0, 0]
    if k12 == 1:
        return b
    f = lambda s, q: (exact(q, -2 * q[2] / pe) + rapid(q, g) + lump(q, -2 * q[2] / pe, g) * np.array([1, 1, k12])) / 2
    return march(b, np.array([0., 60.]), f)[-1]


def one(job):
    world, seed, drift = job
    src = make(world, seed, drift)
    p = Problem([{k: v for k, v in s.items() if k != "rapid"} for s in src]).best(starts=(SSG, LRR))[1]
    out = {}
    for paper in ("HOM25-like", "Brethouwer-like"):
        runs = [dict(t=s["t"], b=s["b"], x=s["x"], R=s["rapid"]) for s in src if FAST.get(s["name"]) == paper]
        out[paper] = [read(runs, g) for g in (p, SSG, LRR)]
    return out


if __name__ == "__main__":
    n = int(os.environ.get("SWAP_SEEDS", 140))
    full = linear_theory(ST[1:])
    drift = np.vstack([[0., 24 / 7, 0.], [needed(B, F) for B, F, _ in full]])
    jobs = [(w, 9000 + s, drift) for w in WORLDS for s in range(n)]
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(one, jobs, chunksize=5))
    print(f"Test 1 on made-up data, {n} sets per world. Accepted if a wrong name comes in at most 5% everywhere and the rapid world is named in at least 60%")
    print("world                  paper             e0 median   eR/e0   eL/e0    rapid  lump  not decided   right name  wrong name     no vote: SSG rapid/lump, LRR rapid/lump")
    ok = True
    for i, (w, right) in enumerate(WORLDS.items()):
        r = res[i * n:i * n + n]
        for paper in ("HOM25-like", "Brethouwer-like"):
            q = [a[paper] for a in r]
            c = [a[0][0] for a in q]
            e = np.array([a[0][1] for a in q])
            good, bad = c.count(right), sum(v not in (right, "not decided") for v in c)
            print(f"{w:22s} {paper:16s}  {np.median(e[:,0]):.3f}      {np.median(e[:,1]/e[:,0]):.2f}    {np.median(e[:,2]/e[:,0]):.2f}     {c.count('rapid'):4d}  {c.count('lump'):4d}   {c.count('not decided'):4d}        {good/n:4.0%}        {bad/n:4.0%}          "
                  + ", ".join(f"{sum(a[j][0]=='rapid' for a in q)}/{sum(a[j][0]=='lump' for a in q)}" for j in (1, 2)))
    print("\nThe rule: a name counts only if both papers give the same one")
    for i, (w, right) in enumerate(WORLDS.items()):
        c = [a["HOM25-like"][0][0] if a["HOM25-like"][0][0] == a["Brethouwer-like"][0][0] else "not decided" for a in res[i * n:i * n + n]]
        good, bad = c.count(right), sum(v not in (right, "not decided") for v in c)
        if bad > .05 * n or (w == "rapid" and good < .6 * n):
            ok = False
        print(f"{w:22s} rapid {c.count('rapid'):4d}  lump {c.count('lump'):4d}  not decided {c.count('not decided'):4d}   right name {good/n:4.0%}  wrong name {bad/n:5.1%}")
    print("ACCEPTED" if ok else "NOT ACCEPTED")
