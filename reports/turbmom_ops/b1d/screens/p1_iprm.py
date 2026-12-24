"""Interacting Particle Representation Model (Kassinos & Reynolds 1996, 1997) in homogeneous turbulence; equations as in ../p1_carrier.md, section 2.
State: directions n (hemisphere is enough, n and -n are the same) and the stress R|n of the eddies in each direction, energy included as weight.
This file holds the model only. Exact-limit checks: p1_iprm_checks.py. No data are read here."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

I = np.eye(3)
LEVI = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    LEVI[a, b, c], LEVI[a, c, b] = 1.0, -1.0
coriolis = lambda om: 2 * np.einsum("ijk,j->ik", LEVI, np.asarray(om, float))       # W: acceleration is -W u
FITTED_NAMES = ("rho", "kap", "C0", "Cs", "Cw")
PUBLISHED = dict(rho=2.2, kap=8.5, C0=11 / 3, Cs=3.0, Cw=0.01)


def directions(nt):
    """Hemisphere n_y >= 0: Gauss points in n_y, 2 nt equal steps in angle about it; weights sum to 1."""
    x, w = np.polynomial.legendre.leggauss(nt)
    c, w = (x + 1) / 2, w / 2
    ph = 2 * np.pi * (np.arange(2 * nt) + 0.5) / (2 * nt)
    c, p = (g.ravel() for g in np.meshgrid(c, ph, indexing="ij"))
    s = np.sqrt(1 - c**2)
    return np.array([s * np.cos(p), c, s * np.sin(p)]).T, np.repeat(w / (2 * nt), 2 * nt)


def isotropic(nt):
    n, w = directions(nt)
    return n, w[:, None, None] * (I - n[:, :, None] * n[:, None, :]) / 2            # q^2 = 1


def adapted(nt, maps):
    """Start directions for long runs. n(t) = A(t) n(0), normalised, with one matrix A for all directions, so the directions that matter at time t fill the
    image of the sphere under A(t)^-1. One direction set per map B: n = B u/|B u|, u even on the sphere; its density is p_B(n) = 1/(|det B| |B^-1 n|^3).
    The sets are joined with weights p_B/sum of all p (balance rule), so the sum integrates any smooth function whatever the maps are."""
    u, w = directions(nt)
    maps = [I] + [np.asarray(B) / abs(np.linalg.det(B))**(1 / 3) for B in maps]
    inv = [np.linalg.inv(B) for B in maps]
    N, V = [], []
    for B in maps:
        n = u @ B.T
        n /= np.linalg.norm(n, axis=1)[:, None]
        N.append(n), V.append(w / sum(np.linalg.norm(n @ C.T, axis=1)**-3 for C in inv))
    return np.concatenate(N), np.concatenate(V)


def even(n):
    """Isotropic turbulence, q^2 = 1, per unit weight."""
    return (I - n[:, :, None] * n[:, None, :]) / 2


def solve(nt, times, G, W, c, start=even, spacing=3.0, reach=4, **kw):
    """march() with joined direction sets. The horizon grows by `reach` map times per pass, each pass using the maps found so far (one even set thins out after
    about 15 shear times), and the last pass repeats the full time with all maps. spacing: time between maps. The maps only place points; they carry no physics."""
    times = np.asarray(times, float)
    tj = np.arange(spacing, times[-1] + 1e-9, spacing)
    grid = np.unique(np.concatenate([times, tj]))
    maps, last = [], False
    while True:
        end = min(len(tj), len(maps) + reach)
        last = len(maps) == len(tj)
        stop = grid if last else grid[grid <= tj[end - 1] + 1e-9]
        n, w = adapted(nt, maps)
        out = march(n, w[:, None, None] * start(n), stop, G, W, c, **kw)
        if last:
            return [out[i] for i in np.searchsorted(grid, times)]
        maps = [np.linalg.inv(out[i]["map"]) for i in np.searchsorted(grid, tj[:end])]


def tensors(n, R):
    e = np.trace(R, axis1=1, axis2=2)
    q2 = e.sum()
    return q2, R.sum(0) / q2, (n * e[:, None]).T @ n / q2, e


def rapid_pressure(n, R, H):
    """Pressure-strain of the exact linear part for the gradient seen by it, H = 2 G + W: sum over directions of H_km (R_im n_k n_j + R_jm n_k n_i)."""
    a = np.einsum("pk,km,pim->pi", n, H, R)
    b = a.T @ n
    return b + b.T


def turning_gradient(n, R, G, epsk, c):
    """Gn: the gradient that turns n (used for the map only)."""
    if not epsk > 0:
        return G
    _, r, d, _ = tensors(n, R)
    rd = r @ d
    return G + c["rho"] * epsk / 2 / np.trace(rd @ r) * rd


def rhs(n, R, G, W, epsk, c):
    """Rates of n and R|n. epsk = eps/k; 0 switches the nonlinear part off."""
    q2, r, d, e = tensors(n, R)
    if epsk > 0:
        rd = r @ d
        iT = epsk / 2 / np.trace(rd @ r)                                             # eps/(q^2 r_ik d_km r_mi)
        Gn, Gv = G + c["rho"] * iT * rd, G + iT * rd
        om = np.einsum("ipq,qp->i", LEVI, rd)
        f = I - r - d
        cr = c["kap"] * iT * np.sqrt(om @ om) * np.maximum(((n @ f) * n).sum(1), 0)
    else:
        Gn = Gv = G
        cr = None
    L = Gv + W
    nG = n @ Gn                                                                      # G_ki n_k
    dn = -nG + (nG * n).sum(1)[:, None] * n
    LR = L @ R
    a = (R @ (n @ (Gn + L))[:, :, None])[:, :, 0]
    an = a[:, :, None] * n[:, None, :]
    dR = -LR - LR.transpose(0, 2, 1) + an + an.transpose(0, 2, 1)
    if cr is not None:
        dR -= cr[:, None, None] * (2 * R - e[:, None, None] * (I - n[:, :, None] * n[:, None, :]))
    return dn, dR


def fastest(n, R, G, W, epsk, c):
    """Largest rate in the equations; the step is dt x 4/rate where that is below dt. The nonlinear rate goes as 1/(r d r) and becomes large when eddies align."""
    v = np.linalg.norm(G) + np.linalg.norm(W)
    if epsk > 0:
        _, r, d, _ = tensors(n, R)
        rd = r @ d
        iT = epsk / 2 / np.trace(rd @ r)
        om = np.einsum("ipq,qp->i", LEVI, rd)
        v += iT * ((1 + c["rho"]) * np.linalg.norm(rd) + 2 * c["kap"] * np.sqrt(om @ om))
    return v


def production(R, G):
    return -np.sum(G * R.sum(0))


def eps_rate(n, R, G, W, epsk, c):
    """d ln(eps)/dt."""
    q2, r, d, _ = tensors(n, R)
    A = G + W / 2                                                                    # absolute gradient; vorticity vector from its skew part
    vort = np.einsum("ijk,kj->i", LEVI, A)
    return -c["C0"] * epsk / 2 + c["Cs"] / 2 * production(R, G) / (q2 / 2) - c["Cw"] * np.sqrt(max(vort @ d @ vort, 0))


def march(n, R, times, G, W, c, epsk0=None, epsk=None, dt=0.02, keep=False):
    """Runge-Kutta 4. Either epsk0 (then the eps equation is on) or epsk(t), a prescribed eps/k. G, W: arrays or functions of time.
    Returns per station: b, ln k, eps/k, state (if keep). Energy is rescaled along the way; ln k keeps the total."""
    fG, fW = (g if callable(g) else (lambda t, g=g: g) for g in (G, W))
    n, R = n.copy(), R.copy()
    q0 = np.trace(R.sum(0))
    A = I.copy()
    lk, le = 0.0, None if epsk0 is None else np.log(epsk0)                           # le = ln(eps/k)
    out = []

    def rate(t, n, R, le):
        x = epsk(t) if le is None else np.exp(le)
        g, w = fG(t), fW(t)
        dn, dR = rhs(n, R, g, w, x, c)
        if le is None:
            return dn, dR, None
        dk = np.trace(dR.sum(0)) / np.trace(R.sum(0))
        return dn, dR, eps_rate(n, R, g, w, x, c) - dk

    def store():
        q2, r, d, _ = tensors(n, R)
        out.append(dict(b=r - I / 3, d=d, lnk=lk + np.log(q2 / q0), epsk=epsk(times[len(out)]) if le is None else np.exp(le), map=A.copy(), state=(n.copy(), R.copy()) if keep else None))

    store()
    for t0, t1 in zip(times, times[1:]):
        t = t0
        while t1 - t > 1e-12 * max(1, abs(t1)):
            v = fastest(n, R, fG(t), fW(t), epsk(t) if le is None else np.exp(le), c)
            if not v < 1e4:
                raise FloatingPointError(f"rate {v:.1e} at time {t:.2f}")
            h = min(dt, 4 * dt / v)
            left = max((t1 - t) / h, 1e-9)
            h = (t1 - t) / np.ceil(left) if left < 20 else h                         # land on the station with equal last steps
            k1 = rate(t, n, R, le)
            add = lambda k, s: (n + s * k[0], R + s * k[1], None if le is None else le + s * k[2])
            k2 = rate(t + h / 2, *add(k1, h / 2))
            k3 = rate(t + h / 2, *add(k2, h / 2))
            k4 = rate(t + h, *add(k3, h))
            n = n + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            R = R + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            if le is not None:
                le = le + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
            gn = turning_gradient(n, R, fG(t + h), epsk(t + h) if le is None else np.exp(le), c)
            X = -h * gn.T
            A = (I + X + X @ X / 2 + X @ X @ X / 6) @ A                              # first order in how Gn varies: enough to place points
            A /= abs(np.linalg.det(A))**(1 / 3)
            n /= np.linalg.norm(n, axis=1)[:, None]
            a = (R @ n[:, :, None])[:, :, 0]                                         # R|n . n = 0 is kept by the equations only if exact; step errors can grow, so
            R = R - a[:, :, None] * n[:, None, :] - n[:, :, None] * a[:, None, :] + (a * n).sum(1)[:, None, None] * (n[:, :, None] * n[:, None, :])   # R is put back: P R P
            q2 = np.trace(R.sum(0))
            lk += np.log(q2 / q0)
            R *= q0 / q2
            t += h
        store()
    return out
