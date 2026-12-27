"""Why net A stalled: its inner linear system at a KEPT state, taken apart (stall.md beside this file). No state is solved or changed. One process, one thread.
usage: stall.py <copy of the state's .one file> <closed file for the guard> <case> [hold=<b:w,b:w,...>] [steps=<n>] [times=half|twice]
case: as_run | rest | two_sided | no_cap | no_cap_two_sided | exact | exact_rest (the guide's own equation solved directly, block by block)"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import runpy, sys
from pathlib import Path
import numpy as np
opt = dict(a.split("=") for a in sys.argv[4:]); case = sys.argv[3]; most = int(opt.get("steps", 60)); sys.argv = sys.argv[:3]
m = runpy.run_path(str(Path(__file__).with_name("inner_look.py"))); ch, R, Q1, h, System, solve_waves = (m[k] for k in ("ch", "R", "Q1", "h", "System", "solve_waves")); BORDER = 1e-6
S = System("no_cap" not in case, opt.get("times", "plan")); two = "two_sided" in case; nw = R.shape[1]; name = lambda b, w: f"({ch.kx[w]:.0f},{ch.kz[w]:.0f}) {b}"
P = np.ones((2, nw, 1, 1)); P[:, 0] = 0
for x in filter(None, opt.get("hold", "").split(",")): b, w = map(int, x.split(":")); P[b, w] = 0
print("case", case, "| held:", [name(*map(int, x.split(":"))) for x in filter(None, opt.get("hold", "").split(","))], "| info", {k: (v if np.ndim(v) == 0 else max(v)) for k, v in S.ev["info"].items()}, flush=True)
A = lambda d: P * S(P * d, two); own = lambda d: P * S(P * d, two, "gain mean loss"); weight = ch.mult[None, :, None, None]
def guide(b): z, left = solve_waves(S.L, dict(S.ev, F=0 * S.ev["F"]), np.zeros_like(R), 1e12, P * b, tol=1e-3, threads=1); worst.append(left); return P * z
if "exact" in case:
    from scipy.linalg import lu_factor, lu_solve
    N = R.shape[-1]; I = np.eye(N); LU, table, grows = {}, np.ones((2, nw)), np.zeros((2, nw))
    for B0 in range(2):
        for w0 in range(1, nw):
            L0, Sw, G0 = S.L[B0, w0], S.F.w[:, None, None] * S.ev["S"][:, B0, w0], S.ev["G"][:, B0, w0]; pairs = lambda X, Y: np.einsum("jab,jcd->acbd", X, Y.conj()).reshape(N * N, N * N)      # rows first: A X B^H
            M = np.kron(L0, I) + np.kron(I, L0.conj()) + pairs(Sw, G0) + pairs(G0, Sw); sv = np.linalg.svd(M, compute_uv=False); table[B0, w0] = sv[-1] / np.median(sv); grows[B0, w0] = np.linalg.eigvals(M).real.max() / np.median(sv); LU[B0, w0] = lu_factor(M)
    i = np.argsort(table.ravel())[:8]; print("own equation of a block, smallest stretch over its middle one: " + ", ".join(f"{name(*np.unravel_index(j, table.shape))} {table.ravel()[j]:.1e} (growth {grows.ravel()[j]:+.1e})" for j in i) + f"; blocks that grow {(grows > 0).sum()}: " + ", ".join(name(*x) for x in np.argwhere(grows > 0)[:12]) + f" | {m['time'].time() - m['T0']:.0f} s", flush=True)
    def guide(b):
        z = np.zeros_like(R)
        for (B0, w0), f in LU.items(): z[B0, w0] = lu_solve(f, -b[B0, w0].ravel()).reshape(N, N)
        z = (z + h(z)) / 2; worst.append(0.0); return P * z
worst = []; e, v = np.linalg.eigh(R); e[:, 0] = 1.0; top = e[..., -1:]; full = e > BORDER * top; bad = e < -1e-14 * top; both = full[..., :, None] & full[..., None, :]; none = ~full[..., :, None] & ~full[..., None, :]; wrong = bad[..., :, None] | bad[..., None, :]
def where(d, what, n=6):
    """where a field of matrices sits: by block; by pairs of R's own motions"""
    x = weight * abs(h(v) @ d @ v)**2; t = x.sum(); by = x.sum((-1, -2)) / t; i = np.argsort(-by.ravel())[:n]
    print(f"   {what}: " + ", ".join(f"{name(*np.unravel_index(j, by.shape))} {by.ravel()[j]:.2f}" for j in i) + f"; first four {np.sort(by.ravel())[-4:].sum():.2f} | pairs: both carried {(x * both).sum() / t:.2f}, one {(x * ~(both | none)).sum() / t:.2f}, both empty {(x * none).sum() / t:.2f}; touching an impossible motion {(x * wrong).sum() / t:.2f}", flush=True); return i
