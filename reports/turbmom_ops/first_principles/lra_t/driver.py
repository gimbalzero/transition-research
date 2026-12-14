"""Module 6b: the fixed-point iteration for rival (a) (DERIV_LRA_T 8.9).  Picard with relaxation; one process per
angle (BLAS single-threaded inside each).  Diagnostics: relative table change, smallest eigenvalue of the weighted
covariance (positivity), and the total energy E = int dtheta int dxi/xi tr r.  kappa is computed only by
kappa_of(), which the smoke tests never call."""
import numpy as np
from multiprocessing import get_context
from scipy.linalg import expm
from .grid import HalfLine, cheb_filter_matrix
from .ops import Ops
from .field import Field
from .assemble import ModeCache, smooth_projector
from .quad import alpha_quadrature
from .solve import sol_basis, sol_basis_smooth, transfer_ops_theta, solve_R, s1_quadrature, response

_ST = {}


class Config:
    def __init__(self, n=24, Nt=8, ntau=8, apsi=16, arho=32, qrho=32, qpsi=16, rho_min=None, rho_cap=None,
                 sub=4, relax=0.3, procs=4, weight="lag", dt=None, wall="zero", filt=None, smooth=None):
        self.__dict__.update(locals()); del self.__dict__["self"]


def lag_from_eul(ops, G, taus):
    U = np.tile(ops.lnxi, 3)
    return np.array([np.exp(1j * ops.c * U * t)[:, None] * G[l] for l, t in enumerate(taus)])   # label frame (fp56)


def gibbs_kernel(xi, c=0.5, ell="local"):
    """Correlated, positive semidefinite test covariance in the similarity variable: Gibbs kernel with correlation
    length c xi/(1+xi) (about y below 1/|k|, about 1/|k| above), amplitude f = sqrt(xi) e^{-xi/2}/(1+xi) (fp59)."""
    f = np.sqrt(xi) * np.exp(-0.5 * xi) / (1 + xi)
    l = (c * xi / (1 + xi) + 1e-12) if ell == "local" else c + 0 * xi      # "const": attached-eddy width ~ 1/|k|
    L2 = l[:, None]**2 + l[None, :]**2
    K = np.sqrt(2 * l[:, None] * l[None, :] / L2) * np.exp(-(xi[:, None] - xi[None, :])**2 / L2)
    return np.sqrt(f)[:, None] * K * np.sqrt(f)[None, :]


def initial_tables(cfg, g, tg, amp=0.1, decay=1.0, kernel="diag", ell="local"):
    th = np.pi * np.arange(cfg.Nt) / cfg.Nt
    xi = g.xi
    f = np.sqrt(xi) * np.exp(-0.5 * xi) / (1 + xi)
    r, gop = [], []
    for t in th:
        ops = Ops(g, t, wall=cfg.wall)
        C0 = np.diag(f) if kernel == "diag" else gibbs_kernel(xi, ell=ell)
        Pk = ops.P if cfg.smooth is None else smooth_projector(g, (np.cos(t), np.sin(t)), cfg.smooth)
        R = Pk @ np.kron(np.eye(3), C0) @ Pk.conj().T * amp
        r.append(0.5 * (R + R.conj().T))
        Ge = np.array([Pk @ expm(ops.L * tt) @ Pk * np.exp(-decay * tt) for tt in tg.xi])
        gop.append(lag_from_eul(ops, Ge, tg.xi))
    return np.array(r), np.array(gop)


def rho_cuts(cfg, g):
    """Grid-tied cuts (mechanical, 8.9 disclosure): a mode finer than the first wall spacing (|q| > 1/xi_1) or coarser
    than the grid (|q| < 1/xi_max) is not representable; aliasing at |q| xi_1 >> 1 gave spurious S1 growth (n = 12)."""
    lo = cfg.rho_min if cfg.rho_min is not None else 1.0 / g.xi[-1]
    hi = cfg.rho_cap if cfg.rho_cap is not None else 1.0 / g.xi[1]
    return lo, hi


