"""The cap of form 1c by its dual, for one wave, block and age: a second way, written from walls.md section 2.

Least of tr(S M) + tr(R M^-1) over 0 < M <= 1.  With M = (1 + Lam)^-1, Lam >= 0, the conditions are Q = R - M S M >= 0, Lam Q = 0.
In the eigenmotions of R (R = diag r) both are scaled by J = r^(1/4) (first try), which keeps Lam Q = 0 and gives them like sizes; then Newton steps on
Lam = positive part of (Lam - Q).  Only pairs that touch a cut motion are unknown.  The returned `over` is the largest eigenvalue of
R^-1/2 (MSM - R) R^-1/2: the demand's miss relative to R motion by motion, stricter than relative to the largest."""
import numpy as np


def _solve(op, diag, b, tol, most):
    x = b / diag
    if not np.any(b):
        return x
    r = b - op(x)
    z = r / diag
    p, rz, b2 = z, np.vdot(r, z).real, np.linalg.norm(b)
    for _ in range(most):
        if np.linalg.norm(r) <= tol * b2:
            break
        q = op(p)
        pq = np.vdot(p, q).real
        if not (pq > 0 and rz > 0):
            break
        a = rz / pq
        x, r = x + a * p, r - a * q
        z = r / diag
        rz, old = np.vdot(r, z).real, rz
        p = z + rz / old * p
    return x


# Newton can stall where many motions are just at the limit; the answer and its conditions don't depend on the scaling (power, factor), so others are tried
SCALES = ((0.25, 1), (0.25, 3), (0.125, 1), (0, 1), (0.375, 3), (0.375, 10), (0.5, 3), (0.125, 0.3))


def _newton(S, r, start, tol, rounds, scale=SCALES[0]):
    n = len(r)
    one = np.eye(n)
    q = 1 / np.sqrt(r)
    top = np.linalg.eigvalsh(S * q * q[:, None])[-1]
    if top <= 1 + tol:
        return one, None, max(top - 1, 0), True
    J = scale[1] * r ** scale[0]
    Ji = 1 / J
    size = max((J * J).max(), (r / J / J).max())
    R = np.diag(r)

    def state(Lh):
        Lam = Lh * Ji * Ji[:, None]
        M = np.linalg.inv(one + Lam)
        M = 0.5 * (M + M.conj().T)
        P = M @ S @ M
        X = Lh - (R - P) * Ji * Ji[:, None]
        X = 0.5 * (X + X.conj().T)
        x, V = np.linalg.eigh(X)
        Phi = V.conj().T @ Lh @ V - np.diag(np.maximum(x, 0))
        return M, P, x, V, Phi, np.linalg.norm(Phi)
    # start: the answer if S and R shared their motions, from the relative excess
    a, V0 = np.linalg.eigh(S * q * q[:, None])
    Z0 = V0 * np.maximum(np.sqrt(np.maximum(a, 0)) - 1, 0)
    Lh = (Z0 @ V0.conj().T) * J * J[:, None] if start is None else start
    M, P, x, V, Phi, err = state(Lh)
    for _ in range(rounds):
        if err <= 1e-13 * size:
            break
        pos = x > 0
        if pos.any():
            Th = np.where(pos[:, None] & pos[None], 1.0, 0.0)
            den = np.abs(x)[:, None] + np.abs(x)[None]
            mix = pos[:, None] != pos[None]
            Th[mix] = (np.maximum(x[:, None], x[None]) / np.where(den > 0, den, 1))[mix]
        else:
            Th = np.zeros((n, n))
        act = Th > 1e-14
        Mh, Ph = V.conj().T @ (M * Ji * Ji[:, None]) @ V, V.conj().T @ (P * Ji * Ji[:, None]) @ V
        Hf = np.where(act, 0, -Phi)
        T = Mh @ Hf @ Ph
        rhs = np.where(act, -Phi / np.where(act, Th, 1) - (T + T.conj().T), 0)
        Wt = np.where(act, (1 - Th) / np.where(act, Th, 1), 0)
        dm, dp = np.diag(Mh).real, np.diag(Ph).real
        dia = np.where(act, Wt + np.outer(dm, dp) + np.outer(dp, dm), 1)

        def op(h):
            t = Mh @ h @ Ph
            return np.where(act, Wt * h + t + t.conj().T, 0)
        step = V @ (Hf + _solve(op, dia, rhs, 1e-10, 400)) @ V.conj().T
        a = 1.0
        while True:
            new = Lh + a * step
            new = 0.5 * (new + new.conj().T)
            low = np.linalg.eigvalsh(one + new * Ji * Ji[:, None])[0]
            if low > 1e-3:
                got = state(new)
                if got[-1] < (1 - 1e-4 * a) * err or a < 1e-3:
                    break
            a *= 0.5
            if a < 1e-6:
                got = state(Lh)
                new = Lh
                break
        if got[-1] >= err * (1 - 1e-12) and a < 1e-3:
            break
        Lh, (M, P, x, V, Phi, err) = new, got
    # exact feasibility check, and the price times the room
    Lam = Lh * Ji * Ji[:, None]
    lo = np.linalg.eigvalsh(Lam)[0]
    over = max(np.linalg.eigvalsh((P - R) * q * q[:, None])[-1], 0.0)
    gap = abs(np.trace(Lam @ (R - P)).real)
    ok = over < 1e-6 and gap < 1e-8 * r.sum() and lo > -1e-6
    return M, Lh, over, ok