b = P * (S.res if "rest" in case else Q1); beta = np.sqrt(S.dot(b, b)); V, Z, H, left = [-b / beta], [], np.zeros((most + 1, most)), []
print(f"carried motions a block: {full[:, 1:].sum(-1).min()} to {full[:, 1:].sum(-1).max()} of {R.shape[-1]}; blocks with an impossible one {bad[:, 1:].any(-1).sum()}"); where(b, "right side")
D = S.L + sum(w * G2 @ h(G) for w, G2, G in zip(S.F.w, S.ev["S"], S.ev["G"])); lam = np.linalg.eigvals(D[:, 1:]); pair = abs(lam[..., :, None] + lam[..., None, :].conj()).reshape(2, nw - 1, -1); near = pair.min(-1) / np.median(pair, -1); grow = lam.real.max(-1) / np.median(abs(lam), -1)
i = np.argsort(near.ravel())[:5]; print("guide, own motion with its loss: closest to not decaying, over the block's middle value: " + ", ".join(f"{name(j // (nw - 1), j % (nw - 1) + 1)} {near.ravel()[j]:.1e} (largest growth {grow.ravel()[j]:+.1e})" for j in i) + f"; blocks that grow {(grow > 0).sum()}", flush=True)
for k in range(most):
    Z.append(guide(-V[-1])); x = A(Z[-1])
    for i, a in enumerate(V): H[i, k] = S.dot(a, x); x = x - H[i, k] * a
    H[k + 1, k] = np.sqrt(S.dot(x, x)); V.append(x / (H[k + 1, k] + 1e-300)); g = np.zeros(k + 2); g[0] = beta
    y = np.linalg.lstsq(H[:k + 2, :k + 1], g, rcond=None)[0]; miss = g - H[:k + 2, :k + 1] @ y; left.append(np.linalg.norm(miss) / beta); stop = left[-1] < 1e-3 or k == most - 1
    if k % 5 == 4 or stop: print(f"   step {k + 1}: left {left[-1]:.2e}, guide's own miss so far {max(worst):.1e} | {m['time'].time() - m['T0']:.0f} s", flush=True)
    if k + 1 in (10, 30, 45) or stop: where(sum(c * a for c, a in zip(miss, V)), f"left at step {k + 1}"); where(sum(c * z for c, z in zip(y, Z)), "   the answer")
    if stop: break
