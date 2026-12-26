"""The five kinds of solver3.md."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom import cap_factor as F
rand = lambda rng, *s: rng.normal(size=s) + 1j * rng.normal(size=s); turn = lambda rng, n: np.linalg.qr(rand(rng, n, n))[0]; t0 = time.time()
def step(rng, n): return expm(.5 * rand(rng, n, n) / np.sqrt(2 * n) - .2 * np.eye(n))
def frame(rng, r, steps):
    """turned into a frame where nothing shows which motions are empty"""
    Q, W = turn(rng, len(r)), turn(rng, len(r)); return (Q * np.sqrt(r)) @ W, [Q @ E @ Q.conj().T for E in steps]
def apart(rng, n, k, own):
    """steps in which the last k motions keep to themselves"""
    out = []
    for _ in range(3): E = np.zeros((n, n), complex); E[: n - k, : n - k] = step(rng, n - k); E[n - k:, n - k:] = own(rng, k); out.append(E)
    return out
def run(name, k, steps, truth=False, r=None):
    words, far, held = Counter(), [], Counter()
    for n in (4, 8, 16):
        for seed in range(5):
            rng = np.random.default_rng([n, seed, k, 3003]); e = np.geomspace(1, 1e-4, n) if k == 0 else np.r_[np.geomspace(1, 1e-3, n - k), np.zeros(k)]; A, E = frame(rng, e, steps(rng, n, k)); word, d = F.settled(A, E, seed=seed); words[word] += 1; far.append(d)
            if truth: _, x = F.settled(A, E, seed=1000 + seed, times=8, solve=F.cap); held["not counted" if 3e-3 <= x <= 3e-2 else "same" if word == ("not settled" if x > 3e-2 else "settled") else f"other: {word} at {d:.0e}, 8 changes {x:.0e}"] += 1
    print(f"{name}, {k} empty: {dict(words)}; apart {min(far):.0e} to {max(far):.0e}{'; against 8 changes: ' + str(dict(held)) if truth else ''} | {time.time() - t0:.0f} s", flush=True)
grow = lambda rng, k: (turn(rng, k) * rng.uniform(1.5, 2.5, k)) @ turn(rng, k)
for k in (2, 3): run("K1 on their own, growing", k, lambda rng, n, k: apart(rng, n, k, grow))
for k in (2, 3): run("K2 on their own, 0.5 or 2 times 1", k, lambda rng, n, k: apart(rng, n, k, lambda rng, k: rng.choice([.5, 2.]) * np.eye(k)))
any_ = lambda rng, n, k: [step(rng, n) for _ in range(3)]
run("K3 at random", 1, any_); run("K4 at random, weakest r 1e-4", 0, any_)
for k in (2, 3): run("K5 at random", k, any_, truth=True)
