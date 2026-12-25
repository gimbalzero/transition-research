"""Exploration, screen-grade, paper only: the cap of form 1c between walls on ONE wave with made-up smooth averages.  How many motions are cut, does the border of the arithmetic matter, is
no slip kept.  No flow is solved.  Setting, marks and predictions, pushed first: reports/turbmom_ops/pieces/exact_motion/walls.md (last part)."""
import json
import os
import sys
import tempfile
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy.linalg as sl

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom.v2_plane import Plane  # noqa: E402

RE, A0, BETA, DRAIN = 230.0, 23.0, 10.0, 5.0
H = lambda a: a.conj().T


def newton(R, S, small):
    """M: least of tr(SM) + tr(R M^-1), 0 < M <= 1, by Newton steps on the barrier -b log det(1 - M), b falling below `small`.  Full matrices, n^2 unknowns"""
    n = len(R)
    I = np.eye(n)
    if np.linalg.eigvalsh(R - S)[0] >= 0:
        return I + 0j
    M, b = 0.5 * I + 0j, np.linalg.norm(S, 2)
    while True:
        for _ in range(30):
            A, K = np.linalg.inv(M), np.linalg.inv(I - M)
            A, K = (A + H(A)) / 2, (K + H(K)) / 2
            B = A @ R @ A
            g = S - B + b * K
            J = np.kron(A, B.T) + np.kron(B, A.T) + b * np.kron(K, K.T)
            s = 1 / np.sqrt(np.diag(J).real)
            d = (s * np.linalg.solve(J * s[:, None] * s, -(s * g.ravel()))).reshape(n, n)
            d = (d + H(d)) / 2
            size = np.sqrt(max(-np.vdot(d, g).real / b, 0))              # Newton decrement in units of the barrier
            t = 1.0 if size < 0.25 else 1 / (1 + size)
            while min(np.linalg.eigvalsh(M + t * d)[0], np.linalg.eigvalsh(I - M - t * d)[0]) <= 0:
                t /= 2
            M = M + t * d
            if size < 1e-3:
                break
        if b < small:
            return M
        b /= 10


def finish(P, r, Z):
    """few motions are cut, so Psi has few columns, one for each: exact second derivatives in n x p unknowns, damped Newton steps"""
    p = P.shape[1]
    n, I, damp = len(r), np.eye(len(r)), 1e-6

    def grad(P):
        J = np.linalg.inv(np.diag(r) + P @ H(P))
        J = (J + H(J)) / 2
        A = J @ Z @ J
        return np.vdot(J, Z).real + np.vdot(P, P).real, P - A @ P, J, A
    v, g, J, A = grad(P)
    weight = 1 / np.sqrt(r)[:, None]                                     # small motions count like large ones
    size = np.linalg.norm(weight * g)
    for _ in range(40):
        if size < 1e-9:
            break
        B, D = J @ P, A @ P
        X = np.kron(I - A, np.eye(p)) + np.kron(J, (H(P) @ D).T) + np.kron(A, (H(P) @ B).T)
        Y = np.einsum("ib,ja->iajb", B, D) + np.einsum("ib,ja->iajb", D, B)
        Y = Y.reshape(n * p, n * p)
        K = np.block([[(X + Y).real, (Y - X).imag], [(X + Y).imag, (X - Y).real]])
        s = np.repeat(np.sqrt(r), p)                                      # unknowns in their own size
        s = np.r_[s, s]
        K = (K + K.T) / 2 * s[:, None] * s
        rhs = -s * np.r_[g.real.ravel(), g.imag.ravel()]
        scale = np.abs(np.diag(K)).max()
        while damp < 1e6:
            K1 = K + damp * np.diag(np.maximum(np.diag(K), 1e-12 * scale))
            d = s * np.linalg.solve(K1, rhs)
            P1 = P + d[:n * p].reshape(n, p) + 1j * d[n * p:].reshape(n, p)
            v1, g1, J1, A1 = grad(P1)
            size1 = np.linalg.norm(weight * g1)
            if v1 < v - 1e-14 * abs(v) or (size1 < size and v1 < v + 1e-13 * abs(v)):
                P, v, g, J, A, size, damp = P1, v1, g1, J1, A1, size1, max(damp / 10, 1e-14)
                break
            damp *= 10
        else:
            break
    return P


