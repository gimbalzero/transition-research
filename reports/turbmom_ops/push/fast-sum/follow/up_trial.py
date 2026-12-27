"""Way in from laminar flow, on the first user only (Re_tau 20): the exact laminar profile, averages = exact linear response to the stirring at a tiny energy, then the energy raised step by step, cap on from the first state.
Compared with the way down (first_user.log) at the energies both meet. Through the row guard. usage: up_trial.py <factor per step> <last energy>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[5]; sys.path[:0] = [str(ROOT / p) for p in ("src", "tools")]
from b1d_row_guard import RowGuard
from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
from turbmom.pair_sum_bench import cap_one
from turbmom.v2_follow import Follow
K.one = cap_one; T0 = time.time(); step, top = float(sys.argv[1]), float(sys.argv[2]); ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 12, 1 / 20, threads=2); s = B.ages(*Go.AGES["plan"]); Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1)
F = Follow(ch, B.Form1c(cap=True), s, B.weights(s), Q1); U = ch.push(0 * Q1) / (ch.nu * ch.mu); R = B.answer(ch, U, Q1, 0.0); e = 6.0 * .85**29; q = e / ch.total(R); R = R * q; guard = RowGuard("up trial", log=lambda *a: None); n = 0
print(f"laminar flow and its linear response; lowest average {np.linalg.eigvalsh(R).min() / np.linalg.eigvalsh(R).max():.0e}")
while True:
    with guard.solve("plane", Re_tau=20) as g:
        U, R, q, m, ok = F.settle(U, R, q, e, 1e-3, 25)
        if ok: g.result(Re_tau=20, Re_b=float(ch.w @ (ch.phi @ U) / 2 * 20))
        else: g.failed("did not settle")
    n += m["n"] + 1; print(f"energy {e:.4f} stirring {q:+.5f} | {'solved' if ok else 'failed ' + m['why']} in {m['n'] + 1}, rate {m['rate']:.1e}, lowest average {m['lowest_all']:.0e}, cuts {m['cuts']} | {n} evaluations, {F.sums} sums, {time.time() - T0:.0f} s", flush=True)
    if not ok or e >= top * .999: break
    f = min(step, top / e); e, R, q = e * f, R * f, q * f
guard.close()
