"""Form 1b in the alive test (reports/turbmom_ops/pieces/exact_motion/page.md, test 3): the eighth form with every correlation coefficient between now and then held at one or below.
Research code, screen-grade.  Base program: v2_alive.py, class Kept; the only new thing is the cap.

S = G R(s) G^H, what survives of the motion a swirl had at age s, is kept beside T for every age.  With the averages R of now, M is the positive map with
M S M = R^1/2 min(1, R^-1/2 S R^-1/2) R^1/2 that moves the swirls least in energy; M <= 1.  It acts on every leg of T.
Each leg is also kept across its wave vector of now: the base class lets a part along k in at second order in the step when k moves, and the exchange then
makes energy at that order."""
import ctypes
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from .v2_alive import Box, Kept, dag, expm3, net, proj, step

I2 = np.eye(2)
CODE = r"""
#include <complex.h>
typedef double complex z;
/* T[age, triad, a, b, c] -> g_a T g_b T g_c T: each leg by its wave's 3 x 3 matrix G[age, wave] */
void legs(long ages, long waves, long tri, const long *w, const z *G, const z *T, z *out) {
  for (long m = 0; m < ages; m++) for (long n = 0; n < tri; n++) {
    const z *g[3], *t = T + 27 * (m * tri + n);
    z *o = out + 27 * (m * tri + n), u[27], v[27];
    for (int i = 0; i < 3; i++) g[i] = G + 9 * (m * waves + w[3 * n + i]);
    for (int x = 0; x < 3; x++) for (int r = 0; r < 9; r++) u[9 * x + r] = g[0][3 * x] * t[r] + g[0][3 * x + 1] * t[9 + r] + g[0][3 * x + 2] * t[18 + r];
    for (int x = 0; x < 3; x++) for (int y = 0; y < 3; y++) for (int r = 0; r < 3; r++)
      v[9 * x + 3 * y + r] = g[1][3 * y] * u[9 * x + r] + g[1][3 * y + 1] * u[9 * x + 3 + r] + g[1][3 * y + 2] * u[9 * x + 6 + r];
    for (int x = 0; x < 9; x++) for (int r = 0; r < 3; r++) o[3 * x + r] = g[2][3 * r] * v[3 * x] + g[2][3 * r + 1] * v[3 * x + 1] + g[2][3 * r + 2] * v[3 * x + 2];
  }
}
"""
LIB, THREADS = None, 4


def compiled():
    global LIB
    if LIB is None:
        with tempfile.TemporaryDirectory() as d:
            with open(d + "/legs.c", "w") as f:
                f.write(CODE)
            subprocess.run(["gcc", "-O3", "-fcx-limited-range", "-shared", "-fPIC", "-o", d + "/legs.so", d + "/legs.c"], check=True)
            LIB = ctypes.CDLL(d + "/legs.so")
    return LIB


def across(k):
    """two unit vectors across each wave as columns, [wave, 3, 2]; the same for k and -k"""
    s = k * np.where(k[:, 2] != 0, np.sign(k[:, 2]), np.where(k[:, 1] != 0, np.sign(k[:, 1]), np.sign(k[:, 0])))[:, None]
    a = np.cross(s, np.array([0.31, 0.52, 0.79]))
    a = a / np.linalg.norm(a, axis=1)[:, None]
    return np.stack([a, np.cross(s, a) / np.linalg.norm(s, axis=1)[:, None]], 2)


def least_map(R, S, floor):
    """2 x 2; R [wave], S [age, wave].  M as above without any inverse of S; largest squared coefficient; largest M before it is held at one"""
    e, v = np.linalg.eigh(R)
    e = np.maximum(e, floor)
    a, b = (v * np.sqrt(e)[:, None]) @ dag(v), (v / np.sqrt(e)[:, None]) @ dag(v)
    w, u = np.linalg.eigh(b @ S @ b)
    w, c = np.maximum(w, 0), a @ u
    allowed = (c * np.minimum(1, w)[..., None, :]) @ dag(c)
    ds, dc = (np.maximum(x.prod(-1) * e.prod(-1), 1e-300) for x in (w, np.minimum(1, w)))
    adj = np.stack([S[..., 1, 1], -S[..., 0, 1], -S[..., 1, 0], S[..., 0, 0]], -1).reshape(S.shape)
    Z = adj / np.sqrt(ds)[..., None, None] + allowed / np.sqrt(dc)[..., None, None]
    dz = 2 + np.einsum("...ab,...ba->...", S, allowed).real / (np.sqrt(ds) * np.sqrt(dc))
    M = np.where((w[..., -1] > 1)[..., None, None], ((dc / ds) ** 0.25 / np.sqrt(dz))[..., None, None] * Z, I2)
    f = (abs(M) ** 2).sum((-1, -2))
    size = np.sqrt(f / 2 + np.sqrt(np.maximum(f ** 2 / 4 - abs(np.linalg.det(M)) ** 2, 0)))
    return M / np.maximum(size, 1)[..., None, None], w.max(), size.max()


