"""Exploration, screen-grade, paper only: memory of a swirl whose partner is pressure.  Page with the checks, pushed before the results:
reports/turbmom_ops/ideas/v2_pressure_partner.md.   Power law E = Ko k^(-5/3), lag x = k^(2/3) s, K(x) = Ko int dy y^(-2/3) J(y) G(y^(2/3) x)"""
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import sqrtm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_lra_box import J, Lagrangian  # noqa: E402


def pair():
    """three swirls of 2 components, each with a partner of 2: product space 64"""
    rng = np.random.default_rng(4)
    I = np.eye(4)
    put = lambda a: np.kron(np.kron(a[0], I), I) + np.kron(np.kron(I, a[1]), I) + np.kron(np.kron(I, I), a[2])
    R = np.eye(4)[:2]
    R = np.kron(np.kron(R, R), R)
    low, same, used = 0, 0, 0
    for n in range(40):
        for shear in (0, rng.uniform(0.3, 2)):
            A, H = [], []
            for leg in range(3):
                C = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
                spin = rng.normal() * np.array([[0, 1], [-1, 0]])
                h = np.diag([0.05, 0.05, 0.6, 0.9]).astype(complex)
                A.append(h - np.block([[spin + shear * np.array([[0, -1], [0, 0]]), -C.conj().T], [C, np.zeros((2, 2))]])); H.append(h)
            M, h = put(A), put(H)
            if np.linalg.eigvals(M).real.min() < 0.02:
                continue
            Mi = np.linalg.inv(M)
            X = R @ Mi @ sqrtm(h)
            new = X @ X.conj().T
            w = np.linalg.eigvalsh(new); low = min(low, w[0] / w[-1]); used += shear > 0
            if not shear:
                r = R @ Mi @ R.T
                same = max(same, np.abs(new - (r + r.conj().T) / 2).max() / np.abs(new).max())
    return low, same, used


def memory(rule, Ko, n, top=24.0):
    x = np.linspace(0, top, n); d = x[1]
    t = np.linspace(-20, 20, 801); y = np.exp(t)
    c = J(y) * y ** (1 / 3) * (t[1] - t[0]) * Ko
    G = np.exp(-x * x / 4)
    for it in range(400):
        K = np.interp(np.outer(x, y ** (2 / 3)), x, G, right=0.0) @ c
        if rule == "kaneda":
            I = np.concatenate([[0], np.cumsum((K[1:] + K[:-1]) / 2 * d)])
            new = np.exp(-np.concatenate([[0], np.cumsum((I[1:] + I[:-1]) / 2 * d)]))
        else:                                                            # G' = -K*G, trapezoid in both integrals
            new, rate = np.ones(n), np.zeros(n)
            for i in range(1, n):
                known = d * (K[i] * new[0] / 2 + K[i - 1:0:-1] @ new[1:i])
                new[i] = (new[i - 1] - d / 2 * (rate[i - 1] + known)) / (1 + d * d * K[0] / 4)
                rate[i] = known + d * K[0] / 2 * new[i]
        off = np.abs(new - G).max()
        G = 0.5 * (G + new)
        if off < 1e-9:
            break
    return x, G, off < 1e-9


def constant(rule, n):
    Ko = 1.72
    x, G, ok = memory(rule, Ko, n)
    b = Lagrangian(0.005, 60, 12, 10, 4)
    b.visc = 0.0
    k = b.k[b.i]
    m = np.maximum(np.maximum(k, b.s), b.g) ** (2 / 3)
    th = 0
    for u, w in zip(*[x, np.gradient(x) * np.where((x == 0) | (x == x[-1]), 0.5, 1)]):       # time in units of the fastest swirl
        th = th + w / m * np.interp(u * k ** (2 / 3) / m, x, G) * np.interp(u * b.s ** (2 / 3) / m, x, G) * np.interp(u * b.g ** (2 / 3) / m, x, G)
    b.balance(np.log(Ko * b.k ** (-5 / 3)), th)
    i = len(b.k) // 2
    flux = -np.trapezoid((b.T * b.k)[:i], np.log(b.k[:i]))
    return Ko * flux ** (-2 / 3), G.min(), ok                            # flux goes as Ko^(3/2) for either rule


if __name__ == "__main__":
    low, same, used = pair()
    print("(1) lowest over highest eigenvalue %.0e in %d cases with shear; without shear against the real part %.0e:" % (low, used, same), "holds" if low > -1e-10 and same < 1e-10 and used > 10 else "FAILS")
    Ko, _, ok = constant("kaneda", 1201)
    print("(2) Kaneda's rule: Ko = %.3f, settled %s:" % (Ko, ok), "holds" if ok and abs(Ko / 1.72 - 1) < 0.01 else "FAILS")
    a, b = constant("partner", 801), constant("partner", 1201)
    print("    pressure as partner: Ko = %.3f and %.3f on two time grids, settled %s %s, lowest G %.3f" % (a[0], b[0], a[2], b[2], b[1]))
    print("(3) Ko asked 1.5 to 1.7:", "holds" if a[2] and b[2] and abs(a[0] / b[0] - 1) < 0.02 and 1.5 <= b[0] <= 1.7 else "FAILS")
