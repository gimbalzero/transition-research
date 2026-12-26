"""The drop-in inside Emmeline's channel program, on made-up averages (linear response to made-up stirring on a made-up mean). Nothing is solved or stepped.
usage: in_bench.py <checkout with v2_bench.py>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np
import scipy.linalg as sl
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from turbmom import v2_bench as B
from turbmom.pair_sum_bench import RatioNet, ratio_channel
RE, NV = 150., int(sys.argv[2]) if len(sys.argv) > 2 else 16; AGES, LW = np.array([.005, .03, .1, .3]), np.array([.02, .05, .12, .2])
def made_up(net):
    ch = ratio_channel(net, NV, 1 / RE, threads=1); Um = ch.phi.T @ (ch.w * 16 * (1 - ch.y**8)); L = ch.linear(Um); R = np.zeros((2, ch.nw, ch.n, ch.n), complex); Gs = np.zeros((len(AGES),) + R.shape, complex)
    for s in (0, 1):
        for w in range(1, ch.nw):
            k2 = ch.kx[w]**2 + ch.kz[w]**2; A = L[s, w] - 4 * (1 + k2)**(1 / 3) * np.eye(ch.n); Q = sl.expm(-3 * ch.visc[s, w]) * k2 / (4 + ch.kx[w]**2 * 2 + ch.kz[w]**2 / 2)**2.5; R[s, w] = sl.solve_continuous_lyapunov(A, -Q)
            for j, t in enumerate(AGES): Gs[j, s, w] = sl.expm(t * A)
    return ch, R, Gs, (ch.phi @ Um)[:ch.nh]
def net_exchange(ch, R, Gs, U):
    N = 0; t0 = time.perf_counter()
    for G, lw, t in zip(Gs, LW, AGES):
        F, S = ch.partners(G @ R, G, None if U is None else t * U); Y = (F + S @ R) @ B.herm(G); N = N + lw * (Y + B.herm(Y))
    f = ch.f; prof = lambda i, j: np.einsum("swya,swab,swyb->wy", f[:, :, i], N, f[:, :, j].conj(), optimize=True).real
    tr = np.einsum("swaa->w", N).real; return np.stack([prof(0, 0), prof(1, 1), prof(2, 2), prof(0, 1)], -1), (ch.mult @ tr) / (ch.mult @ abs(tr)), time.perf_counter() - t0
if __name__ == "__main__":
    T0 = time.time(); out = {}; CASES = [(14, 28, False), (14, 28, True), (14, 36, True), (16, 36, True), (27, 54, True)]
    for n, r, sh in CASES:
        ch, R, Gs, U = made_up(RatioNet(n=n, r=r, single=n < 20)); P, left, t = net_exchange(ch, R, Gs, U if sh else None); nh = ch.nh; out[n, r, sh] = P.reshape(n, n, nh, 4)
        print(f"waves {n} points {r} phases {'taken out' if sh else 'left in'}: {NV} modes, {nh} half heights, {t / len(AGES):.2f} s per age all told; energy left over / moved {100 * left:.3f}%", flush=True)
    ref = out[27, 54, True][::2, ::2]; k = np.hypot(ch.net.kx[::2][:, None], ch.net.kx[::2]); band = np.where((k > 0) & (k < 25), np.clip(3 * np.log(np.maximum(k, .3) / .3) / np.log(25 / .3), 0, 2.99).astype(int), -1).T
    size = lambda v: np.array([[np.sqrt((v[band == b][:, h]**2).mean()) for b in range(3)] for h in np.array_split(np.arange(nh), 3)])
    for key in [q for q in out if q[0] == 14]: print(key, "against the last, %: rows thirds of heights from the wall, columns small to large waves", np.round(100 * size((out[key][::2, ::2] if key[0] == 27 else out[key]) - ref) / size(ref), 2).tolist())
    print("wall %.0f s" % (time.time() - T0))
