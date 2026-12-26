"""Trials of the Newton search in factors (src/turbmom/v2_bench_factor_newton.py) on small cases only: C7's state, and made-up steady states with many cut motions.  Page: reports/turbmom_ops/push/bench/no_border.md.
    python tools/v2_bench_factor_trials.py FOLDER       # one file a finished case in FOLDER; the same command goes on with the next
Every solve behind the row guard, no bulk velocity printed.  Trials, not checks: no line was fixed before them."""
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import numpy as np  # noqa: E402
import turbmom_v2_bench_direct as D  # noqa: E402
import turbmom_v2_bench_form1c as form  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_factor_newton as FN  # noqa: E402
from turbmom import v2_bench_factors as X  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import stirring  # noqa: E402

herm, S = B.herm, B.ages(*D.AGES)


def made(ch, floor):
    """a made-up state with every motion at least `floor` of the largest, made steady by a made-up stirring and a force on the mean flow"""
    U, R = Go.start(ch, 1.0)
    R = R + floor * np.linalg.eigvalsh(R)[..., -1][..., None, None] * np.eye(ch.n)
    R[:, 0] = 0
    A = X.factor(R)
    b = X.balance(ch, U, A, S, pool=pool)
    return U, A, -b["dR"], -b["dU"], b["cert"]["cut"]


def shaken(A, share):
    """every motion changed by up to `share`, at random"""
    rng = np.random.default_rng(2)
    Z = rng.normal(size=A.shape) + 1j * rng.normal(size=A.shape)
    Z = (Z + herm(Z)) / 2
    e, v = np.linalg.eigh(Z / np.linalg.norm(Z, 2, axis=(-1, -2))[..., None, None])
    return A @ ((v * np.exp(share / 2 * e)[..., None, :]) @ herm(v))


def case(name, modes, floor, away, share):
    path = Path(sys.argv[1]) / (name.replace(" ", "_").replace(",", "") + ".done")
    if path.exists():
        return
    ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), modes, 1 / 60, threads=4) if floor else form.channel()

    def solve():
        if floor:
            U, A, Q, force, cut = made(ch, floor)
        else:
            (U, R, _), Q, force, cut = D.known(True), stirring(ch, 2.5), 0, 2
            A = X.factor(R)
        start = (1 - away) * U, shaken(A, share) if share else A * (1 + away) ** 0.5
        newton = FN.Newton(ch, S, Q, force, pool=pool, tell=lambda t: print("  " + t, flush=True))
        t = time.time()
        u, a, n = newton.solve(*start)
        R, r = A @ herm(A), a @ herm(a)
        off = abs(ch.total(r) / ch.total(R) - 1), abs(np.abs(ch.stress(r)).max() / np.abs(ch.stress(R)).max() - 1), np.linalg.norm(u - U) / np.linalg.norm(U)
        return u, r, dict(n, off=off, cut=cut, evaluations=newton.evaluations, seconds=time.time() - t)
    try:
        o = D.guarded(ch, solve)[2]
        text = "%s: %s; %d steps, %d directions, %d evaluations, %.0f s; trials given up for an uncertified cap %d; up to %d motions cut; weakest motion %.0e; off the known state: energy %.1e, largest <uv> %.1e, mean flow %.1e" % (
            name, "ended by itself" if o["why"] is None else "stopped: " + o["why"], o["steps"], o["directions"], o["evaluations"], o["seconds"], o["uncertified"], o["cut"], o["weakest"], *o["off"])
    except Exception as x:
        if type(x).__module__ != "b1d_row_guard":
            raise
        text = name + ": row guard refused or stopped; nothing of it is given"
    print("== " + text, flush=True)
    path.write_bytes(pickle.dumps(text))


if __name__ == "__main__":
    Path(sys.argv[1]).mkdir(parents=True, exist_ok=True)
    pool = ProcessPoolExecutor(4)
    case("C7, 10% off", 12, 0, 0.1, 0)
    case("12 modes, floor 1e-4, 2% off", 12, 1e-4, 0.02, 0)
    case("18 modes, floor 1e-6, 2% off", 18, 1e-6, 0.02, 0)
    case("18 modes, floor 1e-6, shaken by 10%", 18, 1e-6, 0.0, 0.1)
    case("18 modes, floor 1e-9, 2% off", 18, 1e-9, 0.02, 0)