def least(R, S, small):
    """the same M at much less cost.  With M = (1 + R^-1/2 Psi Psi^H R^-1/2)^-1 the dual of the problem is: least of tr[Z (R + Psi Psi^H)^-1] + |Psi|^2, Z = R^1/2 S R^1/2.
    Psi starts with one column per direction in which S exceeds R (never fewer are cut); the conditions of the least value say which are missing.  R diagonal"""
    n, r = len(R), np.diag(R).real
    q = np.sqrt(r)
    w, v = np.linalg.eigh(S / q[:, None] / q)
    up = w > 1 + 1e-12
    if not up.any():
        return np.eye(n) + 0j
    Z = q[:, None] * S * q
    Z = (Z + H(Z)) / 2
    P = q[:, None] * v[:, up] * np.sqrt(np.sqrt(w[up]) - 1)
    for _ in range(12):
        P = finish(P, r, Z)
        J = np.linalg.inv(np.diag(r) + P @ H(P))
        J = (J + H(J)) / 2
        left, z = np.linalg.eigh(np.eye(n) - J @ Z @ J)                   # (R - M S M) with each motion on its own scale
        bad = left < -1e-6
        if not bad.any():
            break
        P = np.hstack([P, z[:, bad] * np.sqrt(-left[bad] * np.einsum("ia,i,ia->a", z[:, bad].conj(), r, z[:, bad]).real) * 0.05])
    M = q[:, None] * J * q
    return (M + H(M)) / 2


def state(kind, p, m, L, stokes):
    lam, V = np.linalg.eigh(stokes)
    n = len(lam)
    g = np.random.default_rng(12)
    Z = (g.normal(size=(200, 2 * 200)) + 1j * g.normal(size=(200, 2 * 200)))[:n]
    w = (1 + lam / lam[9]) ** (-p / 2)
    phase = np.array([v[np.argmax(abs(v))] for v in V.T])
    V = V / (phase / abs(phase))                                         # the same fields at both resolutions, up to what the basis leaves open
    X = V * w @ (Z @ H(Z) / 400) @ H(V * w)
    if kind == "A":
        return X, (V * w)[:, :6].sum(1)
    R = sl.solve_continuous_lyapunov(L - DRAIN * np.eye(n), -X)
    return (R + H(R)) / 2, (V * w)[:, :6].sum(1)


def run(job):
    kind, p, (kx, kz), Nv, eps = job
    b = Plane(4, 4, 2 * np.pi / kx, 2 * np.pi / kz, Nv, 1 / RE, workers=1)
    m = int(np.where((b.ix == 1) & (b.iz == 1))[0][0])
    U = A0 * (1 - np.cosh(BETA * b.y) / np.cosh(BETA))
    L = b.linear((b.phi.T * b.w) @ U)[m]
    R, probe = state(kind, p, m, L, b.stokes[m])
    R = R / np.linalg.norm(R, 2)
    probe = probe / np.linalg.norm(probe)
    e, V = np.linalg.eigh(R)
    keep = e > eps
    V, r = V[:, keep], np.diag(e[keep]) + 0j
    n, steps = keep.sum(), 10
    dt = 1 / DRAIN / steps
    G, bare = np.eye(len(R)) + 0j, np.eye(len(R)) + 0j
    cuts, over, miss = [], [], 0.0
    I = np.eye(n)
    for i in range(steps):
        E = sl.expm(dt * L) * np.exp(-DRAIN ** 2 * (i + .5) * dt * dt)
        G, bare = E @ G, E @ bare
        W = H(V) @ G
        S = W @ R @ H(W)
        S = (S + H(S)) / 2
        q = np.sqrt(np.diag(r).real)
        over.append(int((np.linalg.eigvalsh(S / q[:, None] / q) > 1 + 1e-4).sum()))
        M = least(r, S, 1e-4 * eps)
        room = r - M @ S @ M
        price = np.linalg.inv(M) - I
        miss = max(miss, -np.linalg.eigvalsh(room)[0] / eps, abs(np.trace(price @ M @ room @ M)) / eps / n)
        cuts.append(int((np.linalg.eigvalsh(M) < 1 - 1e-4).sum()))
        G = V @ M @ W
    F = b.F.reshape(b.nw, 3, len(b.y), b.M)[m]
    Sc = G @ R @ H(G)
    uv = -(b.w * np.einsum("ya,ab,yb->y", F[0], Sc, F[1].conj()).real).sum()
    out = {}
    for name, X in (("capped", G), ("bare", bare)):
        c = X @ probe
        f = [np.polynomial.legendre.legfit(b.y, F[i] @ c, len(b.y) - 1) for i in (0, 1)]
        at = lambda yp, i: abs(np.polynomial.legendre.legval(-1 + yp / RE, f[i]))
        out[name] = [np.log(at(1., i) / at(.3, i)) / np.log(1 / .3) for i in (0, 1)] + [at(.01, 0) / .01, np.vdot(c, c).real]
    return dict(n=int(n), N=b.M, cuts=cuts, over=over, miss=float(miss), energy=np.trace(Sc).real, uv=uv, was=np.trace(bare @ R @ H(bare)).real, total=np.trace(R).real, **out)


