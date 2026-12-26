"""Form against flow: true averages of a simulated plane channel put into a pair-average closure's own exchange term, beside the exact one
(reports/turbmom_ops/push/exact-check/plan.md).  Research code, a diagnosis: nothing here sets a number of any form.

The simulation (chdns.py) and the bench (v2_bench.py) use other bases.  Sampler turns a state of the first into coefficients c of the second,
for all waves of the box, folded by both mirrors, and adds up per block of time
    R  = <c c^H>
    N  = <n c^H> + h.c.   n = swirls on swirls alone (the plane average is taken out of both factors): the measured triple products
    M  = <m c^H> + h.c.   m = everything the momentary plane average does to the swirls, U(t) and W(t)
so that  M - visc R - R visc + N = d<c c^H>/dt, near zero in a long average.  Pressure needs no term: the basis has no divergence and no slip.
Arrays [block, wave, n, n] as in v2_bench.
"""
import numpy as np

from .v2_bench import RY, Channel, Even, herm

BANDS = (0.0, 10.0, 30.0, 60.0, 1e9)                                     # height bands in wall units, fixed in the plan


class Bare(Channel):
    """the bench channel without its pressure table: several GB that only the fading h needs"""
    def _pressure(self, Nv):
        self.kern = None


class OnDisk(Channel):
    """the bench channel with its pressure table in files instead of memory: the same numbers"""
    class Shelf(dict):
        def __init__(self, where):
            self.where = where

        def __setitem__(self, key, a):
            path = f"{self.where}/{key[0]}_{key[1]}.npy"
            np.save(path, a)
            super().__setitem__(key, np.asarray(np.load(path, mmap_mode="r")))

    @property
    def kern(self):
        return self._kern

    @kern.setter
    def kern(self, _):                                                   # Channel starts its table with an empty dict and fills it array by array
        import tempfile
        self.folder = tempfile.TemporaryDirectory(prefix="kern_", dir=self.scratch)
        self._kern = self.Shelf(self.folder.name)


def bench_for(sim, Nv, threads=4, single=True, pressure=True, scratch=None):
    """a bench channel on exactly the waves of the simulation; scratch: a directory for the pressure table, where memory is short"""
    if scratch is not None:
        OnDisk.scratch = scratch
        return OnDisk(Even(sim.Kx, sim.Kz, sim.Lx, sim.Lz), Nv, sim.nu, threads, single)
    return (Channel if pressure else Bare)(Even(sim.Kx, sim.Kz, sim.Lx, sim.Lz), Nv, sim.nu, threads, single)


class Sampler:
    def __init__(self, sim, ch):
        self.s, self.ch = sim, ch
        ny, nq = len(ch.y), sim.nq
        leg = np.polynomial.legendre.legvander
        back = (leg(ch.y, ny - 1) * ch.w[:, None]).T * (np.arange(ny) + 0.5)[:, None]
        to = leg(sim.y, ny - 1) @ back                                   # polynomials from the bench's heights to the simulation's, exact
        self.f = []
        for s in (0, 1):                                                 # whole gap again: under y -> -y block 0 has u, w even, v odd
            par = RY * (1 - 2 * s)
            full = np.concatenate([ch.f[s], par[None, :, None, None] * ch.f[s][:, :, ::-1]], 2)     # [wave, comp, y, n]
            self.f.append(np.einsum("qy,wcyn->wncq", to, full, optimize=True).conj() * sim.w)
        self.f = [f.reshape(ch.nw, ch.n, 3 * nq) for f in self.f]
        self.lz = np.arange(sim.Kz + 1)

    def coefficients(self, h):
        """amplitudes [3, point, l, m] -> c [sample, block, wave, n], samples: kz and its mirror"""
        out = []
        for sg in (1, -1):
            x = np.moveaxis(h[:, :, sg * self.lz], (2, 3), (0, 1)).copy()                          # [kz, kx, comp, y]
            x[:, :, 2] *= sg
            x = x.reshape(self.ch.nw, -1, 1)
            out.append([(f @ x)[..., 0] for f in self.f])
        c = np.array(out)
        c[:, :, 0] = 0
        return c

    def forces(self):
        """n and m at this instant"""
        s = self.s
        u, o = s.synth(frame=0.0)
        both = np.empty_like(s.H)
        s.lib.chdns_cross(s.plan, *(x.ctypes.data for x in (u, o, both)), 1.0, s.dy.ctypes.data, 1.0, 0, None, None)
        c = self.coefficients(u)
        u[:, :, 0, 0] = o[:, :, 0, 0] = 0
        s.cross(u, o, s.H)                                               # obeys set_classes: a class of trios can be left out here
        return c, self.coefficients(s.H), self.coefficients(both - s.H if s.classes is None else both)

    def add(self, sums):
        """this instant into sums = dict(R, N, M, U, n)"""
        c, n, m = self.forces()
        out = self.outer
        R, N, M = out(c, c), out(n, c), out(m, c)
        U = self.s.basis.chi @ self.s.U
        for k, v in dict(R=R, N=N + herm(N), M=M + herm(M), U=(U + U[::-1]) / 2, n=1).items():
            sums[k] = sums.get(k, 0) + v
        return c

    @staticmethod
    def outer(a, b):
        return np.einsum("tswi,tswj->swij", a, b.conj(), optimize=True) / 2

    def triples(self, c):
        """N alone at this instant, for the classes of trios that are switched on"""
        N = self.outer(self.forces()[1], c)
        return N + herm(N)

    def mean(self, U):
        """profile at the simulation's heights -> the bench's coefficients of the mean"""
        P = np.polynomial.legendre.legvander
        nq = self.s.nq
        at = P(self.ch.y, nq - 1) @ ((P(self.s.y, nq - 1) * self.s.w[:, None]).T @ U * (np.arange(nq) + 0.5))
        return (self.ch.phi.T * self.ch.w) @ at