def _work(j):
    cfg, g, tg, r, gop = _ST["cfg"], _ST["g"], _ST["tg"], _ST["r"], _ST["gop"]
    lo, hi = rho_cuts(cfg, g)
    th = np.pi * j / cfg.Nt
    F = Field(g, tg, r, gop)
    ops = Ops(g, th, wall=cfg.wall)
    sm = cfg.smooth
    S, Sl = sol_basis(ops) if sm is None else sol_basis_smooth(ops, sm)
    cache = ModeCache(F, tg.xi, wall=cfg.wall, smooth=sm)
    N, Gam, K = transfer_ops_theta(cache, th, alpha_quadrature(th, cfg.apsi, cfg.arho, lo, hi), tg.w)
    Rn = solve_R(ops, S, Sl, N, Gam, K["G"], Rold=r[j], dt=cfg.dt)
    # fine lag grid: each table interval split into cfg.sub substeps
    tf = [0.0]
    for a, b in zip(tg.xi[:-1], tg.xi[1:]):
        tf += list(np.linspace(a, b, cfg.sub + 1)[1:])
    tf = np.array(tf)
    idx = np.arange(0, len(tf), cfg.sub)
    Ge = response(ops, ModeCache(F, tf, wall=cfg.wall, smooth=sm), tf, s1_quadrature(cfg.qrho, cfg.qpsi, lo, hi), idx,
                  weight=cfg.weight, P=None if sm is None else S @ Sl)
    return Rn, lag_from_eul(ops, Ge, tg.xi)


def weighted_min_eig(g, R):
    w = np.sqrt(np.tile(g.w, 3))
    return np.linalg.eigvalsh(0.5 * (w[:, None] * (R + R.conj().T) * w[None, :])).min()


def energy(g, r):
    xi = g.xi; m = xi > 0
    wl = np.where(m, g.w / np.where(m, xi, 1.0), 0.0)
    return np.pi / r.shape[0] * 2 * sum(np.real(np.sum(np.tile(wl, 3) * np.diag(R))) for R in r)


def kappa_of(g, r):
    """kappa = sqrt(-int_0^{2pi} dtheta int dxi/xi Re r_12(xi, xi)); theta + pi gives the conjugate, same real part."""
    n = g.n; xi = g.xi; m = xi > 0
    wl = np.where(m, g.w / np.where(m, xi, 1.0), 0.0)
    I = -2 * np.pi / r.shape[0] * sum(np.real(np.sum(wl * np.diag(R[0:n, n:2 * n]))) for R in r)
    return np.sqrt(I) if I > 0 else float("nan"), I


def iterate(cfg, r, gop, g, tg, its, log=print):
    for it in range(its):
        _ST.update(cfg=cfg, g=g, tg=tg, r=r, gop=gop)
        with get_context("fork").Pool(cfg.procs) as pool:
            out = pool.map(_work, range(cfg.Nt))
        rn = np.array([o[0] for o in out]); gn = np.array([o[1] for o in out])
        if cfg.filt is not None:            # grid-scale control (fp58): R <- P F R F^+ P^+,  G <- P F G F P
            F3 = np.kron(np.eye(3), cheb_filter_matrix(g, order=cfg.filt))
            for j in range(cfg.Nt):
                P = Ops(g, np.pi * j / cfg.Nt, wall=cfg.wall).P
                R = P @ F3 @ rn[j] @ F3.conj().T @ P.conj().T
                rn[j] = 0.5 * (R + R.conj().T)
                gn[j] = P @ F3 @ gn[j] @ F3 @ P
        dr = np.abs(rn - r).max() / np.abs(rn).max(); dg = np.abs(gn - gop).max() / np.abs(gn).max()
        r = rn if cfg.dt is not None else (1 - cfg.relax) * r + cfg.relax * rn
        gop = (1 - cfg.relax) * gop + cfg.relax * gn
        mins = min(weighted_min_eig(g, R) for R in r) / max(np.abs(R).max() for R in r)
        log(f"it {it:3d}: rel change r {dr:.2e}  g {dg:.2e}  min weighted eig / max|r| {mins:+.2e}  E {energy(g, r):.4e}")
    return r, gop


def refine(r, gop, g_c, tg_c, cfg_f, g_f, tg_f):
    """Coarse solution -> start tables of the fine pass: angles by the Field's trigonometric interpolation, xi by
    barycentric interpolation (operators: G_f = M G_c E, with M coarse->fine and E fine->coarse sampling), lags by the
    Field's lag interpolation; then re-projected on the fine grid."""
    F = Field(g_c, tg_c, r, gop)
    Mc = np.kron(np.eye(3), g_c.interp_matrix(g_f.xi))
    E = np.kron(np.eye(3), g_f.interp_matrix(g_c.xi))
    rf, gf = [], []
    for j in range(cfg_f.Nt):
        th = np.pi * j / cfg_f.Nt
        m = (np.cos(th), np.sin(th))
        ops = Ops(g_f, th, wall=cfg_f.wall)
        P = ops.P if cfg_f.smooth is None else smooth_projector(g_f, m, cfg_f.smooth)
        R = P @ (Mc @ F.R(m) @ Mc.T) @ P.conj().T
        rf.append(0.5 * (R + R.conj().T))
        gf.append(np.array([P @ (Mc @ G @ E) @ P for G in F.Gop(m, tg_f.xi)]))
    return np.array(rf), np.array(gf)
