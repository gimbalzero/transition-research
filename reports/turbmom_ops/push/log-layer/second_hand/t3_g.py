# march of G with and without the cap.  usage: t3_g.py level strength dtmax [t ...]
import sys, time, numpy as np, scipy.linalg as sl
from scipy.interpolate import CubicSpline
from t3_h import LEVELS, u_of
from t3_base import *

ASK_T = [0.1, 0.8, 1.5]
TAUS = [0.5, 1.0, 2.0]
PAIRS = [(0, 0), (1, 1), (2, 2), (3, 3), (0, 2), (1, 2)]


def psd(X):
    lam, V = np.linalg.eigh(X)
    k = lam > 0
    return (V[:, k]*lam[k]) @ V[:, k].conj().T


class Cap:
    """Lam >= 0, Z = R - P + Lam P + P Lam >= 0, Lam Z = 0  (scaled ADMM in the eigenbasis of P); G <- (1+Lam)^-1 G."""
    def __init__(s):
        s.Y = None; s.U = None; s.rho = None

    def solve(s, P, R, scale, tol=5e-8, itmax=20000):
        p, Q = np.linalg.eigh(P)
        p = np.maximum(p, 2e-8*scale)
        d = p**-0.25
        E = Q.conj().T @ (R - P) @ Q
        C = (d[:, None]*d[None, :])*E                       # scaled linear term
        H = (p[:, None]+p[None, :])*(d[:, None]*d[None, :])**2
        n = len(p)
        if s.Y is None:
            Y = np.zeros((n, n), complex); U = Y.copy(); rho = float(np.sqrt(H.min()*H.max()))
        else:
            back = Q/d[None, :]                              # scaled coords <- basis
            Y = back.conj().T @ s.Y @ back
            fwd = Q*d[None, :]
            U = fwd.conj().T @ s.U @ fwd
            rho = s.rho
        for it in range(itmax):
            X = (rho*(Y-U)-C)/(H+rho)
            Xr = 1.6*X+(1-1.6)*Y
            Yn = psd(Xr+U)
            U = U + Xr - Yn
            if it % 5 == 4:
                Lam = Q @ ((d[:, None]*d[None, :])*Yn) @ Q.conj().T
                Z = R - P + Lam @ P + P @ Lam
                viol = max(-np.linalg.eigvalsh(Z)[0], 0)/scale
                comp = abs(np.vdot(Lam, Z).real)/scale
                if viol < tol and comp < tol:
                    Y = Yn
                    break
                r = np.linalg.norm(X-Yn)/max(np.linalg.norm(Yn), 1e-30)
                du = np.linalg.norm(rho*(Yn-Y))/max(np.linalg.norm(rho*U), 1e-30)
                if it % 25 == 24 and (r > 5*du or du > 5*r):
                    f = 2.0 if r > du else 0.5
                    rho *= f; U /= f
            Y = Yn
        fwd = (Q*d[None, :])
        s.Y = fwd @ Y @ fwd.conj().T
        back = Q/d[None, :]
        s.U = back @ U @ back.conj().T
        s.rho = rho
        return (s.Y+s.Y.conj().T)/2, it+1, viol, comp


def ages(eta):
    """steps eta*(tau+0.002), at most 0.2*eta: every step halves with eta."""
    out = [0.0]
    for target in TAUS:
        while out[-1] < target-1e-12:
            step = eta*min(out[-1]+0.002, 0.2)
            if target-out[-1] < 1.3*step:
                step = target-out[-1]
            out.append(out[-1]+step)
    return out


def march(S, hsig, h, t, strength, dtmax, capped):
    L = S.L(t); R = S.R(t, False, strength)
    spl = CubicSpline(u_of(hsig), h, axis=0, bc_type='natural')
    b, miss = S.test(t)
    n = len(R)
    G = np.eye(n, dtype=complex); cap = Cap()
    trR = np.trace(R).real
    lamR = np.linalg.eigvalsh(R)[-1]
    taken = 0.0; its = 0; worst = [0, 0]; rows = {}; hist = []
    a = ages(dtmax)
    for t0, t1 in zip(a[:-1], a[1:]):
        dt = t1-t0
        Hm = spl(u_of((t0+t1)/2)); Hm = (Hm+Hm.conj().T)/2
        G = sl.expm((L-Hm)*dt) @ G
        took = 0.0
        if capped:
            P = G @ R @ G.conj().T; P = (P+P.conj().T)/2
            Lam, it, viol, comp = cap.solve(P, R, max(float(np.linalg.eigvalsh(P)[-1]), 0.05*lamR))   # tolerance follows what stands
            its += it; worst = [max(worst[0], viol), max(worst[1], comp)]
            G = np.linalg.solve(np.eye(n)+Lam, G)
            took = (np.trace(P).real - np.linalg.norm(G @ sl.sqrtm(R))**2 if False else np.trace(P).real - np.vdot(G, G @ R).real)/trR
            taken += took
        hist.append((t1, took, np.vdot(G, G @ R).real/trR))
        if any(abs(t1-x) < 1e-9 for x in TAUS):
            tau = round(t1, 6)
            Pn = G @ R @ G.conj().T
            Hn = spl(u_of(t1))
            rows[tau] = dict(GRG=[b[:, i].conj() @ Pn @ b[:, j] for i, j in PAIRS],
                             h=[(b[:, i].conj() @ Hn @ b[:, i]).real for i in range(4)],
                             share=taken, left=np.trace(Pn).real/trR)
    return rows, dict(steps=len(a)-1, its=its, viol=worst, miss=float(max(miss)), hist=np.array(hist))


if __name__ == '__main__':
    level, strength, dtmax = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    ts = [float(v) for v in sys.argv[4:]] or ASK_T
    z = np.load(f'hd_{level}_{strength}.npz'); hsig, h = z['sig'], z['h']
    B = Basis(LEVELS[level]['N']); S = State(B)
    import pickle
    for t in ts:
        for capped in (True, False):
            t0 = time.time()
            rows, info = march(S, hsig, h[ASK_T.index(t)], t, strength, dtmax, capped)
            pickle.dump((rows, info), open(f'g_{level}_{strength}_{dtmax}_{t}_{int(capped)}.pkl', 'wb'))
            top = info['hist'][np.argmax(info['hist'][:, 1]/np.diff(np.r_[0, info['hist'][:, 0]]))] if capped else None
            print(t, capped, 'steps', info['steps'], 'admm its', info['its'], 'viol', info['viol'], 'sec %.0f' % (time.time()-t0),
                  'share', [round(float(rows[x]['share']), 5) for x in TAUS], 'left', ['%.3g' % rows[x]['left'] for x in TAUS],
                  'fastest take at tau', None if top is None else round(float(top[0]), 4), flush=True)
