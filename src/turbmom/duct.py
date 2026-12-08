"""Fully developed flow in a square duct with the principle (constants frozen): the first
test where the cross-section is two-dimensional.

    d/dy[(1 + nu_t) dU/dy] + d/dz[(1 + nu_t) dU/dz] = -G,   G = 2 / Re_tau*
in global wall units (perimeter-averaged u*_tau, nu = 1; side 2 Re_tau*), solved on one
quadrant: walls at y = 0 and z = 0, symmetry at y = z = Re_tau*. The perimeter-averaged wall
stress is 1 by construction of G (force balance).

Principle, applied pointwise with the NEAREST wall (distance d, foot point on that wall):
    tau  = local total stress (1 + nu_t)|grad U|  /  tau_w(foot)
    l    = kappa d (1 - exp(-d sqrt(tau_w(foot)) sqrt(tau) / A)) tau^p,   nu_t = l^2 |grad U|
No secondary flows (an isotropic eddy viscosity cannot produce them).
"""
from __future__ import annotations

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from .principle import CONST


def grid(Re, n=120, first=0.3):
    """Nodes from the wall (0) to the centre (Re), clustered at the wall."""
    s = np.linspace(0, 1, n)
    b = np.arcsinh(Re / first / n) if Re / first / n > 1 else 1.0
    # tanh stretching, solve for strength so the first cell is ~first
    for beta in np.linspace(0.5, 8, 400):
        x = Re * (1 - np.tanh(beta * (1 - s)) / np.tanh(beta))
        if x[1] < first:
            break
    return x


def _gradmag(U, x):
    """|grad U| at nodes from face gradients (mean of the squared one-sided differences in each
    direction), which couples every node to its neighbours; central differences decouple odd
    and even nodes and let the eddy viscosity form a checkerboard."""
    dx = np.diff(x)
    fy = np.diff(U, axis=0) / dx[:, None]; fz = np.diff(U, axis=1) / dx[None, :]
    gy2 = np.zeros_like(U); gz2 = np.zeros_like(U)
    gy2[1:-1] = 0.5 * (fy[1:] ** 2 + fy[:-1] ** 2); gy2[0] = fy[0] ** 2; gy2[-1] = 0.5 * fy[-1] ** 2   # symmetry: zero gradient beyond
    gz2[:, 1:-1] = 0.5 * (fz[:, 1:] ** 2 + fz[:, :-1] ** 2); gz2[:, 0] = fz[:, 0] ** 2; gz2[:, -1] = 0.5 * fz[:, -1] ** 2
    return np.sqrt(gy2 + gz2)


