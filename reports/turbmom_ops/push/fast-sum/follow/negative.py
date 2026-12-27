"""Net A's kept states, read only: averages below zero, block by block.  How large, against round-off and against what the solve left over (no solve; one evaluation a state).
usage: negative.py <copy of the states' folder> <stem> <number> [...]"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pickle, sys
from pathlib import Path
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom import v2_bench as B, v2_bench_cap as K, v2_bench_run as Go
from turbmom.pair_sum_bench import cap_one
from turbmom.v2_follow import Follow
K.one = cap_one; h = B.herm; Kx, Kz, box, Nv = Go.SIZES["A"]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / 150., threads=1); s = B.ages(*Go.AGES["plan"]); Q1 = Go.start_stirring(ch); Q1 = Q1 / ch.total(Q1)
for k in map(int, sys.argv[3:]):
    a = pickle.load(open(Path(sys.argv[1]) / f"{sys.argv[2]}_{k:03d}.one", "rb")); U, R, q = a["U"], a["R"], a["q"]; e, v = np.linalg.eigh(R[:, 1:]); top = e[..., -1]; low = e[..., 0]; big = top.max(); neg = low < 0; E = ch.mult[1:] * np.einsum("swaa->sw", R[:, 1:]).real; tot = E.sum(); sumneg = (np.minimum(e, 0).sum(-1) * ch.mult[1:]).sum()
    F = Follow(ch, B.Form1c(cap=True, border=1e-6), s, B.weights(s), Q1); ev, L, res, _ = F.look(U, R, q); Yx = B.exchange(ev, R)
    print(f"\nstate {k + 1}: energy {tot / 2:.4f}; blocks with an average below zero {neg.sum()} of {neg.size}, below -1e-14 of their own largest {(low < -1e-14 * top).sum()}, below -1e-6 {(low < -1e-6 * top).sum()}; all negative parts together over the whole energy {sumneg / tot:.1e}")
    print("   (kx, kz) half | lowest over own largest, over the largest of all | block's share of the energy | motions below zero | average = what stirring holds there + what the exchange holds - what the solve left over, each over the size of the average")
    held = []
    order = np.argsort((low / top).ravel())
    for o in order:
        b, w = np.unravel_index(o, low.shape)
        if low[b, w] >= 0: continue
        x = v[b, w][:, 0]; form = lambda X: (x.conj() @ X @ x).real; left = lyap(L[b, w + 1], -res[b, w + 1])
        fs = lyap(L[b, w + 1], -q * Q1[b, w + 1]); fy = lyap(L[b, w + 1], -Yx[b, w + 1])
        held.append(form(fs + fy) > 0)
        if len(held) > 12: continue
        print(f"   ({ch.kx[w + 1]:4.1f},{ch.kz[w + 1]:5.1f}) {b} | {low[b, w] / top[b, w]:+.1e} {low[b, w] / big:+.1e} | {E[b, w] / tot:.1e} | {(e[b, w] < 0).sum():2d} | -1 = {form(fs) / abs(low[b, w]):+.2e} {form(fy) / abs(low[b, w]):+.2e} - {form(left) / abs(low[b, w]):.2e}")
    print(f"   in {sum(held)} of these {len(held)} blocks stirring and exchange alone would hold a positive average in that motion")
