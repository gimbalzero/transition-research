"""Rival (a5): the operator-projected memory (DERIV_LRA_T 9.17).  Replaces the A6 scalar g by
    m_k(tau) = Re tr(W D_tau S rho_k(tau) Sl R_k) / tr(W R_k),
the energy-weighted projection of the full Lagrangian response (L with lift-up, A7, S1(tau)), with the advection phase
D_tau removed.  S1(tau) is built from the current memory table through G(phi_q; |q| tau) = int m and H = int tau' m, as
in fp72/fp81.  The same response as fp81_a6_gate_resolved.response (that script's checks: fp81_stream_check_n32.log);
here it is a function of explicit arguments so that fp67 can call it once per outer iteration."""
import numpy as np
from scipy.linalg import expm
from .ops import Ops
from .markov import A6Modes
from .memory import MemTable, _trap_cum
from .response import s1_operator
from .solve import sol_basis_smooth


def operator_memory(g, r, nu, QQ, j, Nt, mtab, s, TAU, sgop, galerkin=True, shearw=1.0, keep=None):
    """m_k(tau) on TAU at the angle pi j / Nt, for background r, A7 viscosity nu, S1 nodes QQ and memory table mtab
    (Nt x len(s)).  sgop(ops, P, nu) is the A7 operator (SBP4 for a5); galerkin: Sl Aadv S in place of Sl L S.
    keep (optional, for fp89): indices into TAU; then also returns m^G (the R-independent projection of 9.17 answers
    item 3, Re tr(W D_tau S rho Sl P) / tr(W P)) and the reduced propagators rho at TAU[keep] (the Lagrangian
    operator is G_L = D_tau S rho Sl, D_tau = diag e^{i c U tau}).  keep=None: the computation and the output are
    those of the a5 solver, unchanged."""
    n = g.n; th = np.pi * j / Nt; ops = Ops(g, th); modes = A6Modes(g, r, None); k = (np.cos(th), np.sin(th))
    K = modes.mode(k); Gs = sgop(ops, K["P"], nu); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    Wd = np.tile(g.w, 3)
    Q = np.array(QQ[0]); qm = np.hypot(*Q.T); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    mem = MemTable(mtab, s); Gt = _trap_cum(mtab, s); Ht = _trap_cum(mtab * s[None, :], s)
    Gq = np.array([np.interp(qm[i] * TAU, s, mem.ang(Gt, qa[i]), right=mem.ang(Gt, qa[i])[-1]) / qm[i] for i in range(len(Q))])
    Hq = np.array([np.interp(qm[i] * TAU, s, mem.ang(Ht, qa[i]), right=mem.ang(Ht, qa[i])[-1]) / qm[i] ** 2 for i in range(len(Q))])
    inv = np.where(g.xi > 0, 1 / np.where(g.xi > 0, g.xi, 1.0), 0.0)
    SA = np.zeros((len(Q), 3 * n, 3 * n), complex); SB = np.zeros_like(SA)
    for i, (q, w) in enumerate(zip(*QQ)):
        C = modes.mode(q)["R"].T; Csh = np.zeros_like(C); Csh[0:n, :] = inv[:, None] * C[n:2 * n, :]
        SA[i] = s1_operator(g.D, k, [q], np.array([w]), [C]); SB[i] = s1_operator(g.D, k, [q], np.array([w]), [Csh])
    S1t = lambda l: Sl @ (np.tensordot(Gq[:, l], SA, 1) + shearw * np.tensordot(Hq[:, l], SB, 1)) @ S
    B0 = Sl @ ((ops.Aadv if galerkin else ops.L) + Gs) @ S
    R = K["R"]; den = np.real(np.sum(Wd * np.diag(R))); X = Sl @ R; U = np.tile(ops.lnxi, 3)
    mval = lambda rh, t: np.real(np.sum(Wd * np.exp(1j * ops.c * U * t) * np.sum((S @ rh) * X.T, axis=1))) / den
    rho = np.eye(B0.shape[0], dtype=complex); S1p = S1t(0); m = [mval(rho, TAU[0])]
    if keep is not None:
        kp = set(int(x) for x in keep); Pk = K["P"]; denP = np.real(np.sum(Wd * np.diag(Pk))); XP = Sl @ Pk
        Dt = lambda t: np.exp(1j * ops.c * U * t)
        mG = [np.real(np.sum(Wd * Dt(TAU[0]) * np.sum((S @ rho) * XP.T, axis=1))) / denP]
        snaps = [rho.copy()] if 0 in kp else []
    for l in range(len(TAU) - 1):
        S1n = S1t(l + 1); h = TAU[l + 1] - TAU[l]
        rho = expm((B0 + 0.5 * (S1p + S1n)) * h) @ rho; S1p = S1n; m.append(mval(rho, TAU[l + 1]))
        if keep is not None:
            mG.append(np.real(np.sum(Wd * Dt(TAU[l + 1]) * np.sum((S @ rho) * XP.T, axis=1))) / denP)
            if l + 1 in kp:
                snaps.append(rho.copy())
    if keep is not None:
        return np.array(m), np.array(mG), np.array(snaps)
    return np.array(m)


def to_table(m, TAU, s, tail_frac=0.25):
    """m on TAU -> the memory-table grid s.  Inside [0, TAU[-1]]: linear interpolation.  Beyond: the exponential
    continuation fitted (least squares in log) on the last tail_frac of TAU where m > 0; zero if m(TAU[-1]) <= 0 or
    the fit does not decay.  The tail carries |m(TAU[-1])| ~ 1e-3 (fp81), so its form changes int m by well under 1%."""
    out = np.interp(s, TAU, m)
    far = s > TAU[-1]
    sel = TAU >= TAU[-1] * (1 - tail_frac)
    tt, mm = TAU[sel], m[sel]
    if m[-1] > 0 and np.all(mm > 0):
        lam = -np.polyfit(tt, np.log(mm), 1)[0]
        out[far] = m[-1] * np.exp(-lam * (s[far] - TAU[-1])) if lam > 0 else 0.0
    else:
        out[far] = 0.0
    return out


def theta_min(mtab, s, QQ, Nt, quad=None, mGtab=None):
    """min over the S1 nodes and table angles of theta_kpq = int m_k m_p m_q.  quad (optional): a function
    theta -> (nodes, weights), the transfer quadrature; then the min is taken over its nodes instead.  Realisability
    (F >= 0) needs theta >= 0 at the transfer nodes, the ones the noise uses (judge 9.19 finding 1).  mGtab (9.19):
    the noise weight theta_k = int m^G_k m_p m_q instead."""
    mem = MemTable(mtab, s); th = []
    memG = None if mGtab is None else MemTable(mGtab, s)
    for j in range(Nt):
        a = np.pi * j / Nt; k = (np.cos(a), np.sin(a))
        for p in (QQ[0] if quad is None else quad(a)[0]):
            q = (k[0] - p[0], k[1] - p[1])
            if memG is None:
                th.append(mem.theta(k, tuple(p), q))
            else:
                f = memG.leg(k, s) * mem.leg(tuple(p), s) * mem.leg(q, s)
                th.append(float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(s))))
    return float(np.min(th))
