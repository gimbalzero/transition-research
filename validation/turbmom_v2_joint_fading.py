"""Exploration, screen-grade, paper only: three swirls stirred by the same frozen field.  Page with the tests, pushed before the results:
reports/turbmom_ops/pieces/shapes/page.md, part 13"""
import itertools
import os
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from scipy.linalg import expm  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_shapes as shapes  # noqa: E402

STEP, STEPS = 0.75, 16                                                          # up to s = 12


class Box:
    def __init__(self, top):
        m = int(top ** 0.5)
        self.k = np.array([k for k in itertools.product(range(-m, m + 1), repeat=3) if 0 < np.dot(k, k) <= top])
        N, at = len(self.k), {tuple(k): i for i, k in enumerate(self.k)}
        self.e = np.zeros((N, 2, 3))
        for i, k in enumerate(self.k):                                           # two real directions across k, the same for -k
            h = k if tuple(k) > tuple(-k) else -k
            a = np.cross(h, [0.3, 0.5, 0.8]); a /= np.linalg.norm(a)
            self.e[i] = a, np.cross(h, a) / np.linalg.norm(h)
        self.n, self.minus = 2 * N, np.array([at[tuple(-k)] for k in self.k])
        self.b = np.zeros((self.n,) * 3, complex)                                # c_i' = (1/2) b_ijl c_j c_l
        for i, j in itertools.product(range(N), repeat=2):
            l = at.get(tuple(self.k[i] - self.k[j]))
            if l is not None:
                ei, ej, el = self.e[i], self.e[j], self.e[l]
                self.b[2*i:2*i+2, 2*j:2*j+2, 2*l:2*l+2] = -1j * (np.einsum("b,ac->abc", ej @ self.k[i], ei @ el.T) + np.einsum("c,ab->abc", el @ self.k[i], ei @ ej.T))
        k2 = np.sum(self.k ** 2, 1)
        r = k2 ** (-11 / 6); r /= np.sum(2 * r)                                  # mean square speed 1
        self.r = np.repeat(r, 2)
        self.unit = 1 / np.sqrt(np.sum(2 * r * k2))                              # 1 / rms gradient
        flip = np.stack([2 * self.minus, 2 * self.minus + 1], 1).ravel()
        t = np.einsum("ijl,j,l->ijl", self.b[:, flip][:, :, flip], self.r, self.r)
        self.T0 = t + t.transpose(1, 2, 0) + t.transpose(2, 0, 1)
        self.norm = np.sum(abs(self.T0) ** 2)

    def draw(self, rng):
        z = (rng.normal(size=self.n) + 1j * rng.normal(size=self.n)) * np.sqrt(self.r / 2)
        out = z.copy()
        for i, m in enumerate(self.minus):
            if i > m:
                out[2*i:2*i+2] = z[2*m:2*m+2].conj()
        return out

    def motion(self, a, uniform=None):
        K = np.einsum("ijl,l->ij", self.b, a)
        return K if uniform is None else K - 1j * np.diag(np.repeat(self.k @ uniform, 2))

    def follow(self, K):
        G, T, c = expm(STEP * self.unit * K).astype(np.complex64), self.T0.astype(np.complex64), [1.0]
        for _ in range(STEPS):
            for _ in range(3):
                T = np.tensordot(T, G, (0, 1))                                   # each turn acts on one leg and moves it to the end
            c.append(np.vdot(self.T0, T).real / self.norm)
        return np.array(c)


BOX = {}


def job(args):
    top, seeds = args
    box = BOX.setdefault(top, Box(top))
    out = []
    for seed in seeds:
        K = box.motion(box.draw(np.random.default_rng([top, seed])))
        out.append((box.follow(K), box.follow((K - K.conj().T) / 2)))
    return out


def overlap(box, a, u, steps, carried, s=3.0):
    """joint overlap at s with uniform motion u; the stirrer stays where it is, or is carried along by u"""
    dt, G, turn = s * box.unit / steps, np.eye(box.n), np.repeat(box.k @ u, 2)
    for i in range(steps):
        G = expm(dt * box.motion(a * np.exp(-1j * turn * (i + 0.5) * dt) if carried else a, u)) @ G
    T = box.T0
    for _ in range(3):
        T = np.tensordot(T, G, (0, 1))
    return np.vdot(box.T0, T).real / box.norm


