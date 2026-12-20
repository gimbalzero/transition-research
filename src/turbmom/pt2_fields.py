"""Prescribed 2-D fields of the D87 check script (validation/turbmom_d87_field_operator.py), copied verbatim for the
unit tests of `turbmom.pt2` (the script itself is frozen with its log and builds the same fields inline)."""
import numpy as np

from . import sigma as SG
from .pt2 import Field

INF = np.inf


def extruded(y, uy_prof, tau_prof, nu, nx=5):
    xs = np.linspace(0.0, 1.0, nx)
    Z = np.zeros((nx, len(y)))
    U = np.tile(np.concatenate([[0.0], np.cumsum(0.5 * (uy_prof[1:] + uy_prof[:-1]) * np.diff(y))]), (nx, 1))
    fx = np.tile(np.gradient(tau_prof, y), (nx, 1))           # f = d tau / dy (= dp/dx), uniform in x
    return Field(xs, y, U, Z, Z, np.tile(uy_prof, (nx, 1)), Z, Z, fx, Z, nu,
                 dict(left="periodic", right="periodic", bottom="wall", top="wall"),
                 [[(xs[0] - 10, y[0]), (xs[-1] + 10, y[0])], [(xs[0] - 10, y[-1]), (xs[-1] + 10, y[-1])]])



