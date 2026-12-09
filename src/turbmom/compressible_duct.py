"""Compressible (cold isothermal wall) square duct with the principle: the 2-D cross-section of
Result 19 combined with the variable-property closure and energy equation of Result 22. No new
constants and no new modelling choice: every ingredient is reused as it was validated.

Global wall units (rho_w, perimeter-averaged u*_tau, nu_w), one quadrant (walls y = 0, z = 0,
symmetry at y = z = Re*_tau):
    div[(mu^ + mu_t) grad U] = -G,  G = 2 / Re*_tau         (perimeter-averaged tau_w = 1)
    c_pT div[(mu^/Pr + mu_t/Pr_t) grad T^] = -(mu^ + mu_t) |grad U|^2,   T^ = 1 at the walls
    c_pT = c_p T_w / u_tau^2 = 1 / ((gamma - 1) M_tau^2),  M_tau = M_b / u_b+
    mu_t = rho^ l^2 |grad U|,  l = kappa d (1 - exp(-d sqrt(rho^)/mu^ sqrt(tau_lam) / A)) tau^p
tau = laminar stress field under the same forcing (constant-property Poisson solution, as in the
incompressible duct), normalised by its value at the foot point on the nearest wall.
rho^ = 1/T^ (uniform pressure), mu^ = T^^omega. Re*_tau is iterated to match the mass-flux
Reynolds number Re_b = 2 Re*_tau <rho^ U+>.

Optional (off by default, Result 42), const={"BM": value}: A -> A / (1 + BM M_tau p*) for p* < 0, with
p* = (d tau/d n+)/(d n*/d n+) along the normal n of the nearest wall (n* = n sqrt(rho^)/mu^) and
M_tau = M_b/u_b+ of the previous iterate, as in compressible.py.

Optional (Result 45), pstar= the stress-gradient input of that rule (only used when BM is set):
  "laminar" (default, Result 42): d tau/d n of the laminar stress field normalised at the foot point;
  "mean":   the half-section mean gradient of the wall-normal stress component, which falls from
            tau_w(foot) at the wall to zero at the opposite symmetry plane a distance h away:
            d tau/d n+ = -1/Re*_tau everywhere (exactly the channel/pipe -1/Re_tau);
  "solved": d tau_n/d n of the solved turbulent stress tau_n = (mu^ + mu_t) dU/dn of the current
            iterate, normalised by the solved foot wall stress, iterated to convergence.
All three are divided by d n*/d n+ (global semi-local units, as in Result 42).
"""
from __future__ import annotations

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from .principle import CONST, damping_A
from .duct import grid, _gradmag


def _operator(coef, x):
    """Matrix of div(coef grad .) on the quadrant (finite volumes, symmetry at the far faces),
    with Dirichlet rows (value 0) at the walls iy = 0 and iz = 0."""
    n = len(x); idx = np.arange(n * n).reshape(n, n); dx = np.diff(x)
    vol = np.empty(n); vol[1:-1] = 0.5 * (x[2:] - x[:-2]); vol[0] = 0.5 * dx[0]; vol[-1] = 0.5 * dx[-1]
    my = 0.5 * (coef[1:, :] + coef[:-1, :]) / dx[:, None]
    mz = 0.5 * (coef[:, 1:] + coef[:, :-1]) / dx[None, :]
    R, C, V = [], [], []; diag = np.zeros(n * n)
    for src, dst, c in ((idx[:-1, :], idx[1:, :], my / vol[:-1, None]), (idx[1:, :], idx[:-1, :], my / vol[1:, None]),
                        (idx[:, :-1], idx[:, 1:], mz / vol[None, :-1]), (idx[:, 1:], idx[:, :-1], mz / vol[None, 1:])):
        R.append(src.ravel()); C.append(dst.ravel()); V.append(c.ravel()); np.add.at(diag, src.ravel(), -c.ravel())
    wall = np.zeros((n, n), bool); wall[0, :] = True; wall[:, 0] = True
    keep = ~wall.ravel()
    r = np.concatenate(R + [idx.ravel()]); c = np.concatenate(C + [idx.ravel()]); v = np.concatenate(V + [diag])
    m = keep[r]
    r, c, v = r[m], c[m], v[m]
    wi = idx[wall]
    r = np.concatenate([r, wi]); c = np.concatenate([c, wi]); v = np.concatenate([v, np.ones(len(wi))])
    return sp.csr_matrix((v, (r, c)), shape=(n * n, n * n)), wall, vol


