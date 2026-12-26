"""python analyse.py N nu T PACK.npz OUT.json : one set, fluid against theory. Words on f (condition C1): the factor by which the theory's EDDY forgetting,
viscosity left alone, must be slowed for its length to equal the fluid's. joint.py makes the words out of the json files."""
import json, sys
import numpy as np
from scipy.interpolate import PchipInterpolator
from theory import Theory, direct, OUT, SHELLS
CL, NB, F = "LMES", 2000, np.geomspace(0.25, 4, 17)
NAME = {"L": "partner much larger", "M": "partner between", "E": "like-sized", "S": "partners much smaller"}
SING = (("answer", "GL"), ("two-time average", "QL"), ("answer, paths not nudged", "GLfix"), ("answer, fixed points", "GE"), ("two-time average, fixed points", "QE"))


def blocks(s, size=3):
    return [i[a:a + size] for c in np.unique(s) for i in [np.nonzero(s == c)[0]] for a in range(0, len(i), size)]


def length(K, t, ref):
    """area / start, up to the first lag where the theory's curve ref is at 5% of its start; the whole window if it never is"""
    low = np.nonzero(ref <= 0.05 * ref[0])[0]; n = low[0] + 1 if len(low) else len(t); w = np.full(n, t[1] - t[0]); w[0] = w[-1] = w[0] / 2
    return (K[..., :n] @ w) / K[..., 0]


def find_f(L, table):
    """ln f with theory length = L; ends count as the end they pass"""
    assert np.all(np.diff(table) > 0), "length not monotone in f"
    return np.clip(PchipInterpolator(table, np.log(F))(np.clip(L, table[0], table[-1])), np.log(F[0]), np.log(F[-1]))


def main():
    N, nu, T = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); z = dict(np.load(sys.argv[4])); n = z["dF"].shape[1]; t = np.linspace(0, T, n)
    bl = blocks(z["seed"]); rng = np.random.default_rng(0); draws = [np.concatenate([bl[j] for j in rng.integers(0, len(bl), len(bl))]) for _ in range(NB)]
    eps = z["eps"].mean(); e = z["E"].sum(-1).mean(); res = {"steady": float(eps), "kmax_eta": float(N / 3 * (nu**3 / eps)**.25)}
    print("%d windows, %d groups; dissipation / stirring %.3f, R_lambda %.0f, kmax eta %.2f, small-swirl time %.3f" % (len(z["seed"]), len(bl), eps, 2 * e / 3 * np.sqrt(15 / nu / eps), res["kmax_eta"], np.sqrt(nu / eps)))
    th = Theory(N, nu); K = int(th.k[-1]); r = np.arange(-K, K + 1); q = (r[:, None, None]**2 + r[None, :, None]**2 + r[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1); U = z["spec"].astype(float).mean(0) / np.maximum(cnt, 1); U[0] = 0
    m = 8; fine = np.linspace(0, 4 * T, 4 * m * (n - 1) + 1); Y = th.memory(U, fine, True)[1]; visc = np.exp(-nu * np.arange(th.K2 + 1)[:, None] * t)
    slow = lambda f: visc * np.exp(-np.array([np.interp(t / fk, fine, y) for fk, y in zip(np.broadcast_to(f, len(Y)), Y)]))     # f may differ from wave to wave
    tr = lambda G, R=None: (lambda a: {c: direct(c, *a)[OUT[c]] for c in CL})(th.tables(U, G, R))
    single = lambda G, s: (lambda o, W: (W[:, None] * G[o]).sum(0) / W.sum())(*(lambda o: (o, (cnt * U)[o]))((th.k >= SH[s][0]) & (th.k < SH[s][1])))
    SH = {s: SHELLS[s] for s in (1, 2, 3)}; SH[5] = (16.0, min(32.0, N / 4 - 0.5)); Gf = [slow(f) for f in F]; G1, Gn = slow(1.0), visc; base = tr(G1); tab = [tr(G) for G in Gf]; none = tr(Gn); rec = {}

    def row(name, m_, ref, table, nof, extra=""):
        cur = m_.mean(0); bs = np.array([m_[j].mean(0) for j in draws]); L, Lb, Lt = length(cur, t, ref), length(bs, t, ref), length(ref, t, ref); tb = np.array([length(x, t, ref) for x in table]); lf, lb = find_f(L, tb), find_f(Lb, tb)
        lo, hi = np.percentile(lb, [2.5, 97.5]); a, b = np.percentile(Lb / Lt, [2.5, 97.5]); rec[name] = {"lnf": float(lf), "draws": lb.tolist(), "rho": float(L / Lt)}
        print("%-44s f %.2f [%.2f, %.2f]   rho %.3f [%.3f, %.3f], no eddy forgetting %.2f; length %.4f, theory %.4f%s" % (name, np.exp(lf), np.exp(lo), np.exp(hi), L / Lt, a, b, length(nof, t, ref) / Lt, L, Lt, extra))
        for nm, v in (("lag", t), ("fluid", cur / cur[0]), ("+-1 sd", bs.std(0) / cur[0]), ("theory", ref / ref[0])): print("     %-7s" % nm, " ".join("%6.3f" % x for x in v[::2]))

    sizes = {}
    for nm, key in SING:
        for s in SH:
            ref = single(G1, s); lab = "%s, waves %g to %g" % (nm, *SH[s]); row(lab, z[key][:, :, s], ref, [single(G, s) for G in Gf], single(Gn, s)); sizes[key, s] = np.exp(rec[lab]["lnf"])
    W = lambda s: (cnt * U * th.k)[(th.k >= SH[s][0]) & (th.k < SH[s][1])].sum() / (cnt * U)[(th.k >= SH[s][0]) & (th.k < SH[s][1])].sum()
    at = lambda key: np.exp(np.interp(np.log(np.maximum(th.k, 1)), np.log([W(s) for s in SH]), np.log([sizes[key, s] for s in SH])))
    prod = tr(slow(at("QL")), slow(at("GL")))                                     # nudged leg: measured answer; the other two: measured two-time average
    for i, c in enumerate(CL):
        ref = base[c]; row("trio %s, %s" % (c, NAME[c]), z["dF"][:, :, i], ref, [x[c] for x in tab], none[c], "; start, fluid/theory %.2f; rho with the measured single memories %.3f" % (z["dF"][:, 0, i].mean() / ref[0], length(prod[c], t, ref) / length(ref, t, ref)))
    res["rows"] = rec; json.dump(res, open(sys.argv[5], "w"))


if __name__ == "__main__":
    main()
