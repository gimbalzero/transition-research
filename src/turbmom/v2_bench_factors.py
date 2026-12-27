"""Form 1c's steady balance in factors: R = A A^H, every motion kept, no border; births whole.  Page and conditions: reports/turbmom_ops/push/bench/no_border.md (ruling judge/push_no_border_derivation.md).
Only for R > 0.  The cap comes from outside: cap(A, B) -> T, M, cert for one block of one wave, T = M B = A K the allowed point nearest to B; cert says how well, in every motion's own size."""
import copy

import numpy as np

from . import v2_bench as B
from .cap_factor import cap_block
from .cap_newton import cap as newton_cap

herm = B.herm


def certificate(A, Bf, M):
    """condition 1 of the ruling.  k: size of K = A^-1 M B above 1; slack: (Z - A^H A)(1 - K K^H) over the size of Z, Z = A^H M^-1 A, rows and columns in every motion's own size; gap: of the two sides of the theorem, over tr R + tr S"""
    u, a, _ = np.linalg.svd(A)                                           # the frame in which A is diag(a): K keeps its size, every row is one motion
    b, m = herm(u) @ Bf, herm(u) @ M @ u
    K = (m @ b) / a[:, None]
    Zn = np.linalg.inv(m)                                                # Z in units of a: a^-1 Z a^-1 = M^-1, so Z - A^H A is M^-1 - 1 there
    room = np.eye(len(a)) - K @ herm(K)
    price = (Zn + herm(Zn)) / 2 - np.eye(len(a))
    far = (np.linalg.norm(b - a[:, None] * K) ** 2)
    total = (a ** 2).sum() + np.linalg.norm(b) ** 2
    left = np.trace(m @ b @ herm(b)).real + (a ** 2 * np.diag(Zn).real).sum()
    scaled = (a[:, None] * price * a) @ room                             # Z - A^H A in A's own frame
    size = np.outer(a * np.sqrt(np.maximum(np.diag(Zn).real, 1)), np.ones(len(a)))
    own = np.abs(scaled) / np.maximum(size * (a * np.sqrt(np.maximum(np.diag(Zn).real, 1)))[None, :], 1e-300)
    return dict(k=max(float(np.linalg.norm(K, 2)) - 1, 0.0), slack=float(own.max()), gap=float(abs(left - (total - far)) / total), above=max(float(np.linalg.eigvalsh((m + herm(m)) / 2)[-1]) - 1, 0.0), cut=int((np.linalg.eigvalsh((m + herm(m)) / 2) < 1 - 1e-6).sum()))


def stand_in(A, Bf, tol=1e-13):
    """the present cap solver used in factors, until one written for them comes.  Certified against the largest motion only: right for motions down to about 1e-9 of it"""
    u, a, _ = np.linalg.svd(A)
    b = herm(u) @ Bf
    if np.linalg.norm(b / a[:, None], 2) <= 1:
        M = np.eye(len(a)) + 0j
        return Bf, M, dict(k=0.0, slack=0.0, gap=0.0, above=0.0, cut=0)
    S = b @ herm(b)
    M, ok, _, _ = newton_cap(a ** 2, (S + herm(S)) / 2, max(1e-7 * (a[-1] / a[0]) ** 2, tol))
    M = u @ M @ herm(u)
    c = certificate(A, Bf, M)
    if not ok:
        c["k"] = np.inf
    return M @ Bf, M, c


class Uncertified(Exception):
    """a cap without its certificate: condition 1 of the ruling voids the answer"""


def certified(A, Bf):
    """Fitzwilliam's solver in factors (cap_factor.py)"""
    T, M, c = cap_block(A, Bf)
    if not c["ok"]:
        raise Uncertified
    m = (M + herm(M)) / 2
    return T, M, dict(k=c["k"], slack=c["slack"], gap=c["gap"], above=0.0, cut=int((np.linalg.eigvalsh(m) < 1 - 1e-6).sum()))