def solve(Re, n=120, iters=400, relax=0.5, tol=1e-8, const=None, tw_floor=0.05, verbose=False, tau_mode="laminar", nut_fixed=None):
    k = {**CONST, **(const or {})}
    x = grid(Re, n)
    Y, Z = np.meshgrid(x, x, indexing="ij")          # U[iy, iz]
    G = 2.0 / Re
    N = n * n
    idx = np.arange(N).reshape(n, n)
    dx = np.diff(x)
    vol = np.empty(n); vol[1:-1] = 0.5 * (x[2:] - x[:-2]); vol[0] = 0.5 * dx[0]; vol[-1] = 0.5 * dx[-1]
    nut = np.zeros((n, n)) if nut_fixed is None else nut_fixed
    U = np.zeros((n, n))
    for it in range(iters):
        mu = 1.0 + nut
        rows, cols, vals = [], [], []
        b = np.zeros(N)
        def add(i, j, v):
            rows.append(i); cols.append(j); vals.append(v)
        # vectorised assembly
        A_diag = np.zeros((n, n))
        # y-direction faces
        my = 0.5 * (mu[1:, :] + mu[:-1, :]) / dx[:, None]          # face between iy and iy+1
        mz = 0.5 * (mu[:, 1:] + mu[:, :-1]) / dx[None, :]
        I = idx
        r_list = []; c_list = []; v_list = []
        # flux into cell (iy,iz) from (iy+1,iz): my[iy] * (U[iy+1]-U[iy]) / vol_y[iy]
        for (src, dst, coef) in (
            (I[:-1, :], I[1:, :], my / vol[:-1, None]),        # north neighbour of rows 0..n-2
            (I[1:, :], I[:-1, :], my / vol[1:, None]),         # south neighbour of rows 1..n-1
            (I[:, :-1], I[:, 1:], mz / vol[None, :-1]),
            (I[:, 1:], I[:, :-1], mz / vol[None, 1:]),
        ):
            r_list.append(src.ravel()); c_list.append(dst.ravel()); v_list.append(coef.ravel())
            np.add.at(A_diag.ravel(), src.ravel(), -coef.ravel())
        r = np.concatenate(r_list + [idx.ravel()]); c = np.concatenate(c_list + [idx.ravel()])
        v = np.concatenate(v_list + [A_diag.ravel()])
        A = sp.csr_matrix((v, (r, c)), shape=(N, N))
        b = -G * np.ones(N)
        # Dirichlet walls: iy = 0 or iz = 0
        wall = np.zeros((n, n), bool); wall[0, :] = True; wall[:, 0] = True
        wi = idx[wall]
        A = A.tolil();
        for i in wi:
            A.rows[i] = [i]; A.data[i] = [1.0]
        A = A.tocsr(); b[wi] = 0.0
        Un = spla.spsolve(A, b).reshape(n, n)
        ch = np.max(np.abs(Un - U)) / max(Un.max(), 1e-12)
        U = Un
        # closure
        if nut_fixed is not None:
            break
        g = _gradmag(U, x)
        if it == 0:
            # first solve has nu_t = 0: the laminar flow under the same forcing. Its stress field
            # |grad U_lam| depends on geometry and forcing only (exactly 1 - eta in a channel,
            # r/R in a pipe); its perimeter-averaged wall stress is 1, as for the turbulent flow.
            tlam = g.copy()
            tlam_w = np.maximum((U[1, :] - U[0, :]) / dx[0], 1e-12)
        twb = mu[0, :] * (U[1, :] - U[0, :]) / dx[0]            # bottom wall (y = 0), along z
        twb = np.maximum(twb, tw_floor)
        near_bottom = Y <= Z
        d = np.where(near_bottom, Y, Z)
        twf = np.where(near_bottom, twb[None, :] * np.ones((n, 1)), twb[:, None] * np.ones((1, n)))  # symmetric quadrant
        if tau_mode == "laminar":
            tlf = np.where(near_bottom, tlam_w[None, :] * np.ones((n, 1)), tlam_w[:, None] * np.ones((1, n)))
            tau = np.maximum(tlam / tlf, 1e-12)
            tloc = tlam                                     # local stress in global units, for the damping
        else:                                               # self-referential: (1 + nu_t)|grad U| (ill-posed)
            tau = np.maximum(mu * g / twf, 1e-12)
            tloc = twf * tau
        l = k["kappa"] * d * (1 - np.exp(-d * np.sqrt(tloc) / k["A"])) * tau ** k["p"]
        nut = (1 - relax) * nut + relax * l**2 * g
        if verbose and it % 20 == 0:
            print(it, ch)
        if ch < tol and it > 5:
            break
    # bulk velocity over the quadrant
    wq = vol[:, None] * vol[None, :]
    Ub = (U * wq).sum() / wq.sum()
    tw_wall = (1.0 + nut[0, :]) * (U[1, :] - U[0, :]) / dx[0]
    return dict(x=x, U=U, nut=nut, Ub=Ub, Uc=U[-1, -1], tw=tw_wall, iters=it + 1)


def _grad2(U, xy, xz):
    """|grad U| on a tensor grid with different spacings in y (axis 0) and z (axis 1); face-based as _gradmag."""
    dy = np.diff(xy); dz = np.diff(xz)
    fy = np.diff(U, axis=0) / dy[:, None]; fz = np.diff(U, axis=1) / dz[None, :]
    gy2 = np.zeros_like(U); gz2 = np.zeros_like(U)
    gy2[1:-1] = 0.5 * (fy[1:] ** 2 + fy[:-1] ** 2); gy2[0] = fy[0] ** 2; gy2[-1] = 0.5 * fy[-1] ** 2
    gz2[:, 1:-1] = 0.5 * (fz[:, 1:] ** 2 + fz[:, :-1] ** 2); gz2[:, 0] = fz[:, 0] ** 2; gz2[:, -1] = 0.5 * fz[:, -1] ** 2
    return np.sqrt(gy2 + gz2)