class Capped(Kept):
    """twin=True also carries a correlation with the same averages but never capped, for the share"""
    def __init__(self, ages, twin=False):
        super().__init__(ages)
        self.twin, self.share, self.top, self.size, self.leak = twin, [], 0.0, 0.0, 0.0

    def begin(self, box, dt):
        super().begin(box, dt)
        self.S = np.zeros((self.J, box.W, 3, 3), complex)
        self.first_of = np.minimum(np.arange(box.W), box.mirror)
        self.flip = self.first_of != np.arange(box.W)
        self.M = None
        if self.twin:
            self.free = self.T.copy()

    def cap(self, R, k):
        """one map per age and wave, computed once for each mirror pair"""
        E = across(k)
        i = np.where(~self.flip)[0]
        e, Et = E[i], np.swapaxes(E[i], 1, 2)
        total = max(np.einsum("waa->", R).real, 1e-300)
        m, c, s = least_map(Et @ (R[i] / total) @ e, Et @ (self.S[:, i] / total) @ e, 1e-15 / self.box.W)
        self.top, self.size = max(self.top, c), max(self.size, s)
        M = np.empty_like(self.S)
        M[:, i] = e @ m @ Et
        j = np.where(self.flip)[0]
        M[:, j] = M[:, self.box.mirror[j]].conj()
        return M

    def legs(self, G, T):
        """the ages are shared among threads; each age is computed alone, so their number doesn't change a digit"""
        G, T = np.ascontiguousarray(G, dtype=complex), np.ascontiguousarray(T)
        tri, out, lib = np.ascontiguousarray(self.box.tri, dtype=np.int64), np.empty_like(T), compiled()
        ptr, n = (lambda x: x.ctypes.data_as(ctypes.c_void_p)), len(T)

        def some(i, j):
            lib.legs(*(ctypes.c_long(v) for v in (j - i, G.shape[1], T.shape[1])), ptr(tri), ptr(G[i:j]), ptr(T[i:j]), ptr(out[i:j]))
        cut = np.linspace(0, n, min(THREADS, n) + 1).astype(int)
        with ThreadPoolExecutor(THREADS) as pool:
            list(pool.map(some, cut[:-1], cut[1:]))
        return out

    def exchange(self, R, k):
        if self.first:
            return np.zeros_like(R)
        B, self.M = self.box.coef(k), self.cap(R, k)
        self.held = self.legs(self.M, self.T)
        new = 0.5 * self.box.source(B, R)
        I = self.dt * (new + self.held.sum(0))
        if self.twin:
            part = lambda I: np.concatenate([np.einsum("tdbc,tabc->tad", B[0], I), np.einsum("tdca,tabc->tbd", B[1], I), np.einsum("tdab,tabc->tcd", B[2], I)])
            size = lambda x: np.linalg.norm(x, axis=(1, 2)).sum()
            x, y = part(I), part(self.dt * (new + self.legs(proj(k)[None] + 0j, self.free.sum(0)[None])[0]))
            self.last_share = size(x - y) / max(size(y), 1e-300)
        N = self.box.receive(B, I)
        e = np.einsum("waa->w", N).real
        self.leak = max(self.leak, abs(e.sum()) / max(abs(e).sum(), 1e-300))  # energy the exchange makes
        return N

    def advance(self, R, k, kmid, dt):
        """called after exchange(R, k) with the same R: the cap found there is kept, then everything ages by one step"""
        b = self.box
        F, P = b.curve(R, k, self.s)[1], proj(kmid)
        G = expm3(dt * (b.linear(kmid)[None] - P @ F @ P))
        T, S = (self.T, self.S) if self.first else (self.held, self.M @ self.S @ dag(self.M))
        new = b.source(b.coef(k), R)[None]
        w = 0.5 if self.first else 1.0
        self.T = self.legs(G, np.concatenate([w * new, T[:-1]]))
        if self.twin:
            self.free = self.legs(G, np.concatenate([w * new, self.free[:-1]]))
            if not self.first:
                self.share.append(self.last_share)
        self.S = G @ np.concatenate([R[None], S[:-1]]) @ dag(G)
        self.first = False

    def remap(self, m):
        super().remap(m)
        if self.twin:
            keep, self.T = self.T, self.free
            super().remap(m)
            self.free, self.T = self.T, keep
        self.S = np.where(m["wave"][None, :, None, None] >= 0, self.S[:, m["wave"]], 0)

    def scale(self, c):
        raise NotImplementedError("S goes with c^(2/3) of T; not needed in this test")