n = len(Z); first = next((i + 1 for i, x in enumerate(left) if x < .1), None); d = sum(c * z for c, z in zip(y, Z)); true = A(d) + b; g = np.array([[S.dot(a, c) for a in V[:n]] for c in V[:n]]) - np.eye(n)
print(f"{case}: steps to 0.1 {first}; at step 30 {left[min(29, n - 1)]:.2e}; end ({n}) {left[-1]:.2e}, really {np.sqrt(S.dot(true, true)) / beta:.2e}; directions square to each other within {abs(g).max():.1e}; guide's worst own miss {max(worst):.1e}")
u, s, vh = np.linalg.svd(H[:n + 1, :n]); print(f"   guided system: smallest stretches {np.array2string(s[::-1][:6], precision=4)}, middle {np.median(s):.3f}, largest {np.array2string(s[:4], precision=2)}")
ritz = np.linalg.eigvals(H[:n, :n]); ritz = ritz[np.argsort(abs(ritz))]; print(f"   values nearest zero {np.array2string(ritz[:6], precision=4)}; negative ones {(ritz.real < 0).sum()}, sizes {np.array2string(np.sort(ritz.real[ritz.real < 0]), precision=4)}")
if "exact" in case:                                                          # test 8 and 10: the parts of the softest directions, brought back through the direct guide
    size = lambda x: np.sqrt(S.dot(x, x)); print(f"   (R itself: {name(*np.unravel_index(np.argmax((weight * abs(R)**2).sum((-1, -2))), (2, nw)))} largest)")
    for k in range(1, min(2, n) + 1):
        d = sum(c * z for c, z in zip(vh[-k], Z)); d = P * (d + h(d)) / 2; c = lambda x: S.dot(d, -guide(P * x)) / S.dot(d, d); z0 = own(d); al = lambda x: P * S(d, True, x); whole = al(""); no = {x: al(x) for x in ("gain", "loss", "mean")}; g0 = c(al("gain mean loss"))
        print(f"   parts of soft direction {k}: own motion and loss {g0:+.3f}, gain {c(whole - no['gain']):+.3f}, loss by the partners {c(whole - no['loss']):+.3f}, mean flow {c(whole - no['mean']):+.3f}; whole {c(whole):+.4f}; its likeness to R {S.dot(d, R) / size(d) / size(R):+.3f}", flush=True)
        if "ages" in opt:
            for cap in (1, 0):
                for t in ("plan", "half", "twice"): X = S if cap and t == "plan" else System(cap, t); a1, a2 = P * X(d, True), P * X(d, True, "gain mean loss"); print(f"      cap {'on' if cap else 'off'}, ages '{t}': whole over own {size(a1) / size(a2):.4f}, along own {S.dot(a1, a2) / size(a2)**2:+.4f}", flush=True)
own_e = np.maximum(abs(np.einsum("swaa->sw", R).real), 1e-300); own_e[:, 0] = np.inf
for k in range(1, min(3, n) + 1):                                             # test 11: change of a block over the block's own energy
    x = np.sqrt((abs(sum(c * z for c, z in zip(vh[-k], Z)))**2).sum((-1, -2))) / own_e; x = x / x[:, 8].max(); i = np.argsort(-x.ravel())[:9]; print(f"   soft direction {k}, change over the block's own energy, (0,4)'s larger half = 1: " + ", ".join(f"{name(*np.unravel_index(j, x.shape))} {x.ravel()[j]:.2g}" for j in i) + f"; blocks over 1: {(x > 1).sum()}")
np.savez(Path(sys.argv[2]).with_suffix(".soft"), *[sum(c * z for c, z in zip(vh[-k], Z)) for k in range(1, min(3, n) + 1)])
for k in range(1, min(3, n) + 1): where(sum(c * z for c, z in zip(vh[-k], Z)), f"soft direction {k} (stretch {s[-k]:.4f})"); where(sum(c * a for c, a in zip(u[:, n - k], V)), "   and what it moves")
where(sum(c * z for c, z in zip(vh[0], Z)), f"stiffest direction (stretch {s[0]:.1f})")
r = np.zeros(n + 1); w = guide(-V[min(29, n)]); q = own(w) - V[min(29, n)]; t = np.sqrt((abs(q)**2).sum((-1, -2)) / np.maximum((abs(V[min(29, n)])**2).sum((-1, -2)), 1e-300)); t[:, 0] = 0; i = np.argsort(-t.ravel())[:5]; print("guide's own equation, left by block at step 30's direction: " + ", ".join(f"{name(*np.unravel_index(j, t.shape))} {t.ravel()[j]:.1e}" for j in i))
print("numbers of the four blocks with most left:", ",".join(f"{a}:{c}" for a, c in (np.unravel_index(j, (2, nw)) for j in np.argsort(-(weight * abs(sum(c * a for c, a in zip(miss, V)))**2).sum((-1, -2)).ravel())[:8])))