def wake_field(eps, nx=41, ny=401, Ud0=0.2, eta0=2.27):
    x0 = 1.0 / eps; xs = np.linspace(x0 - 3.0, x0 + 3.0, nx); ys = np.linspace(-4.0, 4.0, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    dl = np.sqrt(X / x0); Ud = Ud0 / dl; mm = Ud * dl                   # delta = sqrt(x x0) * eps x0 / x0, m const
    et = Y / dl; ae = np.abs(et); inside = ae < eta0
    ph = np.where(inside, (1 - (ae / eta0) ** 1.5) ** 2, 0.0)
    dph = np.where(inside, 2 * (1 - (ae / eta0) ** 1.5) * (-1.5 * ae ** 0.5 / eta0 ** 1.5) * np.sign(et), 0.0)
    xx = X / (eps * x0) * eps                                           # x in units where delta(x0) = 1: x0 = 1/eps
    U = 1.0 - Ud * ph
    uy = -Ud * dph / dl
    ux = (Ud / (2 * xx)) * (ph + et * dph) * eps * 0 + (Ud / (2 * X)) * (ph + et * dph)
    V = -(mm / (2 * X)) * et * ph * 1.0
    detph = ph + et * dph
    vx = (mm / (2 * X**2)) * (et * ph + 0.5 * et * detph)
    vy = -ux
    return Field(xs, ys, U, V, ux, uy, vx, vy, U * ux + V * uy, U * vx + V * vy, 1e-5,
                 dict(left="stream", right="stream", bottom="stream", top="stream"), []), nx // 2


def bl_field(eps, nx=41, ny=301, nexp=4):
    x0 = 1.0 / eps; xs = np.linspace(x0 - 3.0, x0 + 3.0, nx); ys = np.linspace(0.0, 2.5, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    dl = eps * X; et = Y / dl; inside = et < 1
    Fv = np.where(inside, 1 - (1 - et) ** nexp, 1.0); dF = np.where(inside, nexp * (1 - et) ** (nexp - 1), 0.0)
    Gv = np.where(inside, et + ((1 - et) ** (nexp + 1) - 1) / (nexp + 1), et - 1.0 / (nexp + 1))
    U = Fv; uy = dF / dl; ux = -dF * et * eps / dl
    V = -eps * (Gv - et * Fv); vy = -ux; vx = -eps**2 * et**2 * dF / dl
    fx = U * ux + V * uy
    nu = 1e-4
    return Field(xs, ys, U, V, ux, uy, vx, vy, fx, U * vx + V * vy, nu,
                 dict(left="stream", right="stream", bottom="wall", top="stream"),
                 [[(xs[0] - 50, 0.0), (xs[-1] + 50, 0.0)]]), nx // 2


def mix_field(eps, nx=41, ny=401, r=0.6):
    x0 = 1.0 / eps; xs = np.linspace(x0 - 3.0, x0 + 3.0, nx); ys = np.linspace(-6.0, 6.0, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    dl = eps * X; et = Y / dl; dU = 1 - r; Um = 0.5 * (1 + r)
    sech2 = 1 / np.cosh(et) ** 2
    U = Um + 0.5 * dU * np.tanh(et); uy = 0.5 * dU * sech2 / dl; ux = -0.5 * dU * sech2 * et * eps / dl
    V = -0.5 * dU * eps * (np.log(np.cosh(et)) - et * np.tanh(et)); vy = -ux; vx = -0.5 * dU * eps**2 * et**2 * sech2 / dl
    U[:, 0] = r; U[:, -1] = 1.0                                         # stream values at the far boundaries
    return Field(xs, ys, U, V, ux, uy, vx, vy, U * ux + V * uy, U * vx + V * vy, 1e-5,
                 dict(left="stream", right="stream", bottom="stream", top="stream"), []), nx // 2


def cyl_field(n=241, Rc=1.0, wall=None):
    xs = np.linspace(-2.2, 2.2, n); ys = np.linspace(-2.2, 2.2, n)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    rr = np.hypot(X, Y); th_ = np.arctan2(Y, X)
    ur = (1 - Rc**2 / np.maximum(rr, 1e-9) ** 2) * np.cos(th_); ut = -(1 + Rc**2 / np.maximum(rr, 1e-9) ** 2) * np.sin(th_)
    bl = np.tanh(np.maximum(rr - Rc, 0.0) / 0.08)
    U = (ur * np.cos(th_) - ut * np.sin(th_)) * bl; V = (ur * np.sin(th_) + ut * np.cos(th_)) * bl
    Ux = np.gradient(U, xs, axis=0); Uy = np.gradient(U, ys, axis=1); Vx = np.gradient(V, xs, axis=0); Vy = np.gradient(V, ys, axis=1)
    fx = U * Ux + V * Uy; fy = U * Vx + V * Vy
    return Field(xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, 1e-4,
                 dict(left="stream", right="stream", bottom="stream", top="stream"), [wall],
                 solid=lambda x, y: np.hypot(np.asarray(x), np.asarray(y)) < Rc - 1e-12)


def step_field(nx, ny):
    xs = np.linspace(-2.0, 10.0, nx); ys = np.linspace(0.0, 3.0, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    yw = np.where(X < 0, 1.0, 0.0)
    yc = np.where(X < 0, 1.0, 1.0 - 0.08 * np.maximum(X, 0))
    w = 0.06 + 0.06 * np.maximum(X, 0)
    beta = 0.25 * np.maximum(X, 0) * np.exp(-np.maximum(X, 0) / 3.0)
    core = (1 + beta) / 2 * (1 + np.tanh((Y - yc) / w)) - beta
    U = np.tanh((3.0 - Y) / 0.12) * np.tanh(np.maximum(Y - yw, 0) / 0.08) * core
    # recirculation vortex below the shear layer, zero at the floor
    G = 0.6 * np.exp(-((X - 3.0) / 1.4) ** 2 - ((Y - 0.45) / 0.35) ** 2) * np.minimum(Y, 1.0) ** 2
    U = U + np.gradient(G, ys, axis=1) * (X >= 0)
    V = -np.gradient(G, xs, axis=0) * (X >= 0)
    solid = Y < yw - 1e-12
    U[solid] = 0.0; V[solid] = 0.0
    Ux = np.gradient(U, xs, axis=0); Uy = np.gradient(U, ys, axis=1)
    Vx = np.gradient(V, xs, axis=0); Vy = np.gradient(V, ys, axis=1)
    P = -0.5 * (U**2 + V**2) + 0.02 * X
    fx = U * Ux + V * Uy + np.gradient(P, xs, axis=0)
    fy = U * Vx + V * Vy + np.gradient(P, ys, axis=1)
    F = Field(xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, 1e-4,
              dict(left="stream", right="stream", bottom="wall", top="wall"),
              [[(-2.0, 1.0), (0.0, 1.0), (0.0, 0.0), (10.0, 0.0)], [(-2.0, 3.0), (10.0, 3.0)]],
              solid=lambda x, y: (np.asarray(x) < 0) & (np.asarray(y) < 1.0 - 1e-12))
    return F


def code_parallel(y, tau, nu, upper, r):
    """Transcription of sigma.parallel's preamble (sigma.py:534-557, closure 'principle', options off)."""
    n = len(y); m = np.ones(n) if r is None else np.asarray(r, float)
    tw_lo = abs(tau[0])
    if upper == "wall":
        tw_hi = abs(tau[-1])
        if tw_hi <= 1e-9 * tw_lo:
            j0 = n - 1
        else:
            scx = np.where(np.sign(tau[:-1]) * np.sign(tau[1:]) < 0)[0]
            j0 = int(scx[0] + (abs(tau[scx[0] + 1]) < abs(tau[scx[0]]))) if len(scx) else int(np.argmin(np.abs(y - 0.5 * y[-1])))
        lower = np.arange(n) <= j0
        dw = np.where(lower, y - y[0], y[-1] - y); tw = np.where(lower, tw_lo, tw_hi)
    else:
        lower = np.ones(n, bool); j0 = n - 1
        dw = y - y[0]; tw = np.full(n, tw_lo)
    tw = np.maximum(tw, 1e-300)
    dwp = dw * np.sqrt(tw) / nu
    th = np.abs(tau) / tw
    rw = 1.0 if r is None else (np.where(lower, m / m[0], m / m[-1]) if upper == "wall" else m / m[0])
    return SG.length(dw, th, dwp, dw, INF, rw, rw), lower

