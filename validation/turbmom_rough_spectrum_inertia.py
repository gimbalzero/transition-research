"""Depth of low roughness under a straight shear with inertia, per wave of the surface (second order in the height).

Page: reports/turbmom_ops/pieces/rough/spectrum_inertia.md (equations, predictions and marks pushed before this program). No measured data.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np


def cheb(n):
    x = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.r_[2, np.ones(n - 1), 2] * (-1) ** np.arange(n + 1)
    dx = x[:, None] - x[None, :] + np.eye(n + 1)
    D = np.outer(c, 1 / c) / dx
    D -= np.diag(D.sum(axis=1))
    w = np.zeros(n + 1)
    th = np.pi * np.arange(n + 1) / n
    for k in range(0, n + 1, 2):
        w += (1 if k == 0 or k == n else 2) * np.cos(k * th) / (1 - k * k)
    w *= 2 / n
    w[[0, -1]] /= 2
    return D, x, w


def M(R, deg, n=120, L=25.0, shear=False):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    c = 0.0 if deg == 90 else c
    D, x, w = cheb(n)
    b = min(1.0, max(R * abs(c), 1.0) ** (-1 / 3)) * 2        # points gather in the layer next to the wall
    g = 1 + 2 * b / L
    y = b * (1 + x) / (g - x)                                  # x = -1 wall, x = 1 top
    J = b * (g + 1) / (g - x) ** 2                             # dy/dx
    D = D / J[:, None]
    w = w * J
    N = n + 1
    I = np.eye(N)
    lap = D @ D - I
    adv = np.diag(1j * R * c * y)
    A = np.zeros((2 * N, 2 * N), complex)                      # unknowns v, w
    A[:N, :N], A[:N, N:] = lap, -I
    A[N:, N:] = lap - adv
    r = np.zeros(2 * N, complex)
    top, wall = 0, n
    for row, col, op, val in ((top, 0, I[top], 0), (wall, 0, I[wall], 0), (N + wall, 0, D[wall], 1j * R * c), (N + top, N, I[top], 0)):
        A[row] = 0
        A[row, col:col + N] = op
        r[row] = val
    v = np.linalg.solve(A, r)[:N]
    B = lap - adv
    q = R * s * v
    B[top], B[wall] = I[top], I[wall]
    q[top], q[wall] = 0, -R * s
    ut = np.linalg.solve(B, q)
    ux = c * 1j * (D @ v) + s * ut
    if shear:
        return (D @ ux)[wall] / R
    return ((D @ ux)[wall].real - w @ (ux * v.conj()).real) / R


def main():
    Rs = (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 3000.0, 10000.0)
    T = (0, 30, 45, 60, 90)
    print("M(R, theta); R = S/(nu k^2)\n       R " + "".join(f"{t:>11d}" for t in T))
    m, num = {}, 0.0
    for R in Rs:
        for t in T:
            m[R, t] = M(R, t)
            num = max(num, abs(M(R, t, 180) / m[R, t] - 1), abs(M(R, t, 180, 40.0) / m[R, t] - 1))
        print(f"{R:9.2f}" + "".join(f"{m[R, t]:11.5f}" for t in T))
    e = lambda t: 1 + (np.cos(np.radians(t)) ** 2 if t != 90 else 0)
    print("\nmarks")
    a = max(abs(m[0.01, t] / e(t) - 1) for t in (0, 45, 90))
    print(f"1 slow limit, largest error {a:.1e} (below 1e-3): {a < 1e-3}")
    for t in (0, 45):
        f = (m[0.1, t] - e(t)) / (m[0.01, t] - e(t))
        print(f"2 start as R^2, {t} deg: factor {f:.1f} (90 to 110): {90 <= f <= 110}")
    a = max(abs(m[R, 90] - 1) for R in Rs)
    print(f"3 along the crests, largest error {a:.1e} (below 1e-4): {a < 1e-4}")
    a = min(m[R, t] / e(t) - 1 for R in Rs for t in T if t != 90)
    print(f"4 smallest M/(1+c^2) - 1: {a:.2e} (above 0): {a > 0}")
    p = np.log(m[10000.0, 0] / m[3000.0, 0]) / np.log(10 / 3)
    print(f"5 exponent {p:.3f} (0.31 to 0.35): {0.31 <= p <= 0.35}")
    print(f"6 grids and box heights, largest change {num:.1e} (below 1e-3): {num < 1e-3}")
    print("\nafter the fact, no mark: exponent at 0 deg further up")
    q = [M(R, 0, 180) for R in (1e4, 1e5, 1e6, 1e7)]
    for R, a, b, d in zip((1e4, 1e5, 1e6), q, q[1:], (M(R, 0, 240) for R in (1e5, 1e6, 1e7))):
        print(f"R {R:.0e} to {10 * R:.0e}: {np.log10(b / a):.4f}   M at the upper end {b:.4f}, change with a finer grid {abs(d / b - 1):.1e}")

    print("\nagainst published first-order wall shear, waves across (Charru, Andreotti & Claudin 2013: 2 + iR/2 at small R; 1.06 e^(i pi/6) R^(1/3) at large R)")
    for R in (0.01, 0.1):
        q = M(R, 0, shear=True)
        print(f"R {R:.0e}: real part {q.real:.5f} (2), imaginary part over R {q.imag / R:.4f} (0.5)")
    for R in (1e4, 1e6, 1e7):
        q = M(R, 0, 240, shear=True)
        print(f"R {R:.0e}: size over R^(1/3) {abs(q) / R ** (1 / 3):.4f} (1.06), phase {np.degrees(np.angle(q)):.2f} degrees (30)")


if __name__ == "__main__":
    main()