def carried_check():
    box, rng = Box(3), np.random.default_rng(1)
    a, u = box.draw(rng), 5 * np.array([1, 0.4, -0.3]) / np.linalg.norm([1, 0.4, -0.3])
    return overlap(box, a, 0 * u, 1, False), overlap(box, a, u, 1, False), overlap(box, a, u, 200, True), overlap(box, a, u, 400, True), overlap(box, 0 * a, u, 1, False)


def uniform_check():
    box, rng = Box(3), np.random.default_rng(1)
    worst, single = 0, 0
    M = 200
    for i in range(M):
        a, u = box.draw(rng), 5 * rng.normal(size=3) / np.sqrt(3)
        if i < 5:
            worst = max(worst, abs(overlap(box, a, 0 * u, 1, False) - overlap(box, a, u, 1, False)))
        single = single + expm(0.25 * box.unit * box.motion(0 * a, u)) / M
    T = box.T0
    for _ in range(3):
        T = np.tensordot(T, single, (0, 1))
    return worst, np.vdot(box.T0, T).real / box.norm


def stretching_outside(n):
    shapes.rng = np.random.default_rng(6)
    L, out = shapes.Layer(n), []
    for k in (np.array([0.0, 1.0]), np.array([1.0, 0.0]), np.array([0.7, 1.1])):
        v = L.swirl(k); wv = L.curl(k, v)
        for p in (np.array([0.8, 0.5]), np.array([-1.1, 0.9])):
            a = L.swirl(p); wa, q = L.curl(p, a), k + p
            rate = np.einsum("iy,ijy->jy", wa, L.grad(k, v)) + np.einsum("iy,ijy->jy", wv, L.grad(p, a))
            div = np.einsum("iiy->y", L.grad(q, rate))
            fixed = rate - L.grad0(q, L.poisson(np.sqrt(q @ q), div))
            out.append(np.abs(fixed[:, L.out]).max() / np.abs(fixed[:, L.inside]).max())
    return min(out), max(out)


if __name__ == "__main__":
    w, s = uniform_check()
    print(f"J1. uniform stirring: joint overlap changes by {'less' if w < 1e-10 else 'MORE'} than 1e-10 (largest change at s = 3, five draws: {w:.2f}); three separate averages at s = 0.25 keep {s:.3f}")
    print("    why, one draw at s = 3: no uniform motion {:.4f}; with it, stirrer left in place {:.4f}; stirrer carried along {:.4f}, {:.4f} (200, 400 steps); no stirrer {:.4f}".format(*carried_check()))
    times = STEP * np.arange(STEPS + 1)
    print("J2, J3. overlap c(s), averaged over draws (in brackets: over the first half of them); median draw")
    with Pool(4) as pool:
        for top, draws in ((3, 1600), (5, 80)):
            res = [x for part in pool.map(job, [(top, range(i, draws, 20)) for i in range(20)]) for x in part]
            for which, name in enumerate(("exact motion", "energy-conserving half")):
                c = np.array([x[which] for x in res])
                m, h, med = c.mean(0), c[: draws // 2].mean(0), np.median(c, 0)
                area = lambda e: np.trapezoid(m[: e + 1], times[: e + 1])
                print(f"   |k|^2 <= {top}, {name}, {draws} draws")
                for i in (1, 2, 4, 8, 12, 16):
                    print(f"      s {times[i]:5.2f}: {m[i]:7.2f} ({h[i]:.2f});  median {med[i]:.2f}")
                print(f"      area to 6: {area(8):.2f}, to 12: {area(16):.2f}")
    for n in (36, 48):
        lo, hi = stretching_outside(n)
        print(f"J4. stretching made divergence-free, {n} points: vorticity rate outside over inside, six pairs: {lo:.3f} to {hi:.3f}")