def exact(ch, Um, R):
    """the exchange a steady flow must have: -(L R + R L^H)"""
    X = ch.linear(Um) @ R
    return -(X + herm(X))


def form(ch, memory, Um, R, nets, part=None, every=10):
    """a closure's exchange Y + Y^H for given U and R, on several nets of ages at once: nets = (ages, list of index lists into them).
    memory: start(ch, Um, R), then step(d) -> G.  part: file that keeps the state after every `every` ages; a later call goes on from it, bit for bit"""
    import os

    from .v2_bench import weights
    ages, sub = nets
    w = [dict(zip(i, weights(ages[i]))) for i in sub]
    Y = [np.zeros_like(R) for _ in sub]
    G, first = memory.start(ch, Um, R), 0
    if part is not None and os.path.exists(part):
        with np.load(part) as z:
            assert np.array_equal(z["ages"], ages) and np.array_equal(z["R"], R)
            first, Y = int(z["j"]) + 1, [y.copy() for y in z["Y"]]
            G = memory.resume({k: z[k] for k in z.files})
    for j in range(first, len(ages)):
        if j:
            G = memory.step(ages[j] - ages[j - 1])
        F, S = ch.partners(G @ R, G)
        y = (F + S @ R) @ herm(G)
        for a, q in zip(Y, w):
            if j in q:
                a += q[j] * y
        if part is not None and j % every == every - 1:
            tmp = str(part) + ".tmp.npz"
            np.savez(tmp, ages=ages, R=R, j=j, Y=np.array(Y), **memory.state())
            os.replace(tmp, part)
    return [y + herm(y) for y in Y]


class Form1c:
    """form 1c's memory, one age at a time: Form1c of v2_bench with nothing stored"""
    def __init__(self, border=1e-6, pool=None, tell=None):
        self.border, self.pool, self.tell = border, pool, tell

    def start(self, ch, Um, R):
        from .v2_bench import empty
        from .v2_bench_cap import Cap
        self.ch, self.R, self.L, self.A = ch, R, ch.linear(Um), empty(ch)
        self.J, self.cap = np.zeros_like(self.A), Cap(R, self.border, self.pool)
        self.G = self.cap.start(empty(ch))
        return self.G

    def step(self, d):
        from .v2_bench import expm, spread
        ch, R, A = self.ch, self.R, self.A
        h = ch.fade(self.J + d / 2 * (A @ R @ herm(A)))
        K = -(h + ch.visc) / 2

        def move(K, A, M, G):
            e = expm(d / 2 * K)
            mid = e @ A
            return np.stack([mid, e @ mid, expm(d * M) @ G], 2)
        both = spread(move, ch.threads, K, A, self.L - h, self.G)
        mid, self.A = both[:, :, 0], both[:, :, 1]
        self.J = self.J + d * mid @ R @ herm(mid)
        self.G = self.cap(both[:, :, 2])
        if self.tell:
            self.tell(self.cap)
        return self.G

    def state(self):
        return dict(A=self.A, J=self.J, G=self.G, maps=self.cap.maps, bad=self.cap.bad, cuts=self.cap.cuts)

    def resume(self, z):
        self.A, self.J, self.G = z["A"], z["J"], z["G"]
        self.cap.maps, self.cap.bad, self.cap.cuts = int(z["maps"]), int(z["bad"]), z["cuts"].tolist()
        return self.G


# ---- what is compared
def tables(ch, N):
    """energy handed to every wave, by height [wave, y half], and the part that feeds <uv> [wave, y half]; both signs of kx, kz counted, both halves of the gap"""
    e = np.einsum("w,swcya,swab,swcyb->wy", ch.mult, ch.f, N, ch.f.conj(), optimize=True).real
    uv = np.einsum("w,swya,swab,swyb->wy", ch.mult, ch.f[:, :, 0], N, ch.f[:, :, 1].conj(), optimize=True).real
    return e * ch.w[:ch.nh] * 2, uv


def banded(ch, e):
    yp = (1 + ch.y[:ch.nh]) / ch.nu
    return np.stack([e[:, (yp >= a) & (yp < b)].sum(1) for a, b in zip(BANDS, BANDS[1:])], 1)


def compare(ch, N, X, low=0.0):
    """N against the exact X: ratio (slope of N on X) and distance (sum |N - X| / sum |X|) for the three questions, and for the whole matrix.
    low: the three questions count heights from y+ = low up only (amendment F: 30); the whole matrix has no heights left out"""
    (e, a), (f, b) = tables(ch, N), tables(ch, X)
    if low:
        on = (1 + ch.y[:ch.nh]) / ch.nu >= low
        e, a, f, b = e * on, a * on, f * on, b * on
    w = ch.w[:ch.nh]                                                     # integral over the height where a sum over cells isn't one already
    q = {"waves": (e.sum(1), f.sum(1), 1.0), "waves and heights": (banded(ch, e), banded(ch, f), 1.0), "feeds uv": (a.sum(0), b.sum(0), w)}
    out = {k: (float((g * n * x).sum() / (g * x * x).sum()), float((g * np.abs(n - x)).sum() / (g * np.abs(x)).sum())) for k, (n, x, g) in q.items()}
    m = ch.mult[None, :, None, None]
    dot = lambda p, r: float((m * (p * r.conj()).real).sum())
    out["whole matrix"] = dot(N, X) / dot(X, X), float(np.sqrt(dot(N - X, N - X) / dot(X, X)))
    return out
