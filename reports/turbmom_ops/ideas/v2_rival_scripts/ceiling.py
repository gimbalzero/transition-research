"""Ceiling on the stress ratio for isotropic rebirth in plane shear without rotation (../v2_rival.md, section 3).
The density of ages is a survival curve, so it never increases, with or without growth of the whole; every such density
is a mixture of flat ones on [0, T]. So -uv/k <= the largest ratio of running integrals. No flow data are read.
Second part: lives ended at the turnover rate of the eddy's current size, (|k|/|k0|)^(2/3)/T."""
import numpy as np
from renewal import grid, isotropic, mean_flow, rates

G, Om = mean_flow(1.0, 0.0, 0.0)
LIVES = np.array([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 12.0])
for res, h in (((32, 48), 0.04), ((64, 96), 0.02)):
    K, W = grid([0, 0, 1], *res)
    U, n, age, out, siz = isotropic(K), int(40 / h), np.zeros(len(W)), [], np.zeros((len(LIVES), 4))
    for i in range(n + 1):
        q = np.einsum("api,api->p", U, U) / 2
        c = np.stack([-(U[..., 0] * U[..., 2]).sum(0), (U[..., 0]**2).sum(0), (U[..., 2]**2).sum(0), q])
        out.append(c @ W)
        w = h * (0.5 if i in (0, n) else 1)
        siz += w * (np.exp(-np.outer(1 / LIVES, age)) * W) @ c.T
        a, A = rates(K, U, G, Om)
        b, B = rates(K + h / 2 * a, U + h / 2 * A, G, Om)
        cc, C = rates(K + h / 2 * b, U + h / 2 * B, G, Om)
        d, D = rates(K + h * cc, U + h * C, G, Om)
        K1 = K + h / 6 * (a + 2 * b + 2 * cc + d)
        age += h / 2 * ((K**2).sum(1)**(1 / 3) + (K1**2).sum(1)**(1 / 3))
        K, U = K1, U + h / 6 * (A + 2 * B + 2 * C + D)
    t, (uv, vv, uu, k) = np.arange(n + 1) * h, np.array(out).T
    I = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) * h / 2)])
    r = I(uv)[1:] / I(k)[1:]
    j = np.argmax(r)
    print(f"grid {res}: one age, largest -uv/k {np.max(uv/k):.4f}")
    print(f"   any lives at all: -uv/k <= {r[j]:.4f} (flat ages to S T = {t[j+1]:.2f})")
    e = [((uv * np.exp(-t / T)).sum() / (k * np.exp(-t / T)).sum(), T) for T in LIVES]
    print("   exponential lives: largest %.4f at S T = %.1f" % max(e))
    print("   size-dependent lives, S T: -uv/k, rr/k, zz/k")
    for T, s in zip(LIVES, siz):
        print(f"      {T:4.1f}  {s[0]/s[3]:.4f} {s[1]/s[3]:.4f} {s[2]/s[3]:.4f}")
