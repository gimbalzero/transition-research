"""The steady balance of form 1c in factors (src/turbmom/v2_bench_factors.py): conditions 2, 3 and 5 of the ruling on reports/turbmom_ops/push/bench/no_border.md.  Made-up states, single evaluations, no solve; the numbers are no flow's.
Lines, fixed before the first run: against the border program 1e-6; turned factors and turned basis 1e-8 in energy and 1e-6 in the own measure; ten digits in A in place of sixteen: 1e-3 in both."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_factors as X  # noqa: E402
from turbmom import v2_bench_newton as N  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import line  # noqa: E402

v2_bench_cap.one = Go.cap_tight
herm = B.herm
S = B.ages(0.01, 1.15, 3)
rng = np.random.default_rng(7)
size = lambda a: np.linalg.norm(a[:, 1:])
apart = lambda a, b: size(a - b) / size(b)


def state(floor):
    """3 x 3 waves, 12 modes, Re_tau 60, energy 1; floor: the weakest motion's share of the largest of its block and wave"""
    ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 12, 1 / 60, threads=1)
    U, R = Go.start(ch, 1.0)
    top = np.linalg.eigvalsh(R)[..., -1][..., None, None]
    if floor > 1e-8:
        R = R + floor * top * np.eye(ch.n)
    else:                                                                # this start's own weakest motions are near 1e-9: the weakest of every block is lowered to the floor
        e, v = np.linalg.eigh(R)
        e[..., 0] = floor * e[..., -1]
        R = (v * e[..., None, :]) @ herm(v)
    R[:, 0] = 0
    return ch, U, R


def unitary(ch):
    return np.linalg.qr(rng.normal(size=(2, ch.nw, ch.n, ch.n)) + 1j * rng.normal(size=(2, ch.nw, ch.n, ch.n)))[0]


def tell(name, b):
    print("%s: motions cut at most %d, maps with a cut %d; weakest motion over the largest: 1e%d; certificates: K above 1 by 1e%d, slack 1e%d, gap 1e%d" % (
        name, b["cert"]["cut"], b["maps"], np.floor(np.log10(b["weakest"].min())), *(np.ceil(np.log10(max(b["cert"][k], 1e-16))) for k in ("k", "slack", "gap"))))


if __name__ == "__main__":
    pool = ProcessPoolExecutor(4)
    for floor in (1e-4, 1e-6, 1e-10):
        ch, U, R = state(floor)
        A = X.factor(R)
        b = X.balance(ch, U, A, S, pool=pool)
        name = "floor %.0e" % floor
        tell(name, b)
        if floor > 1e-8:                                                 # condition 2: every motion is above a border of a hundredth of the floor, so the present program solves the same thing
            memory = N.Memory(border=1e-2 * floor, pool=pool, whole=True)
            ev = B.evaluate(ch, memory, U, R, S)
            dR, dU = B.residual(ch, ev, U, R)
            line("F1", name + ", against the present program with births whole: balance; mean flow", [apart(b["dR"], dR), np.linalg.norm(b["dU"] - dU) / np.linalg.norm(dU)], 1e-6)
        W = unitary(ch)
        c = X.balance(ch, U, A @ W, S, pool=pool)
        line("F2", name + ", A turned from the right: balance in energy", [apart(c["dR"], b["dR"])], 1e-8)
        line("F2", name + ", the same in every motion's own size", [apart(W @ c["own"] @ herm(W), b["own"])], 1e-6)
        O = unitary(ch)
        c = X.balance(X.turned(ch, O), U, herm(O) @ A, S, pool=pool)
        line("F3", name + ", basis turned: balance in energy", [apart(O @ c["dR"] @ herm(O), b["dR"])], 1e-8)
        line("F3", name + ", the same in every motion's own size", [apart(c["own"], b["own"])], 1e-6)
        c = X.balance(ch, U, A * (1 + 1e-10 * rng.normal(size=A.shape)), S, pool=pool)
        line("F4", name + ", ten digits in A: balance in energy; in every motion's own size", [apart(c["dR"], b["dR"]), apart(c["own"], b["own"])], 1e-3)