def progress_file(**case):
    """where a run keeps its progress when nothing else is said"""
    d = os.path.join(tempfile.gettempdir(), "turbmom_progress")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "capped_" + "_".join("%s%s" % x for x in sorted(case.items())) + ".npz")


def run(save="default", K=2.5, nu=0.01, dt=0.05, memory=10, E0=0.1, cycles=20, stop=None, form=None, every=True):
    """test 2b's flow (validation/turbmom_v2_alive_shear.py, claude/piece-wall): round start, shear S = 1, net put back every S t = 2.
    Everything is saved after each S t = 2 and taken up again from there, unless save=None; stop: leave after that many cycles.
    every: a swirl is faded by every stirrer in the box, as the form is written, not only where the third wave is in the box too.
    Returns rows (S t, uu, vv, ww, uv, viscous loss, energy dropped), lowest eigenvalue over the mean energy per wave, share per step, (largest M before it is held, largest energy error of the exchange), a note"""
    k, tri, m = net(K)
    b = Box(k, tri, nu, 1.0)
    b.every = every
    f = form or Capped(int(round(memory / dt)), twin=True)
    f.begin(b, dt)
    names = [n for n in ("T", "S", "free", "watch") if hasattr(f, n)]
    for x in ("share", "top", "size", "leak"):
        if not hasattr(f, x):
            setattr(f, x, [] if x == "share" else 0.0)                    # a form without a cap
    n = int(round(2 / dt))
    R = proj(k) * ((k * k).sum(1) <= 4 + 1e-9)[:, None, None] + 0j
    R *= 2 * E0 / np.trace(R, axis1=1, axis2=2).real.sum()
    rows, low, dropped, at, note = [], 0.0, 0.0, 0, ""
    key = np.array([K, nu, dt, memory, E0, every], float)
    if save == "default":
        save = progress_file(form=type(f).__name__, K=K, nu=nu, dt=dt, memory=memory, E0=E0, every=every)
    if save and os.path.exists(save):
        with np.load(save) as z:
            assert np.array_equal(z["key"], key), "saved progress belongs to another case"
            R, rows, low, dropped, at = z["R"], [tuple(x) for x in z["rows"]], float(z["low"]), float(z["dropped"]), int(z["at"])
            f.first, f.share, f.top, f.size, f.leak = False, list(z["share"]), float(z["top"]), float(z["size"]), float(z["leak"])
            for x in names:
                setattr(f, x, z[x])
    while at < (cycles if stop is None else min(stop, cycles)):
        for i in range(n):
            q, k2 = np.einsum("waa->a", R).real, (b.at(i * dt) ** 2).sum(1)
            low = min(low, np.linalg.eigvalsh(R).min() / (q.sum() / b.W))
            rows.append((at * 2 + i * dt, *q, R[:, 0, 1].sum().real, nu * (k2 * np.einsum("waa->w", R).real).sum(), dropped))
            R, _ = step(b, f, R, i * dt, dt)
            if not np.isfinite(R).all() or abs(R).max() > 1e4:
                return np.array(rows), low, np.array(f.share), (f.size, f.leak), "blew up at S t = %.2f" % (at * 2 + i * dt)
        e = np.einsum("waa->", R).real / 2
        R = np.where(m["wave"][:, None, None] >= 0, R[m["wave"]], 0)
        dropped += e - np.einsum("waa->", R).real / 2
        f.remap(m)
        at += 1
        if save:
            np.savez(save + ".new.npz", key=key, R=R, rows=np.array(rows), low=low, dropped=dropped, at=at, share=np.array(f.share), top=f.top, size=f.size, leak=f.leak, **{x: getattr(f, x) for x in names})
            os.replace(save + ".new.npz", save)
    return np.array(rows), low, np.array(f.share), (f.size, f.leak), note
