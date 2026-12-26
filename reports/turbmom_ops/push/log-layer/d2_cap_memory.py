"""Made-up small systems, not a closure: does the capped memory fade?
dG/dtau = [L - h(tau)] G, G(0) = 1, after each step G R^1/2 -> nearest W' with W'W'^H <= R (the cap).  h(tau) = h (1 - exp(-tau)), growing with age as in 1c.
Claim: with A = L - h(inf), a survivor state of one motion that never fades exists if and only if A - mu R^-1 has an eigenvalue on the
imaginary axis for some mu > 0; that needs top(mu) = largest real part of its eigenvalues to reach 0 (sufficient if top(0) >= 0 or top passes 0).
None if A + A^H < 0 or A R + R A^H < 0."""
import numpy as np
rng = np.random.default_rng(3)
H = lambda a: np.conj(np.swapaxes(a, -1, -2))
bdiag = lambda d: d[..., None] * np.eye(d.shape[-1])


def root(R):
    e, v = np.linalg.eigh(R)
    return v @ bdiag(np.sqrt(e)) @ H(v), e


def nearest(W, Rh, step, K, most=25):
    """accelerated projected gradient for min |R^1/2 K - W|, |K| <= 1"""
    Z, t = K, 1.0
    for _ in range(most):
        U, s, V = np.linalg.svd(Z - step * (Rh @ (Rh @ Z - W)))
        new = U @ (np.minimum(s, 1)[..., None] * V)
        t2 = (1 + np.sqrt(1 + 4 * t * t)) / 2
        Z, K, t = new + (t - 1) / t2 * (new - K), new, t2
    return K


def expm(M):
    M = M / 16; I = np.eye(M.shape[-1]); E = I
    for j in range(8, 0, -1):
        E = I + M / j @ E
    for _ in range(4):
        E = E @ E
    return E


def march(L, h, R, cap=True, T=60.0, dt=0.1):
    Rh, e = root(R); step = 1 / e.max(-1)[..., None, None]
    n = L.shape[-1]; K = np.broadcast_to(np.eye(n) + 0 * L, L.shape).copy(); W = Rh.astype(K.dtype)
    out = []
    for i in range(int(T / dt)):
        W = expm(dt * (L - (1 - np.exp(-(i + 0.5) * dt)) * h)) @ W
        if cap:
            K = nearest(W, Rh, step, K); W = Rh @ K
        if i in (int(T / dt / 2) - 1, int(T / dt) - 1):
            out.append(np.linalg.norm(W, axis=(-2, -1)) / np.linalg.norm(Rh, axis=(-2, -1)))
    return out


def pos(n, m, c, low):
    X = rng.normal(size=(m, n, n)) + (1j * rng.normal(size=(m, n, n)) if c else 0)
    return X @ H(X) / n + low * np.eye(n)


def table(name, L, h, R):
    A = L - h; Ri = np.linalg.inv(R); scale = np.linalg.eigvalsh(A @ R + R @ H(A))[:, -1] / 2       # no mu above this can do it
    tops = np.array([np.linalg.eigvals(A - (q * np.maximum(scale, 0))[:, None, None] * Ri).real.max(-1) for q in np.linspace(0, 1, 201)])
    own, best = tops[0], tops.max(0)
    P = np.linalg.eigvalsh(A + H(A))[:, -1] < 0; Q = scale < 0
    half, end = march(L, h, R)
    lives = (end > 1e-3) & (end > 0.9 * half)
    print(f"{name}: {len(L)} cases, lives on (size > 1e-3 and not falling by a tenth from age 30 to 60): {lives.sum()}")
    for lab, s in (("A + A^H < 0 or AR + RA^H < 0", P | Q), ("else, top(mu) < 0 for all mu", ~(P | Q) & (best < 0)), ("A decays by itself, but top(mu) > 0 for some mu", (own < 0) & (best > 0)), ("A grows by itself", own >= 0)):
        near = s & (abs(best) < 0.03)
        print(f"   {lab:48s} {s.sum():4d} cases, live on {(lives & s).sum():4d}   (|best top| < 0.03: {near.sum()}, live on {(lives & near).sum()})")


m = 200
E = rng.uniform(1, 6, m); L = np.zeros((m, 2, 2)); L[:, 0, 1] = -E          # u' = -E v, lift-up
R = pos(2, m, False, 0.1); s = -np.sign(R[:, 0, 1]); R[:, 0, 1] *= s; R[:, 1, 0] *= s     # uv < 0: energy goes from the mean flow to the swirls
table("k_x = 0, u and v", L, pos(2, m, False, 0.2), R)
n = 4; L = np.zeros((m, n, n)); L[:, :2, 2:] = -rng.normal(size=(m, 2, 2)) * 2.5
table("k_x = 0, two u and two v", L, pos(n, m, False, 0.2), pos(n, m, False, 0.1))
L = L + bdiag(1j * rng.normal(size=(m, n)) * 1.5)
table("with phase mixing", L, pos(n, m, True, 0.2), pos(n, m, True, 0.1))
print("one case by hand: E = 4, h = [[1, .1], [.1, 1]], R = [[2, -1.3], [-1.3, 1]]")
L, h, R = np.array([[[0., -4], [0, 0]]]), np.array([[[1, .1], [.1, 1]]]), np.array([[[2, -1.3], [-1.3, 1]]])
print("   eigenvalues of A:", np.round(np.linalg.eigvals(L - h)[0], 3), " of AR:", np.round(np.linalg.eigvals((L - h) @ R)[0], 3))
for dt in (0.1, 0.05, 0.025):
    print("   step", dt, " size at age 30, 60 with cap", [round(float(x[0]), 4) for x in march(L, h, R, dt=dt)], " without", ["%.0e" % x[0] for x in march(L, h, R, cap=False, dt=dt)])