def solve(Re_b, M_b, Re0, n=100, Pr=0.71, Prt=0.9, omega=0.683, gamma=1.4, iters=800, tol=1e-7,
          relax=0.5, const=None, verbose=False, pstar="laminar"):
    k = {**CONST, **(const or {})}
    eta = grid(Re0, n) / Re0                      # fixed grid in units of the half-side
    Re = Re0
    T = np.ones((n, n)); nut = np.zeros((n, n))
    near_bottom = None
    Mt = 0.0
    for it in range(iters):
        x = eta * Re
        rho = 1 / T; mu = T ** omega
        A, wall, vol = _operator(mu + nut, x)
        b = np.full(n * n, -2.0 / Re); b[wall.ravel()] = 0
        U = spla.spsolve(A, b).reshape(n, n)
        g = _gradmag(U, x)
        if it == 0:                                # constant-property laminar stress field
            tlam = g.copy(); tlam_w = np.maximum((U[1, :] - U[0, :]) / (x[1] - x[0]), 1e-12)
            Y, Z = np.meshgrid(eta, eta, indexing="ij"); near_bottom = Y <= Z
            tlf = np.where(near_bottom, tlam_w[None, :] * np.ones((n, 1)), tlam_w[:, None] * np.ones((1, n)))
            tau = np.maximum(tlam / tlf, 1e-12)
        d = np.where(near_bottom, Y, Z) * Re
        ys = d * np.sqrt(rho) / mu
        Aeff = k["A"]
        pst_min_den = None; pst = None
        if k.get("BM") and Mt:
            # optional (Result 42): p* along the normal of the nearest wall (y for the bottom wall, z for the side wall)
            dn = lambda f: np.where(near_bottom, np.gradient(f, x, axis=0), np.gradient(f, x, axis=1))
            if pstar == "laminar":
                dtau = dn(tau)
            elif pstar == "mean":                  # Result 45, C1: -1/h in global wall units (h = Re)
                dtau = np.full((n, n), -1.0 / Re)
            elif pstar == "solved":                # Result 45, C2: solved turbulent wall-normal stress
                tn = np.where(near_bottom, (mu + nut) * np.gradient(U, x, axis=0), (mu + nut) * np.gradient(U, x, axis=1))
                twf = np.where(near_bottom, tn[0, :][None, :] * np.ones((n, 1)), tn[:, 0][:, None] * np.ones((1, n)))
                dtau = dn(tn / np.maximum(twf, 1e-12))
            else:
                raise ValueError(pstar)
            pst = dtau / np.maximum(dn(ys), 1e-12)
            Aeff = damping_A(k["A"], k["BM"] * Mt, pst)
            pst_min_den = float(np.min(1 + k["BM"] * Mt * np.minimum(pst, 0.0)))
        l = k["kappa"] * d * (1 - np.exp(-ys * np.sqrt(tlam) / Aeff)) * tau ** k["p"]
        nut_new = rho * l**2 * g
        w = vol[:, None] * vol[None, :]
        m = (rho * U * w).sum() / w.sum(); rb = (rho * w).sum() / w.sum(); ub = m / rb
        Mt = M_b / ub; cpT = 1 / ((gamma - 1) * Mt**2)
        AT, _, _ = _operator(cpT * (mu / Pr + nut / Prt), x)
        bT = -((mu + nut) * g**2).ravel(); bT[wall.ravel()] = 0
        Tn = 1 + spla.spsolve(AT, bT).reshape(n, n)
        Ren = Re * (Re_b / (2 * Re * m)) ** 0.7
        ch = max(np.max(np.abs(Tn - T)), abs(Ren / Re - 1), np.max(np.abs(nut_new - nut)) / max(nut_new.max(), 1e-12))
        nut = (1 - relax) * nut + relax * nut_new
        T = (1 - relax) * T + relax * Tn
        Re = (1 - relax) * Re + relax * Ren
        if verbose and it % 20 == 0:
            print(it, Re, ch, T.max(), flush=True)
        if ch < tol and it > 10:
            break
    tw = (mu[0, :] + nut[0, :]) * (U[1, :] - U[0, :]) / (x[1] - x[0])
    return dict(Re_tau=Re, eta=eta, U=U, T=T, rho=1 / T, ub=ub, rb=rb, Cf=2 / (rb * ub**2), tw=tw, iters=it + 1, change=ch, min_den=pst_min_den, pstar=pst)
