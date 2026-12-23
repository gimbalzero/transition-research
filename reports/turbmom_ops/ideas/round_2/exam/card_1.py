"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

A = 31.4
KAPPA = 0.41
INDEX = 2.5


def kept(theta):
    return 1.0 - (1.0 + 1.0 / ((INDEX - 1) * np.maximum(theta, 1e-12))) ** (1 - INDEX)


def lowest_birth(tau, top, A):
    h = np.linspace(0.0, top, 40001)[1:]
    ok = h * np.sqrt(np.maximum(tau(h), 0)) >= A
    return float(h[ok.argmax()]) if ok.any() else None


def birth_speed(y, tau, top, A, geometry):
    h0 = lowest_birth(tau, top, A)
    if h0 is None:
        return np.zeros_like(y)
    M = np.minimum(np.maximum(y, h0), top * (1 - 1e-6))
    u = (np.arange(600) + 0.5) / 600
    h = M[:, None] / np.sqrt(u)[None, :]                 # u = (M/h)^2 is uniform for this birth density
    born = h <= (2.0 * top if geometry == "plate" else top)
    w = np.where(born, np.maximum(tau(h), 0), 0.0)
    if geometry == "pipe":
        w = w * np.clip((top - h) / np.maximum(top - y[:, None], 1e-9), 0, None) ** 0.5
    n = born * (1 / (1 + 5.5 * (h / top) ** 6)) if geometry == "plate" else born * 1.0
    return np.sqrt(w.sum(1) / np.maximum(n.sum(1), 1e-300))


def law(geometry, A=A):
    def shear(y, tau_y, H):
        if geometry == "plate":
            tau = lambda h: np.interp(h, y, tau_y, right=0.0)
        else:
            tau = lambda h: 1 - h / H
        with np.errstate(divide="ignore", invalid="ignore"):
            theta = KAPPA * y * -np.expm1(-y / A) * birth_speed(y, tau, H, A, geometry)
            R = kept(theta)
            l2 = (1 - R) / R**2
            return 2 * tau_y / (1 + np.sqrt(1 + 4 * l2 * np.maximum(tau_y, 0)))
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
