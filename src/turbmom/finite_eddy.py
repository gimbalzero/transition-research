"""Result 57: finite eddies driven by the velocity difference across their span (new module; option
fe= of the 'principle' closure in sigma.py; every default unchanged).

    nu_t = C_e l^2 u_e / (2 s),   s = l/kappa,   u_e = 2 sqrt(3) sigma_U,
    sigma_U^2 = (1/|J|) int_J (U - <U>_J)^2 dy',   J = [y - s, y + s]

l is the principle's own length.  For U linear over the span u_e = 2 s |dU/dy| and nu_t = C_e l^2 |dU/dy|.
Ends of the span: 'mirror' (symmetry plane / axis / free-slip surface: U reflected), 'const' (free stream:
U continued at its end value), 'wall' (no fluid beyond: J truncated, s -> half the truncated length).
"""
from __future__ import annotations

import numpy as np

SQ3 = np.sqrt(3.0)


def _extend(y, U, lo, hi):
    """Extended (monotone) grid and U, and the admissible interval [ya, yb] for spans."""
    y = np.asarray(y, float); U = np.asarray(U, float)
    span = y[-1] - y[0]
    ya, yb = -np.inf, np.inf
    if lo == "mirror":
        y = np.concatenate([2 * y[0] - y[:0:-1], y]); U = np.concatenate([U[:0:-1], U])
    elif lo == "const":
        y = np.concatenate([[y[0] - 1e3 * span], y]); U = np.concatenate([[U[0]], U])
    elif lo == "wall":
        ya = y[0]
    else:
        raise ValueError(lo)
    if hi == "mirror":
        y = np.concatenate([y, 2 * y[-1] - y[-2::-1]]); U = np.concatenate([U, U[-2::-1]])
    elif hi == "const":
        y = np.concatenate([y, [y[-1] + 1e3 * span]]); U = np.concatenate([U, [U[-1]]])
    elif hi == "wall":
        yb = y[-1]
    else:
        raise ValueError(hi)
    return y, U, max(ya, y[0]), min(yb, y[-1])


def span_stats(y, U, s, lo="wall", hi="const"):
    """Mean, standard deviation and half-length of U over J = [y - s, y + s] (truncated at walls),
    exact for piecewise-linear U.  Returns (mean, sigma_U, s_eff)."""
    y0 = np.asarray(y, float); s = np.maximum(np.asarray(s, float), 0.0)
    ye, Ue, ya, yb = _extend(y0, U, lo, hi)
    c = 0.5 * (Ue.max() + Ue.min())                    # shift (reduces cancellation)
    u = Ue - c
    h = np.diff(ye)
    F1 = np.concatenate([[0.0], np.cumsum(h * (u[1:] + u[:-1]) / 2)])
    F2 = np.concatenate([[0.0], np.cumsum(h * (u[1:] ** 2 + u[1:] * u[:-1] + u[:-1] ** 2) / 3)])

    def F(x):
        k = np.clip(np.searchsorted(ye, x, "right") - 1, 0, len(ye) - 2)
        d = x - ye[k]
        ux = u[k] + d * (u[k + 1] - u[k]) / h[k]
        return F1[k] + d * (u[k] + ux) / 2, F2[k] + d * (u[k] ** 2 + u[k] * ux + ux ** 2) / 3
    a = np.maximum(y0 - s, ya); b = np.minimum(y0 + s, yb)
    L = b - a
    A1, A2 = F(a); B1, B2 = F(b)
    with np.errstate(invalid="ignore", divide="ignore"):
        m1 = np.where(L > 0, (B1 - A1) / np.where(L > 0, L, 1.0), np.interp(y0, ye, u))
        m2 = np.where(L > 0, (B2 - A2) / np.where(L > 0, L, 1.0), m1 ** 2)
    var = np.maximum(m2 - m1 ** 2, 0.0)
    return m1 + c, np.sqrt(var), 0.5 * L


def nut(y, U, l, kappa, Ce, lo="wall", hi="const"):
    """nu_t = C_e l^2 u_e/(2 s_eff), u_e = 2 sqrt(3) sigma_U over the span s = l/kappa."""
    l = np.maximum(np.asarray(l, float), 0.0)
    _, sd, se = span_stats(y, U, l / kappa, lo, hi)
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(se > 0, Ce * l ** 2 * SQ3 * sd / np.where(se > 0, se, 1.0), 0.0)
    return out


def nut_fe(y, U, l, kappa, fe, lo="wall", hi="const"):
    """Option dict fe = dict(Ce=..[, span=a]): span s = l/kappa (the rule) or s = a l (span ratio a, the
    disclosed amendment's scan)."""
    k_span = 1.0 / fe["span"] if fe.get("span") else kappa
    return nut(y, U, l, k_span, fe["Ce"], lo, hi)


def ratio_log(eps, n=200001):
    """R(eps) = sqrt(3) std(ln t, t uniform on [1 - eps, 1 + eps]) / eps (log-layer curvature factor)."""
    t = np.linspace(1 - eps, 1 + eps, n)[1:] if eps >= 1 else np.linspace(1 - eps, 1 + eps, n)
    return float(SQ3 * np.log(t).std() / eps)
