"""N4: how fast do two renewals come back to a state that is steady by construction? Made-up averages and mean flow; the stirring is computed so that they are steady. No flow is solved.
usage: between_walls.py <checkout with v2_bench.py> <energy> <memory held | F and S held>"""
from in_bench import *
from turbmom.pair_sum_bench import renew_together
en, how = float(sys.argv[2]), sys.argv[3]; NVV, RE = 8, 60.; t0 = time.time()
import in_bench; in_bench.NV, in_bench.RE = NVV, RE
ch, R, _, U = made_up(RatioNet(kmax=15., n=9, r=20, single=False)); Um = ch.phi.T @ (ch.w * 16 * (1 - ch.y**8)); R = (R + B.herm(R)) / 2; R *= en / ch.total(R); s = B.ages(.01, 1.45, 1.2)
drift = lambda t: t * U; memory = B.Form1c(cap=False)
def evaluate(X):
    G = memory(ch, Um, X, s, {}); FS = [ch.partners(g @ X, g, drift(t)) for g, t in zip(G, s)]; return dict(G=G, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS]), w=B.weights(s), ages=s, info={})
L = ch.linear(Um); ev = evaluate(R); Q = -(L @ R + B.herm(L @ R) + B.exchange(ev, R)); Q[:, 0] = 0
g = np.einsum("j,j...->...", ev["w"], ev["F"] @ B.herm(ev["G"])); tr = lambda A: np.einsum("swaa->w", A).real; nrm = lambda A: (ch.mult * np.sqrt((abs(A)**2).sum((0, -1, -2)))).sum(); far = lambda X: 100 * nrm(X - R) / nrm(R)
if "memory" in how: print(f"{len(s)} ages to {s[-1]:.2f}, {ch.nw} waves, {ch.n} unknowns a block, energy {en}: gain over net exchange, by waves, median {np.median(abs(2 * tr(g)[1:] / tr(B.exchange(ev, R))[1:])):.1f}, largest {np.max(abs(2 * tr(g)[1:] / tr(B.exchange(ev, R))[1:])):.0f}")
rng = np.random.default_rng(0); k = np.hypot(ch.kx, ch.kz); f = 1 + .1 * np.sin(1.5 * np.log(.3 + k) + 1); X = R * f[None, :, None, None]; miss, inner = [far(X)], []
while len(miss) < (6 if "memory" in how else 14) and time.time() - t0 < 85:
    ev = evaluate(X)
    if "memory" in how: X, n = renew_together(ch, ev, Um, X, Q, drift, threads=1); inner.append(n)
    else: X = B.solve_waves(L, ev, X, 1e12, Q, threads=1)[0]
    miss.append(far(X))
print(f"energy {en}, {how}: distance from the steady state after each evaluation, %:", np.round(miss, 3), "inner sums", inner, "wall %.0f s" % (time.time() - t0))