def solve_rect(Re, AR, ny=100, nz=None, iters=600, relax=0.5, tol=1e-8, const=None):
    """Rectangular duct, half-height h, half-width AR*h, global wall units (perimeter-averaged u_tau,
    nu = 1, h = Re). One quadrant: walls y = 0 (long wall) and z = 0 (short wall), symmetry at
    y = Re, z = AR Re. Force balance: G = (1 + AR) / (AR Re). Same closure as solve()
    (tau = laminar stress field of the same forcing, nearest wall)."""
    k = {**CONST, **(const or {})}
    nz = nz or int(ny * min(AR, 4))
    xy = grid(Re, ny); xz = grid(AR * Re, nz)
    Y, Z = np.meshgrid(xy, xz, indexing="ij")
    G = (1 + AR) / (AR * Re)
    N = ny * nz; idx = np.arange(N).reshape(ny, nz)
    dy = np.diff(xy); dz = np.diff(xz)
    vy = np.empty(ny); vy[1:-1] = 0.5 * (xy[2:] - xy[:-2]); vy[0] = 0.5 * dy[0]; vy[-1] = 0.5 * dy[-1]
    vz = np.empty(nz); vz[1:-1] = 0.5 * (xz[2:] - xz[:-2]); vz[0] = 0.5 * dz[0]; vz[-1] = 0.5 * dz[-1]
    wall = np.zeros((ny, nz), bool); wall[0, :] = True; wall[:, 0] = True
    near_y = Y <= Z                                   # nearest wall is y = 0
    d = np.where(near_y, Y, Z)
    nut = np.zeros((ny, nz)); U = np.zeros((ny, nz))
    for it in range(iters):
        mu = 1.0 + nut
        my = 0.5 * (mu[1:, :] + mu[:-1, :]) / dy[:, None]; mz = 0.5 * (mu[:, 1:] + mu[:, :-1]) / dz[None, :]
        R_, C_, V_ = [], [], []; diag = np.zeros(N)
        for src, dst, c in ((idx[:-1, :], idx[1:, :], my / vy[:-1, None]), (idx[1:, :], idx[:-1, :], my / vy[1:, None]),
                            (idx[:, :-1], idx[:, 1:], mz / vz[None, :-1]), (idx[:, 1:], idx[:, :-1], mz / vz[None, 1:])):
            R_.append(src.ravel()); C_.append(dst.ravel()); V_.append(c.ravel()); np.add.at(diag, src.ravel(), -c.ravel())
        r = np.concatenate(R_ + [idx.ravel()]); c = np.concatenate(C_ + [idx.ravel()]); v = np.concatenate(V_ + [diag])
        keep = ~wall.ravel()[r]
        wi = idx[wall]
        r = np.concatenate([r[keep], wi]); c = np.concatenate([c[keep], wi]); v = np.concatenate([v[keep], np.ones(len(wi))])
        A = sp.csr_matrix((v, (r, c)), shape=(N, N))
        b = np.full(N, -G); b[wi] = 0
        Un = spla.spsolve(A, b).reshape(ny, nz)
        ch = np.max(np.abs(Un - U)) / max(Un.max(), 1e-12); U = Un
        g = _grad2(U, xy, xz)
        if it == 0:
            tlam = g.copy()
            tw_y = np.maximum((U[1, :] - U[0, :]) / dy[0], 1e-12)     # along the long wall (function of z)
            tw_z = np.maximum((U[:, 1] - U[:, 0]) / dz[0], 1e-12)     # along the short wall (function of y)
            foot = np.where(near_y, tw_y[None, :] * np.ones((ny, 1)), tw_z[:, None] * np.ones((1, nz)))
            tau = np.maximum(tlam / foot, 1e-12)
        l = k["kappa"] * d * (1 - np.exp(-d * np.sqrt(tlam) / k["A"])) * tau ** k["p"]
        nut = (1 - relax) * nut + relax * l**2 * g
        if ch < tol and it > 5:
            break
    w = vy[:, None] * vz[None, :]
    Ub = (U * w).sum() / w.sum()
    return dict(Ub=Ub, U=U, xy=xy, xz=xz, iters=it + 1)
