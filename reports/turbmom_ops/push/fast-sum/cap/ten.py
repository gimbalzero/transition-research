"""Ten evaluations of form 1c, cap included, timed: Re_tau 180, the advised net, a made-up state on a made-up mean flow, steady by a stirring computed for it, pushed 10% off.
Prints times, counts and the distance from that state; no profile, friction or bulk speed. usage: ten.py <checkout with v2_bench.py> <modes> <save folder>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pickle, sys, time, warnings; warnings.simplefilter("ignore")
from multiprocessing import Pool
from pathlib import Path
import numpy as np, scipy.linalg as sl
sys.path[:0] = [os.path.join(sys.argv[1], "src"), os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../../tools")]
from b1d_row_guard import RowGuard
from turbmom import v2_bench as B, v2_bench_cap as K
from turbmom.pair_sum_bench import RatioNet, cap_one, ratio_channel, renew_together
NV, out, RE, EN = int(sys.argv[2]), Path(sys.argv[3]), 180., 5.; out.mkdir(exist_ok=True); clock = lambda: (time.process_time(), time.perf_counter()); spent = {}

def timed(job): t = time.process_time(); r = cap_one(job); return r, time.process_time() - t
class Timed:
    """a pool that adds up what its workers spend"""
    def __init__(s, pool): s.pool = pool
    def map(s, f, jobs, chunksize=4): q = s.pool.map(timed, jobs, chunksize=chunksize); spent["cap"] = spent.get("cap", 0) + sum(b for _, b in q); spent.setdefault("ms", []).extend(1e3 * b for _, b in q); return [a for a, _ in q]
def book(name, f):
    def g(*a, **k): t = time.process_time(); r = f(*a, **k); spent[name] = spent.get(name, 0) + time.process_time() - t; return r
    return g

def main(pool):
    ch = ratio_channel(RatioNet(n=16, r=32, scale=.5, n_z=14, scale_z=1.), NV, 1 / RE, threads=4); U = ch.phi.T @ (ch.w * 16 * (1 - ch.y**8)); u = (ch.phi @ U)[:ch.nh]; L = ch.linear(U); s = B.ages(.01, 1.15, 1.5); drift = lambda t: t * u
    closed = open(out / "guard.closed", "a"); guard = RowGuard("fast-sum ten", log=lambda *a: print(*a, file=closed, flush=True))
    with guard.solve("plane", Re_tau=RE) as S_:
        S_.result(Re_tau=RE, Re_b=float(ch.w @ (ch.phi @ U) / 2 * RE)); print("row guard: passed", flush=True)
    guard.close(); R = np.zeros((2, ch.nw, ch.n, ch.n), complex)
    for b in (0, 1):
        for w in range(1, ch.nw):
            k2 = ch.kx[w]**2 + ch.kz[w]**2; Q = sl.expm(-3 * ch.visc[b, w]) * k2 / (4 + 2 * ch.kx[w]**2 + ch.kz[w]**2 / 2)**2.5; R[b, w] = sl.solve_continuous_lyapunov(L[b, w] - 4 * (1 + k2)**(1 / 3) * np.eye(ch.n), -Q)
    R = (R + B.herm(R)) / 2; R *= EN / ch.total(R); ch.fade(0 * R); ch.fade = book("fading", ch.fade); sums = ch.partners; memory = B.Form1c(cap=True, border=1e-6, pool=Timed(pool))
    from concurrent.futures import ThreadPoolExecutor
    def evaluate(X):
        spent.clear(); t = clock(); info = {}; G = memory(ch, U, X, s, info); spent["memory, all but the cap's maps"] = time.process_time() - t[0]; t1 = time.process_time()
        with ThreadPoolExecutor(4) as ex: FS = list(ex.map(lambda q: sums(q[0] @ X, q[0], drift(q[1])), zip(G, s)))
        spent["sum"] = time.process_time() - t1; ev = dict(G=G, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS]), w=B.weights(s), ages=s, info=info); return ev, sum(v for k, v in spent.items() if k in ("cap", "sum", "memory, all but the cap's maps")), time.perf_counter() - t[1]
    f = out / f"state_{NV}.pkl"
    if f.exists(): X, Q, n = pickle.load(open(f, "rb")); print("resumed after evaluation", n, flush=True)
    else:
        ev, _, _ = evaluate(R); Q = -(L @ R + B.herm(L @ R) + B.exchange(ev, R)); Q[:, 0] = 0; k = np.hypot(ch.kx, ch.kz); X = R * (1 + .1 * np.sin(1.5 * np.log(.3 + k) + 1))[None, :, None, None]; n = 0
        print(f"{ch.nw} waves, {ch.n} unknowns a block, {2 * ch.nh} heights, {len(s)} ages", flush=True)
    nrm = lambda A: (ch.mult * np.sqrt((abs(A)**2).sum((0, -1, -2)))).sum(); far = lambda X: 100 * nrm(X - R) / nrm(R)
    while n < 10:
        d = far(X); ev, cpu, wall = evaluate(X); i, ms = ev["info"], np.array(spent["ms"]); t = clock(); new, inner = renew_together(ch, ev, U, X, Q, drift); t = [b - a for a, b in zip(t, clock())]; n += 1; X = new
        print(f"evaluation {n}: off by {d:.3f}% | core s: all {cpu:.0f} = sum {spent['sum']:.0f}, fading {spent['fading']:.0f}, rest of the memory {spent[chr(109) + 'emory, all but the cap' + chr(39) + 's maps'] - spent['fading']:.0f}, cap's maps {spent['cap']:.0f} ({len(ms)} maps, mean {ms.mean():.1f} ms, worst {ms.max():.0f}; uncertified {i['uncertified']}, most cut {max(i['cuts'])}) ; wall {wall:.0f} s | renewal: {inner} inner sums, core s {t[0]:.0f}, wall {t[1]:.0f}; step's lowest eigenvalue of R over the largest {np.linalg.eigvalsh(X).min() / np.linalg.eigvalsh(X).max():.0e}", flush=True)
        pickle.dump((X, Q, n), open(out / "new", "wb")); os.replace(out / "new", f)
    print(f"end: off by {far(X):.3f}%", flush=True)
if __name__ == "__main__":
    with Pool(4) as pool: main(pool)
