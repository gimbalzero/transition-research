"""The option `low` against the old path, on a small net with r*: h (two repetitions from nothing), G, gain and loss summed over ages (Y).  And the option off against the file before the change (git HEAD~), to the bit.
usage: low_test.py old-file-of-loglayer"""
import importlib.util
import sys

sys.path[:0] = [__file__.rsplit("/", 2)[0], __file__.rsplit("/reports/", 1)[0] + "/src"]
import numpy as np  # noqa: E402

import k7  # noqa: E402
import turbmom.loglayer as new  # noqa: E402

spec = importlib.util.spec_from_file_location("turbmom.loglayer_old", sys.argv[1])
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def run(mod, **kw):
    h = mod.Heights(0.01, 30.0, 0.2, 1.0)
    P = mod.Pairs(h, 5, dp=0.14, far=0.14, fine=0.75, plow=h.yr[0])
    ages, clock = mod.Ages(0.01, 0.45, 12.0), mod.Ages(0.05, 0.45, 1200.0)
    X = mod.Exchange(P, ages, clock, 0.03, 3, **kw)
    R = k7.state(h, P.tin, 1.0)
    mem = mod.Memory(X, 0.01, True, 1e-6, 2)
    mem.settle(R, 0, 2)
    G = mem.march(R)
    F, S = X(G, R)
    g, s = X.balance(F, S, G, R)
    return dict(h=mem.h, G=G, F=F, S=S, Y=g + s + mod.herm(g + s), Ygain=g, Yloss=s)


a, off, low = run(old), run(new), run(new, low=True)
print("option off against the old file, bit-identical:", {k: bool(np.array_equal(a[k], off[k])) for k in a})
for k in a:
    d = abs(low[k] - a[k])
    per = max(np.linalg.norm(d[i]) / np.linalg.norm(a[k][i]) for i in range(len(a[k])) if np.linalg.norm(a[k][i]) > 1e-12 * np.linalg.norm(a[k]) / len(a[k]))
    print(f"{k:6s} low against old: whole {np.linalg.norm(d)/np.linalg.norm(a[k]):.1e}, worst leading index (age, or direction) {per:.1e}, largest entry {d.max()/abs(a[k]).max():.1e}")

# where the difference comes from: (1) the same G through both exchanges; (2) the old path alone with h moved by a random 2e-7, the size of low's change of h
def parts(mod_h_noise, **kw):
    h = new.Heights(0.01, 30.0, 0.2, 1.0)
    P = new.Pairs(h, 5, dp=0.14, far=0.14, fine=0.75, plow=h.yr[0])
    ages, clock = new.Ages(0.01, 0.45, 12.0), new.Ages(0.05, 0.45, 1200.0)
    X = new.Exchange(P, ages, clock, 0.03, 3, **kw)
    R = k7.state(h, P.tin, 1.0)
    mem = new.Memory(X, 0.01, True, 1e-6, 2)
    rng = np.random.default_rng(0)
    mem.h = a["h"] * (1 + mod_h_noise * rng.standard_normal(a["h"].shape))
    mem.h = (mem.h + new.herm(mem.h)) / 2
    return X, mem.march(R), R


def y(X, G, R):
    g, s = X.balance(*X(G, R), G, R)
    return g + s + new.herm(g + s)


def size(d, ref):
    return f"whole {np.linalg.norm(d)/np.linalg.norm(ref):.1e}, worst direction {max(np.linalg.norm(d[i])/np.linalg.norm(ref[i]) for i in range(len(ref))):.1e}"


X0, G0, R = parts(0)
Y0 = y(X0, G0, R)
X1 = parts(0, low=True)[0]
print("(1) Y, same G, low exchange against old:", size(y(X1, G0, R) - Y0, Y0))
_, G2, _ = parts(2e-7)
print("(2) old path, h moved by 2e-7: G", f"{np.linalg.norm(G2-G0)/np.linalg.norm(G0):.1e}", "; Y", size(y(X0, G2, R) - Y0, Y0))
