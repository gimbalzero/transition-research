"""Answer of a nudged wave k read on true fluid paths, in equations cut to a set of waves (../second_hand_22.md).
Direct: one partner wave u = 2 Re(eps a(t) e^{i q.x}), phase averaged exactly over 16 labels; nudge v on waves k + j q, kept set given;
path X of the fluid, its change xi by the nudge; reading  v(X) + (xi.grad)u(X)  at wave k(t), made perpendicular to k(t).
Paper: second-order part by the page's rule for partners whose product is dropped.  Main flow A, viscosity nu, waves move."""
import numpy as np

k0, q0 = np.array([1.0, 0.4, -0.3]), np.array([0.5, -0.9, 0.7])
a0 = np.cross(q0, [0.3, 1.0, 0.2]) + 1j * np.cross(q0, [-0.5, 0.1, 0.9])
a0 = a0 / np.linalg.norm(a0)
e0 = np.cross(k0, [0.2, -0.3, 1.0])
e0 = e0 / np.linalg.norm(e0)
PH = 2 * np.pi * np.arange(16) / 16


def perp(k):
    return np.eye(3) - np.outer(k, k) / (k @ k)


def lin(A, nu, k):
    return -A + 2 * np.outer(k, k) @ A / (k @ k) - nu * (k @ k) * np.eye(3)


def direct(eps, keep, A, nu, T, n):
    J = sorted(keep)

    def rhs(y):
        k, q, a, v, eta, xi = y
        dv = {}
        for j in J:
            m = k + j * q
            s = np.zeros(3, complex)
            for sg, b in ((1, a), (-1, a.conj())):
                if j - sg in v:
                    mp = k + (j - sg) * q
                    s += 1j * (mp @ b) * v[j - sg] + 1j * sg * (q @ v[j - sg]) * b
            dv[j] = lin(A, nu, m) @ v[j] - eps * perp(m) @ s
        ph = np.exp(1j * (PH + eta @ q))
        u = 2 * np.real(ph[:, None] * a) * eps
        gu = 2 * np.real(1j * ph[:, None, None] * q[None, :, None] * a[None, None, :]) * eps          # d_l u_i
        vx = sum(np.exp(1j * (eta @ k + j * (PH + eta @ q)))[:, None] * v[j] for j in J)            # label phase k0.x taken out
        dxi = xi @ A.T + vx + np.einsum("nl,nli->ni", xi, gu)
        return (-A.T @ k, -A.T @ q, lin(A, nu, q) @ a, dv, u + eta @ A.T, dxi), (vx + np.einsum("nl,nli->ni", xi, gu))

    y = (k0.copy(), q0.copy(), a0.copy(), {j: (e0.astype(complex) if j == 0 else np.zeros(3, complex)) for j in J}, np.zeros((16, 3)), np.zeros((16, 3), complex))

    def add(y, d, h):
        return tuple({j: y[3][j] + h * d[3][j] for j in J} if i == 3 else y[i] + h * d[i] for i in range(6))
    h = T / n
    for _ in range(n):
        d1, _r = rhs(y)
        d2, _r = rhs(add(y, d1, h / 2))
        d3, _r = rhs(add(y, d2, h / 2))
        d4, _r = rhs(add(y, d3, h))
        d = tuple({j: (d1[3][j] + 2 * d2[3][j] + 2 * d3[3][j] + d4[3][j]) / 6 for j in J} if i == 3 else (d1[i] + 2 * d2[i] + 2 * d3[i] + d4[i]) / 6 for i in range(6))
        y = add(y, d, h)
    return perp(y[0]) @ rhs(y)[1].mean(0)


