"""The four sets of solver2.md (its logs were made with the first form of `settled`, which held B fixed; at commit aaa970c1 plus this file).  usage: solver2.py c7 <file to keep the state in> | neta <a kept state of net A, read only> | empty | kink | agree <sizes>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pickle, sys, time
from pathlib import Path
import numpy as np
from scipy.linalg import expm
ROOT = Path(__file__).resolve().parents[5]; sys.path[:0] = [str(ROOT / p) for p in ("src", "tools", "validation")]
from turbmom import cap_factor as F, cap_newton as N
h = lambda a: a.conj().T; what = sys.argv[1]
rand = lambda rng, *s: rng.normal(size=s) + 1j * rng.normal(size=s)


def blocks(ch, U, R, name):
    L, count, skipped, worst, ways, t = ch.linear(U), {}, 0, [0, 0, 0], {}, time.time(); bad = []
    for s in range(2):
        for w in range(1, R.shape[1]):
            e, v = np.linalg.eigh(R[s, w])
            if e[0] <= 0: skipped += 1; continue
            A = v * np.sqrt(e); T = A
            for d in (.05, .1, .2, .4):
                T, M, c = F.cap_block(A, expm(d * L[s, w]) @ T); k = "at least 1e-12" if c["weakest"] >= 1e-12 else "1e-12 to 1e-14" if c["weakest"] >= 1e-14 else "under 1e-14"; n = count.setdefault(k, [0, 0]); n[0] += 1; n[1] += c["ok"]; ways[c["way"]] = ways.get(c["way"], 0) + 1
                if c["ok"]: worst = [max(x, y) for x, y in zip(worst, (c["k"], c["slack"], c["gap"]))]
                elif c["weakest"] >= 1e-12: bad.append((round(ch.kx[w], 1), round(ch.kz[w], 1), s, d, "%.0e k %.0e slack %.0e gap %.0e" % (c["weakest"], c["k"], c["slack"], c["gap"])))
                if not c["ok"]: break                                       # an uncertified map isn't used further
    print(f"{name}: {2 * (R.shape[1] - 1)} blocks, {skipped} with an average not above zero (no A)"); [print(f"   weakest r {k}: certified {n[1]} of {n[0]} maps") for k, n in sorted(count.items())]; print(f"   worst of the certified: k {worst[0]:.0e}, slack {worst[1]:.0e}, gap {worst[2]:.0e}; ways {ways}; {time.time() - t:.0f} s"); [print("   NOT certified:", *b) for b in bad]


if what == "c7":
    import turbmom_v2_bench_form1c as form
    from b1d_row_guard import RowGuard
    guard = RowGuard("cap in factors, C7", log=lambda *a: None); ch = form.channel()
    with guard.solve("plane", Re_tau=20.) as g: o, U, R = form.solve((60.0, 0.05)); g.result(Re_tau=20., Re_b=20. * float((ch.phi.T @ ch.w) @ U / 2))
    guard.close(); print("C7's state: settled", o["ok"], "after", o["n"], "rounds, uncertified", o["bad"]); blocks(ch, U, R, "C7's state")
elif what == "neta":
    from turbmom import v2_bench as B, v2_bench_run as Go
    Kx, Kz, box, Nv = Go.SIZES["A"]; ch = B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / 150., threads=1); a = pickle.load(open(sys.argv[2], "rb")); blocks(ch, a["U"], a["R"], f"net A's kept state {Path(sys.argv[2]).stem[-3:]}, energy {ch.total(a['R']):.3f}")
elif what == "empty":
    for name, tail in (("none, weakest 1e-4", None), ("one empty", [0.]), ("two empty", [0.] * 2), ("three empty", [0.] * 3), ("two tiny", [3e-15, 1e-15]), ("three tiny", [3e-15, 2e-15, 1e-15])):
        out = []
        for n in (4, 8, 16):
            for seed in range(5):
                rng = np.random.default_rng([n, seed, 77]); r = np.geomspace(1, 1e-4, n) if tail is None else np.r_[np.geomspace(1, 1e-3, n - len(tail)), tail]; Q, W = (np.linalg.qr(rand(rng, n, n))[0] for _ in range(2)); A = (Q * np.sqrt(r)) @ W; E = expm(.8 * rand(rng, n, n) / np.sqrt(2 * n) - .3 * np.eye(n)); B = E @ A; T, K, off = F.survivors(A, B); yes, apart, sure = F.settled(A, [E], seed=seed); out.append((off, yes, apart, sure))
        c = list(zip(*out)); print(f"{name}: M B within {max(c[0]):.0e} of B (line 1e-4: {sum(x <= 1e-4 for x in c[0])} of 15); 'memory not settled' said in {15 - sum(c[1])} of 15; M G apart {min(c[2]):.0e} to {max(c[2]):.0e}; both changed maps certified in {sum(c[3])}", flush=True)
elif what == "kink":
    for n in (4, 8, 16):
        for low in (1e-4, 1e-10):
            out = {0.: [], 1e-10: [], 1e-6: []}
            for seed in range(5):
                rng = np.random.default_rng([n, seed, 99]); a = np.sqrt(np.geomspace(1, low, n)); p = int(rng.integers(1, n - 1)); j = rng.choice(n, p, replace=False)
                W = np.minimum(a[:, None], a[j]) / np.sqrt(a[j]) * rand(rng, n, p) / np.sqrt(2); D = W @ h(W); q = np.linalg.qr(np.c_[W / np.linalg.norm(W, axis=0), rand(rng, n, 1)])[0]; X = rand(rng, n, n); X = X @ h(X); X /= 1.05 * np.linalg.norm(X, 2); o = np.eye(n) - q @ h(q)
                P = o @ X @ o; e, v = np.linalg.eigh(np.eye(n) - (P + h(P)) / 2); K = (v * np.sqrt(np.maximum(e, 0))) @ h(v) @ np.linalg.qr(rand(rng, n, n))[0]; B = (np.diag(a**2) + D) @ K / a[:, None]
                for x in out: Y = rand(rng, n, n); k, _, ok, c, way = F.cap_quick(a, B + x * np.linalg.norm(B) * Y / np.linalg.norm(Y)); out[x].append((ok, np.linalg.norm(k - K, axis=1).max(), *c, way))
            for x, l in out.items(): c = list(zip(*l)); print(f"size {n:2d}, weakest r {low:.0e}, B changed by {x:.0e}: certified {sum(c[0])} of 5; M B over sqrt(r) off the chosen answer by {max(c[1]):.0e}; room {min(c[2]):+.0e}, price {max(c[3]):.0e}, gap {max(c[4]):.0e}; {sorted(c[5])}", flush=True)
elif what == "agree":
    sys.argv = sys.argv[2:]; sizes = list(map(int, sys.argv)); sys.argv = [""]; sys.path.insert(0, str(Path(__file__).resolve().parent)); from solver import case
    for n in sizes:
        for low in (1e-4, 1e-8, 1e-12):
            out = []
            for seed in (3, 4, 5):
                a, E = case(n, low, seed); K, G = np.eye(n), np.eye(n)
                for age in range(2): B, G = E @ (a[:, None] * K), E @ G; K, D, ok, _, _ = F.cap(a, B); MG = F.memory(a, D, G); S = B @ h(B); M, sure, _, _ = N.cap(a**2, (S + h(S)) / 2, 1e-14); out.append((ok, sure, (np.linalg.norm(M @ B - a[:, None] * K, axis=1) / a).max(), (np.linalg.norm(M @ G - MG, axis=1) / np.linalg.norm(MG, axis=1)).max())); G = MG
            c = list(zip(*out)); print(f"size {n:2d}, weakest r {low:.0e}: certified inside {sum(c[0])}, present {sum(c[1])} of 6; M B apart {max(c[2]):.0e}, M G {max(c[3]):.0e}", flush=True)
