"""Form 1c without its cap, and simpler rivals, in the sheared box: answers of single swirls and of trios to a nudge given when the shear begins.
Every wave of the box has its own 3x3 answer G; nothing is assumed round but the start.  Plane fixed: U_x = S y.
  dG_k/dt = [L_k(t) - nu k(t)^2 - P h_k P] G,  h_k = 2 sum_p (k.[int_0^t A_p R_p(t) A_p^T dr].k) p p^T/|k+p|^2,  dA_p/dr = -(1/2) P (h_p(r) + nu p^2) A_p      (all waves at time t)
Ways to carry the shear:
  '1c'     as written; the stirrers' averages R_p(t) follow exact linear motion from their round start (exchange left out of their change)
  '1cX'    as written, the exchange included in the change of R_p at first order in S (partners.py): this is form 1c
  '1cR0'   as 1c, stirrers kept round (for the size of that choice)
  'size'   legs move by exact linear motion; the rate of forgetting is the unsheared one of the wave's present size, the same in all directions
  'label'  the same with the rate of the wave's size at birth"""
import ctypes, hashlib, os, subprocess
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
P_ = lambda a: a.ctypes.data_as(ctypes.c_void_p)
BIT = {"Q1": 1, "Q2": 2, "A": 4, "B": 8, "H": 16, "S": 32}
EDGE = {"Q1": (0.5, 2.5), "Q2": (2.5, 5.0), "A": (5.0, 8.0), "B": (8.0, 12.7), "H": (5.0, 12.7), "S": (16.0, 32.0)}
TRIOS = {"L": ("B", [("H", "Q1"), ("Q1", "H")]), "M": ("B", [("H", "Q2"), ("Q2", "H")]), "E": ("B", [("H", "H")]), "S": ("S", [("A", "S"), ("S", "A")])}


def lib():
    s = HERE / "sheo.cpp"; so = Path(os.environ.get("TMPDIR", "/tmp")) / ("sheo_%s.so" % hashlib.md5(s.read_bytes()).hexdigest()[:10])
    if not so.exists(): subprocess.check_call(["g++", "-O3", "-march=native", "-mprefer-vector-width=512", "-ffast-math", "-fopenmp", "-shared", "-fPIC", str(s), "-o", str(so)])
    return ctypes.CDLL(str(so))


def expm(M):
    """exp of many 3x3 matrices: series after four halvings"""
    M = M / 16; E = np.eye(3) + M; T = M
    for j in range(2, 9): T = T @ M / j; E = E + T
    for _ in range(4): E = E @ E
    return E


MIR = np.array([[1, -1, -1], [-1, 1, 1], [-1, 1, 1.]])                                  # reflection x -> -x: turns +S into -S


