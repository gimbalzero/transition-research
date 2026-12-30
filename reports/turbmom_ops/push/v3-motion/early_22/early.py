"""The table of ../early_22.md.  python early.py WORK EXACT.npz ... + TOGETHER.npz ...   (WORK holds pieces, round_dump, exam_start.py)"""
import os
import subprocess
import sys

import numpy as np

work = sys.argv[1]
cutat = sys.argv.index("+")
ex = [np.load(f) for f in sys.argv[2:cutat]]
tg = np.concatenate([np.load(f)["o"] for f in sys.argv[cutat + 1 :]])
o, q = np.concatenate([z["o"] for z in ex]), float(ex[0]["q"])


def pieces(dk, N):
    return np.array([x.split() for x in subprocess.run([os.path.join(work, "pieces"), str(dk), str(N)], capture_output=True, text=True, check=True).stdout.splitlines()], float)


def flux(k, X, k0):
    dk = k[0]
    return -(4 * np.pi * k**2 * dk * X * np.where(k < k0 - 1e-9, 1, np.where(abs(k - k0) < 1e-9, 0.5, 0))).sum()


def own(who, k0):                                     # the closure's own program, viscosity 0: slope of flux/t against t^2 between two short times
    subprocess.run([sys.executable, "exam_start.py", "0.1", "120", "e0.txt"], cwd=work, check=True, capture_output=True)
    r = []
    for t in (0.015, 0.03):
        for n in (30, 60):                            # two step sizes: the t^3 term of a trapezoid needs its step taken to zero
            subprocess.run(["./round_dump", who, "0", "0.1", "120", str(t / n), str(t), "e0.txt", "1.5:10"], cwd=work, env=dict(os.environ, DUMP="e.bin"), check=True, capture_output=True)
            r.append(flux(np.arange(1, 121) * 0.1, np.fromfile(os.path.join(work, "e.bin")).reshape(120, -1, 3)[:, 0, 2], k0) / t)
    a, b = (4 * r[1] - r[0]) / 3, (4 * r[3] - r[2]) / 3
    return (b - a) / (0.03**2 - 0.015**2) / ((4 * a - b) / 3)


p, c = pieces(0.05, 240), pieces(0.1, 120)
k2 = np.arange(o.shape[2]) * q * q
print(f"exact: {len(o)} draws, T by itself: {len(tg)}; pairs' two ways to the first slope agree to {np.abs(p[:, 10][p[:, 0] < 8]).max():.0e}")
print("b/a, flux through k0; flux = a t + b t^3.  Closures: change with dk .1 -> .05 at most in the last digit but one unless shown")
for k0 in (2.5, 3.0, 4.0, 5.0, 6.0):
    w = np.where(k2 < k0 * k0 - 1e-6, 1, np.where(abs(k2 - k0 * k0) < 1e-6, 0.5, 0))
    a, b = -2 * o[:, 1] @ w, -4 * o[:, 2] @ w
    n = len(a)
    j = np.array([(b.sum() - b[i]) / (a.sum() - a[i]) for i in range(n)])
    r, e = b.mean() / a.mean(), np.sqrt((n - 1) / n * ((j - j.mean()) ** 2).sum())
    f = [[flux(z[:, 0], z[:, i], k0) for i in range(1, 8)] for z in (p, c)]
    x, y = ([v / z[0] for v in z[1:]] for z in f)
    E, Lk, Lp, Pk, Pp, A = x
    form, pairs = E + Lk + Lp, E + A + Pk + Pp
    d = max(abs(u - v) for u, v in zip(x, y))
    print(f"k0 {k0}: a exact {a.mean():.3f} +- {a.std(ddof=1) / n**0.5:.3f}, closures {f[0][0]:.3f}")
    print(f"   exact {r:+.2f} +- {e:.2f}")
    print(f"   form  {form:+.2f} = E {E:+.2f}  L_k {Lk:+.2f}  L_partners {Lp:+.2f}         | left out, T on paths  {r - form:+.2f}")
    print(f"   pairs {pairs:+.2f} = E {E:+.2f}  L_k {Pk:+.2f}  L_partners {Pp:+.2f}  A {A:+.2f} | left out, T at places {r - pairs:+.2f}    (grid {d:.3f})")
    T = -4 * tg[:, :, : len(w)] @ w / a.mean()
    s = lambda v: f"{v.mean():+.2f} +- {v.std(ddof=1) / len(v)**0.5:.2f}"
    print(f"   by itself: T at places {s(T[:, 0])}, all single-swirl pieces {s(T[:, 1])}, sum {s(T.sum(1))}")
    if k0 == 4.0:
        print(f"   own programs, viscosity 0: form {own('form', k0):+.2f}, pairs {own('pairs', k0):+.2f}")
