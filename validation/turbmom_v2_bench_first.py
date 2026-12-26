"""The bench's first user: one loss rate put in by hand, stirred by a given force, mean flow included (reports/turbmom_ops/push/bench/first_user.md).  A test problem, no physics.
No benchmark row: Re_tau 20 with stirring.  Checks C5 (for the second program), C6 and C9 of plan.md."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
from b1d_row_guard import Incomplete, NearRow, RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom_v2_bench_checks import line, stirring  # noqa: E402

RATE, NU = 5.0, 1 / 20


def nothing(ch, Um, R, s, info):
    return np.zeros((len(s),) + R.shape, complex)


def solve(job):
    on, Nv, first, ratio, start, dt, q = job
    ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), Nv, NU, threads=1)
    Q = stirring(ch, q)
    find = B.Search(ch, B.memory_rate(RATE) if on else nothing, B.ages(first, ratio, 1.6), Q)
    Um = B.mean_profile(ch, lambda y: start * (1 - y * y))
    R = B.answer(ch, Um, Q, 3.0)
    Um, R, look, ok = find.settle(Um, R, 0.02, 100, 5.0, 0.1, still=1e-3)
    Um, R, look, ok = find.mix(Um, R, dt, 80, still=1e-7 if on else 1e-8, faster=5.0)      # C6 compares R itself: at 1e-7 it missed by the settling alone
    out = dict(look, ok=ok, parts=(ch.w[:ch.nh] * ch.energies(R)).sum(1), heights=ch.nh)
    if not on:                                                            # third way: R = int exp(Lt) Q exp(L^H t) dt, summed over the decaying motions of L
        lam, V = np.linalg.eig(ch.linear(Um)[:, 1:])
        Vi = np.linalg.inv(V)
        X = V @ (-(Vi @ Q[:, 1:] @ B.herm(Vi)) / (lam[..., :, None] + lam[..., None, :].conj())) @ B.herm(V)
        out["third"] = float(np.abs(X - R[:, 1:]).max() / np.abs(R).max())
    return out, Um, R


def show(name, o):
    print("%-44s bulk %.4f  energy %.3f  uu %.3f vv %.3f ww %.3f  largest <uv> %.4f  exchange moves %.3f of the supply  rounds %d  %s; negative averages: %s" % (
        name, o["bulk"], o["energy"], *o["parts"], o["uv"], o["moved"], o["n"], "settled" if o["ok"] else "DIDN'T SETTLE (%.0e)" % o["still"], "none" if o["lowest"] > -1e-9 else "%.0e" % o["lowest"]), flush=True)


def march(state, dt, q):
    """C9: from half the energy, in real time"""
    out, Um, R = state
    ch = B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 12, NU, threads=1)
    m = B.March(ch, Um, R / 2, dt, int(round(1.0 / dt)), RATE, Q=stirring(ch, q))
    out = []
    for end in (3, 6):
        while m.t < end - 1e-9:
            m.step()
        out.append((ch.phi.T @ ch.w @ m.U / 2, ch.total(m.R)))
    return out


def strength(ex):
    """the rule of first_user.md: halve q from 10 until the guard accepts both numbers together, for both states"""
    q = 10.0
    while True:
        q /= 2
        guard, ok = RowGuard("bench, stirring %g" % q, log=lambda *a: None), True
        for f in [ex.submit(solve, (on, 12, 5e-3, 1.2, 10, 0.5 if on else 1.0, q)) for on in (1, 0)]:
            o = f.result()[0]
            try:
                with guard.solve("plane", Re_tau=20) as c:
                    c.result(Re_tau=20, Re_b=20 * o["bulk"])
            except Incomplete:
                ok = False
        print("stirring %g: %s by the row guard" % (q, "accepted" if ok else "refused"), flush=True)
        if ok:
            guard.close()
            return q
        try:                                                              # a refusal is closed too; nothing this strength gave is kept or shown
            guard.close(dropped="refused strength, nothing it gave is kept")
        except (Incomplete, NearRow) as x:
            print("    the guard on closing: %s" % x, flush=True)


if __name__ == "__main__":
    with ProcessPoolExecutor(3) as ex:
        q = strength(ex)
    guard = RowGuard("bench, first user")
    jobs = {"exchange on, 12 modes": (1, 12, 5e-3, 1.2, 10, 0.5), "exchange on, 12 modes, other start and step": (1, 12, 5e-3, 1.2, 3, 0.2), "exchange on, 12 modes, finer ages": (1, 12, 2.5e-3, 1.1, 10, 0.5),
            "exchange on, 18 modes": (1, 18, 5e-3, 1.2, 10, 0.5), "exchange off, 12 modes": (0, 12, 0.5, 2, 10, 1.0), "exchange off, 18 modes": (0, 18, 0.5, 2, 10, 1.0), "exchange off, 24 modes": (0, 24, 0.5, 2, 10, 1.0)}
    jobs = {n: (*j, q) for n, j in jobs.items()}
    with ProcessPoolExecutor(3) as ex:
        got = {n: ex.submit(solve, j) for n, j in jobs.items()}
        base = got["exchange on, 12 modes"].result()
        real = [ex.submit(march, base, dt, q) for dt in (0.02, 0.01)]
        for n, g in got.items():
            o = g.result()[0]
            with guard.solve("plane", Re_tau=20) as c:                   # both numbers together; a refusal ends the script
                c.result(Re_tau=20, Re_b=20 * o["bulk"])
            show(n, o)
        e1, e0 = got["exchange on, 18 modes"].result()[0]["energy"], got["exchange off, 18 modes"].result()[0]["energy"]
        print("the exchange changes the energy by %.1f%% (asked: at least 5%%): %s" % (100 * (e1 / e0 - 1), "it shows" if abs(e1 / e0 - 1) >= 0.05 else "TOO LITTLE"), flush=True)
        line("C6", "linear response against the sum over decaying motions", [g.result()[0]["third"] for n, g in got.items() if "off" in n], 1e-6)
        for dt, r in zip((0.02, 0.01), real):
            for end, (u, e) in zip((3, 6), r.result()):
                miss = [abs(u / base[0]["bulk"] - 1), abs(e / base[0]["energy"] - 1)]
                with guard.solve("plane", Re_tau=20) as c:
                    c.result(Re_tau=20, Re_b=20 * u)
                line("C9", "real time from half the energy, step %g, after %d time units: bulk and energy against the bench" % (dt, end), miss, 5e-3, True)
    guard.close()