def saved(job):
    """every finished case is kept in the temporary directory; --fresh starts over"""
    warnings.simplefilter("ignore")
    d = Path(tempfile.gettempdir()) / "turbmom_progress"
    d.mkdir(exist_ok=True)
    f = d / ("one_wave_" + "_".join(map(str, job)).replace(" ", "") + ".json")
    if "--fresh" in sys.argv or not f.exists():
        text = json.dumps(run(job), default=float)
        f.with_suffix(".new").write_text(text)
        os.replace(f.with_suffix(".new"), f)
    return json.loads(f.read_text())


if __name__ == "__main__":
    guard = RowGuard("one made-up wave", log=lambda *a: None)
    ub = A0 * (1 - np.tanh(BETA) / BETA)
    print("made-up profile far from every scored row:", guard.check("plane", Re_tau=RE, Re_b=ub * RE))
    guard.close()
    states = [(k, p, w) for k in "CA" for p in (2, 4) for w in ((2.4, 14.5), (1., 4.))]
    # the border 1e-8 was fixed too and stopped: none of its four cases had finished after 12 minutes; one A case at 1e-6 the same after 14
    jobs = [(*s, 48, 1e-4) for s in states] + [(*s, 48, 1e-6) for s in states if s != ("A", 4, (2.4, 14.5))] + [(*s, 64, 1e-6) for s in states if s[0] == "C"]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(saved, jobs)))
    for s in states:
        o = {q: out[(*s, *q)] for q in ((48, 1e-4), (48, 1e-6), (64, 1e-6)) if (*s, *q) in out}
        print("\nstate %s, p = %d, wave %s" % s)
        for (Nv, eps), x in o.items():
            print("  N %3d border %.0e: %3d motions above it; cut in steps 1 to 10: %s (at least %s); survivors' energy %.4f (never capped %.4f), uv %.4f, probe %.4f (%.4f); near-wall powers %.2f %.2f; conditions missed %.0e of the border: E0 %s"
                  % (x["N"], eps, x["n"], " ".join(map(str, x["cuts"])), " ".join(map(str, x["over"])), x["energy"], x["was"], x["uv"], x["capped"][3], x["bare"][3], *x["capped"][:2], x["miss"], "holds" if x["miss"] < 1e-3 else "FAILS"))
        if (48, 1e-6) in o:
            a, c = o[(48, 1e-4)], o[(48, 1e-6)]
            d = [abs(c[k] / a[k] - 1) for k in ("energy", "uv")] + [abs(c["capped"][3] / a["capped"][3] - 1)]
            print("  E1 at 1e-4 and 1e-6, at most 10 after the first step: %s;  from border 1e-4 to 1e-6: energy, uv, probe change by %.2f%%, %.2f%%, %.2f%% (stands in for E2, which needs 1e-8 and can't be read)"
                  % ("few" if max(a["cuts"][1:] + c["cuts"][1:]) <= 10 else "MANY", *(100 * v for v in d)))