def factor(R):
    """A with A A^H = R, columns graded by energy; refuses what isn't above rounding"""
    e, v = np.linalg.eigh(R)
    low = (e[:, 1:, 0] / e[:, 1:, -1]).min()
    if low < 1e-14:
        raise ValueError("an average is empty or negative to rounding: the factors aren't defined (smallest over largest %.0e)" % low)
    A = v[..., ::-1] * np.sqrt(np.maximum(e, 0))[..., None, ::-1]
    A[:, 0] = 0
    return A


def balance(ch, U, A, s, Q=0, force=0, cap=certified, pool=None, keep=False):
    """left sides of the steady equations at (U, A), memory worked out anew.  Returns dict: dR (energy units), own = A^-1 dR A^-H (every motion in its own size), dU, and the worst certificate of all maps; keep: also F, S, E, M of every age, for the derivative"""
    waves = [(p, w) for p in range(2) for w in range(1, ch.nw)]
    R, L, w8 = A @ herm(A), ch.linear(U), B.weights(s)
    P, G, T = B.empty(ch), B.empty(ch), A.copy()
    J, Y = np.zeros_like(R), np.zeros_like(R)
    hold = dict(F=[], S=[], E=[], M=[], w=w8, L=L) if keep else None
    worst, maps = dict(k=0.0, slack=0.0, gap=0.0, above=0.0, cut=0), 0

    def add(j):
        F, S = ch.partners(T @ herm(A), G)
        if keep:
            hold["F"].append(F), hold["S"].append(S)
        return Y + w8[j] * (F @ herm(G) + S @ A @ herm(T))
    Y = add(0)
    for j, d in enumerate(np.diff(s)):
        h = ch.fade(J + d / 2 * P @ R @ herm(P))
        half = B.expm(-d / 4 * (h + ch.visc))
        mid = half @ P
        J, P = J + d * mid @ R @ herm(mid), half @ mid
        E = B.expm(d * (L - h))
        T, G = E @ T, E @ G
        got = (pool.map if pool else map)(cap, [A[k] for k in waves], [T[k] for k in waves])
        Ms = B.empty(ch)
        for k, (t, M, c) in zip(waves, got):
            T[k], G[k], Ms[k] = t, M @ G[k], M
            maps += c["cut"] > 0
            worst = {q: max(worst[q], c[q]) for q in worst}
        if keep:
            hold["E"].append(E), hold["M"].append(Ms)
        Y = add(j + 1)
    X = L @ R + Y
    dR = X + herm(X) + Q
    dR[:, 0] = 0
    inv = np.zeros_like(A)
    inv[:, 1:] = np.linalg.inv(A[:, 1:])
    a = np.linalg.svd(A[:, 1:], compute_uv=False)
    return dict(dR=dR, own=inv @ dR @ herm(inv), dU=ch.push(R) - ch.nu * ch.mu * U + force, cert=worst, maps=maps, weakest=(a[..., -1] / a[..., 0]) ** 2, hold=hold)


def turned(ch, O):
    """the same channel with the flow fields of every block and wave turned by the unitary O: coefficients c become O^H c"""
    new = copy.copy(ch)
    part = lambda f: (f.reshape(f.shape[:2] + (-1, ch.n)) @ O).reshape(f.shape)
    new.f, new.fw = part(ch.f), part(ch.fw)
    new.f_, new.g_ = ch.f_ @ O, herm(O) @ ch.g_
    new.fw_, new.gw_ = ch.fw_ @ O, ch.gw_ @ O
    new.fwh_, new.gwh_ = herm(new.fw_), herm(new.gw_)
    new.visc = herm(O) @ ch.visc @ O
    return new


def raised(R, floor=1e-10):
    """a start only: every eigenvalue below `floor` of the largest of its block and wave is raised to that.  Returns R and how many were raised"""
    e, v = np.linalg.eigh(R)
    top = np.maximum(e[..., -1:], 1e-300)
    low = e < floor * top
    low[:, 0] = False
    out = (v * np.where(low, floor * top, e)[..., None, :]) @ herm(v)
    out[:, 0] = 0
    return (out + herm(out)) / 2, int(low.sum())