class Sheory:
    def __init__(self, N, nu):
        self.lib = lib(); self.nu = nu; self.K2 = K2 = int((N / 3)**2 + 1e-9); M = self.M = int(np.sqrt(K2) + 1e-9); r = np.arange(-M, M + 1)
        l = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3); q = (l * l).sum(1); o = (q > 0) & (q <= K2); self.id = np.full(len(l), -1, np.int32); self.id[o] = np.arange(o.sum())
        self.l = l[o].astype(np.int32); self.q = q[o]; self.n = len(self.l); k = np.sqrt(self.q); self.cls = sum(BIT[b] * ((k >= a) & (k < c)) for b, (a, c) in EDGE.items()).astype(np.int32)
        x, y, z = self.l.T; rep = ((z > 0) & ((x > 0) | ((x == 0) & (y >= 0)))) | ((z == 0) & ((x > 0) | ((x == 0) & (y > 0))))        # one of each four: k -> -k and z -> -z
        self.rep = np.nonzero(rep)[0]; W = 2 * M + 1; at = lambda v: self.id[((v[:, 0] + M) * W + v[:, 1] + M) * W + v[:, 2] + M]
        self.src = np.empty(self.n, int); self.flip = np.ones((self.n, 3, 3)); lr = self.l[self.rep]; F = np.ones((3, 3)); F[:2, 2] = F[2, :2] = -1; c = np.zeros(self.n, int)
        for s, f in (((1, 1, -1), F), ((-1, -1, 1), F), ((-1, -1, -1), None), ((1, 1, 1), None)):
            j = at(lr * np.array(s)); self.src[j] = np.arange(len(self.rep)); self.flip[j] = F if f is not None else 1.0; c[j] = 1
        assert c.all(); self.mult = np.bincount(self.src, minlength=len(self.rep)).astype(np.float32); self.cnt = np.bincount(self.q, minlength=K2 + 1)
        self.kr = lr.astype(float); self.mir = self.src[at(lr * np.array([-1, 1, 1]))]; self.mflip = self.flip[at(lr * np.array([-1, 1, 1]))]

    full = lambda self, X: X[self.src] * self.flip                                   # from one of four waves to all

    def waves(self, S, t, k0): k = k0.astype(float).copy(); k[:, 1] -= S * t * k[:, 0]; return k

    @staticmethod
    def proj(k): return np.eye(3) - k[:, :, None] * k[:, None, :] / (k**2).sum(1)[:, None, None]

    def h(self, k, kall, B):
        """B on the quarter; answer on the quarter, made perpendicular"""
        b = self.full(B); b = np.stack([b[:, 0, 0], b[:, 1, 1], b[:, 2, 2], b[:, 0, 1], b[:, 0, 2], b[:, 1, 2]]).astype(np.float32); o = np.zeros((len(k), 6))
        self.lib.hsum(len(k), P_(np.ascontiguousarray(k, np.float32)), self.n, P_(np.ascontiguousarray(kall.T, np.float32)), P_(b), P_(o)); P = self.proj(k); m = o[:, [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(-1, 3, 3)
        return P @ m @ P

    def lin(self, k, S):
        """shear with its pressure, on a wave k"""
        L = 2 * S * (k * k[:, :1])[:, :, None] * np.array([0, 1, 0]) / (k**2).sum(1)[:, None, None]; L[:, 0, 1] -= S; return L

    def fading(self, S, t, R, k, P):
        """h_k at age t[-1], everything taken at the present moment"""
        kall = self.waves(S, t[-1], self.l); k2 = (k**2).sum(1)[:, None, None]; A = P.copy(); I = np.zeros_like(A); f = A @ R @ A.transpose(0, 2, 1); h = np.zeros_like(A); hp = h; dr = t[1] - t[0] if len(t) > 1 else 0
        for i in range(len(t) - 1):
            g = 2 * h - hp if i else h                                                # guess, then one evaluation, then the mean
            a = expm(-dr / 2 * ((h + g) / 2 + self.nu * k2 * P)) @ A; fa = a @ R @ a.transpose(0, 2, 1); J = I + dr / 2 * (f + fa); hn = self.h(k, kall, J)
            A = expm(-dr / 2 * ((h + hn) / 2 + self.nu * k2 * P)) @ A; fn = A @ R @ A.transpose(0, 2, 1); I = I + dr / 2 * (f + fn); f = fn; hp, h = h, hn
        return h

    def rates0(self, U, t):
        """unsheared forgetting h(k2, t), as a smooth function of size (mean over waves of one length)"""
        k = self.kr; P = self.proj(k); r = U[self.q[self.rep]][:, None, None] * P; o = np.zeros((len(t), self.K2 + 1)); A = P.copy(); q = self.q[self.rep]; m = np.bincount(q, self.mult, self.K2 + 1); h = hp = np.zeros_like(P); I = 0 * P; f = r; dr = t[1] - t[0]; self.H0 = [h]
        k2 = q[:, None, None]
        for i in range(len(t) - 1):
            g = 2 * h - hp if i else h; a = expm(-dr / 2 * ((h + g) / 2 + self.nu * k2 * P)) @ A; J = I + dr / 2 * (f + a @ r @ a.transpose(0, 2, 1)); hn = self.h(k, self.l.astype(float), J)
            A = expm(-dr / 2 * ((h + hn) / 2 + self.nu * k2 * P)) @ A; fn = A @ r @ A.transpose(0, 2, 1); I = I + dr / 2 * (f + fn); f = fn; hp, h = h, hn; self.H0.append(h)
            o[i + 1] = np.bincount(q, self.mult * np.trace(h, axis1=1, axis2=2) / 2, self.K2 + 1) / np.maximum(m, 1)
        return o

    def answers(self, U, S, t, way, H=None, part=None):
        """G[t, quarter, 3, 3]; U = energy of a wave by its squared label; H = rates0(U, t) for the last two ways"""
        k0 = self.kr; q = self.q[self.rep]; P0 = self.proj(k0); G = [P0]; dt = t[1] - t[0]; old = None; has = np.nonzero(self.cnt)[0][1:]; Rl = expm(np.zeros_like(P0)); u = U[q][:, None, None]; pl = None
        for j, tj in enumerate(t):
            k = self.waves(S, tj, k0); k2 = (k**2).sum(1); P = self.proj(k); lin = self.lin(k, S)
            if j:                                                                      # exact linear motion of the stirrers' averages, beyond the unsheared balance
                m = (lin + pl) / 2 - self.nu * (((k2 + pk2) / 2 - q)[:, None, None]) * np.eye(3); Rl = expm(dt * m) @ Rl
            pl, pk2 = lin, k2
            if way in ("1c", "1cR0", "1cX"):
                R = P @ (Rl @ (u * P0) @ Rl.transpose(0, 2, 1)) @ P if way == "1c" else u * P
                if way == "1cX": R = part.at(tj) if S >= 0 else MIR * part.at(tj)[self.mir] * self.mflip
                h = self.fading(S, t[:j + 1], R, k, P)
            else:
                x = np.sqrt(k2) if way == "size" else np.sqrt(q); h = np.interp(np.log(x), np.log(has) / 2, np.log(np.maximum(H[j][has], 1e-12))); far = x > np.sqrt(has[-1]); h = np.exp(h + np.where(far, 2 / 3 * np.log(x / np.sqrt(has[-1])), 0)) if j else 0 * x
                h = h[:, None, None] * P
            m = lin - h - self.nu * k2[:, None, None] * np.eye(3)
            if j: G.append(P @ expm(dt / 2 * (m + old)) @ G[-1])
            old = m
        return np.array(G)

    def fresh(self, G, U, S, t, H):
        """'fresh': partners round as in 'size', but each piece the shear makes forgets from its own birth: G1 = int ds G0(t-s) L G0(s), viscosity exact.
        G = answers of way 'size' at +S or -S; its piece made by L, e(t) t L P, becomes L P int e(t-s) e(s) ds (e = unsheared eddy factor of the size at birth)"""
        q = self.q[self.rep]; dt = t[1] - t[0]; X = np.concatenate([[0 * H[0]], np.cumsum((H[1:] + H[:-1]) / 2 * dt, 0)]); e = np.exp(-X)[:, q]; P = self.proj(self.kr); LP = self.lin(self.kr, S) @ P; o = G.copy()
        for j in range(1, len(t)): w = np.full(j + 1, dt); w[0] = w[-1] = dt / 2; x = (w[:, None] * e[:j + 1] * e[j::-1]).sum(0) - t[j] * e[j]; o[j] += (np.exp(-self.nu * q * t[j]) * x)[:, None, None] * LP
        return o

    def singles(self, G, U, lo, hi):
        """readings of one swirl for a round nudge with energies U: trace, w trace, ab+ba, turning ba-ab; [t, 4]"""
        q = self.q[self.rep]; o = (q >= lo * lo - 1e-9) & (q < hi * hi); g = G[:, o]; w = self.mult[o] * U[q[o]]; tr = np.trace(g, axis1=2, axis2=3); d = 2 * self.kr[o, 0] * self.kr[o, 1] / q[o]
        return np.stack([tr @ w, tr @ (w * d), (g[:, :, 0, 1] + g[:, :, 1, 0]) @ w, (g[:, :, 0, 1] - g[:, :, 1, 0]) @ w], 1)

    def trio(self, c, G, S, t, U, every=None):
        """class S (very many trios): only one in `every` of the output waves, the same ones each time"""
        every = every or (6 if c == "S" else 1); out, pairs = TRIOS[c]; nt = len(t); g = np.stack([self.full(x) for x in G]).astype(np.float32).reshape(nt, self.n, 9); kt = np.stack([self.waves(S, x, self.l) for x in t]).astype(np.float32); u = U[self.q]
        o = self.rep[(self.cls[self.rep] & BIT[out]) > 0].astype(np.int32)[::every]; m = every * self.mult[self.src[o]].astype(np.float32); F = np.zeros((nt, 3)); g = np.ascontiguousarray(g); kt = np.ascontiguousarray(kt)
        for a, b in pairs: self.lib.trio(self.n, P_(self.l), self.M, P_(self.id), P_(self.cls), len(o), P_(o), P_(m), BIT[a], BIT[b], nt, P_(kt), P_(g), P_(u), 0, 1, P_(F))
        return F
