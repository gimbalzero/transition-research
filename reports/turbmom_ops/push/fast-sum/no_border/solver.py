"""The lines of solver.md.  usage: solver.py <size> [...]"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom import cap_factor as F, cap_newton as N
h = lambda a: a.conj().T
def case(n, low, seed):
    """a and a linear step E: decay and turning of each motion, and mixing that lets some grow"""
    rng = np.random.default_rng([n, seed]); X = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2 * n); from scipy.linalg import expm
    return np.sqrt(np.geomspace(1, low, n)), expm(0.8 * X - 0.3 * np.eye(n))
met = total = 0; print("  n, weakest r, seed, age | cut | room, price, gap | steps, s | present cap: certified, M B and M G apart")
for n in map(int, sys.argv[1:]):
    for low in (1e-4, 1e-8, 1e-12):
        for seed in range(3):
            a, E = case(n, low, seed); K, G = np.eye(n), np.eye(n)
            for age in ("first", "later"):
                B, G = E @ (a[:, None] * K), E @ G; t = time.time(); K, D, ok, (room, price, gap), it = F.cap(a, B); t = time.time() - t; MG = F.memory(a, D, G)
                S = B @ h(B); M, sure, _, _ = N.cap(a**2, (S + h(S)) / 2, 1e-3 * low); mb = (np.linalg.norm(M @ B - a[:, None] * K, axis=1) / a).max(); mg = (np.linalg.norm(M @ G - MG, axis=1) / np.linalg.norm(MG, axis=1)).max()
                u = time.time(); M2, sure2, _, _ = N.cap(a**2, (S + h(S)) / 2, 1e-14); u = time.time() - u; tight = max((np.linalg.norm(M2 @ B - a[:, None] * K, axis=1) / a).max(), (np.linalg.norm(M2 @ G - MG, axis=1) / np.linalg.norm(MG, axis=1)).max()); apart = f"{mb:.0e} {mg:.0e}" + ("" if max(mb, mg) < 1e-6 or not (sure and ok) else " OVER"); good = ok and not (sure and max(mb, mg) > 1e-6); met += good; total += 1
                print(f"{n:3d} {low:.0e} {seed} {age} | {int((np.linalg.eigvalsh(np.eye(n) - K @ h(K)) < 1e-6).sum()):2d} | {room:+.0e} {price:.0e} {gap:.0e} {'met' if ok else 'MISSED'} | {it} {t:.2f} | {'yes' if sure else 'no '} {apart} | tightened to 1e-14: {'yes' if sure2 else 'no '} {tight:.0e}, {u:.2f} s", flush=True); G = MG
print(f"met {met} of {total}")
