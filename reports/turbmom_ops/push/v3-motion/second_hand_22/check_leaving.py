"""A bent swirl that leaves the set at t1 (claim of version 2.2, page 3c at 3f1389b): read on true paths the answer jumps by -P_k S_q, then follows the
rule for a dropped product.  Direct solution of check_cut.py with waves taken away at t1, against the hand formula; no shear, no viscosity, bare."""
import numpy as np

import check_cut as cc
from check_cut import a0, e0, full, k0, perp, q0

Z = np.zeros((3, 3))


def direct_leaving(eps, before, after, t1, t2, n):
    """as cc.direct, but the kept set changes at t1; returns the reading just before, just after, and at t2"""
    def rhs(y, keep):
        eta, xi, v = y
        dv = {}
        for j in keep:
            m, s = k0 + j * q0, np.zeros(3, complex)
            for sg, b in ((1, a0), (-1, a0.conj())):
                if j - sg in keep:
                    s += 1j * ((k0 + (j - sg) * q0) @ b) * v[j - sg] + 1j * sg * (q0 @ v[j - sg]) * b
            dv[j] = -eps * perp(m) @ s
        ph = np.exp(1j * (cc.PH + eta @ q0))
        u = 2 * np.real(ph[:, None] * a0) * eps
        gu = 2 * np.real(1j * ph[:, None, None] * q0[None, :, None] * a0[None, None, :]) * eps
        vx = sum(np.exp(1j * (eta @ k0 + j * (cc.PH + eta @ q0)))[:, None] * v[j] for j in keep)
        r = vx + np.einsum("nl,nli->ni", xi, gu)
        return (u, r, dv), perp(k0) @ r.mean(0)

    def go(y, keep, T):
        h = T / n
        add = lambda y, d, h: (y[0] + h * d[0], y[1] + h * d[1], {j: y[2][j] + h * d[2][j] for j in keep})  # noqa: E731
        for _ in range(n):
            d1 = rhs(y, keep)[0]
            d2 = rhs(add(y, d1, h / 2), keep)[0]
            d3 = rhs(add(y, d2, h / 2), keep)[0]
            d4 = rhs(add(y, d3, h), keep)[0]
            for d, w in ((d1, 1), (d2, 2), (d3, 2), (d4, 1)):
                y = add(y, d, w * h / 6)
        return y
    y = (np.zeros((16, 3)), np.zeros((16, 3), complex), {j: (e0.astype(complex) if j == 0 else np.zeros(3, complex)) for j in before})
    y = go(y, before, t1)
    r1 = rhs(y, before)[1]
    y = (y[0], y[1], {j: y[2][j] for j in after})
    r2 = rhs(y, after)[1]
    return np.array([r1, r2, rhs(go(y, after, t2 - t1), after)[1]])


t1, t2 = 0.6, 1.1
g0 = direct_leaving(0.0, sorted(full), [0], t1, t2, 100)
d = [(direct_leaving(e, sorted(full), [0], t1, t2, 100) - g0) / e ** 2 for e in (0.02, 0.01)]
W = (4 * d[1] - d[0]) / 3
S = np.zeros(3, complex)                                  # (6), bare: int_0^t1 dr G_m [k.c + c q^T] g,  c = t1 a a^H k,  both partner waves
drop = np.zeros(3, complex)
for sg, a in ((1, a0), (-1, a0.conj())):                  # partner wave sg q brings the bent swirl m = k - sg q back to k: its conjugate made it
    q, m = sg * q0, k0 - sg * q0
    c = t1 * a * (a.conj() @ k0)
    S += perp(k0) @ perp(m) @ (((k0 @ c) * np.eye(3) + 0j) @ e0 - a.conj() * (k0 @ a) * t1 * (q @ e0)) * t1
    drop += (t2 ** 2 - t1 ** 2) / 2 * (-abs(k0 @ a) ** 2 * e0 + a.conj() * (k0 @ a) * (q @ e0))
ref = np.linalg.norm(W[2])
print(f"jump at t1: size {np.linalg.norm(W[1] - W[0]):.4f}, against -P_k S: relative miss {np.linalg.norm(W[1] - W[0] + S) / np.linalg.norm(W[1] - W[0]):.1e}")
print(f"from t1 to t2 against the rule for dropped products: miss {np.linalg.norm(W[2] - W[1] - perp(k0) @ drop) / ref:.1e}")
