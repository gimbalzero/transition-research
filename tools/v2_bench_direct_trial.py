"""How many directions do checks (i) and (ii) of the direct search need?  A trial beside the ruling, whose limit is 40: the same program with the limit at 150.  Small made-up case, Re_tau 60, behind the row guard.
    python tools/v2_bench_direct_trial.py FOLDER         # saves its state after every step
    python tools/v2_bench_direct_trial.py FOLDER near    # second trial: check (i) from 0.2% and 0.02% off in place of 2%"""
import os
import pickle
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import numpy as np  # noqa: E402
import turbmom_v2_bench_direct as D  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_newton as N  # noqa: E402


def run(job):
    name, add, away = job
    V, P, o = D.made(0)
    ch, path = D.hard(), Path(sys.argv[1]) / f"trial_{name}.state"
    top = np.linalg.eigvalsh(P)[..., -1][..., None, None] * np.eye(ch.n)
    newton = N.Newton(ch, N.Memory(whole=True), B.ages(*D.AGES), o["Q"], o["force"], tell=lambda t: print(name, t, flush=True))
    newton.MOST = 150

    def keep(st):
        path.with_suffix(".new").write_bytes(pickle.dumps(st))
        os.replace(path.with_suffix(".new"), path)

    def solve():
        U, R, n = newton.solve((1 - away) * V, (1 + away) * P + add * top, keep) if not path.exists() else newton.solve(keep=keep, st=pickle.loads(path.read_bytes()))
        return U, R, n
    U, R, n = D.guarded(ch, solve)
    off = abs(ch.total(R) / ch.total(P) - 1), abs(np.abs(ch.stress(R)).max() / np.abs(ch.stress(P)).max() - 1), np.linalg.norm(U - V) / np.linalg.norm(V)
    return name, n["why"], n["steps"], n["directions"], off


if __name__ == "__main__":
    Path(sys.argv[1]).mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(2) as ex:
        for name, why, steps, m, off in ex.map(run, [("i, 0.2% off", 0.0, 2e-3), ("i, 0.02% off", 0.0, 2e-4)] if "near" in sys.argv else [("i", 0.0, 0.02), ("ii", 3e-6, 0.02)]):
            print("%s: row guard clear; ended: %s; %d steps, %d directions; off the known state: energy %.1e, largest <uv> %.1e, mean flow %.1e" % (name, why or "by itself", steps, m, *off))