def paper(dropped, A, nu, T, n, loss_only=False):
    """integral form: - 1/2 <|k.eta_q|^2> v0(t) + int dr (q.v0(r)) <(k.eta_q(r)) a_q(t)*>, summed over the partner waves q in `dropped` (q and -q are two)"""
    h = T / n
    k, q, a, v = k0.copy(), q0.copy(), a0.copy(), e0.astype(complex)
    f = lambda s: (-A.T @ s[0], -A.T @ s[1], lin(A, nu, s[1]) @ s[2], lin(A, nu, s[0]) @ s[3], s[0] @ s[2], (s[1] @ s[3]) * s[4], (s[1] @ s[3]) * np.conj(s[4]))  # noqa: E731
    s = (k, q, a, v, 0j, 0j, 0j)
    for _ in range(n):
        d1 = f(s)
        d2 = f(tuple(x + h / 2 * d for x, d in zip(s, d1)))
        d3 = f(tuple(x + h / 2 * d for x, d in zip(s, d2)))
        d4 = f(tuple(x + h * d for x, d in zip(s, d3)))
        s = tuple(x + h / 6 * (p + 2 * r + 2 * t + w) for x, p, r, t, w in zip(s, d1, d2, d3, d4))
    k, q, a, v, ke, yp, ym = s
    out = np.zeros(3, complex)
    for sg in dropped:
        out += -0.5 * abs(ke) ** 2 * v
        if not loss_only:
            out += yp * a.conj() if sg == 1 else -ym * a                          # wave of the partner is sg q
    return perp(k) @ out


def pressure_only(sides, T):
    """equation (5) for A = nu = 0, integrated: h = 2 sum (k.c)(P q)(P q)^T/m^2, c(t,t) = t a a^H k"""
    out = np.zeros(3, complex)
    for sg in sides:
        m, b = k0 + sg * q0, (a0 if sg == 1 else a0.conj())
        w = perp(k0) @ q0
        out -= T ** 2 / 2 * 2 * abs(k0 @ b) ** 2 * w * (w @ e0) / (m @ m)
    return out


def unpaired(sides, T):
    """by hand, A = nu = 0: what a kept partner wave q adds to (5) when -q isn't kept:  + P_k (c_q + c_q*) q^T,  integrated"""
    out = np.zeros(3, complex)
    for sg in sides:
        b = a0 if sg == 1 else a0.conj()
        out += T ** 2 * np.real(np.conj(k0 @ b) * b) * (sg * q0 @ e0)
    return perp(k0) @ out


full = {-2, -1, 0, 1, 2}
shear = np.zeros((3, 3))
shear[0, 1] = 1.0


def second(keep, A, nu, T, n=200):
    g0 = direct(0.0, keep, A, nu, T, n)
    d = [(direct(e, keep, A, nu, T, n) - g0) / e ** 2 for e in (0.02, 0.01)]
    return (4 * d[1] - d[0]) / 3


if __name__ == "__main__":
    Z = np.zeros((3, 3))
    r = second(full, Z, 0.0, 0.8)
    p = pressure_only((1, -1), 0.8)
    print(f"nothing dropped, no shear, no viscosity: direct against (5) alone, relative miss {np.linalg.norm(r - p) / np.linalg.norm(r):.1e}")
    for name, A, nu in (("no shear, no viscosity", Z, 0.0), ("viscosity", Z, 0.3), ("shear 1, viscosity 0.3", shear, 0.3), ("shear 3, viscosity 0.1", 3 * shear, 0.1)):
        for T in (0.4, 1.0):
            r = second({0}, A, nu, T)
            p = paper((1, -1), A, nu, T, 400)
            q = paper((1, -1), A, nu, T, 400, loss_only=True)
            line = f"{name:24s} age {T}: both products dropped: rule {np.linalg.norm(r - p) / np.linalg.norm(r):.1e}"
            line += f", its first term alone {np.linalg.norm(r - q) / np.linalg.norm(r):.2f}, nothing at all 1"
            if nu == 0 and not A.any():
                line += f", (5) kept {np.linalg.norm(r - pressure_only((1, -1), T)) / np.linalg.norm(r):.2f}"
            print(line)
    r = second({-1, 0}, Z, 0.0, 0.8)
    p = paper((1,), Z, 0.0, 0.8, 400) + pressure_only((-1,), 0.8)
    print(f"one dropped, one kept, no shear: rule for the dropped + (5) for the kept {np.linalg.norm(r - p) / np.linalg.norm(r):.1e}, with the unpaired term {np.linalg.norm(r - p - unpaired((-1,), 0.8)) / np.linalg.norm(r):.1e}")
    # slow large partner: q small.  Dropped product against kept product
    q_old = q0
    for s_ in (1.0, 0.3, 0.1):
        q0 = q_old * s_
        both = second({0}, Z, 0.0, 0.8)
        none = second(full, Z, 0.0, 0.8)
        print(f"partner {s_:.1f} times as large a wave number: loss with both products kept {np.linalg.norm(none):.2e}, with both dropped {np.linalg.norm(both):.2e}")
