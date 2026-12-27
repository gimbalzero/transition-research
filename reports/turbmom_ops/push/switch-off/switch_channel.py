"""Plane channel with a weight on each class of swirl trios (kernel: switch_channel.cpp).  Units: half height 1, friction speed 1.
Groups of waves along the wall: 0 = streaks and rolls (kx = 0); 1..4 = waves with kx != 0, by wavelength 2 pi/|k| in wall units, longest first.
Classes (each trio without the mean belongs to exactly one; `role` is who carries):
  SS         three streaks/rolls
  SWx        streak + two waves, a wave carries: energy passes between streak and waves
  SWc        the same trios, the streak carries: energy passes between the two waves only
  like_long  three waves of like size (bands differ by at most one), none of the finest band
  like_fine  the same, at least one of the finest band
  far_x      long wave + two short ones (bands differ by two or more), a short one carries: energy passes between long and short
  far_c      the same trios, the long one carries: energy passes between the two short ones only
"""
import ctypes, hashlib, itertools, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
FLAGS = ["-O3", "-march=native", "-mprefer-vector-width=512", "-ffp-contract=fast", "-fno-math-errno", "-w", "-shared", "-fPIC", "-std=c++17"]
CLASSES = ["SS", "SWx", "SWc", "like_long", "like_fine", "far_x", "far_c"]
NB = 5
dp = np.ctypeslib.ndpointer(np.float64, flags="C"); ip = np.ctypeslib.ndpointer(np.int32, flags="C")


def lib(real="double"):
    src = HERE / "switch_channel.cpp"
    h = hashlib.sha256(src.read_bytes() + " ".join(FLAGS).encode() + real.encode()).hexdigest()[:16]
    out = Path(os.environ.get("TURBMOM_BUILD_DIR", Path.home() / ".cache" / "turbmom")) / f"switch_channel_{h}.so"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True); fd, t = tempfile.mkstemp(suffix=".so", dir=out.parent); os.close(fd)
        subprocess.run(["g++", *FLAGS, f"-DREAL={real}", str(src), "-o", t], check=True); os.replace(t, out)
    L = ctypes.CDLL(str(out)); L.ch_new.restype = ctypes.c_void_p
    L.ch_new.argtypes = [ctypes.c_int] * 5 + [ctypes.c_double] * 5 + [dp] * 6
    L.ch_free.argtypes = [ctypes.c_void_p]; L.ch_weights.argtypes = [ctypes.c_void_p, ctypes.c_int, ip, dp, ip]
    L.ch_state.argtypes = [ctypes.c_void_p] + [dp] * 5 + [ctypes.c_int]; L.ch_steps.argtypes = [ctypes.c_void_p, ctypes.c_int]
    L.ch_vel.argtypes = [ctypes.c_void_p, dp]; L.ch_tensors.argtypes = [ctypes.c_void_p, ctypes.c_int, dp]
    return L


def cheb(N):
    """N Gauss-Lobatto points from +1 to -1, first derivative (negative-sum trick), quadrature weights."""
    n = N - 1; th = np.pi * np.arange(N) / n; y = np.sin(np.pi * (n - 2 * np.arange(N)) / (2 * n))
    c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** np.arange(N)
    dy = 2 * np.sin((th[:, None] + th[None]) / 2) * np.sin((th[None] - th[:, None]) / 2)
    D = np.outer(c, 1 / c) / (dy + np.eye(N)); D -= np.diag(D.sum(1))
    w = np.zeros(N); k = np.arange(0, n + 1, 2)
    for j in range(N):
        b = np.where((k == 0) | (k == n), 1.0, 2.0) / (1 - k ** 2.0); w[j] = (b * np.cos(k * th[j])).sum() * (1 if j in (0, n) else 2) / n
    return y, D, w


def classify(a, b, c):
    """Class of the interaction in which group a carries group b and pushes group c; None if it can't occur."""
    t = sorted((a, b, c)); s = t.count(0)
    if s == 3: return "SS"
    if s == 2: return None                                            # two waves with kx = 0 leave the third with kx = 0
    if s == 1: return "SWc" if a == 0 else "SWx"
    if t[2] - t[0] <= 1: return "like_fine" if t[2] == NB - 1 else "like_long"
    return "far_c" if a == t[0] else "far_x"                          # a tie for longest (1,1,3) can't close by more than a sliver: far_c for either


def table(weights):
    """weights: {class: e}, 'all': e for everything.  -> e[a,b,c] on the five groups."""
    e = np.ones((NB,) * 3)
    for a, b, c in itertools.product(range(NB), repeat=3):
        k = classify(a, b, c)
        if k: e[a, b, c] = weights.get(k, weights.get("all", 1.0))
    assert np.array_equal(e, e.transpose(0, 2, 1)); return e


def merge(e):
    """Coarsest union of groups on which e is constant: fewer transforms.  Impossible trios (S,S,W) count as wild."""
    pos = np.array([[[classify(a, b, c) is not None for c in range(NB)] for b in range(NB)] for a in range(NB)])
    part = [[i] for i in range(NB)]
    def val(A, B, C):
        v = {e[a, b, c] for a in A for b in B for c in C if pos[a, b, c]}; return v
    def ok(P): return all(len(val(A, B, C)) <= 1 for A in P for B in P for C in P)
    best = part
    def parts(s):
        if not s: yield []; return
        for p in parts(s[1:]):
            yield [[s[0]]] + p
            for i in range(len(p)): yield p[:i] + [[s[0]] + p[i]] + p[i + 1:]
    for p in parts(list(range(NB))):
        if len(p) < len(best) and ok(p): best = p
    n = len(best); w = np.ones((n,) * 3)
    for i, j, k in itertools.product(range(n), repeat=3):
        v = val(best[i], best[j], best[k])
        if v: w[i, j, k] = v.pop()
    gm = np.zeros(NB, int)
    for i, p in enumerate(best): gm[p] = i
    return gm, w


