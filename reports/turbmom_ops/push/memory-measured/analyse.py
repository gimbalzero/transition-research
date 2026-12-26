"""python analyse.py N nu T outdir [scatter]   : fluid against theory. With 'scatter' only sizes of error bars and one-time averages are printed."""
import glob, os, re, sys
import numpy as np
from theory import Theory, direct, OUT, SHELLS
CL, NB = "LMES", 2000
NAME = {"L": "partner much larger", "M": "partner 1 to 5 times larger", "E": "like-sized", "S": "partners much smaller"}


def load(d):
    f = sorted(glob.glob(d + "/w_*_????.npz"), key=lambda s: tuple(map(int, re.findall(r"w_(\d+)_(\d+)", s)[0]))); s = [int(re.findall(r"w_(\d+)_", x)[0]) for x in f]
    z = [np.load(x) for x in f]; return {k: np.array([q[k] for q in z]) for k in z[0].files}, np.array(s)


def blocks(s, size=int(os.environ.get("BLOCK", 3))):
    out = []
    for c in np.unique(s):
        i = np.nonzero(s == c)[0]; out += [i[a:a + size] for a in range(0, len(i), size)]
    return out


def length(K, t, ref=None):
    """area / start, up to the first lag where the theory's curve ref (default: K itself) is at 5% of its start; the whole window if it never is"""
    r = K if ref is None else ref; low = np.nonzero(r <= 0.05 * r[0])[0]; n = low[0] + 1 if len(low) else len(t)
    w = np.full(n, t[1] - t[0]); w[0] = w[-1] = w[0] / 2
    return (K[..., :n] @ w) / K[..., 0]


