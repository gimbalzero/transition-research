"""Why kind K2 of solver3.md comes out "not settled": the same steps (each group on its own, E = 0.5 or 2 times 1 for the empty motions), A changed (a) in any way, (b) only inside each group."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom.cap_factor import cap, cap_block
rand = lambda rng, *s: rng.normal(size=s) + 1j * rng.normal(size=s)
for k in (1, 2, 3):
    for n in (4, 8):
        far = {"any change": [], "inside each group": []}
        for seed in range(5):
            rng = np.random.default_rng([n, seed, k, 4004]); a = np.r_[np.sqrt(np.geomspace(1, 1e-3, n - k)), np.zeros(k)]; steps = []
            for _ in range(3): E = np.zeros((n, n), complex); m = n - k; E[:m, :m] = expm(.5 * rand(rng, m, m) / np.sqrt(2 * m) - .2 * np.eye(m)); E[m:, m:] = rng.choice([.5, 2.]) * np.eye(k); steps.append(E)
            for name in far:
                got = []
                for _ in range(2):
                    X = rand(rng, n, n)
                    if name != "any change": X[:m, m:] = X[m:, :m] = 0
                    A = T = np.diag(a) + 1e-5 * X / np.linalg.norm(X, 2); G = np.eye(n)
                    for E in steps: T, M, _ = cap_block(A, E @ T, solve=cap); G = M @ E @ G
                    got.append(G)
                far[name].append(np.linalg.norm(got[0] - got[1], 2) / np.linalg.norm(got[0], 2))
        print(f"{k} empty, size {n}: " + "; ".join(f"{name}: memories apart {min(v):.0e} to {max(v):.0e}" for name, v in far.items()), flush=True)