class Channel:
    def __init__(s, Re, Lx, Lz, Kx, Kz, N, dt, nx=None, nz=None, shift=0.0, real="double", edges=(140.0, 70.0, 35.0)):
        s.p = dict(Re=Re, Lx=Lx, Lz=Lz, Kx=Kx, Kz=Kz, N=N, dt=dt, shift=shift, real=real)
        good = [n for n in range(4, 1000, 2) if _smooth(n)]
        s.nx = nx or next(n for n in good if n > 3 * Kx); s.nz = nz or next(n for n in good if n > 3 * Kz)
        s.y, s.D, s.wq = cheb(N); D2 = s.D @ s.D; Di = D2[1:-1, 1:-1]; lam, V = np.linalg.eig(Di); lam, V = lam.real, V.real
        Vi = np.linalg.inv(V); Q = np.zeros((N, N)); Qi = np.zeros((N, N)); Q[1:-1, 1:-1] = V; Qi[1:-1, 1:-1] = Vi; la = np.full(N, -1.0); la[1:-1] = lam
        s.D2 = D2; s.L = lib(real); s.ax, s.az = 2 * np.pi / Lx, 2 * np.pi / Lz; s.N, s.nm = N, (Kx + 1) * (2 * Kz + 1); s.nu = 1 / Re
        s.h = s.L.ch_new(Kx, Kz, s.nx, s.nz, N, s.ax, s.az, s.nu, dt, shift, s.y, np.ascontiguousarray(s.D), np.ascontiguousarray(D2), Q, Qi, la)
        i, k = np.meshgrid(np.arange(Kx + 1), np.arange(-Kz, Kz + 1), indexing="ij"); s.i, s.k = i.ravel(), k.ravel()
        s.kx, s.kz = s.ax * s.i, s.az * s.k; s.k2 = s.kx ** 2 + s.kz ** 2; s.herm = np.where(s.i == 0, 1.0, 2.0)
        with np.errstate(divide="ignore"): lw = 2 * np.pi / np.sqrt(s.k2) * Re
        s.group = np.where(s.i == 0, 0, 1 + sum((lw < q).astype(int) for q in edges)); s.group[(s.i == 0) & (s.k == 0)] = -1
        s.weights({})

    def weights(s, w, dead=()):
        """w: {class: weight}; dead: groups held at zero (truncated runs)."""
        e = table(w); d = np.isin(s.group, list(dead)).astype(np.int32)
        if np.all(e == 1): s.L.ch_weights(s.h, 0, s.group.astype(np.int32), np.zeros(1), d); s.ng = 0; return
        gm, ww = merge(e); g = np.where(s.group >= 0, gm[np.maximum(s.group, 0)], -1).astype(np.int32); s.ng = len(ww)
        s.L.ch_weights(s.h, s.ng, g, np.ascontiguousarray(ww), d)

    def get(s):
        a = [np.zeros((s.nm, 2, s.N)) for _ in range(3)] + [np.zeros(s.N) for _ in range(2)]; s.L.ch_state(s.h, *a, 0); return a
    def set(s, a): s.L.ch_state(s.h, *[np.ascontiguousarray(q, dtype=float) for q in a], 1)
    def steps(s, n): s.L.ch_steps(s.h, n)
    def vel(s):
        o = np.zeros((3, s.nm, 2, s.N)); s.L.ch_vel(s.h, o); return o[:, :, 0] + 1j * o[:, :, 1]
    def tensors(s, full):
        o = np.zeros((9, s.nm, 2, s.N)); s.L.ch_tensors(s.h, full, o); return (o[:, :, 0] + 1j * o[:, :, 1]).reshape(3, 3, s.nm, s.N)
    def force(s, T):
        """-d_j T_ij, without pressure."""
        return -(1j * s.kx[:, None] * T[:, 0] + T[:, 1] @ s.D.T + 1j * s.kz[:, None] * T[:, 2])

    def from_v_g(s, v, g, U, W=None):
        phi = v @ s.D2.T - s.k2[:, None] * v; f = lambda q: np.stack([q.real, q.imag], 1)
        s.set([f(phi), f(v), f(g), U, np.zeros(s.N) if W is None else W])

    def noise(s, amp, seed, Ub):
        """Random start: smooth divergence-free waves on a plug-like mean of bulk speed Ub."""
        r = np.random.default_rng(seed); y = s.y; v = np.zeros((s.nm, s.N), complex); g = v.copy()
        for m in range(s.nm):
            if s.k2[m] == 0: continue
            a = amp / (1 + (s.k2[m] / 60.0) ** 1.5); c = r.normal(size=(2, 4)) + 1j * r.normal(size=(2, 4))
            v[m] = a * (1 - y ** 2) ** 2 * np.polynomial.chebyshev.chebval(y, c[0]); g[m] = 4 * a * (1 - y ** 2) * np.polynomial.chebyshev.chebval(y, c[1]) * np.sqrt(s.k2[m])
        s._sym(v); s._sym(g); U = Ub * 8 / 7 * (1 - y ** 8) * 9 / 8 * 7 / 8 * 8 / 8; s.from_v_g(v, g, U * Ub / ((U * s.wq).sum() / 2) - s.p["shift"])

    def _sym(s, a):
        K = s.p["Kz"]; a[K] = 0
        for k in range(1, K + 1): a[K - k] = a[K + k].conj()


def _smooth(n):
    for p in (2, 3):
        while n % p == 0: n //= p
    return n == 1
