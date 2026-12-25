"""Exploration, screen-grade, paper only: eighth form with its own fading, and no correlation coefficient between now and then above one (route 1).
Page with the test, pushed before the results: reports/turbmom_ops/pieces/exact_motion/page.md (test 2).   Usage: [output of all cases] or  --case kind stretch turn step time"""
import ctypes
import subprocess
import sys
import tempfile
import time as clock
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.linalg import expm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_nothing_to_give as V  # noqa: E402

N, I2, ti, tj, tl = V.N, V.I2, V.ti, V.tj, V.tl
H = lambda x: x.conj().swapaxes(-1, -2)
FLOOR = 1e-15


def roots(R):
    w, v = np.linalg.eigh(R)
    w = np.maximum(w, FLOOR / N)
    return (v * np.sqrt(w)[:, None]) @ H(v), (v / np.sqrt(w)[:, None]) @ H(v)


def hold(R, S):
    """M with M S M^H <= R: canonical correlation coefficients above one are set to one.  S: ages x waves x 2 x 2"""
    a, b = roots(R)
    w, v = np.linalg.eigh(b @ S @ b)
    return a @ (v * np.minimum(1, 1 / np.sqrt(np.maximum(w, 1e-300)))[..., None, :]) @ H(v) @ b, w.max()


CODE = r"""
#include <complex.h>
typedef double complex z;
static inline void slots(const z *a, const z *b, const z *c, const z *t, z *o) {
  z u[8], v[8];
  for (int x = 0; x < 2; x++) for (int r = 0; r < 4; r++) u[4 * x + r] = a[2 * x] * t[r] + a[2 * x + 1] * t[4 + r];
  for (int x = 0; x < 2; x++) for (int y = 0; y < 2; y++) for (int r = 0; r < 2; r++) v[4 * x + 2 * y + r] = b[2 * y] * u[4 * x + r] + b[2 * y + 1] * u[4 * x + 2 + r];
  for (int x = 0; x < 4; x++) for (int r = 0; r < 2; r++) o[2 * x + r] = c[2 * r] * v[2 * x] + c[2 * r + 1] * v[2 * x + 1];
}
/* keep = 1: every age; keep = 0: only the sum over ages with weights w */
void push(long ages, long waves, long tri, const long *i, const long *j, const long *l, const z *G, const z *T, const double *w, long keep, z *out) {
  z o[8];
  for (long m = 0; m < ages; m++) for (long n = 0; n < tri; n++) {
    const z *g = G + 4 * m * waves;
    slots(g + 4 * i[n], g + 4 * j[n], g + 4 * l[n], T + 8 * (m * tri + n), keep ? out + 8 * (m * tri + n) : o);
    if (!keep) for (int x = 0; x < 8; x++) out[8 * n + x] += w[m] * o[x];
  }
}
"""
with tempfile.TemporaryDirectory() as _d:
    (Path(_d) / "push.c").write_text(CODE)
    subprocess.run(["gcc", "-O3", "-fcx-limited-range", "-shared", "-fPIC", "-o", _d + "/push.so", _d + "/push.c"], check=True)
    LIB = ctypes.CDLL(_d + "/push.so")
LONGS = [np.ascontiguousarray(x, dtype=np.int64) for x in (ti, tj, tl)]


def push(G, T, w=None):
    """each slot of T by its wave's operator, for all ages at once; the same three operators as V.push.  With weights w: only the sum over ages"""
    G, T = np.ascontiguousarray(G, dtype=complex), np.ascontiguousarray(T)
    out = np.empty_like(T) if w is None else np.zeros(T.shape[1:], complex)
    ptr = lambda x: x.ctypes.data_as(ctypes.c_void_p)
    LIB.push(*(ctypes.c_long(v) for v in (len(G), N, len(ti))), *map(ptr, LONGS), ptr(G), ptr(T), ptr(np.ones(len(G)) if w is None else w),
             ctypes.c_long(w is None), ptr(out))
    return out


STIR = np.einsum("kp,kpa,kpb,kpc,kpd->kabpcd", V.W2, V.pF, V.pF, V.kF, V.kF, optimize=True).reshape(4 * N, 4 * N)


def fading(R, n, ds):
    """V.fading with its sum over stirrers as one matrix"""
    A, h, out, Rr = np.broadcast_to(I2, (N, 2, 2)).copy(), np.zeros((N, 2, 2)), [], R.real
    for _ in range(n):
        d = ds * (STIR @ (A @ Rr @ A.transpose(0, 2, 1)).ravel()).reshape(N, 2, 2)
        X = ds / 2 * (h + d / 2)
        out.append(h + d / 2); h = h + d
        Y = I2 + X / 2                                                   # 2 x 2 inverse written out
        inv = np.stack([Y[:, 1, 1], -Y[:, 0, 1], -Y[:, 1, 0], Y[:, 0, 0]], 1).reshape(N, 2, 2) / (Y[:, 0, 0] * Y[:, 1, 1] - Y[:, 0, 1] * Y[:, 1, 0])[:, None, None]
        A = inv @ (A - X / 2 @ A)
    return np.array(out)


