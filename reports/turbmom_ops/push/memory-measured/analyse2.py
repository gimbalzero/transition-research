"""python analyse2.py N nu T PACK.npz OUT.json SINGLES.log|- [classes] : trios in the moving frame against the theory. Lengths, f, cut, groups and draws are those of analyse.py, imported.
SINGLES.log = log of analyse.py for the single swirls of the same flow, only for the unmarked line 'do memories multiply'; '-' leaves that line out (condition R3)."""
import json, re, sys
import numpy as np
import trio                                                                                     # sets the edges of class S
from analyse import blocks, length, find_f, NAME, NB, F
from theory import Theory, direct, OUT


def main():
    N, nu, T = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); z = dict(np.load(sys.argv[4])); C = sys.argv[7] if len(sys.argv) > 7 else "LMES"; n = z["dF"].shape[1]; t = np.linspace(0, T, n); assert z["dF"].shape[2] == len(C)
    bl = blocks(z["seed"]); rng = np.random.default_rng(0); draws = [np.concatenate([bl[j] for j in rng.integers(0, len(bl), len(bl))]) for _ in range(NB)]
    eps = z["eps"].mean(); e = z["E"].mean(); res = {"steady": float(eps), "kmax_eta": float(N / 3 * (nu**3 / eps)**.25)}
    print("%d windows, %d groups; dissipation / stirring %.3f, R_lambda %.0f, kmax eta %.2f" % (len(z["seed"]), len(bl), eps, 2 * e / 3 * np.sqrt(15 / nu / eps), res["kmax_eta"]))
    th = Theory(N, nu); K = int(th.k[-1]); r = np.arange(-K, K + 1); q = (r[:, None, None]**2 + r[None, :, None]**2 + r[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1); U = z["spec"].astype(float).mean(0) / np.maximum(cnt, 1); U[0] = 0
    fine = np.linspace(0, 4 * T, 32 * (n - 1) + 1); Y = th.memory(U, fine, True)[1]; visc = np.exp(-nu * np.arange(th.K2 + 1)[:, None] * t)
    slow = lambda f: visc * np.exp(-np.array([np.interp(t / fk, fine, y) for fk, y in zip(np.broadcast_to(f, len(Y)), Y)]))
    tr = lambda G, R=None: (lambda a: {c: direct(c, *a)[OUT[c]] for c in C})(th.tables(U, G, R)); tab = [tr(slow(f)) for f in F]; base, none = tr(slow(1.0)), tr(visc)
    P = sys.argv[6] != "-"; txt = open(sys.argv[6]).read() if P else ""; mid = np.log([4.0, 6.5, 10.0, 19.0]); got = lambda nm: np.log([float(x) for x in re.findall(r"^%s, waves \S+ to \S+ +f (\S+)" % nm, txt, re.M)]); at = lambda nm: np.exp(np.interp(np.log(np.maximum(th.k, 1)), mid, got(nm)))
    prod = tr(slow(at("two-time average")), slow(at("answer"))) if P else None; rec = {}
    for i, c in enumerate(C):
        m_, ref = z["dF"][:, :, i], base[c]; cur = m_.mean(0); bs = np.array([m_[j].mean(0) for j in draws]); L, Lb, Lt = length(cur, t, ref), length(bs, t, ref), length(ref, t, ref); tb = np.array([length(x[c], t, ref) for x in tab]); lf, lb = find_f(L, tb), find_f(Lb, tb)
        lo, hi = np.percentile(lb, [2.5, 97.5]); a, b = np.percentile(Lb / Lt, [2.5, 97.5]); nm = "trio %s, %s" % (c, NAME[c]); rec[nm] = {"lnf": float(lf), "draws": lb.tolist(), "rho": float(L / Lt)}
        print("%-36s f %.2f [%.2f, %.2f]   rho %.3f [%.3f, %.3f], no eddy forgetting %.2f; start, fluid/theory %.2f" % (nm, np.exp(lf), np.exp(lo), np.exp(hi), L / Lt, a, b, length(none[c], t, ref) / Lt, cur[0] / ref[0]))
        if P: print("     if the measured single memories multiply: rho %.3f, f %.2f" % (length(prod[c], t, ref) / Lt, np.exp(find_f(length(prod[c], t, ref), tb))))
        for h, v in (("lag", t), ("fluid", cur / cur[0]), ("+-1 sd", bs.std(0) / cur[0]), ("theory", ref / ref[0])) + ((("product", prod[c] / prod[c][0]),) if P else ()): print("     %-7s" % h, " ".join("%6.3f" % x for x in v[::2]))
    res["rows"] = rec; json.dump(res, open(sys.argv[5], "w"))


if __name__ == "__main__":
    main()
