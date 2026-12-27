"""Does a renewal settle with the cap in, when the stirring only gives energy? Made-up fixed mean flow; no friction, profile or bulk number is printed.
usage: stirred.py <checkout> <energy of the made-up start> <together | held | fading> <cap | nocap> [border] [evaluations] [tol=] [dt=] [polish] [rel] [first=] [mix] [from=] [start=] [stop=]
from=n: mixing only after n rounds; start=e: the start scaled to energy e under the stirring that belongs to <energy>; stop=x: end below x %
first=n: n polished rounds before the method named; mix: Anderson mixing of the last 8 rounds
polish: after the fast step one sum with the memory still held, then each wave solved exactly with F and S held"""
from in_bench import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../tools"))
from b1d_row_guard import RowGuard
from turbmom import v2_bench_cap as K
from turbmom.pair_sum_bench import Memory1c, cap_one, renew_fading_held, renew_together
from turbmom import pair_sum_bench as P
opt = lambda k, d: next((float(a[len(k) + 1:]) for a in sys.argv if a.startswith(k + '=')), d)
import in_bench; in_bench.NV, in_bench.RE = 8, 60.; K.one = cap_one; t0 = time.time()
en, how, capped, border, N = float(sys.argv[2]), sys.argv[3], sys.argv[4] == "cap", float(sys.argv[5]) if len(sys.argv) > 5 else 1e-6, int(sys.argv[6]) if len(sys.argv) > 6 else 12
ch, R, _, U = made_up(RatioNet(kmax=15., n=9, r=20, single=False)); Um = ch.phi.T @ (ch.w * 16 * (1 - ch.y**8)); R = (R + B.herm(R)) / 2; R *= en / ch.total(R); s = B.ages(.01, 1.45, 1.2); drift = lambda t: t * U; L = ch.linear(Um)
guard = RowGuard("fast-sum stirred", log=lambda *a: None)
def evaluate(X, m):
    info = {}; G = m(ch, Um, X, s, info); FS = [ch.partners(g @ X, g, drift(t)) for g, t in zip(G, s)]; return dict(G=G, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS]), w=B.weights(s), ages=s, info=info)
with guard.solve("plane", Re_tau=60) as S_:
    S_.result(Re_tau=60, Re_b=float(ch.w @ (ch.phi @ Um) / 2 * 60)); ev = evaluate(R, B.Form1c(cap=False)); Q = -(L @ R + B.herm(L @ R) + B.exchange(ev, R)); Q[:, 0] = 0; e, V = np.linalg.eigh(Q); take = ch.mult @ np.minimum(e, 0).sum((0, -1)) / (ch.mult @ np.maximum(e, 0).sum((0, -1))); Q = (V * np.maximum(e, 0)[..., None, :]) @ B.herm(V)
    m = Memory1c(cap=capped, border=border); steps = []; X = R * opt('start', en) / en; xs, ds = [], []; left, change, inner, cuts = [], [], [], []; rate = lambda A: (ch.mult * abs(np.linalg.eigvalsh(A)).sum((0, -1))).sum()
    while len(left) < N and (not left or left[-1] > opt('stop', 0)) and time.time() - t0 < opt('wall', 100):
        ev = evaluate(X, m); z = L @ X; left.append(100 * rate(z + B.herm(z) + B.exchange(ev, X) + Q) / rate(Q)); cuts.append(ev["info"].get("maps", 0))
        way = "together" if len(left) <= opt("first", 0) else how; polish = "polish" in sys.argv or len(left) <= opt("first", 0)
        if way == "together":
            Y, n = renew_together(ch, ev, Um, X, Q, drift, threads=1, tol=opt('tol', .1), dt=opt('dt', 1e12), most=int(opt('most', 20)), relative='rel' in sys.argv, border=1e-9)
            if polish: FS = [ch.partners(g @ Y, g, drift(t)) for g, t in zip(ev['G'], s)]; Y = P.inside(Y, B.solve_waves(L, dict(ev, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS])), Y, opt('dt', 1e12), Q, threads=1)[0] - Y); n += 1
            inner.append(n)
        elif way == 'fading': Y, n = renew_fading_held(ch, m, ev, Um, X, Q, drift, threads=1, tol=opt('tol', .1), tell=steps); inner.append(n)
        else: Y = B.solve_waves(L, ev, X, 1e12, Q, threads=1)[0]
        if "mix" in sys.argv and len(left) > opt("from", 0):
            xs.append(Y); e, V = np.linalg.eigh(X); W = V / np.sqrt(np.maximum(e, 1e-4 * np.maximum(e[..., -1:], 1e-300)))[..., None, :]; ds.append(Y - X); xs, ds = xs[-8:], ds[-8:]; view = [((B.herm(W) @ d @ W) * np.sqrt(ch.mult * np.sqrt((abs(X)**2).sum((0, -1, -2))))[None, :, None, None])[:, 1:].ravel() for d in ds]
            if len(xs) > 1:
                M = np.array([[np.vdot(a, b).real for b in view] for a in view]); c = np.linalg.solve(M + 1e-10 * np.trace(M) * np.eye(len(M)), np.ones(len(M))); c /= c.sum(); Y = P.inside(X, sum(a * b for a, b in zip(c, xs)) - X)
        change.append(100 * (ch.mult * np.sqrt((abs(Y - X)**2).sum((0, -1, -2)))).sum() / (ch.mult * np.sqrt((abs(X)**2).sum((0, -1, -2)))).sum()); X = Y
np.save("/tmp/end_%s.npy" % "_".join(sys.argv[2:]).replace("/", ""), np.array([X, Q])); guard.close(); f = lambda v: [float("%.2g" % a) for a in v]
print(f"start energy {en}, {how}, {'cap' if capped else 'no cap'}, border {border:g} {sys.argv[7:]}: the computed stirring took {-100 * take:.1f}% of what it gave (dropped)\n   left of the balance, %: {f(left)}\n   change of R, %: {f(change)} | maps {cuts} | inner {inner} | (inner steps, share of the step taken) {steps} | wall {time.time() - t0:.0f} s")
