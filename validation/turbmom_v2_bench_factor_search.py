"""The search in factors on C7's stirred state (Re_tau 20): conditions 1, 5 and 7 of the ruling on reports/turbmom_ops/push/bench/factor_search_plan.md (judge/push_factor_search_gate.md).
Found again from 10% off; a stopped run goes on bit-identically; forced failures give the plan's words; the derivative; stirring taken away; the wrong weak motion of the ruling's finding 1 is caught.  Behind the row guard, no bulk velocity printed."""
import os
import pickle
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import turbmom_v2_bench_direct as D  # noqa: E402
import turbmom_v2_bench_form1c as form  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_factor_newton as FN  # noqa: E402
from turbmom import v2_bench_factors as X  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import line, stirring  # noqa: E402

v2_bench_cap.one = Go.cap_tight
herm, S = B.herm, B.ages(0.01, 1.15, 10)
CALLS = {"n": 0, "fail": None}


def failing(A, Bf):
    """Fitzwilliam's cap, but without a certificate from the chosen evaluation on: evaluations are counted by their maps"""
    CALLS["n"] += 1
    if CALLS["fail"](CALLS["n"]):
        raise X.Uncertified
    return X.certified(A, Bf)


def search(job):
    name, U, A, stir = job
    ch = form.channel()
    told, saved, maps = [], [], 16 * (len(S) - 1)                        # maps of one evaluation

    def solve():
        n = FN.Newton(ch, S, stirring(ch, 2.5) * stir, tell=told.append)
        n.POINT = False
        CALLS["n"] = 0
        if name.startswith("uncertified"):
            n.cap = failing
            CALLS["fail"] = dict(first=lambda c: True, difference=lambda c: c > maps, trials=lambda c: late[0] and c > late[0])[name.split()[-1]]
            late = [0]
            if name.endswith("trials"):                                  # let the differences through: only trial states carry keep=True
                CALLS["fail"], plain = (lambda c: False), n.balance

                def balance(U, A, keep=False):
                    if keep and late[0]:
                        raise X.Uncertified
                    late[0] += keep
                    return plain(U, A, keep)
                n.balance = balance
        if name == "linear solve":
            n.MOST = 1
        ticks = iter(range(10 ** 9))
        u, a, o = n.solve(U, A, keep=lambda st: saved.append(pickle.dumps(st)), clock=(lambda: next(ticks) > 12) if name == "clock" else None)
        o["told"] = told
        if name == "10% off":
            u2, a2, o2 = FN.Newton.solve(n, st=pickle.loads(saved[2]))
            o["resume"] = np.array_equal(u, u2) and np.array_equal(a, a2) and o["word"] == o2["word"]
            n.us = 1 / np.linalg.norm(U)
            b = n.balance(U, A, keep=True)
            inv = np.zeros_like(A)
            inv[:, 1:] = np.linalg.inv(A[:, 1:])
            z = n.prepare((U, A), b)((b["dU"], b["own"]))
            sl = {e: n.slope((U, A), b, inv, z, e) for e in (1e-5, 1e-6, 1e-7)}
            o["slopes"] = [n.norm(tuple(p - q for p, q in zip(sl[e], sl[1e-6]))) / n.norm(sl[1e-6]) for e in (1e-5, 1e-7)]
            # finding 1: the weakest motion of every block made 100 times weaker
            w, v = np.linalg.eigh(a[:, 1:] @ herm(a[:, 1:]))
            w[..., 0] /= 100
            weak = a.copy()
            weak[:, 1:] = v * np.sqrt(w)[..., None, :]
            m = n.read((u, weak), n.balance(u, weak, keep=True))
            o["trap"] = m["rate"] < 1e-3 and m["budget"] < 5e-4 and m["own_momentum"] < 5e-4, m["own_size"], m["lines"]
        return u, a @ herm(a), o
    try:
        return D.guarded(ch, solve)
    except Exception as x:
        if type(x).__module__ != "b1d_row_guard":
            raise
        return None


if __name__ == "__main__":
    ch = form.channel()
    U, R, _ = D.known(True)
    A = X.factor(R)
    near = 0.9 * U, A * 1.1 ** 0.5
    jobs = [("10% off", *near, 1), ("uncertified, first", U, A, 1), ("uncertified, in a difference", U, A * 1.02, 1), ("uncertified, in all trials", U, A * 1.02, 1), ("linear solve", U, A * 1.1, 1), ("clock", U, A * 1.1, 1), ("stirring taken away", U, A, 0)]
    with ProcessPoolExecutor(4) as ex:
        got = list(ex.map(search, jobs))
    for (name, *_), g in zip(jobs, got):
        print("condition %s: %s: %s" % ("1" if name in ("10% off", "clock") else "5", name, "row guard refused or stopped; nothing of it is given" if g is None else "word '%s'%s; %d steps, %d uncertified trials" % (g[2]["word"], " (%s)" % g[2]["more"] if g[2]["more"] else "", g[2]["steps"], g[2]["uncertified"])))
    r, o = got[0][1], got[0][2]
    line("condition 1: G1", "C7's state again from 10% off: energy, largest <uv>, mean flow", [abs(ch.total(r) / ch.total(R) - 1), abs(np.abs(ch.stress(r)).max() / np.abs(ch.stress(R)).max() - 1), np.linalg.norm(got[0][0] - U) / np.linalg.norm(U)], 1e-3)
    line("condition 5: G2", "derivative at 1e-5 and 1e-7 against 1e-6", o["slopes"], 1e-2)
    print("condition 1: G3  stop and resume bit-identical:", o["resume"])
    print("condition 2: G4  weakest motion of every block 100 times weaker: energy lines met: %s; own size of the balance 1e%d; all lines met: %s" % (o["trap"][0], np.floor(np.log10(o["trap"][1])), o["trap"][2]))
    print("condition 7: G5  smallest r over the largest, block by block, at the state found: 1e%s" % " 1e".join("%d" % np.floor(np.log10(w)) for w in o["m"]["weakest"].ravel()))
