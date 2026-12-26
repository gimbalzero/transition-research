"""Form 1c's own change of the partners' averages at first order in S, its exchange included: R1(k,t)/S = al(k,t) 2(n.e.n) P + be(k,t) 2(P e P)' for U_x = S y switched on at t = 0
(e_xy = e_yx = 1/2, ' = without its trace, n by label). Linear motion gives d al/dt = U/2 + 2 nu t k^2 U, d be/dt = -U at first order (derived below, checked in check_partners.py).
The exchange of the state with shear minus that of the state without is read at `nodes` sizes on sampled directions and their mirror images and projected on the two shapes.
python partners.py N nu T nt SPECTRUM_GLOB OUT.npz [S npast ndir]   -> al, be at the nodes, for sheory.answers(..., way '1cX')"""
import glob, sys, time
import numpy as np
from sheory import MIR, Sheory, expm, P_


class Partners:
    def __init__(self, th, U, S, T, nt, npast, ndir=10, nodes=(1, 1.7, 2.5, 3.6, 5, 7, 9.5, 12.5, 16, 20, 25, 30)):
        self.th, self.U, self.S, self.t = th, U, S, np.linspace(0, T, nt); self.dt = self.t[1]; self.np_ = npast; r = np.random.default_rng(0); W = 2 * th.M + 1; pick = []; self.x = np.array([v for v in nodes if v <= th.M - 1], float)
        at = lambda v: th.id[((v[:, 0] + th.M) * W + v[:, 1] + th.M) * W + v[:, 2] + th.M]; k = np.sqrt(th.q[th.rep]); self.node = []
        for i, v in enumerate(self.x):
            c = th.rep[np.abs(k - v) < max(0.5, 0.03 * v)]; c = c[th.l[c, 0] * th.l[c, 1] != 0]; c = r.choice(c, min(ndir, len(c)), replace=False); pick += list(c) + list(at(th.l[c] * np.array([-1, 1, 1]))); self.node += [i] * (2 * len(c))
        self.pick, self.node = np.array(pick, np.int32), np.array(self.node); self.shapes = self.shape(th.l[self.pick].astype(float))

    @staticmethod
    def shape(k):
        n = k / np.sqrt((k**2).sum(1))[:, None]; P = np.eye(3) - n[:, :, None] * n[:, None, :]; e = np.zeros((3, 3)); e[0, 1] = e[1, 0] = 0.5; Q = P @ e @ P; return 2 * (n[:, 0] * n[:, 1] * 1.0)[:, None, None] * P, 2 * (Q - P * np.trace(Q, axis1=1, axis2=2)[:, None, None] / 2)

    def fit(self, X):
        """al, be at the nodes; mirror pairs make the even part drop out"""
        a = np.zeros((2, len(self.x))); A, B = self.shapes
        for i in range(len(self.x)):
            o = self.node == i; M = np.stack([A[o].ravel(), B[o].ravel()], 1); a[:, i] = np.linalg.lstsq(M, X[o].ravel(), rcond=None)[0]
        return a

    def spread(self, a):
        """nodes -> quarter waves, in units of the energy of the wave"""
        k = np.sqrt(self.th.q[self.th.rep]); u = np.interp(np.log(self.x), np.log(np.maximum(np.arange(len(self.U)), .5)) / 2, np.log(np.maximum(self.U, 1e-30))); return np.array([np.interp(np.log(k), np.log(self.x), v / np.exp(u)) for v in a]) * self.U[self.th.q[self.th.rep]]

    def R(self, j, a):
        """averages at time level j (j <= 0: round) with the first-order part a at the nodes, perpendicular to the present wave"""
        th = self.th; k = th.waves(self.S, max(j, 0) * self.dt, th.kr); P = th.proj(k); r = self.U[th.q[th.rep]][:, None, None] * P
        if j > 0: A, B = self.shape(th.kr); al, be = self.spread(a); r = r + self.S * P @ (al[:, None, None] * A + be[:, None, None] * B) @ P
        return k, P, r

    def at(self, t):
        """averages at any time t >= 0, first-order part between the levels by straight lines"""
        th = self.th; k = th.waves(self.S, t, th.kr); P = th.proj(k); r = self.U[th.q[th.rep]][:, None, None] * P; a = np.array([[np.interp(t, self.t, self.a[:, i, m]) for m in range(len(self.x))] for i in range(2)])
        if t > 0: A, B = self.shape(th.kr); al, be = self.spread(a); r = r + self.S * P @ (al[:, None, None] * A + be[:, None, None] * B) @ P
        return r

    def answers(self):
        """answers to a nudge given at t = 0, at +S and, by the mirror, at -S"""
        th = self.th; G = np.array(self.G0); return G, MIR * G[:, th.mir] * th.mflip

    def ladder(self, k, kall, k2, P, R, n):
        """h at ages 0..n dt, all taken at the present moment"""
        th = self.th; dr = self.dt; A = P.copy(); I = 0 * P; f = A @ R @ A.transpose(0, 2, 1); h = hp = 0 * P; o = [h]
        for i in range(n):
            g = 2 * h - hp if i else h; a = expm(-dr / 2 * ((h + g) / 2 + th.nu * k2 * P)) @ A; J = I + dr / 2 * (f + a @ R @ a.transpose(0, 2, 1)); hn = th.h(k, kall, J); A = expm(-dr / 2 * ((h + hn) / 2 + th.nu * k2 * P)) @ A; fn = A @ R @ A.transpose(0, 2, 1); I = I + dr / 2 * (f + fn); f = fn; hp, h = h, hn; o.append(h)
        return o

    def exchange(self, k, G, Rs, ks):
        th = self.th; n = len(G); w = np.full(n, self.dt, np.float32); w[0] /= 2; w[-1] /= 2; o = np.zeros((len(self.pick), 2, 3, 3)); full = lambda L: np.ascontiguousarray(np.stack([th.full(x) for x in L]).reshape(n, th.n, 9), np.float32); g, r = full(G), full(Rs); kb = np.ascontiguousarray(np.stack(ks), np.float32); kn = np.ascontiguousarray(k, np.float32)
        th.lib.exch(th.n, P_(th.l), th.M, P_(th.id), len(self.pick), P_(self.pick), n, P_(w), P_(kn), P_(kb), P_(g), P_(r), P_(o)); return o

    def run(self, exchange=True, say=True):
        th, S, dt, m, U = self.th, self.S, self.dt, self.np_, self.U; nt = len(self.t); un = np.exp(np.interp(np.log(self.x), np.log(np.maximum(np.arange(len(U)), .5)) / 2, np.log(np.maximum(U, 1e-30)))); a = np.zeros((nt, 2, len(self.x))); k, P, r0 = self.R(0, None); lab = th.l.astype(float); NN = []; self.G0 = []
        src = lambda t: np.array([un / 2 + 2 * th.nu * self.x**2 * t * un, -un])
        for j in range(nt):
            if exchange:
                k, P, R = self.R(j, a[j]); kall = th.waves(S, j * dt, th.l); k2 = (k**2).sum(1)[:, None, None]; hs = self.ladder(k, kall, k2, P, R, m + j); lin = th.lin(k, S if j else 0.0)
                rate = lambda age: lin - hs[age] - th.nu * k2 * np.eye(3)
                if j == 0:                                                              # steady past: age by age
                    G = [P]; [G.append(P @ expm(dt / 2 * (rate(i) + rate(i + 1))) @ G[-1]) for i in range(m)]; G = G[::-1]; Rs = [r0] * (m + 1); ks = [lab] * (m + 1); linS = th.lin(k, S)
                    old = [linS - hs[i] - th.nu * k2 * np.eye(3) for i in range(m + 1)][::-1]
                else:
                    new = [rate(m + j - i) for i in range(m + j)]; G = [P @ expm(dt / 2 * (x + y)) @ g for x, y, g in zip(old, new, G)] + [P]; old = new + [rate(0)]; Rs.append(R); ks.append(kall)
                self.G0.append(G[m])
                X = self.exchange(kall, G, Rs, ks)
                if j == 0:
                    tr = lambda q: np.array([np.trace(q[self.node == i].mean(0)) for i in range(len(self.x))]) / 2; self.gain, self.loss = tr(X[:, 0]), tr(X[:, 1]); eta = np.maximum(-self.loss / un, 0); N = 0 * a[0]
                else: N = self.fit(X.sum(1)) / S + eta * a[j]
            else: eta, N = np.zeros(len(self.x)), 0 * a[0]
            NN.append(N)
            if j + 1 < nt:
                Nm = N if j == 0 else 1.5 * N - 0.5 * NN[-2]; f = src(j * dt + dt / 2) + Nm; e = eta * dt; phi = np.where(e > 1e-8, (1 - np.exp(-e)) / np.maximum(e, 1e-8), 1.0); a[j + 1] = a[j] * np.exp(-e) + dt * phi * f
            if say: print("level %d of %d" % (j + 1, nt), flush=True)
        self.a = a; return a


if __name__ == "__main__":
    from predict import spectrum
    N, nu, T, nt = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); th = Sheory(N, nu); U = spectrum(th, sorted(glob.glob(sys.argv[5]))); S = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
    p = Partners(th, U, S, T, nt, int(sys.argv[8]) if len(sys.argv) > 8 else nt - 1, int(sys.argv[9]) if len(sys.argv) > 9 else 10); a = p.run(); np.savez(sys.argv[6], t=p.t, x=p.x, a=a, gain=p.gain, loss=p.loss)
