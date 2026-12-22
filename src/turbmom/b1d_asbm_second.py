"""Written from the rejected form of the ASBM page (reading R4: F = Ce (3 fd)^(1/6) with constant C_T, C_P fails the report's fig. 5.1). The model is dropped; no value here is a result.

Second 1-D code of the ASBM yardstick column (Langer and Reynolds 2003), for comparison with the first one.

Written from reports/turbmom_ops/b1d/baseline_asbm.md (the page) and solver_equations.md, not from the first code.
It scores nothing.

Method: C0 spectral elements (order p, Gauss-Lobatto nodes, Gauss quadrature) in a fully coupled Galerkin form.
Unknowns: u, k, z = ln w2, Phi at the nodes, the driving force G and u_tau. Pointwise Jacobian by central
differences, implicit-Euler pseudo-time continuation that turns into Newton, then elements doubled.
At a wall the two conditions k = 0 and dk/dn = 0 are imposed as: k = 0 at the node, and the k equation's weak
residual of that node (with no boundary flux) as the equation of w2 there; w2 itself has no wall condition.

The constitutive law is evaluated as 3x3 tensors, the expressions of the page's section 2. Reductions used:
- eq. 3.15 is solved in the eigenframe of S*, a' = diag proportional to 1/(1 - 2 tau lam_i/D), with one scalar
  equation for the denominator D (all eigenframe off-diagonals vanish while 1 - tau (lam_i + lam_j)/D != 0).
- eq. 3.23, implicit: for one strain plane R(a^h) = R(a^h at 45 deg) sin 2theta, where theta is the angle of H,
  so r = lam^2 (lam <= 1) or lam^(2/3), lam = R at 45 deg. The residual of 3.23 is checked at every evaluation.
- eps = F k^(3/2)/l + nu w2 has F = Ce (3 fd)^(1/6), and fd depends on the structure, which depends on tau and so
  on eps. The page does not say how to close this; here it is solved self-consistently at each point.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

ROOT = Path(__file__).resolve().parents[2]

C = dict(a0=1.6, Cb=-1.0, b0=1.0, b1=100.0, b2=0.8, b3=1.0, p0=1.3, p1=1.0, LP=23.0, al=0.25, Ctau=2.0, Ce=0.3,
         CT=2.56 * 0.3, CP=1.73 * 0.3, Cnu=5.0 / 6.0, Cl1=0.1, Cl2=20.0, sk=1.0, sw=1.45)

I3 = np.eye(3)
LEVI = np.zeros((3, 3, 3))
for _i, _j, _k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    LEVI[_i, _j, _k], LEVI[_i, _k, _j] = 1.0, -1.0


def mul(a, b):
    return a @ b


def tr(a):
    return np.trace(a, axis1=-1, axis2=-2)


def dd(a, b):
    """a_ij b_ij"""
    return np.sum(a * b, axis=(-1, -2))


def T(a):
    return np.swapaxes(a, -1, -2)


# ----------------------------------------------------------------- constitutive law

def strained_axes(lam, V, tau):
    """eq. 3.15: a^s from the eigen-decomposition (lam, V) of S*."""
    top = np.max(np.abs(lam), axis=-1)
    D = C["a0"] + 2.0 * tau * top            # right of the pole at 2 tau lam_max, where the root lies
    for _ in range(60):
        x = 2.0 * tau[:, None] * lam / D[:, None]
        w = 1.0 / (1.0 - x)
        a = w / w.sum(-1, keepdims=True)
        s2 = np.sum(lam**2 * a, -1)
        root = np.sqrt(s2)
        g = D - C["a0"] - 2.0 * tau * root
        dw = -w**2 * x / D[:, None]
        da = (dw - a * dw.sum(-1, keepdims=True)) / w.sum(-1, keepdims=True)
        dg = 1.0 - tau * np.sum(lam**2 * da, -1) / np.where(root > 0, root, 1.0)
        step = g / dg
        # stay right of the pole D = 2 tau lam_max
        new = np.maximum(D - step, 0.5 * (D + 2.0 * tau * np.max(lam, -1)))
        done = np.max(np.abs(new - D) / D) < 1e-14
        D = new
        if done:
            break
    else:
        raise RuntimeError("eq. 3.15 did not converge")
    w = 1.0 / (1.0 - 2.0 * tau[:, None] * lam / D[:, None])
    a = w / w.sum(-1, keepdims=True)
    return mul(V * a[:, None, :], T(V))


def rotation_matrix(What, theta):
    h1 = math.sqrt(2.0) * np.sin(theta)
    h2 = 4.0 * np.sin(0.5 * theta) ** 2
    return I3 + h1[:, None, None] * What + h2[:, None, None] * mul(What, What)


def r_of_a(a, W, S):
    """eq. 3.23: a_pq W_qr S_rp / (S_kn S_nm a_mk)."""
    den = tr(mul(mul(S, S), a))
    return tr(mul(mul(a, W), S)) / np.where(den > 0, den, 1.0)          # no strain: 0


def homogeneous_axes(S, W, tau):
    """a^h (eqs. 3.15-3.23) and r."""
    lam, V = np.linalg.eigh(S)
    a_s = strained_axes(lam, V, tau)
    wn = np.sqrt(dd(W, W))
    What = W / np.where(wn > 0, wn, 1.0)[:, None, None]
    H45 = rotation_matrix(What, np.full(len(tau), math.pi / 4))
    lm = r_of_a(mul(mul(H45, a_s), T(H45)), W, S)
    if np.min(lm) < -1e-9:
        raise RuntimeError("r < 0")
    lm = np.maximum(lm, 0.0)
    low = lm <= 1.0
    safe = np.where(low, 1.0, lm)
    r = np.where(low, lm**2, safe ** (2.0 / 3.0))
    theta = np.where(low, 0.5 * np.arcsin(np.minimum(lm, 1.0)),
                     0.5 * math.pi - 0.5 * np.arcsin(np.minimum(safe ** (-1.0 / 3.0), 1.0)))
    H = rotation_matrix(What, theta)
    ah = mul(mul(H, a_s), T(H))
    res = np.max(np.abs(r_of_a(ah, W, S) - r) / np.maximum(r, 1.0))
    if res > 1e-8:
        raise RuntimeError(f"eq. 3.23 residual {res:.2e}")
    return ah, r


def line_one(ef, A, Q):
    """phi1, beta1, chi1 (eqs. 3.46-3.48)."""
    neg, mid, hi = ef < 0, (ef >= 0) & (ef <= 1), ef > 1
    den = np.where(mid, 1.0, 3.0 * ef - 1.0)
    phi = np.where(mid, 1.0 - ef, (ef - 1.0) / den)
    bn = 1.0 / (1.0 - C["b0"] * (np.minimum(ef, 0.0) / A) * (1.0 + Q))
    bh = 1.0 / (1.0 + C["b2"] * (np.maximum(ef - 1.0, 0.0) / A) * ef * Q)
    beta = np.where(neg, bn, np.where(hi, bh, 1.0))
    em = np.clip(ef, 0.0, 1.0)
    cm = 0.5 + 0.5 * (1.0 - (1.0 - em) ** 2 / (1.0 + C["b1"] * em / A))
    ch = 1.0 - (1.0 - bh) * (ef - 1.0) / np.where(hi, A + ef - 1.0, 1.0)
    chi = np.where(neg, 0.5 * bn, np.where(hi, ch, cm))
    return phi, beta, chi


def line_zero(ef, A, Q):
    """phi0, beta0, chi0 (eqs. 3.50-3.55), even in eta_f (reading R7)."""
    e = np.abs(ef)
    cut = math.sqrt(3.0) / 4.0
    low = e <= cut
    z = (2.0 * np.minimum(e, cut)) ** 2 / 0.75
    b = 1.0 / (1.0 + C["b3"] * (np.maximum(e - cut, 0.0) / A) * e * Q)
    phi = np.where(low, 0.145 * (z - z**9), (1.0 - b) / 3.0)
    beta = np.where(low, 1.0, b)
    chi = np.where(low, -(0.342 * z + 0.658 * z**6), -b)
    return phi, beta, chi


def scalars(em, ef, a2):
    """phi*, beta*, chi* and the homogeneous phi, beta, chi (eqs. 3.58-3.67)."""
    A = 1.0 - a2
    Q = np.sqrt(np.maximum(a2 - 1.0 / 3.0, 0.0))
    s3 = math.sqrt(3.0)
    inner = em <= 1.0
    mm = np.minimum(em, 1.0)
    est = -mm + (4.0 / s3 + (2.0 - 4.0 / s3) * mm) * ef
    P1, B1, C1 = line_one(0.5 * (est + 1.0), A, Q)
    P0, B0, C0 = line_zero(s3 * est / 4.0, A, Q)
    pin, bin_, cin = P0 + (P1 - P0) * mm**2, B0 + (B1 - B0) * mm**2, C0 + (C1 - C0) * mm**4
    p1, b1, c1 = line_one(ef, A, Q)
    g = 1.0 + (np.maximum(em, 1.0) - 1.0) / A
    ps = np.where(inner, pin, 1.0 / 3.0 + (p1 - 1.0 / 3.0) / g)
    bs = np.where(inner, bin_, b1 / g)
    cs = np.where(inner, cin, c1 / g)
    D = np.abs(em - ef)
    q = math.sqrt(1.5) * Q
    Dq = D * q
    phi = ps * (D**2 / (D**2 + A**2)) * (Dq / (Dq + C["p0"] * A))
    chi = cs * (q**2) ** C["p1"]
    return phi, bs, chi


def structure(Gt, Of, tau, Phi):
    """Normalised r, d, f (3x3) of the blocked turbulence.

    Gt: du_i/dx_j (n,3,3); Of: frame vorticity (3,); tau: time scale (n,); Phi: blocking scalar (n,), normal = x2.
    """
    n = len(tau)
    S = 0.5 * (Gt + T(Gt))
    S = S - tr(S)[:, None, None] * I3 / 3.0
    W = 0.5 * (Gt - T(Gt))
    Wf = 0.5 * np.einsum("zji,z->ij", LEVI, Of)
    WT = W + Wf
    ah, _ = homogeneous_axes(S, W, tau)

    Om = np.sqrt(np.maximum(-dd(ah, mul(W, W)), 0.0))
    OTh = np.sqrt(np.maximum(-dd(ah, mul(WT, WT)), 0.0))
    Sh = np.sqrt(dd(ah, mul(S, S)))
    X = dd(ah, mul(WT, S))
    em = Om / Sh
    sx = np.sign(X)
    sx = np.where(np.abs(X) <= 1e-13 * np.sqrt(np.maximum(dd(WT, WT), 0) * dd(S, S)), 0.0, sx)
    ef = em - sx * OTh / Sh
    ef = np.where(np.abs(ef) < 1e-12, 0.0, ef)
    a2 = dd(ah, ah)
    phih, beta, chi = scalars(em, ef, a2)
    gam_h = beta * np.sqrt(np.maximum(2.0 * phih * (1.0 - phih) / (1.0 + chi), 0.0))

    B = np.zeros((n, 3, 3))
    B[:, 1, 1] = Phi
    Da = np.sqrt(1.0 - (2.0 - Phi) * dd(ah, B))
    Hp = (I3 - B) / Da[:, None, None]
    a = mul(mul(Hp, ah), T(Hp))
    phi = 1.0 + (phih - 1.0) * (1.0 - Phi) ** 2
    gam = gam_h * (1.0 - Phi)

    Om_vec = np.einsum("kij,nji->nk", LEVI, Gt)
    v = Om_vec + C["Cb"] * Of
    vv = np.sum(v**2, -1)
    e3 = np.zeros((n, 3))
    e3[:, 2] = 1.0
    vh = np.where(vv[:, None] > 0, v / np.sqrt(np.where(vv > 0, vv, 1.0))[:, None], e3)
    b = vh[:, :, None] * vh[:, None, :]
    OT_vec = Om_vec + Of
    tn = np.sqrt(np.sum(OT_vec**2, -1))
    gk = gam[:, None] * OT_vec / np.where(tn > 0, tn, 1.0)[:, None]

    ab = dd(a, T(b))
    c_ = chi[:, None, None]
    ab_ = ab[:, None, None]
    ph_ = phi[:, None, None]
    abn = mul(a, b)
    sym = abn + T(abn)
    d = 0.5 * (1 - c_ * (1 - ab_)) * I3 - 0.5 * (1 - c_ * (1 + ab_)) * a + c_ * b - c_ * sym
    M = (1 - c_ * (1 - ab_)) * 0.5 * I3 + c_ * b - c_ * abn
    w = np.einsum("nk,nkr->nr", -gk, M)
    hel = np.einsum("ipr,npj,nr->nij", LEVI, a, w, optimize=True)
    r = ((1 - ph_) * 0.5 * (I3 - a) + ph_ * a
         + (1 - ph_) * c_ * (0.5 * (1 - ab_) * I3 - 0.5 * (1 + ab_) * a - b + sym)
         + hel + T(hel))
    f = I3 - r - d
    return r, d, f, a


def point_law(Gt, Of, k, w2, lh_grad2, Phi, nu):
    """Turbulence quantities at points: structure, eps, F, l."""
    lh2 = k / w2
    l = np.sqrt(lh2 / (1 + C["Cl1"]) * (1 + C["Cl1"] / (1 - Phi) ** 2) * (1 + C["Cl2"] * lh_grad2))

    def step(F):
        eps = F * k**1.5 / l + nu * w2
        tau = np.sqrt((k / eps) ** 2 + C["Ctau"] ** 2 * nu / eps)
        r, d, f, _ = structure(Gt, Of, tau, Phi)
        fd = dd(f, T(d))
        if np.min(fd) <= 0:
            raise RuntimeError("fd <= 0")
        return C["Ce"] * (3 * fd) ** (1.0 / 6.0), (r, d, f, eps)

    F = np.full(len(k), C["Ce"])
    Fold = gold = None
    for _ in range(40):
        Fn, out = step(F)
        g = Fn - F
        if np.max(np.abs(g)) < 1e-12:
            break
        if Fold is None:
            Fnew = Fn
        else:                                          # secant acceleration
            dg = g - gold
            ok = np.abs(dg) > 1e-15
            Fnew = np.where(ok, F - g * (F - Fold) / np.where(ok, dg, 1.0), Fn)
            Fnew = np.where((Fnew > 0.5 * Fn) & (Fnew < 2 * Fn), Fnew, Fn)
        Fold, gold, F = F, g, Fnew
    else:
        raise RuntimeError("F fixed point did not converge")
    r, d, f, eps = out
    return r, d, f, eps, F, l


# ----------------------------------------------------------------- spectral elements

def gll(p):
    """Gauss-Lobatto nodes on [-1, 1]."""
    x = -np.cos(np.pi * np.arange(p + 1) / p)
    for _ in range(100):
        P = np.polynomial.legendre.legvander(x, p)
        dx = (x * P[:, p] - P[:, p - 1]) / ((p + 1) * P[:, p])
        x = x - dx
        if np.max(np.abs(dx)) < 1e-15:
            break
    return x


def lagrange(nodes, x):
    """Values and derivatives of the Lagrange basis of `nodes` at x."""
    n = len(nodes)
    V = np.polynomial.legendre.legvander(nodes, n - 1)
    Vx = np.polynomial.legendre.legvander(x, n - 1)
    dV = np.zeros_like(Vx)
    for j in range(1, n):
        c = np.zeros(n)
        c[j] = 1.0
        dV[:, j] = np.polynomial.legendre.legval(x, np.polynomial.legendre.legder(c))
    Vi = np.linalg.inv(V)
    return Vx @ Vi, dV @ Vi


class Mesh:
    """Elements on [a, b] with tanh clustering at the walls; walls = 'both', 'left' or 'right'."""

    def __init__(self, a, b, walls, nhalf, p=4, g=3.0, fit=(), levels=6, ratio=0.15):
        def one(n):                                    # 0..1, clustered at 0
            return 1.0 - np.tanh(g * (1.0 - np.linspace(0, 1, n + 1))) / math.tanh(g)

        if walls == "both":
            h = one(nhalf)
            br = np.concatenate([a + 0.5 * (b - a) * h, (b - 0.5 * (b - a) * h[::-1])[1:]])
        elif walls == "left":
            br = a + (b - a) * one(nhalf)
        else:
            br = (b - (b - a) * one(nhalf))[::-1]
        # fit: points (shear zeros) that get an element boundary and geometric refinement towards them
        for c in fit:
            e = int(np.clip(np.searchsorted(br, c, side="right") - 1, 0, len(br) - 2))
            h = br[e + 1] - br[e]
            steps = c + h * np.concatenate([-ratio ** np.arange(1, levels), [0.0], ratio ** np.arange(1, levels)])
            steps = steps[(steps > a) & (steps < b)]
            near = np.min(np.abs(br[:, None] - steps[None, :]), axis=1) < 0.05 * h * ratio
            near[0] = near[-1] = False
            br = np.unique(np.concatenate([br[~near], steps]))
        self.a, self.b, self.p, self.br = a, b, p, br
        ne = len(br) - 1
        self.ne = ne
        self.ref = gll(p)
        self.he = np.diff(br)
        self.nn = ne * p + 1
        self.conn = np.arange(p + 1)[None, :] + p * np.arange(ne)[:, None]
        self.x = np.empty(self.nn)
        for e in range(ne):
            self.x[self.conn[e]] = br[e] + 0.5 * (self.ref + 1) * self.he[e]
        xq, wq = np.polynomial.legendre.leggauss(p + 2)
        self.B, dB = lagrange(self.ref, xq)
        self.D = dB[None, :, :] * (2.0 / self.he)[:, None, None]
        self.xq = br[:-1, None] + 0.5 * (xq + 1) * self.he[:, None]
        self.wq = 0.5 * wq * self.he[:, None]

    def at_q(self, f):
        fl = f[self.conn]
        return np.einsum("qi,ei->eq", self.B, fl), np.einsum("eqi,ei->eq", self.D, fl)

    def interp(self, f, x):
        e = np.clip(np.searchsorted(self.br, x, side="right") - 1, 0, self.ne - 1)
        xi = np.clip(2 * (x - self.br[e]) / self.he[e] - 1, -1, 1)
        B, _ = lagrange(self.ref, xi)
        return np.sum(B * f[self.conn[e]], axis=1)


# ----------------------------------------------------------------- flows

def flow_setup(flow, inp):
    """Domain and conditions of solver_equations.md section 6."""
    s = dict(flow=flow, m=0, V=0.0, F=0.0, G=None, mean=None, curved=False, uD={}, a=0.0, b=1.0, walls="both")
    if flow == "channel":
        s.update(nu=1.0 / inp["Re_tau"], G=1.0, walls="left", ut0=1.0, uD={"l": 0.0}, U0=20.0)
    elif flow == "open_channel":
        s.update(nu=1.0 / inp["Re_b"], mean=1.0, walls="left", ut0=0.055, uD={"l": 0.0})
    elif flow == "pipe":
        s.update(nu=2.0 / inp["Re_b"], mean=1.0, walls="right", m=1, ut0=0.05, uD={"r": 0.0})
    elif flow == "annulus_axial":
        ri = inp["alpha"] / (1 - inp["alpha"])
        s.update(a=ri, b=ri + 1, m=1, nu=1.0 / inp["R_b"], mean=1.0, ut0=0.063, uD={"l": 0.0, "r": 0.0})
    elif flow == "couette":
        s.update(nu=1.0 / inp["Re_c"], G=0.0, walls="left", ut0=0.047, uD={"l": 0.0, "r": 1.0})
    elif flow == "cp_kkh":
        s.update(b=2.0, nu=1.0 / inp["Uw_delta_over_nu"], G=inp["minus_dP_dx_delta_over_rhoUw2"], ut0=0.05,
                 uD={"l": 0.0, "r": 1.0})
    elif flow == "cp_corenflos":
        s.update(nu=1.0 / inp["Re_q"], mean=1.0, ut0=0.055, uD={"l": inp["Re_w"] / inp["Re_q"], "r": 0.0})
    elif flow == "cp_cpqs":
        s.update(a=-1.0, b=1.0, nu=1.0 / inp["Re_Uw_h_over_nu"], G=inp["P"], ut0=0.06, uD={"l": -1.0, "r": 1.0})
    elif flow == "cp_cheng":
        s.update(b=2.0, nu=1.0 / inp["Re"], cheng=True, ut0=0.06, uD={"l": 0.0})
    elif flow == "rotating_channel":
        s.update(b=2.0, nu=1.0 / inp["Re_b"], mean=1.0, F=inp["Ro"], ut0=0.055, uD={"l": 0.0, "r": 0.0})
    elif flow == "curved_channel":
        R = inp["r_c_over_H"]
        s.update(a=R - 0.5, b=R + 0.5, m=1, curved=True, R=R, nu=1.0 / inp["Re_b"], mean=1.0, ut0=0.05,
                 uD={"l": 0.0, "r": 0.0})
    elif flow == "injection":
        s.update(b=2.0, nu=2.0 / inp["Re_m"], mean=1.0, V=inp["v0_over_Um"], ut0=0.06, uD={"l": 0.0, "r": 0.0})
    else:
        raise ValueError(f"cannot run {flow}")
    return s


FIELDS = ("u", "k", "z", "phi")
VARS = ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0))          # (field, derivative) of the point law


class Problem:
    forcing = None

    def __init__(self, s, nhalf, p=4, fit=()):
        self.s = s
        self.mesh = m = Mesh(s["a"], s["b"], s["walls"], nhalf, p, fit=fit)
        nn = self.nn = m.nn
        self.N = 4 * nn + 2
        self.iG, self.iu = 4 * nn, 4 * nn + 1
        ends = {"both": ("l", "r"), "left": ("l",), "right": ("r",)}[s["walls"]]
        self.walls = [(e, 0 if e == "l" else nn - 1) for e in ends]
        self.ufix = [(0 if e == "l" else nn - 1, v) for e, v in s["uD"].items()]
        r = m.xq
        self.rm = r ** s["m"]
        self.rmu = r**2 if s["curved"] else self.rm
        rows = m.conn[:, :, None] + 0 * m.conn[:, None, :]
        self.ij = (rows, np.swapaxes(rows, 1, 2))

    # -- point law: fluxes (times v') and sources (times v) of the u, k, w2/2 equations
    def law(self, x, G, r=None):
        s, nu = self.s, self.s["nu"]
        u, du, k, dk, z, dz, Phi = x
        r = self.mesh.xq.ravel() if r is None else r
        n = len(r)
        k = np.maximum(k, 1e-30)
        w2 = np.exp(z)
        Gt = np.zeros((n, 3, 3))
        Gt[:, 0, 1] = du
        shear = du
        if s["curved"]:
            Gt[:, 1, 0] = -u / r
            shear = du - u / r
        lg = k / w2 * (0.5 * dk / k - 0.5 * dz) ** 2
        rs, d, f, eps, F, l = point_law(Gt, np.array([0.0, 0.0, s["F"]]), k, w2, lg, Phi, nu)
        R = 2 * k[:, None, None] * rs
        Pk = -dd(R, Gt)
        sq = np.sqrt(k)
        dif = 2 * C["al"] * rs[:, 1, 1] * sq * l / F
        rdf = tr(mul(mul(rs, d), f))
        Fu = nu * shear - R[:, 0, 1]
        Su = -G / r if s["curved"] else np.full(n, -G)
        Su = Su + s["V"] * du
        Fk = (nu + dif / C["sk"]) * dk
        Sk = -(Pk - eps) + s["V"] * dk
        Fw = (nu + dif / C["sw"]) * 0.5 * w2 * dz
        Sw = -(w2 * dd(f, Gt) - (C["CT"] - 9 * rdf * C["CP"]) * w2 * sq / l - C["Cnu"] * nu * w2 / l**2) \
            + s["V"] * 0.5 * w2 * dz
        extra = dict(R12=R[:, 0, 1], shear=shear)
        return np.array([Fu, Su, Fk, Sk, Fw, Sw]), extra

    def point_inputs(self, y):
        nn, m = self.nn, self.mesh
        out = []
        for fld, der in VARS:
            out.append(m.at_q(y[fld * nn:(fld + 1) * nn])[der].ravel())
        return np.array(out)

    def assemble(self, y, jac=True):
        m, s, nn = self.mesh, self.s, self.nn
        G, ut = y[self.iG], y[self.iu]
        x = self.point_inputs(y)
        base, extra = self.law(x, G)
        ne, nq = m.xq.shape
        base = base.reshape(6, ne, nq)
        L2 = (C["LP"] * s["nu"] / ut) ** 2
        phi, dphi = m.at_q(y[3 * nn:4 * nn])
        wt = [m.wq * self.rmu, m.wq * self.rm, m.wq * self.rm, m.wq * self.rm]
        fs = [(base[0], base[1]), (base[2], base[3]), (base[4], base[5]), (L2 * dphi, phi)]
        R = np.zeros(self.N)
        for eq in range(4):
            Fx, Sx = fs[eq]
            loc = np.einsum("eq,eqi->ei", wt[eq] * Fx, m.D) + np.einsum("eq,qi->ei", wt[eq] * Sx, m.B)
            np.add.at(R, eq * nn + m.conn, loc)
        if self.forcing is not None:                     # manufactured solutions (the validation script)
            R -= self.forcing
        J = None
        if jac:
            dJ = self.jacobian(y, x, G, wt, L2, dphi)
            J = dJ
        return self.close(y, R, J, extra)

    def jacobian(self, y, x, G, wt, L2, dphi):
        m, nn = self.mesh, self.nn
        ne, nq = m.xq.shape
        rows, cols, vals = [], [], []
        Bq = np.broadcast_to(m.B, (ne,) + m.B.shape)
        he = np.repeat(m.he, nq)
        for iv, (fld, der) in enumerate(VARS):
            v = x[iv]
            if iv == 0:
                h = 1e-6 * (np.abs(v) + 0.1)
            elif iv == 1:
                h = 1e-6 * (np.abs(v) + 1e-2)
            elif iv == 2:
                h = 1e-6 * np.maximum(v, 1e-12)
            elif iv == 3:
                h = 1e-6 * (np.abs(v) + np.maximum(x[2], 1e-12) / he)
            elif iv == 4:
                h = np.full_like(v, 1e-6)
            elif iv == 5:
                h = 1e-6 * (np.abs(v) + 1.0 / he)
            else:
                h = np.clip(0.5 * (1 - v), 1e-11, 1e-6)
            xp, xm = x.copy(), x.copy()
            xp[iv] += h
            xm[iv] -= h
            d = ((self.law(xp, G)[0] - self.law(xm, G)[0]) / (xp[iv] - xm[iv])).reshape(6, ne, nq)
            trial = m.D if der else Bq
            for eq in range(3):
                if not (np.any(d[2 * eq]) or np.any(d[2 * eq + 1])):
                    continue
                loc = np.einsum("eq,eqi,eqj->eij", wt[eq] * d[2 * eq], m.D, trial) \
                    + np.einsum("eq,qi,eqj->eij", wt[eq] * d[2 * eq + 1], m.B, trial)
                rows.append((eq * nn + self.ij[0]).ravel())
                cols.append((fld * nn + self.ij[1]).ravel())
                vals.append(loc.ravel())
        loc = np.einsum("eq,eqi,eqj->eij", wt[3] * L2, m.D, m.D) + np.einsum("eq,qi,eqj->eij", wt[3], m.B, Bq)
        rows.append((3 * nn + self.ij[0]).ravel())
        cols.append((3 * nn + self.ij[1]).ravel())
        vals.append(loc.ravel())
        # columns G and u_tau
        gS = -1.0 / m.xq if self.s["curved"] else -np.ones_like(m.xq)
        col = np.zeros(self.N)
        np.add.at(col, m.conn, np.einsum("eq,qi->ei", wt[0] * gS, m.B))
        nz = np.nonzero(col)[0]
        rows.append(nz)
        cols.append(np.full(len(nz), self.iG))
        vals.append(col[nz])
        col = np.zeros(self.N)
        np.add.at(col, 3 * nn + m.conn,
                  np.einsum("eq,eqi->ei", wt[3] * (-2 * L2 / y[self.iu]) * dphi, m.D))
        nz = np.nonzero(col)[0]
        rows.append(nz)
        cols.append(np.full(len(nz), self.iu))
        vals.append(col[nz])
        return sparse.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                                 shape=(self.N, self.N))

    def close(self, y, R, J, extra):
        """Boundary conditions, constraint rows."""
        s, m, nn = self.s, self.mesh, self.nn
        G, ut = y[self.iG], y[self.iu]
        N = self.N
        ends = {"l": (0, s["a"], -1.0), "r": (nn - 1, s["b"], 1.0)}
        mw = 2 if s["curved"] else s["m"]
        tau, area, terms = {}, 0.0, []
        # wall stress from the momentum residual of the wall node (no stress where the stress condition is natural)
        fixed = {n for n, _ in self.ufix}
        for e, n in self.walls:
            _, xw, sg = ends[e]
            A = xw ** s["m"]
            area += A
            if n in fixed:
                t = sg * R[n] / xw**mw
                tau[e] = t
                terms.append((n, A, sg / xw**mw, t))
            else:
                tau[e] = 0.0
        mean_tau = sum(A * abs(t) for _, A, _, t in terms) / area
        R[self.iu] = ut**2 - mean_tau

        wmean = m.wq * (m.xq if s["curved"] else self.rm)
        row = np.zeros(nn)
        np.add.at(row, m.conn, np.einsum("eq,qi->ei", wmean, m.B))
        norm = s["R"] * (s["b"] - s["a"]) if s["curved"] else row.sum()
        row = row / norm
        ubar = row @ y[:nn]
        if s.get("cheng"):
            U2 = y[nn - 1]
            R[self.iG] = (U2 / 2) ** 2 + (ubar - U2 / 2) ** 2 - 1.0
            crow = 2 * (ubar - U2 / 2) * row
            crow[nn - 1] += U2 / 2 - (ubar - U2 / 2)
        elif s["mean"] is not None:
            R[self.iG] = ubar - s["mean"]
            crow = row
        else:
            R[self.iG] = G - s["G"]
            crow = None

        for _, n in self.walls:
            R[2 * nn + n] = R[nn + n]                   # k residual of the wall node: the equation for w2
            R[nn + n] = y[nn + n]
            R[3 * nn + n] = y[3 * nn + n] - 1.0
        for n, v in self.ufix:
            R[n] = y[n] - v
        if J is None:
            return R, None, dict(tau=tau, ubar=ubar, **extra)

        utrow = sparse.csr_matrix((1, N))
        for n, A, c, t in terms:
            utrow = utrow - (A / area) * math.copysign(1.0, t) * c * J[n]
        utrow = utrow + sparse.csr_matrix(([2 * ut], ([0], [self.iu])), shape=(1, N))
        if crow is None:
            grow = sparse.csr_matrix(([1.0], ([0], [self.iG])), shape=(1, N))
        else:
            nz = np.nonzero(crow)[0]
            grow = sparse.csr_matrix((crow[nz], (np.zeros(len(nz), int), nz)), shape=(1, N))
        src = np.arange(N)
        keep = np.ones(N)
        ident_r, ident_c = [], []
        for _, n in self.walls:
            src[2 * nn + n] = nn + n
            for i in (nn + n, 3 * nn + n):
                keep[i] = 0.0
                ident_r.append(i)
                ident_c.append(i)
        for n, _ in self.ufix:
            keep[n] = 0.0
            ident_r.append(n)
            ident_c.append(n)
        keep[self.iG] = keep[self.iu] = 0.0
        P = sparse.csr_matrix((keep, (np.arange(N), src)), shape=(N, N))
        E = sparse.csr_matrix((np.ones(len(ident_r)), (ident_r, ident_c)), shape=(N, N))
        eg = sparse.csr_matrix(([1.0], ([self.iG], [0])), shape=(N, 1))
        eu = sparse.csr_matrix(([1.0], ([self.iu], [0])), shape=(N, 1))
        Jc = (P @ J + E + eg @ grow + eu @ utrow).tocsc()
        return R, Jc, dict(tau=tau, ubar=ubar, **extra)

    def mass(self, y):
        """Pseudo-time matrix diagonal (lumped), zero on algebraic rows."""
        m, nn = self.mesh, self.nn
        wl = [m.wq * self.rmu, m.wq * self.rm]
        M = np.zeros(self.N)
        for eq in range(3):
            np.add.at(M, eq * nn + m.conn, np.einsum("eq,qi->ei", wl[min(eq, 1)], m.B**2))
        M[2 * nn:3 * nn] *= 0.5 * np.exp(y[2 * nn:3 * nn])
        for _, n in self.walls:
            M[nn + n] = M[2 * nn + n] = 0.0
        for n, _ in self.ufix:
            M[n] = 0.0
        return M

    # -- start (SPEC section 4 step 4, page section 4)
    def start(self, factor=1.0):
        s, m, nn = self.s, self.mesh, self.nn
        nu, ut = s["nu"], s["ut0"]
        x = m.x
        dist = np.full(nn, np.inf)
        for e, _ in self.walls:
            dist = np.minimum(dist, np.abs(x - (s["a"] if e == "l" else s["b"])))
        L = (s["b"] - s["a"]) / (2.0 if s["walls"] == "both" else 1.0)
        dist = np.maximum(dist, 1e-30)
        nut = np.minimum(0.41 * ut * dist, 0.09 * ut * L) * factor
        d1 = nu / (0.41 * ut * factor)
        k = ut**2 / 0.3 * np.minimum(1.0, (dist / d1) ** 2)
        dd_ = np.maximum(dist, 0.05 * d1)
        kk = ut**2 / 0.3 * np.minimum(1.0, (dd_ / d1) ** 2)
        nn_ = np.minimum(0.41 * ut * dd_, 0.09 * ut * L) * factor
        l = C["Ce"] * kk**1.5 / (0.09 * kk**2 / nn_)
        w2 = np.maximum(kk / l**2, 2 * kk / dd_**2)
        y = np.zeros(self.N)
        y[nn:2 * nn] = k
        y[2 * nn:3 * nn] = np.log(w2)
        y[self.iu] = ut
        for _, n in self.walls:
            y[nn + n] = 0.0
        # Phi and u from linear problems
        wp = m.wq * self.rm
        L2 = (C["LP"] * nu / ut) ** 2
        A = np.zeros((nn, nn))
        P = np.zeros((nn, nn))
        nq = m.xq.shape[1]
        nutq = np.minimum(0.41 * ut * np.min([np.abs(m.xq - (s["a"] if e == "l" else s["b"]))
                                             for e, _ in self.walls], axis=0), 0.09 * ut * L) * factor
        for e in range(m.ne):
            ix = np.ix_(m.conn[e], m.conn[e])
            P[ix] += L2 * (m.D[e] * wp[e][:, None]).T @ m.D[e] + (m.B * wp[e][:, None]).T @ m.B
            A[ix] += (m.D[e] * ((nu + nutq[e]) * m.wq[e] * self.rmu[e])[:, None]).T @ m.D[e]
        rp = np.zeros(nn)
        for _, n in self.walls:
            P[n] = 0
            P[n, n] = 1
            rp[n] = 1
        y[3 * nn:4 * nn] = np.linalg.solve(P, rp)
        load = np.zeros(nn)
        gs = 1.0 / m.xq if s["curved"] else np.ones((m.ne, nq))
        np.add.at(load, m.conn, np.einsum("eq,qi->ei", m.wq * self.rmu * gs, m.B))
        uD = np.zeros(nn)
        for n, v in self.ufix:
            A[n] = 0
            A[n, n] = 1
            load[n] = 0
            uD[n] = v
        u0 = np.linalg.solve(A, uD)
        u1 = np.linalg.solve(A, load)
        wm = m.wq * (m.xq if s["curved"] else self.rm)
        row = np.zeros(nn)
        np.add.at(row, m.conn, np.einsum("eq,qi->ei", wm, m.B))
        row /= s["R"] if s["curved"] else row.sum()
        if s.get("cheng"):
            # u(0)=0: u = G u1; scale to the constraint
            U2 = u1[-1]
            G = 1.0 / math.hypot(U2 / 2, row @ u1 - U2 / 2)
        elif s["mean"] is not None:
            G = (s["mean"] - row @ u0) / (row @ u1)
        else:
            G = s["G"]
        y[:nn] = u0 + G * u1
        y[self.iG] = G
        return y

    def change(self, y, dy):
        nn = self.nn
        u, k = y[:nn], y[nn:2 * nn]
        cu = np.max(np.abs(dy[:nn])) / np.max(np.abs(u))
        ck = np.max(np.abs(dy[nn:2 * nn]) / (np.abs(k) + 1e-6 * np.max(k)))
        cz = np.max(np.abs(dy[2 * nn:3 * nn]))
        cg = abs(dy[self.iG]) / (abs(y[self.iG]) + 1e-3) + abs(dy[self.iu]) / y[self.iu]
        return max(cu, ck, cz, cg)

    def march(self, y, dt=0.02, growth=2.0, tol=1e-9, maxit=300, log=False):
        """Pseudo-time continuation: dt grows while steps are accepted; full Newton once dt is large."""
        nn = self.nn
        nstep = 0
        relax = 1.0
        hist = []
        while nstep < maxit:
            nstep += 1
            R, J, _ = self.assemble(y)
            while True:
                A = (J + sparse.diags(self.mass(y) / dt)).tocsr()
                big_row = abs(A).max(axis=1).toarray().ravel()
                Dr = sparse.diags(1.0 / big_row)
                dy = splu((Dr @ A).tocsc()).solve(-R / big_row)
                big = self.change(y, dy)
                ok = np.all(np.isfinite(dy)) \
                    and np.max(np.abs(dy[2 * nn:3 * nn])) * relax < 1.5 and y[self.iu] + dy[self.iu] > 0.3 * y[self.iu]
                if ok:
                    break
                dt *= 0.3
                if dt < 1e-9:
                    raise RuntimeError("time step collapsed")
            ynew = y + relax * dy
            # k stays positive: a step downward is applied multiplicatively
            k, dk = y[nn:2 * nn], relax * dy[nn:2 * nn]
            down = (dk < 0) & (k > 0)
            kn = k + dk
            kn[down] = k[down] * np.exp(np.maximum(dk[down] / k[down], -1.5))
            ynew[nn:2 * nn] = np.maximum(kn, 0.0)
            ynew[3 * nn:4 * nn] = np.clip(ynew[3 * nn:4 * nn], 0.0, 1.0)
            for _, n in self.walls:                     # Dirichlet values exactly, free of the solve's round-off
                ynew[nn + n], ynew[3 * nn + n] = 0.0, 1.0
            for n, v in self.ufix:
                ynew[n] = v
            y = ynew
            hist.append(big)
            if log:
                print(f"    {nstep:3d} dt {dt:9.2e} relax {relax:4.2f} change {big:9.2e}")
            if big < tol and dt > 1e3:
                return y, nstep
            # under-relax when Newton cycles (square-root stress at a shear zero)
            if dt > 1e3 and len(hist) > 6 and hist[-1] > 0.6 * hist[-4] and hist[-1] < 0.1:
                relax = max(relax * 0.5, 0.1)
                hist = []
            elif len(hist) > 2 and hist[-1] < 0.3 * hist[-2]:
                relax = min(1.0, relax * 2)
            dt = min(growth * dt, 1e12)
        raise RuntimeError(f"unconverged: change {big:.2e} after {maxit} steps")

    FIRST = ((0.02, 2.0), (0.02, 1.5), (1e-3, 2.0), (1.0, 1.5))     # (first dt, growth) from the SPEC start
    NEXT = ((1.0, 1.5), (0.1, 1.3), (1e3, 2.0), (0.02, 2.0))         # from the coarser mesh's solution

    def solve(self, y, coarse_start=False):
        """March with each schedule in turn until one converges. The schedule changes the path only."""
        errors = []
        for dt, growth in (self.NEXT if coarse_start else self.FIRST):
            try:
                return self.march(y, dt, growth)
            except RuntimeError as err:
                errors.append(f"dt0 {dt} growth {growth}: {err}")
        raise RuntimeError("unconverged: " + "; ".join(errors))

    def transfer(self, coarse, y):
        nc, nn = coarse.nn, self.nn
        out = np.zeros(self.N)
        x = self.mesh.x
        for f in range(4):
            v = y[f * nc:(f + 1) * nc]
            out[f * nn:(f + 1) * nn] = coarse.mesh.interp(v, x)
        out[nn:2 * nn] = np.maximum(out[nn:2 * nn], 0.0)
        kc = y[nc:2 * nc]
        inner = out[nn:2 * nn] <= 0
        out[nn:2 * nn][inner] = 1e-10 * kc.max()
        for _, n in self.walls:
            out[nn + n] = 0.0
        out[self.iG], out[self.iu] = y[coarse.iG], y[coarse.iu]
        return out

    def shear_zeros(self, y):
        """Interior points where the mean shear changes sign."""
        m, s = self.mesh, self.s
        u, du = m.at_q(y[:self.nn])
        sh = (du - u / m.xq if s["curved"] else du).ravel()
        x = m.xq.ravel()
        i = np.nonzero(sh[:-1] * sh[1:] < 0)[0]
        return [float(x[j] - sh[j] * (x[j + 1] - x[j]) / (sh[j + 1] - sh[j])) for j in i]

    def shears_per_stress(self, y, samples=160):
        """Per quadrature point: how many mean shears give the solution's shear stress there (k, w2 and their
        gradients and Phi held). More than one: the point could sit on another branch, the profile can jump."""
        x = self.point_inputs(y)
        have = self.law(x, y[self.iG])[0][0]
        base = x[0] / self.mesh.xq.ravel() if self.s["curved"] else 0.0       # shear = du - u/r there
        half = np.logspace(-3, math.log10(2 * np.max(np.abs(x[1] - base))), samples // 2)
        vals = np.concatenate([-half[::-1], half])
        g = np.empty((len(vals), x.shape[1]))
        for i, v in enumerate(vals):
            xv = x.copy()
            xv[1] = v + base
            g[i] = self.law(xv, y[self.iG])[0][0] - have
        return np.sum((g[:-1] < 0) != (g[1:] < 0), axis=0)

    # -- outputs
    def outputs(self, y, names):
        s, nn = self.s, self.nn
        R, _, ex = self.assemble(y, jac=False)
        tau, ubar = ex["tau"], ex["ubar"]
        ut = {e: math.sqrt(abs(t)) for e, t in tau.items()}
        nu = s["nu"]
        o = {}
        for name in names:
            flow = s["flow"]
            if name == "Ub_plus":
                o[name] = ubar / ut["l"]
            elif name == "lambda":
                o[name] = 8 * ut["r"] ** 2 / ubar**2
            elif name == "Cf":
                o[name] = 2 * abs(tau["l"])
            elif name in ("Cf_inner", "Cf_convex", "Cf_blown"):
                o[name] = 2 * abs(tau["l"])
            elif name in ("Cf_outer", "Cf_concave", "Cf_suction"):
                o[name] = 2 * abs(tau["r"])
            elif flow == "cp_kkh":
                o[name] = ut["l" if name == "Retau_fixed" else "r"] / nu
            elif flow == "cp_corenflos":
                o[name] = ut["r" if name == "Retau_fixed" else "l"] * 0.5 / nu
            elif name in ("Retau_fpg", "Retau_top", "Retau_unstable"):
                o[name] = ut["l"] / nu
            elif name == "Retau_stable":
                o[name] = ut["r"] / nu
            else:
                raise ValueError(name)
        nut = -ex["R12"] / np.where(np.abs(ex["shear"]) > 1e-12, ex["shear"], np.inf)
        o["_nut_max"] = float(np.max(nut) / nu)
        o["_kmin"] = float(np.min(y[nn:2 * nn]))
        return o


# ----------------------------------------------------------------- frozen inputs

def check_not_frozen(flow, inputs, rtol=2e-3):
    """Raise if the case's inputs are those of a frozen row."""
    frozen = json.loads((ROOT / "reports/turbmom_ops/b1d/frozen_inputs.json").read_text())["wall"]
    fam = lambda f: "couette_poiseuille" if f.startswith("cp_") or f == "couette_poiseuille" else f
    for row in frozen:
        ri = row["inputs"]
        if fam(row["flow"]) == fam(flow) and set(ri) == set(inputs) \
                and all(abs(ri[k] - inputs[k]) <= rtol * max(abs(ri[k]), 1e-12) for k in ri):
            raise ValueError(f"refused: {flow} {inputs} are the inputs of a frozen row")
