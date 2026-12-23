"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

A = 23.9
L = 25.0
KAPPA = 0.40


def split(length, tau):
    return 2 * tau / (1 + np.sqrt(1 + 4 * length**2 * np.abs(tau)))


def law(geometry, A=A, L=L):
    def shear(y_in, tau_in, h):
        edge = h * 1.6 if geometry == "plate" else y_in[-1]
        y = np.linspace(0, max(3000.0, 2 * edge + 20 * L), 12001)
        n, c = len(y), (L / y[1]) ** 2
        tau = np.where(y <= edge, np.interp(y, y_in, tau_in, right=0), 0)
        l0 = KAPPA * y * -np.expm1(-y / A)
        matrix = sp.diags([np.full(n - 1, -c), np.full(n, 1 + 2 * c), np.full(n - 1, -c)], [-1, 0, 1]).tolil()
        matrix[0, 1] = matrix[-1, -2] = -2 * c
        lu = sl.splu(matrix.tocsc())
        s0 = split(l0, 1.0)
        phi0 = lu.solve(KAPPA * y * (1 - s0) * s0)
        S = split(l0, tau) * (tau > 0)
        for _ in range(3000):
            load = KAPPA * y * (tau - S) * S
            mirrored = (y > edge) & (y < 2 * edge) if geometry == "channel" else np.zeros(n, bool)
            load = np.where(mirrored, np.interp(2 * edge - y, y, load), np.where(y <= edge, load, 0))
            r = np.ones(n)
            r[1:] = np.clip(lu.solve(load)[1:] / np.maximum(phi0[1:], 1e-30), 0, None)
            new = split(l0 * r, tau) * (tau > 0)
            if np.max(np.abs(new - S)) < 1e-6:
                break
            S = 0.5 * (S + new)
        return np.interp(y_in, y, S)
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