def main():
    N, nu, T, d = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; only = len(sys.argv) > 5
    z, seeds = load(d); n = z["dF"].shape[1]; t = np.linspace(0, T, n); bl = blocks(seeds); rng = np.random.default_rng(0)
    draws = [np.concatenate([bl[j] for j in rng.integers(0, len(bl), len(bl))]) for _ in range(NB)]
    eps = z["eps"].mean(); e = z["E"].sum(-1).mean(); up = np.sqrt(2 * e / 3); eta = (nu**3 / eps)**.25
    print("%d windows, %d blocks; dissipation / stirring %.3f, R_lambda %.0f, kmax eta %.2f, small-swirl time %.3f" % (len(seeds), len(bl), eps, up**2 * np.sqrt(15 / nu / eps), N / 3 * eta, np.sqrt(nu / eps)))
    th = Theory(N, nu); K = int(th.k[-1]); r = np.arange(-K, K + 1); q = (r[:, None, None]**2 + r[None, :, None]**2 + r[None, None]**2).ravel(); cnt = np.maximum(np.bincount(q[q <= th.K2], minlength=th.K2 + 1), 1); cnt[0] = 1
    U = z["spec"].mean((0, 1)) / cnt; U[0] = 0
    G = th.memory(U, np.linspace(0, T, 8 * (n - 1) + 1))[:, ::8]; gn, ls = th.tables(U, G); th_o = {c: direct(c, gn, ls)[OUT[c]] for c in CL}
    # single swirls first: their measured lengths stretch the theory's curves, for the row 'product of measured memories'
    mid, st = [], []
    for s in (1, 2, 3, 5):
        a, b = (16.0, N / 4 - 0.5) if s == 5 and N // 4 - 1 < 32 else SHELLS[s]; o = (k_ := th.k) >= a; o &= k_ < b; W = (cnt * U)[o]; m = z["GL"][:, :, s].mean(0); mid.append((W * k_[o]).sum() / W.sum()); g = (W[:, None] * G[o]).sum(0) / W.sum(); st.append(length(m, t, g) / length(g, t))
    fac = np.exp(np.interp(np.log(np.maximum(th.k, 1)), np.log(mid), np.log(st))); Gs = np.ones_like(G); fine = np.linspace(0, T, 8 * (n - 1) + 1); Gf = th.memory(U, np.linspace(0, 2 * T, 16 * (n - 1) + 1))
    for i in range(1, len(fac)):
        Gs[i] = np.interp(t / fac[i], np.linspace(0, 2 * T, Gf.shape[1]), Gf[i])
    g2, l2 = th.tables(U, Gs); pr = {c: direct(c, g2, l2)[OUT[c]] for c in CL}
    lens = {}
    for i, c in enumerate(CL):
        m = z["dF"][:, :, i]; full = th_o[c]
        cur = m.mean(0); bs = np.array([m[j].mean(0) for j in draws]); L = length(cur, t, full); Lb = np.log(np.maximum(length(bs, t, full), 1e-9)); Lt = length(full, t); lens[c] = (np.log(L / Lt), Lb - np.log(Lt))
        lo, hi = np.percentile(Lb, [2.5, 97.5])
        if only:
            print("class %s: half width of ln length %.3f; of the start %.3f" % (c, (hi - lo) / 2, np.diff(np.percentile(np.log(bs[:, 0]), [2.5, 97.5]))[0] / 2)); continue
        print("class %s (%s): length %.4f, theory %.4f (with the measured single memories %.4f), ratio %.3f [%.3f, %.3f]; start, fluid/theory %.3f" % (c, NAME[c], L, Lt, length(pr[c], t, full), L / Lt, np.exp(lo) / Lt, np.exp(hi) / Lt, cur[0] / full[0]))
        s = bs.std(0) / cur[0]; print("   lag   ", " ".join("%6.3f" % v for v in t[::2])); print("   fluid ", " ".join("%6.3f" % v for v in (cur / cur[0])[::2])); print("   +-1sd ", " ".join("%6.3f" % v for v in s[::2])); print("   theory", " ".join("%6.3f" % v for v in (full / full[0])[::2]))
    for a, b in (("E", "L"), ("E", "S"), ("E", "M")):
        x = lens[a][1] - lens[b][1]; lo, hi = np.percentile(x, [2.5, 97.5])
        print("ln ratio(%s) - ln ratio(%s): half width %.3f" % (a, b, (hi - lo) / 2) if only else "ln ratio(%s) - ln ratio(%s) = %+.3f [%+.3f, %+.3f]" % (a, b, lens[a][0] - lens[b][0], lo, hi))
    k = th.k
    for nm, key, norm in (("answer of single swirls, moving with the fluid", "GL", "d2"), ("same, paths not nudged", "GLfix", "d2"), ("two-time average, moving with the fluid", "QL", None), ("answer, at fixed points", "GE", "d2"), ("two-time average, at fixed points", "QE", None)):
        for s in (1, 2, 3, 5):
            if s == 5 and N // 4 - 1 < 32: a, b = 16.0, N / 4 - 0.5
            else: a, b = SHELLS[s]
            m = z[key][:, :, s]; cur = m.mean(0); bs = np.array([m[j].mean(0) for j in draws]); o = (k >= a) & (k < b); W = (cnt * U)[o]; g = (W[:, None] * G[o]).sum(0) / W.sum(); Lt = length(g, t)
            L = length(cur, t, g); Lb = np.log(np.maximum(length(bs, t, g), 1e-9)); lo, hi = np.percentile(Lb, [2.5, 97.5])
            if only: print("%-46s waves %4.1f to %4.1f: half width %.3f" % (nm, a, b, (hi - lo) / 2)); continue
            print("%-46s waves %4.1f to %4.1f: length %.4f, theory %.4f, ratio %.3f [%.3f, %.3f]" % (nm, a, b, L, Lt, L / Lt, np.exp(lo) / Lt, np.exp(hi) / Lt)); print("   fluid ", " ".join("%6.3f" % v for v in (cur / cur[0])[::2])); print("   theory", " ".join("%6.3f" % v for v in g[::2]))


if __name__ == "__main__":
    main()
