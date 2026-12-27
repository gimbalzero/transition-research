"""K7: h, A and G of a made-up state marched together with the cap (../made_up.md, T3).  This is not form 1c solved: the averages are given and stay.
usage: k7.py d step y0 y1 nt dp far fine age-step steps strength [border] [march]"""
import os
import resource
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from made_up import fields, shares_s, turn  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs, herm  # noqa: E402

WORK = int(os.environ.get("WORK", "2"))
T3, CUT, VISC, LAST = np.array([0.1, 0.8, 1.5]), 0.03, 0.05, 2.0


def state(h, t, s):
    """r of T3 in the basis"""
    x, f = h.yf, fields(h.yf)[0]
    m = np.ones((4, 3, len(t)))
    m[:, 2] = turn(t)
    c = np.array([[h.coefficients(f[j] * m[j, :, q, None]) for j in range(4)] for q in range(len(t))])
    R = np.einsum("jt,tjm,tjn->tmn", shares_s(t) + 0j, c, c.conj())
    d, sg = abs(x[:, None] - x), np.sign(x[:, None] - x)
    e = np.exp(-d)
    r0, r1, r2 = (1 + d + d * d / 3) * e, -(d + d * d) / 3 * e, -(1 + d - d * d) / 3 * e
    a, a1, b = x * np.exp(-x / 3), (1 - x / 3) * np.exp(-x / 3), np.exp(-x / 3)
    o = np.outer
    VV = o(a, a) * r0
    V1V = o(a1, a) * r0 + o(a, a) * sg * r1                              # <V'(x) V(x')>
    V1V1 = o(a1, a1) * r0 - o(a1, a) * sg * r1 + o(a, a1) * sg * r1 - o(a, a) * r2
    WW = o(b, b) * (1 + d) * e
    u = h.u.conj() * h.w[:, None]
    q = lambda i, C, j: u[i].T @ C @ u[j].conj()
    R5 = 0.3 * (q(0, V1V1, 0) + 1j * q(0, V1V, 1) - 1j * q(1, V1V.T, 0) + q(1, VV, 1) + q(2, WW, 2))
    return s * (R + (R5 + herm(R5)) / 2)


def tests(h, t):
    """f_1, f_2, f_3, f_5 as coefficients [n, 4]"""
    x, f = h.yf, fields(h.yf)[0].copy()
    f[:, 2] *= turn(np.array([t]))
    f5 = np.stack([1j * (2 * x - x * x) * np.exp(-x), x * x * np.exp(-x) + 0j, x * np.exp(-x) + 0j])
    return h.coefficients(np.moveaxis(np.array([f[0], f[1], f[2], f5]), 0, -1))


if __name__ == "__main__":
    d, step, y0, y1 = (float(a) for a in sys.argv[1:5])
    nt, dp, far, fine, da = int(sys.argv[5]), *(float(a) for a in sys.argv[6:10])
    steps, strength = int(sys.argv[10]), float(sys.argv[11])
    border = float(sys.argv[12]) if len(sys.argv) > 12 and sys.argv[12] != "march" else 1e-7
    t0 = time.time()
    say = lambda s: print(f"{s}   [{time.time()-t0:.0f} s]", flush=True)
    h = Heights(y0, y1, d, step)
    P, Po = (Pairs(h, nt, dp=dp, far=far, fine=fine, plow=h.yr[0], tout=o) for o in (None, T3))
    # partners p > k are older on their own shell: their ages reach p / k times 2; what is asked ends at 2
    ages, clock = Ages(y0, da, LAST * 4), Ages(0.05, da, LAST * 4 / y0)
    X, Xo = Exchange(P, ages, clock, CUT, 2, workers=WORK, low=True), Exchange(Po, ages, clock, CUT, 2, workers=WORK, low=True)
    R, Ro = state(h, P.tin, strength), state(h, T3, strength)
    say(f"net: d {d} step {step} heights {h.N} from {y0} to {y1}; directions {nt}; partner sizes {len(P.lp)}; ratios {P.nl}; ages {len(ages.s)} to {ages.s[-1]:.1f}; clock {len(clock.s)}; steps {steps}; strength {strength}; border {border}; smallest over largest eigenvalue of r {min(np.linalg.eigvalsh(r)[0]/np.linalg.eigvalsh(r)[-1] for r in Ro):.1e}")
    mem = Memory(X, VISC, True, border, steps)
    net = "_".join(sys.argv[1:10] + sys.argv[11:12])                    # h depends on the net and the strength; its own steps are fourth order
    kept = os.path.join(os.environ.get("K7_SAVE", "/tmp"), "k7_" + net + ".npy")                     # h after every repetition, read again after a stop
    if os.path.exists(kept):
        mem.h = np.load(kept)
        say("h read from the last run's end")
    for _ in range(14 if "march" not in sys.argv else 0):                # `march`: h as saved
        gap = mem.settle(R, 1e-3, 1, say)
        np.save(kept + ".tmp.npy", mem.h)
        os.replace(kept + ".tmp.npy", kept)
        if gap < 1e-3:
            break
    ho = Memory(Xo, VISC, True, border, steps)
    ho.L = np.array([h.linear(t, VISC) for t in T3])
    ho.h = Memory.fading(ho, mem.survivors(R))
    f = [tests(h, t) for t in T3]
    pairs = [(0, 0), (1, 1), (2, 2), (3, 3), (0, 2), (1, 2)]
    names = ["f1", "f2", "f3", "f5"]
    W = ages.at(np.array([0.5, 1.0, 2.0]))
    for q, t in enumerate(T3):
        for a, s in enumerate((0.5, 1.0, 2.0)):
            hh = np.einsum("a,amn->mn", W[a], ho.h[:, q])
            say(f"h t {t} age {s}: " + " ".join(f"<{names[i]}> {(f[q][:, i].conj() @ hh @ f[q][:, i]).real:.7g}" for i in range(4)))
    for cap in (False, True):
        ho.cap = mem.cap = cap
        Go = ho.march(Ro)
        for q, t in enumerate(T3):
            for a, s in enumerate((0.5, 1.0, 2.0)):
                S = np.einsum("a,amn->mn", W[a], np.array([g[q] @ Ro[q] @ herm(g[q]) for g in Go]))
                m = f[q].conj().T @ S @ f[q]
                say(f"G R G^H, cap {'on' if cap else 'off'}, t {t} age {s}: " + " ".join(f"({names[i]},{names[j]}) {m[i, j]:.6g}" for i, j in pairs) + f"  trace/trace R {np.trace(S).real/np.trace(Ro[q]).real:.4f}  taken so far {W[a] @ np.array(ho.share)[:, q]:.5f}")
        if cap:
            say(f"cap: problems without certificate {ho.capped.bad}")
        G = mem.march(R)
        F, S = Xo(G, R)
        # ages 0 to 2 only
        x, w = np.polynomial.legendre.leggauss(60)
        A = ages.at(1 + x)
        FF, SS, GG = (np.einsum("xa,atmn->xtmn", A, Z) for Z in (F, S, Go))
        Y = np.einsum("x,xtmn,xtkn->tmk", w, FF + SS @ Ro, GG.conj(), optimize=True)
        for q, t in enumerate(T3):
            m = f[q].conj().T @ (Y[q] + herm(Y[q])) @ f[q]
            say(f"Y + Y^H, cap {'on' if cap else 'off'}, t {t}: " + " ".join(f"<{names[i]}> {m[i, i].real:.7g}" for i in range(4)))
    say(f"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20:.1f} GB")
