"""S9: pressure fading. (a) my form against the bench's on an even net; (b) on ratio-spaced waves, against a finer net. Made-up averages. usage: fading.py <checkout with v2_bench.py>"""
from in_bench import *
from turbmom import pair_sum_bench as P

def even():
    g = np.random.default_rng(0); net = B.Even(3, 4, 4., 2.5); ch = B.Channel(net, 10, 1 / 50, threads=1); mine = B.Channel.__new__(B.Channel)
    class Keep(B.Channel):
        def _pressure(self, Nv): super()._pressure(Nv); P.fading_setup(self, Nv)
    ch = Keep(net, 10, 1 / 50, threads=1); a = g.normal(size=(2, ch.nw, ch.n, ch.n)) + 1j * g.normal(size=(2, ch.nw, ch.n, ch.n)); J = a @ B.herm(a)
    for s in (0, 1):                                                                        # both symmetries on the lines kx = 0, kz = 0
        d = ch.flip[s]
        for w in range(ch.nw):
            if ch.kz[w] == 0: J[s, w] = (J[s, w] + d[:, None] * J[s, w] * d) / 2
            if ch.kx[w] == 0: J[s, w] = (J[s, w] + np.conj(d[:, None] * J[s, w] * d)) / 2
    J[:, 0] = 0
    # the kernel for every q that pairs can reach, on the bench's own points
    qx, qz = net.kx[1] * np.arange(2 * net.nx - 1), net.kz[1] * np.arange(2 * net.nz - 1); big = B.Even(len(qx) - 1, len(qz) - 1, 4., 2.5)._maps(*net.points); KZ, KX = np.meshgrid(qz, qx, indexing="ij"); G, rest = P.fading_kernels(ch, KX, KZ); S = (1, 1, -1); lay = lambda v: v.reshape(len(qz), len(qx), -1) + 0j
    ker = B.to_points(big, 1, lay(G)), {q: B.to_points(big, S[q[0]] * S[q[1]] * S[q[2]] * S[q[3]], lay(v)) for q, v in rest.items()}
    # q = 0 on a discrete net: 1/q^2 is left out there by the bench, so the part 1/(q^2 + c) of the constant mode must be left out too
    G0 = np.zeros_like(G); G0[0, 0] = .5 / ch.fade_c; ker = ker[0] - B.to_points(big, 1, lay(G0)), ker[1]
    h = P.fade_on(ch, J, ker, lambda f, s: B.to_points(net.fading, s, f.reshape(net.nz, net.nx, -1)), lambda x, s: B.to_nodes(net.fading, s, x).reshape(ch.nw, -1)); ref = ch.fade(J)
    print("(a) even net: my form against the bench's, relative %.1e" % (abs(h - ref).max() / abs(ref).max()))

def ratio():
    out = {}
    for n, r in ((14, 28), (14, 36), (27, 54)):
        ch, R, Gs, U = made_up(RatioNet(n=n, r=r, single=n < 20)); J = sum(lw * (G @ R @ B.herm(G)) for lw, G in zip(LW, Gs)); ch.fade(0 * J); t = time.perf_counter(); h = ch.fade(J); t = time.perf_counter() - t; y = ch.y[:ch.nh]; v = np.zeros((4, 2, ch.nw, ch.n), complex)
        for s in (0, 1):                                                                    # made-up motions, the same fields on every net: projections of plain shapes
            for m, (c, y0) in enumerate(((0, .1), (0, .5), (1, .3), (2, .2))): v[m, s] = np.einsum("wyn,y->wn", ch.fw[s][:, c].conj(), (1 - y**2) * np.exp(-((1 + y - y0) / .15)**2))
        e = np.einsum("mswa,swab,mswb->mw", v.conj(), h, v).real; k = np.hypot(ch.kx, ch.kz); out[n, r] = (e / ((1 + k**2) * np.einsum("mswa->mw", abs(v)**2) + 1e-30)).reshape(4, n, n); print(f"(b) waves {n} points {r}: fading {t:.1f} s an age; lowest eigenvalue over highest {min(np.linalg.eigvalsh(h[s, w])[0] for s in (0, 1) for w in range(1, ch.nw)) / np.linalg.eigvalsh(h).max():.1e}", flush=True); K = ch.net.kx
    ref = out[27, 54][:, ::2, ::2]; k = np.hypot(K[::2][:, None], K[::2]); band = np.where((k > 0) & (k < 25), np.clip(3 * np.log(np.maximum(k, .3) / .3) / np.log(25 / .3), 0, 2.99).astype(int), -1)
    size = lambda v: np.array([[np.sqrt((v[m][band == b]**2).mean()) for b in range(3)] for m in range(4)])
    for q in ((14, 28), (14, 36)): print(q, "against (27, 54), %: rows made-up motions, columns small to large waves", np.round(100 * size(out[q] - ref) / size(ref), 2).tolist(), "| at the last wave, 50: %.1f%%" % (100 * abs(out[q][:, -1, 0] / ref[:, -1, 0] - 1).max()))
even(); ratio()
