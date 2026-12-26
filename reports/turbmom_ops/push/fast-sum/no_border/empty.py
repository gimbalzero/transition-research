"""Several motions of nearly no energy together (added after solver.md): weakest `k` motions all within a factor 2 of `low`."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from scipy.linalg import expm
from turbmom.cap_factor import cap_block
for n, k in ((6, 2), (6, 4), (16, 4), (16, 10), (29, 15)):
    for low in (1e-8, 1e-12, 1e-14):
        c = []
        for seed in range(4):
            rng = np.random.default_rng([n, k, seed]); X = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2 * n); a = np.sqrt(np.r_[np.geomspace(1, 1e-3, n - k), low * np.linspace(2, 1, k)]); E = expm(.8 * X - .3 * np.eye(n)); T, _, one = cap_block(np.diag(a), E * a); c += [one, cap_block(np.diag(a), E @ T)[2]]
        print(f"size {n}, {k} motions near {low:.0e}: certified {sum(x['ok'] for x in c)} of 8; k {max(x['k'] for x in c):.0e}, slack {max(x['slack'] for x in c):.0e}, gap {max(x['gap'] for x in c):.0e}; ways {sorted(x['way'] for x in c)}", flush=True)
