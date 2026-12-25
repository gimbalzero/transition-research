"""Slow shear flow over low roughness: height of the apparent wall, direct solution against the height-spectrum formula.

Page: reports/turbmom_ops/pieces/rough/spectrum_viscous.md (prediction and pass marks pushed before this program). No measured data.
U = (y - H, 0, 0) + decaying Stokes solutions, coefficients by least squares so that all three velocities vanish on y = h(x, z).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np


def solve(h, M, N):
    """H and largest surface velocity; waves m <= M along the flow, n <= N across (N = 0 or M = 0: ridges)."""
    nx = 1 if M == 0 else 4 * M + 3
    nz = 1 if N == 0 else 4 * N + 3
    x = np.zeros(1) if M == 0 else np.pi * (np.arange(nx) + 0.5) / nx
    z = np.zeros(1) if N == 0 else np.pi * (np.arange(nz) + 0.5) / nz
    X, Z = (q.ravel() for q in np.meshgrid(x, z, indexing="ij"))
    Y = h(X, Z)
    zero = np.zeros_like(X)
    cols = [np.concatenate([-np.ones_like(X), zero, zero])]          # -H
    for m in range(M + 1):
        for n in range(N + 1):
            if m == n == 0:
                continue
            q = np.hypot(m, n)
            e = np.exp(-q * Y)
            sx, cx, sz, cz = np.sin(m * X), np.cos(m * X), np.sin(n * Z), np.cos(n * Z)
            if m:
                fx, fy, fz, f = m * cx * cz * e, -q * sx * cz * e, -n * sx * sz * e, sx * cz * e
                cols.append(np.concatenate([fx, fy, fz]))                  # grad phi
                cols.append(np.concatenate([Y * fx, Y * fy - f, Y * fz]))  # grad(y phi) - 2 phi e_y
            if n:
                cols.append(np.concatenate([n * cx * cz * e, zero, m * sx * sz * e]))  # turning about y
    A = np.array(cols).T
    scale = np.abs(A).max(axis=0)
    rhs = np.concatenate([-Y, zero, zero])
    c = np.linalg.lstsq(A / scale, rhs, rcond=1e-15)[0]
    return c[0] / scale[0], np.abs(A / scale @ c - rhs).max()


CASES = {
    "1 across ridges": (lambda a: lambda x, z: a * np.cos(x), 1.0, (16, 0), (22, 0)),
    "2 along ridges": (lambda a: lambda x, z: a * np.cos(z), 0.5, (0, 16), (0, 22)),
    "3 egg box": (lambda a: lambda x, z: a * np.cos(x) * np.cos(z), 0.375 * np.sqrt(2), (8, 8), (10, 10)),
    "4 two waves +": (lambda a: lambda x, z: a * (np.cos(x) + np.cos(2 * x)), 3.0, (28, 0), (40, 0)),
    "4 two waves -": (lambda a: lambda x, z: a * (np.cos(x) - np.cos(2 * x)), 3.0, (28, 0), (40, 0)),
}


def main():
    S = (0.05, 0.1, 0.2, 0.3)
    H, num = {}, []
    print("case               s     H/(a^2 k)   predicted   error %   residual/a   change with more waves")
    for name, (surf, pred, few, many) in CASES.items():
        for s in S:
            h0, _ = solve(surf(s), *few)
            h1, r = solve(surf(s), *many)
            H[name, s] = h1 / s**2
            if s <= 0.1:
                num.append((r / s, abs(h1 / h0 - 1)))
            print(f"{name:16s} {s:5.2f} {h1 / s**2:11.6f} {pred:11.6f} {100 * (h1 / s**2 / pred - 1):9.3f} {r / s:11.1e} {abs(h1 / h0 - 1):11.1e}")
    print("\nmean of case 4 and the two one-spectrum surfaces' difference")
    p, m = "4 two waves +", "4 two waves -"
    for s in S:
        H["4 mean", s] = (H[p, s] + H[m, s]) / 2
        print(f"s {s:4.2f}  mean {H['4 mean', s]:9.6f}  error % {100 * (H['4 mean', s] / 3 - 1):8.3f}  difference of H {(H[p, s] - H[m, s]) * s**2: .4e}")
    print("\nmarks")
    for name, pred in (("1 across ridges", 1.0), ("2 along ridges", 0.5), ("3 egg box", 0.375 * np.sqrt(2)), ("4 mean", 3.0)):
        e1, e2 = (H[name, s] / pred - 1 for s in (0.05, 0.1))
        ok = "" if name == "4 mean" else f", error ratio {e2 / e1:.2f} (3 to 5): {3 <= e2 / e1 <= 5}"
        extra = f" (error ratio {e2 / e1:.2f})" if name == "4 mean" else ""
        print(f"{name:16s} error at 0.05 {100 * e1:7.3f} % (within 2): {abs(e1) < 0.02}{ok}{extra}")
    d1, d2 = ((H[p, s] - H[m, s]) * s**2 for s in (0.05, 0.1))
    print(f"4 difference falls by {d2 / d1:.2f} (6 to 10): {6 <= d2 / d1 <= 10}")
    print(f"numerical, s 0.05 and 0.1: residual below 1e-8 {max(q[0] for q in num) < 1e-8}, more waves below 1e-6 {max(q[1] for q in num) < 1e-6}")


if __name__ == "__main__":
    main()
