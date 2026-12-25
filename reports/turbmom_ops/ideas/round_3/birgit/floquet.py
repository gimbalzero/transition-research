"""One Kelvin wave on u = (-(g+e) y, (g-e) x, 0) in a frame turning at R*g about z: largest growth rate over e.
Run: python floquet.py"""
import numpy as np
from scipy.integrate import solve_ivp


def rate(e, R, th, g=1.0):
    A = np.array([[0, -(g + e), 0], [g - e, 0, 0], [0, 0, 0.0]])
    Om = R * g
    C = np.array([[0, -Om, 0], [Om, 0, 0], [0, 0, 0.0]])  # C a = Omega x a

    def f(t, y):
        k, a = y[:3], y[3:].reshape(3, 3)
        b = -(A + 2 * C) @ a + np.outer(k, k @ ((2 * A + 2 * C) @ a)) / (k @ k)
        return np.concatenate([-A.T @ k, b.ravel()])

    k0 = np.array([np.sin(th), 0, np.cos(th)])
    n = k0 / 1.0
    P = np.eye(3) - np.outer(n, n)  # start divergence-free
    T = 2 * np.pi / np.sqrt(g * g - e * e)
    y = solve_ivp(f, (0, T), np.concatenate([k0, P.ravel()]), rtol=1e-9, atol=1e-11).y[:, -1]
    mu = np.linalg.eigvals(y[3:].reshape(3, 3))
    return np.log(max(np.abs(mu).max(), 1.0)) / T / e


def best(e, R):
    th = np.linspace(0.01, np.pi / 2 - 0.001, 120)
    v = [rate(e, R, t) for t in th]
    i = int(np.argmax(v))
    fine = np.linspace(th[max(i - 1, 0)], th[min(i + 1, len(th) - 1)], 41)
    w = [rate(e, R, t) for t in fine]
    j = int(np.argmax(w))
    return w[j], np.degrees(fine[j])


if __name__ == "__main__":
    for e in (0.02, 0.2, 0.63):
        for R in (0.0, -0.25, 0.5, 1.0, -0.75, -1.0, -1.25):
            s, a = best(e, R)
            f = (3 + 2 * R) ** 2 / (16 * (1 + R) ** 2) if R != -1 else float("nan")
            print(f"e/g {e:4.2f}  R {R:5.2f}  sigma/e {s:.4f}  angle {a:5.1f}  weak-strain formula {f:.4f}")
