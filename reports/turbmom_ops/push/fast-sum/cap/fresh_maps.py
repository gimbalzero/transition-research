"""K1 to K5 and the control: the new cap solver on maps it wasn't built on, against the bench's. Made-up averages; no flow is solved.
The first draw (seed 77) found 2 to 9 percent of the maps uncertified; the solver was mended on it, so the run of record uses other seeds, which also draw the mean flow.
usage: fresh_maps.py <checkout with v2_bench.py> <flow | random> <border> <seed>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time, warnings; warnings.simplefilter("ignore")
import numpy as np, scipy.linalg as sl
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from turbmom import v2_bench as B, v2_bench_cap as K
from turbmom.pair_sum_bench import RatioNet, ratio_channel
from turbmom.cap_newton import cap
kind, border = sys.argv[2], float(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4])); h = lambda a: a.conj().T; jobs = []; T0 = time.time()

def judge(r, S, M):
    """by duality, from M alone: f(M) = tr S M + tr R M^-1 is at least the least over 0 < M of tr (S + Z) M + tr R M^-1 - tr Z = 2 tr (R^1/2 (S + Z) R^1/2)^1/2 - tr Z for every Z >= 0.
    Z = positive part of M^-1 R M^-1 - S. Returns how far M is from allowed (0 < M <= 1), and the gap over f"""
    m, U = np.linalg.eigh((M + h(M)) / 2); Mi = (U / m) @ h(U); f = np.trace(S @ M).real + (r * np.diag(Mi).real).sum(); Z = Mi @ (r[:, None] * Mi) - S; e, W = np.linalg.eigh((Z + h(Z)) / 2); Z = (W * np.maximum(e, 0)) @ h(W); q = np.sqrt(r)
    low = 2 * np.sqrt(np.maximum(np.linalg.eigvalsh(q[:, None] * (S + Z) * q), 0)).sum() - np.trace(Z).real; return max(m[-1] - 1, -m[0]), (f - low) / f

def states():
    if kind == "random":
        for _ in range(60):
            n = int(rng.integers(18, 34)); z = lambda m: (rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m))) / np.sqrt(2 * m); r = np.sort(np.exp(-rng.uniform(.2, .6) * np.arange(n)))[::-1]; r = np.maximum(r, border * 1.01); A = np.sqrt(r)[:, None] * z(2 * n) * np.exp(rng.normal(size=n) * .5)[:, None]; yield [(r / r[0], A @ h(A) * rng.uniform(.5, 2) / r[0])]
        return
    p, Re, cd, top = int(rng.integers(2, 9)) * 2, 180, rng.uniform(1.5, 9), rng.uniform(10, 25); ch = ratio_channel(RatioNet(n=16, r=32, scale=.5, n_z=14, scale_z=1.), 38, 1 / Re, threads=1); U = ch.phi.T @ (ch.w * top * (1 - ch.y**p)); L = ch.linear(U)
    for w in rng.permutation(np.arange(1, ch.nw))[:16]:
        s = int(rng.integers(2)); k2 = ch.kx[w]**2 + ch.kz[w]**2; d = cd * (1 + k2)**(1 / 3); I = np.eye(ch.n); Q = sl.expm(-ch.visc[s, w] * rng.uniform(.5, 6)); Q = (Q + h(Q)) / 2; R = sl.solve_continuous_lyapunov(L[s, w] - d * I, -Q); R = (R + h(R)) / 2; e, v = np.linalg.eigh(R); q = e > border * e[-1]; v, r = v[:, q], e[q] / e[-1]
        G, t, out = np.eye(len(r)) + 0j, 0, []
        for dt in np.geomspace(.02, .3, 8) / d:
            G = sl.expm(dt * h(v) @ (L[s, w] - d * d * (t + dt / 2) * I) @ v) @ G; t += dt; S = G @ (r[:, None] * h(G)); S = (S + h(S)) / 2; x = np.sqrt(r)
            if np.linalg.eigvalsh(S / x[:, None] / x)[-1] > 1 + 1e-9: out.append((r, S)); G = cap(r, S, 1e-3 * border)[0] @ G
        yield out
res = []
for r, S in (j for q in states() for j in q):
    t = time.perf_counter(); M, ok, V, it = cap(r, S, 1e-3 * border); a = time.perf_counter() - t; out_, gap = judge(r, S, M); good = out_ < 1e-10 and gap < 1e-2 * border; c = cap(r, S, 1e-3 * border, most=2); old = None
    if time.time() - T0 < 70: t = time.perf_counter(); M0, ok0, _ = K.one((r, S, border)); b = time.perf_counter() - t; old = b, a, ok0, abs(np.trace(M @ S @ M - M0 @ S @ M0).real) / np.trace(M0 @ S @ M0).real, np.linalg.norm((M - M0) * r) / np.linalg.norm(M0 * r)
    res.append((a, ok, good, it, c[1], len(r), int((np.linalg.eigvalsh(M) < 1 - 1e-4).sum()), old, gap))
a = np.array([q[0] for q in res]) * 1e3; o = [q[7] for q in res if q[7]]; g = [q for q in o if q[2]]
print(f"{kind}, seed {sys.argv[4]}, border {border:g}: {len(res)} maps, {min(q[5] for q in res)}-{max(q[5] for q in res)} motions, cut {min(q[6] for q in res)}-{max(q[6] for q in res)} | solver says certified {sum(q[1] for q in res)}, proved by duality to 1e-2 of the border {sum(q[2] for q in res)} (largest gap {max(q[8] for q in res):.1e} of the value) | control, two steps: certified {sum(q[4] for q in res)}\n   ms: median {np.median(a):.1f}, mean {a.mean():.1f}, worst {a.max():.0f}; {len(g)} of {len(o)} maps that the old one certified too: old {1e3 * np.mean([q[0] for q in g]):.0f}, new {1e3 * np.mean([q[1] for q in g]):.1f} = {np.mean([q[0] for q in g]) / np.mean([q[1] for q in g]):.1f} times; there survivors' energy differs by at most {max(q[3] for q in g):.1e}, M R by {max(q[4] for q in g):.1e}")
