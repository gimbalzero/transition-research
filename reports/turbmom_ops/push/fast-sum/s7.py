"""S7 and C3: the full vector sum (27 fields forward, 54 back) on made-up solenoidal averages, y periodic. No flow is solved.
flux_ma = u_m u_a.  gain[ma, nb] = C_mn C_ab + C_mb C_an;  loss[ma, c] = 2 sum_l (C_ml g_a,lc + C_al g_m,lc),  g_a,lc = -(i/2)(q_l G_ac + q_c G_al).
Y_k = K_m K_n P gain P G_k^H - i K_m P loss C_k^H, everything at one age; net = Y + Y^H."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../src"))
from turbmom.pair_sum import Axis, PairSum
from s3 import TAUS, LW, thirds
KMAX, H, LY = 50., 32, 2.
KY = 2 * np.pi / LY * np.fft.fftfreq(H, 1 / H); KY[H // 2] = 0; LIVE = np.arange(H) != H // 2
SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]; ID = np.array([[0, 3, 4], [3, 1, 5], [4, 5, 2]])
S0 = np.array([[2., -.6, 0], [-.6, .6, 0], [0, 0, 1.]]); LIFT = np.zeros((3, 3)); LIFT[0, 1] = 1

def spectral(kx, kz, t):
    """C and G as [point, ky, 3, 3], and K"""
    K = np.stack(np.broadcast_arrays(kx[:, None], KY, kz[:, None]), -1); K2 = (K**2).sum(-1); P = np.eye(3) - K[..., :, None] * K[..., None, :] / np.maximum(K2, 1e-12)[..., None, None]
    f = np.exp(-t * ((1 + K2)**(1 / 3) + .045 * K2)) * LIVE * (K2 > 1e-12); E = K2 / (1 + K2 + .5 * K[..., 0]**2)**(17 / 6) * np.exp(-np.sqrt(K2) * 8 / KMAX) * f
    M = P @ (np.eye(3) - 1.5 * t / (1 + t) * LIFT) @ P
    return M @ (P @ S0 @ P) * E[..., None, None], M * (f * np.exp(-((kx[:, None]**2 + kz[:, None]**2) / (.75 * KMAX)**2)**4))[..., None, None], K, P

def fields(kx, kz, t):
    """on separations d: C [point, 9, d], g [point, 18, d]"""
    C, G, K, _ = spectral(kx, kz, t); g = np.stack([-.5j * (K[..., l, None] * G[..., :, c] + K[..., c, None] * G[..., :, l]) for l, c in SYM], -1)
    to_d = lambda a: np.fft.ifft(a.reshape(len(kx), H, -1), axis=1).transpose(0, 2, 1) * H; return to_d(C), to_d(g)

def products(C, g):
    """C [9 arrays], g [18 arrays] -> gain 36, loss 18; works on lists of arrays"""
    c, h = (lambda i, j: C[3 * i + j]), (lambda a, l, m: g[6 * a + ID[l, m]])
    gain = [c(m, n) * c(a, b) + c(m, b) * c(a, n) for m, a in SYM for n, b in SYM]
    loss = [2 * sum(c(m, l) * h(a, l, e) + c(a, l) * h(m, l, e) for l in range(3)) for m, a in SYM for e in range(3)]
    return gain, loss

SIDE = np.array([1, 1, -1]); S9 = [SIDE[i] * SIDE[j] for i in range(3) for j in range(3)]; S18 = [SIDE[a] * SIDE[l] * SIDE[c] for a in range(3) for l, c in SYM]
S36 = [SIDE[m] * SIDE[a] * SIDE[n] * SIDE[b] for m, a in SYM for n, b in SYM]; SL = [SIDE[m] * SIDE[a] * SIDE[e] for m, a in SYM for e in range(3)]

def net(kx, kz, t, gain, loss):
    """gain [point, 36, d], loss [point, 18, d] -> uu, vv, ww, uv of Y + Y^H summed over ky, and the same of the gain alone"""
    C, G, K, P = spectral(kx, kz, t); to_k = lambda a: np.fft.fft(a, axis=-1) / H; A, B = to_k(gain).reshape(-1, 6, 6, H), to_k(loss).reshape(-1, 6, 3, H); idx = ID
    F = np.einsum("pym,pyn,pmanby->pyab", K, K, A[:, idx][:, :, :, idx]); L = -1j * np.einsum("pym,pmacy->pyac", K, B[:, idx]); h = lambda a: np.conj(np.swapaxes(a, -1, -2)); out = []
    for Y in ((P @ F @ P) @ h(G), P @ L @ h(C)):
        Y = (Y + h(Y)).sum(1).real; out.append(np.stack([Y[:, 0, 0], Y[:, 1, 1], Y[:, 2, 2], Y[:, 0, 1]], -1))
    return out[0] + out[1], out[0]

def brute(job):
    ks, t, nr, na = job; x, w = np.polynomial.legendre.leggauss(nr); T = np.arcsinh(1.5 * KMAX / .3); s = (x + 1) / 2 * T; rho = .3 * np.sinh(s); wr = w / 2 * T * .3 * np.cosh(s) * rho
    ph = (np.arange(na) + .5) * 2 * np.pi / na; cx, cz = (rho[:, None] * np.cos(ph)).ravel(), (rho[:, None] * np.sin(ph)).ravel(); wt = np.repeat(wr * 2 * np.pi / na, na); C0, g0 = fields(cx, cz, t); A, B = [], []
    for kx, kz in ks:
        qx, qz = kx - cx, kz - cz; p4, q4 = (cx**2 + cz**2)**2, (qx**2 + qz**2)**2; c = (wt * q4 / (p4 + q4 + 1e-300)); u = np.hypot(qx, qz) < 1.5 * KMAX; C1, g1 = fields(qx[u], qz[u], t); c = c[u]; gain, loss = 0, 0
        for p, g in ((C0[u], g1), (C1, g0[u])):
            a, b = products(p.transpose(1, 0, 2), g.transpose(1, 0, 2)); gain = gain + np.array([c @ v for v in a]) / 2 * 1; loss = loss + np.array([c @ v for v in b])
        # gain is symmetric in p <-> q after both pairings only; do the second centre explicitly
        a, _ = products_mixed(C0[u].transpose(1, 0, 2), C1.transpose(1, 0, 2)); gain = np.array([c @ v for v in a]); A.append(gain); B.append(loss)
    return net(ks[:, 0], ks[:, 1], t, np.array(A), np.array(B))

def products_mixed(P, Q):
    p, q = (lambda i, j: P[3 * i + j]), (lambda i, j: Q[3 * i + j])
    return [p(m, n) * q(a, b) + p(m, b) * q(a, n) + q(m, n) * p(a, b) + q(m, b) * p(a, n) for m, a in SYM for n, b in SYM], None

def fast(ps, t, energy=False):
    n = ps.ax.n; KX, KZ = np.meshgrid(ps.ax.k, ps.az.k, indexing="ij"); C, g = fields(KX.ravel(), KZ.ravel(), t); lay = lambda a: a.reshape(n, n, H).transpose(0, 2, 1)
    c = [ps.forward(lay(C[:, i]), "C", S9[i]) for i in range(9)]; h = [ps.forward(lay(g[:, i]), "G", S18[i]) for i in range(18)]; A, B = products(c, h)
    back = lambda L, kd, S: np.stack([ps.backward(v, kd, s) for v, s in zip(L, S)], 1).transpose(0, 3, 1, 2).reshape(n * n, len(L), H)
    return net(KX.ravel(), KZ.ravel(), t, back(A, "C", S36), back(B, "G", SL))

if __name__ == "__main__":
    n, rs, pp = int(sys.argv[1]), [int(r) for r in sys.argv[2].split(",")], tuple(int(p) for p in sys.argv[3].split(",")); T0 = time.time(); axes = [Axis(n, KMAX, r, partner_powers=pp) for r in rs]; k = axes[0].k
    I, J = np.meshgrid(range(n), range(n), indexing="ij"); m = np.hypot(k[I], k[J]); ok = (m > 0) & (m < KMAX / 2); at = np.c_[I[ok], J[ok]][np.random.default_rng(5).permutation(ok.sum())]; b = thirds(m[at[:, 0], at[:, 1]], .3, KMAX / 2); at = np.concatenate([at[b == q][:5] for q in range(3)]); ks = k[at]
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as pool: res = pool.map(brute, [(ks, t, a, b) for a, b in ((44, 52), (34, 40)) for t in TAUS], chunksize=1)
    S = lambda L: sum(lw * v for lw, v in zip(LW, L)); ref, gr, half = S([r[0] for r in res[:6]]), S([r[1] for r in res[:6]]), S([r[0] for r in res[6:]]); size = lambda v: np.sqrt((v.reshape(3, 5, 4)**2).mean((1, 2)))
    print(f"n {n}, partner powers {pp}: gain over net by thirds", np.round(size(gr) / size(ref), 1), "reference against itself %", np.round(100 * size(half - ref) / size(ref), 3))
    wk = np.array([axes[0].basis(np.concatenate([a]), "G", "e") for a in ()]) if False else None
    from numpy.polynomial.legendre import leggauss
    x, w = leggauss(40); ed = k; kq = ((ed[:-1, None] + ed[1:, None]) / 2 + (ed[1:, None] - ed[:-1, None]) / 2 * x).ravel(); wq = ((ed[1:, None] - ed[:-1, None]) / 2 * w).ravel(); wk = wq @ axes[0].basis(kq, "C", "e")
    for ax in axes:
        for d in (np.float64, np.float32):
            f = [fast(PairSum(ax, dtype=d), t) for t in TAUS]; F, Ga = S([a for a, _ in f]), S([a for _, a in f]); q = F.reshape(n, n, 4)[at[:, 0], at[:, 1]]; tr = lambda v: v[:, :3].sum(1).reshape(n, n)
            print(f"r {ax.r} {d.__name__}: miss by thirds %", np.round(100 * size(q - ref) / size(ref), 3), "| energy left over / moved %.3f%%" % (100 * abs(wk @ tr(F) @ wk) / (wk @ abs(tr(F)) @ wk)), flush=True)
    print("wall %.0f s" % (time.time() - T0))