def integral(T, ds):
    return V.parts(ds * (T.sum(0) - T[0] / 2 - T[-1] / 2))


def run(job):
    kind, stretch, turn, ds, time, rule = job
    n, L = int(round(10 / ds)), V.P.linear(stretch, turn)
    E = np.array([expm(l * ds / 2) for l in L])
    move = lambda R: E @ R @ H(E)
    R = V.start(kind)
    T, S = np.zeros((n + 1, len(ti), 2, 2, 2), complex), np.zeros((n + 1, N, 2, 2), complex)
    T[0], S[0] = V.source(R), R
    free = T.copy() if rule else None                                    # same history of R, never clipped
    w = np.full(n, ds); w[-1] = ds / 2                                   # trapezoid over the ages 1..n; age 0 has ds/2
    low, energy, share, held, x = np.inf, 0.0, [], [], integral(T, ds)
    size = lambda x: max(np.linalg.norm(x, axis=(1, 2)).sum(), 1e-300)
    for _ in range(int(round(time / ds))):
        energy = max(energy, abs(np.einsum("naa->", x).sum()) / size(x))
        if rule:
            y = integral(free, ds)
            share.append(size(x - y) / size(y))
        G = V.exp2(ds * (L - fading(R, n, ds)))
        S1, M = G @ S[:-1] @ H(G), np.broadcast_to(I2, G.shape)
        new = move(R) + ds * V.total(x)
        for _ in range(2):                                               # exchange at mid-step; the rule read at the end of the step
            Rn = move(new)
            if rule:
                M = hold(Rn, S1)[0]
            xn = V.parts(ds / 2 * V.source(Rn) + push(M @ G, T[:-1], w))
            new = move(R) + ds / 2 * V.total(x + xn)
        R = move(new)
        if rule:
            M, c = hold(R, S1); held.append(c)
            free[1:] = push(G, free[:-1])
        g = np.einsum("naa->", R).real
        if not np.isfinite(g) or g <= 0 or abs(R).max() > 1e3:
            return -np.inf, energy, [np.nan], 0
        R = R / g
        T[1:], S[1:] = push(M @ G, T[:-1]) / g ** 1.5, M @ S1 @ H(M) / g
        T[0], S[0] = V.source(R), R
        if rule:
            free[1:] /= g ** 1.5; free[0] = T[0]
        x = integral(T, ds)
        low = min(low, np.linalg.eigvalsh(R).min() * N)
    k = int(round(5 / ds))
    return low, energy, [100 * np.mean(share[i:i + k]) for i in range(0, len(share), k)] if rule else [], np.mean(np.array(held) > 1 + 1e-9) if rule else 0


FLOWS = [(0.3, 0), (1, 0), (3, 0), (0, 1), (0, 3), (0, 10), (1, 3), (3, 3), (3, 10)]
CASES = [(kind, *f, 20) for kind in ("round", "one-component") for f in FLOWS] + [("nearly largest", 0, 0, 20), ("nearly largest", 1, 3, 20), ("round", 1, 3, 60)]
STEPS = (0.1, 0.05)


def jobs():
    return [(k, a, b, ds, t, rule) for ds in STEPS[::-1] for (k, a, b, t) in sorted(CASES, key=lambda c: -c[3]) for rule in (True, False)]


def report(out):
    ok, bare = [True] * 4, 0
    for (k, a, b, t) in CASES:
        c, f = out[(k, a, b, STEPS[0], t, True)], out[(k, a, b, STEPS[1], t, True)]
        n = out[(k, a, b, STEPS[1], t, False)]
        wc, wf = max(c[2]), max(f[2])
        print("%-14s %3g/%-2g to %d: without the rule %8.1e   with it %8.1e %8.1e   share, largest window %5.1f%% %5.1f%%   windows: %s"
              % (k, a, b, t, n[0], c[0], f[0], wc, wf, " ".join("%.0f" % v for v in f[2])))
        ok[0] &= f[0] > -1e-3 and (f[0] > c[0] / 3 or min(f[0], c[0]) > -1e-9)
        ok[1] &= max(c[1], f[1]) < 1e-12
        bare += n[0] < -1e-2
        ok[3] &= wf < 10 and wc < 10 and abs(wf - wc) <= 0.2 * max(wf, wc)
    ok[2] = bare >= 3
    for n, (o, t) in enumerate(zip(ok, ("never negative, up to an error that shrinks with the step", "exchange makes no energy", "not empty: at least three cases fail without the rule",
                                       "share below 10% in every window, steps agree")), 1):
        print("(M%d) %s:" % (n, t), "holds" if o else "FAILS")


if __name__ == "__main__":
    if "--case" in sys.argv:
        k, a, b, ds, t = sys.argv[sys.argv.index("--case") + 1:][:5]
        t0 = clock.time()
        for rule in (True, False):
            print(rule, run((k, float(a), float(b), float(ds), float(t), rule)), "%.0f s" % (clock.time() - t0))
    else:
        with ProcessPoolExecutor(4) as ex:
            J = jobs()
            report(dict(zip(J, ex.map(run, J))))