def cap(S, r, tol=1e-9, rounds=60):
    """M, Lam (scaled), the demand's relative miss, and whether every condition of the least value holds"""
    for scale in SCALES:
        got = _newton(S, r, None, tol, rounds, scale)
        if got[3]:
            return got
    # hard case: walk from R, where M = 1, to S, each answer starting the next
    at, step, start = 0.0, 0.25, None
    while at < 1 and step > 1e-4:
        to = min(1.0, at + step)
        new = _newton((1 - to) * np.diag(r) + to * S, r, start, tol, rounds, SCALES[1])
        if new[3]:
            at, start, step, got = to, new[1], 2 * step, new
        else:
            step *= 0.4
    return got if at >= 1 else (got[0], got[1], np.inf, False)


_lib = None


def many(S, r, first, threads=1):
    """the compiled twin (v2_second_cap.cpp) for a stack: S (count, n, n) in the eigenmotions of R, r ascending, motions below `first` left out"""
    global _lib
    import ctypes
    if _lib is None:
        _lib = _build(ctypes)
    n = S.shape[-1]
    S = np.ascontiguousarray(S, complex)
    r, first = np.ascontiguousarray(r, float), np.ascontiguousarray(first, np.int32)
    M, over = np.empty_like(S), np.empty(len(S))
    cuts, ok = np.zeros(len(S), np.int32), np.zeros(len(S), np.int32)
    p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    _lib.caps(len(S), n, p(S), p(r), p(first), p(M), p(over), p(cuts), p(ok), threads)
    return M, over, cuts, ok.astype(bool)


def _build(ctypes):
    import glob
    import hashlib
    import os
    import subprocess
    import tempfile

    import scipy
    import scipy.linalg  # noqa: F401  (loads the library the program links to)
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v2_second_cap.cpp")
    lib = glob.glob(os.path.join(os.path.dirname(scipy.__file__), "..", "scipy.libs", "libscipy_openblas-*.so"))[0]
    with open(here, "rb") as f:
        tag = hashlib.sha256(f.read()).hexdigest()[:12]
    folder = os.path.join(tempfile.gettempdir(), f"v2_second_{os.getuid()}")
    os.makedirs(folder, exist_ok=True)
    out = os.path.join(folder, f"cap_{tag}.so")
    if not os.path.exists(out):
        part = f"{out}.{os.getpid()}"
        subprocess.run(["g++", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-std=c++17", here, "-o", part, os.path.abspath(lib),
                        "-Wl,-rpath," + os.path.dirname(os.path.abspath(lib))], check=True)
        os.replace(part, out)
    return ctypes.CDLL(out)
