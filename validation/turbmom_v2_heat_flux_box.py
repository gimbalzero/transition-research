"""Exploration, screen-grade, paper only: heat flux under a uniform mean gradient (= 1) in steady round turbulence stirred at k0 to 2 k0, nothing below k0, Schmidt number 1.
Page with the marks, pushed before this file: reports/turbmom_ops/pieces/heat/heat_flux_box.md.   Units: viscosity 1, stirring rate 1 (smallest swirl k = 1).
Velocity: Kaneda's equations (turbmom_v2_lra_box).  Heat: 0 = - 2 U - (gradient inside the memory) + exchange(f) - 4 k^2 f, linear in f."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_heat_memory import M, proj, source_uuu  # noqa: E402
from turbmom_v2_lra_box import Lagrangian  # noqa: E402

E = lambda spec, *a: np.einsum(spec, *a, optimize=True)


class Heat(Lagrangian):
    def __init__(self, k0, nk, ns, nl, nt, top=6.0, band=True):
        super().__init__(4 * k0, nk, ns, nl, nt, top=top)                                 # lowest wave number k0
        if band:
            f = 0.5 * (1 - np.tanh(np.log(self.k / (2 * k0)) / 0.05))
            self.F = f / (self.w @ f)

    def legs(self):
        a = self.k[self.i]
        for p, q, Ip, Iq in ((self.s, self.g, self.Is, self.Ig), (self.g, self.s, self.Ig, self.Is)):
            z = (a * a + p * p - q * q) / (2 * a)
            K = np.zeros((len(a), 3)); K[:, 2] = a
            P = np.stack([np.sqrt(np.maximum(p * p - z * z, 0)), 0 * z, z], 1)
            yield K, P, K - P, p, q, Ip, Iq, 2 * np.pi * p * q / a * self.W

    def times(self, curves):
        """int ds exp(-sum): curves = list of (table over sizes, interpolation or None for the size itself); -ln of each factor"""
        out = np.empty(len(self.i)); dt = np.diff(self.t)
        for a in range(0, len(out), 4000):
            c = slice(a, a + 4000)
            v = sum(T[self.i[c]] if I is None else I[c] @ T for T, I in curves)
            v = np.exp(-np.minimum(v, 700))
            out[c] = ((v[:, 1:] + v[:, :-1]) / 2 * dt[1:]).sum(1) + v[:, 0] * dt[0]
        return out

    def flux(self, rule, visc=None):
        """f(k) with F_n;g = P_ng f;  returns -f and, for the check, the exchange matrix acting on f / shape"""
        k, n, visc = self.k, len(self.k), self.visc if visc is None else visc
        U = self.E / (4 * np.pi * k * k)
        shape = U * k ** (-2 / 3)
        Phi = self.memory(self.E)
        t = self.t[1:]
        if rule == "H4":
            Th, ln = Phi, np.log(t) - Phi[:, 1:]
        else:
            Th = visc * k[:, None] ** 2 * self.t
            d = -(Phi - Th)                                                            # gained = exp(-Th) int exp(d) dr
            I = np.cumsum((np.exp(d[:, 1:]) + np.exp(d[:, :-1])) / 2 * np.diff(self.t), 1)
            ln = np.log(I) - Th[:, 1:]
        Phi, Th = Phi[:, 1:], Th[:, 1:]
        lU, lS = np.log(U), np.log(shape)
        L, B = np.zeros((n, n)), np.zeros(n)
        for K, P, Q, p, q, Ip, Iq, w in self.legs():
            u = [np.exp(lU[self.i]), np.exp(Ip @ lU), np.exp(Iq @ lU)]
            s = [np.exp(lS[self.i]), np.exp(Ip @ lS), np.exp(Iq @ lS)]
            pk, pp, pq = proj(K), proj(P), proj(Q)
            ta, tb = self.times([(Phi, Ip), (Phi, Iq), (Th, None)]), self.times([(Phi, None), (Phi, Ip), (Th, Iq)])
            # (a) -i k_m P_gn <u_m(p) u_n(q) theta(-k)>;g      sources: u(p) needs f(k), u(q) needs f(k), theta needs f(q), f(p)
            a = lambda S: E("tm,tgn,tmng->t", -1j * K, pk, S).real * w * ta
            onk = a(-1j * (E("tamn,tmb,tng->tabg", M(P), pq, pk) * u[2][:, None, None, None] + E("tbmn,tma,tng->tabg", M(Q), pp, pk) * u[1][:, None, None, None])) * s[0]
            onq = a(-1j * E("tj,tja,tbg->tabg", -K, pp, pq)) * u[1] * s[2]
            onp = a(-1j * E("tj,tjb,tag->tabg", -K, pq, pp)) * u[2] * s[1]
            # (b) i k_j <u_g(k) u_j(-p) theta(-q)>;g          sources: u(k) and u(-p) need f(q), theta needs f(p), f(k)
            b = lambda S: E("tj,tgjg->t", 1j * K, S).real * w * tb
            onq = onq + b(-1j * (E("tamn,tmb,tng->tabg", M(K), pp, pq) * u[1][:, None, None, None] + E("tbmn,tma,tng->tabg", M(-P), pk, pq) * u[0][:, None, None, None])) * s[2]
            onp = onp + b(-1j * E("tj,tja,tbg->tabg", -Q, pk, pp)) * u[0] * s[1]
            onk = onk + b(-1j * E("tj,tjb,tag->tabg", -Q, pp, pk)) * u[1] * s[0]
            L += np.add.reduceat(onp[:, None] * Ip + onq[:, None] * Iq, self.first, 0) + np.diag(np.bincount(self.i, onk, n))
            ha, hb = self.times([(Phi, Ip), (Phi, Iq), (-ln, None)]), self.times([(Phi, None), (Phi, Ip), (-ln, Iq)])
            S1 = self.uuu(P, Q, -K, u[1], u[2], u[0]); S2 = self.uuu(K, -P, -Q, u[0], u[1], u[2])
            B += np.bincount(self.i, w * (ha * E("tm,tgn,tmng->t", -1j * K, pk, S1).real + hb * E("tj,tgjg->t", 1j * K, S2).real), n)
        A = L - np.diag(4 * visc * k * k * shape)
        phi = np.linalg.solve(A, 2 * U + B)
        self.L, self.shape, self.U = L, shape, U
        return -phi * shape

    @staticmethod
    def uuu(k1, k2, k3, a, b, c):
        n = np.sqrt((k1 * k1).sum(1)), np.sqrt((k2 * k2).sum(1)), np.sqrt((k3 * k3).sum(1))
        v = iter((a, b, c))
        return source_uuu(k1, k2, k3, lambda _: next(v))


def similar():
    """known: exchange on k^(-13/3) at the similar state, -2.766 (H0) and -1.651 (H4) supplies (turbmom_v2_heat_memory_scan.log)"""
    out = []
    for rule in ("H0", "H4"):
        b = Heat(1e-5, 90, 10, 10, 160, top=30.0, band=False)
        b.visc = 0.0; b.E = 1.722 * b.k ** (-5 / 3)
        b.flux(rule)
        x = b.L @ (b.k ** (-13 / 3) / b.shape) / (2 * b.U)                                # both go as k^(-11/3)
        out.append(x[len(b.k) // 2])
    return out


def run(a):
    R, grid = a
    k0 = 0.0081 * (174 / R) ** 1.5
    for _ in range(4):
        b = Heat(k0, *grid).solve()
        got = b.numbers()["R"]
        if abs(got / R - 1) < 0.02:
            break
        k0 *= (got / R) ** 1.5
    k, w = b.k, b.w
    En, out = w @ b.E, {}
    u, Lg = np.sqrt(2 * En / 3), 3 * np.pi / 4 / En * (w @ (b.E / k))
    for rule in ("H0", "H4"):
        EF = 8 * np.pi / 3 * k * k * b.flux(rule)
        c = EF * k ** (7 / 3)
        m = np.geomspace(0.005, 0.02, 40)
        out[rule] = (w @ EF) / (u * Lg), np.interp(np.log(m), np.log(k), c).mean(), np.interp(np.log([0.005, 0.01, 0.02, 0.05]), np.log(k), c)
    return R, grid, b.ok, got, Lg / u ** 3, out


if __name__ == "__main__":
    grids = (48, 8, 8, 120), (64, 10, 10, 160)
    with ProcessPoolExecutor(4) as ex:
        known = ex.submit(similar)
        res = list(ex.map(run, [(R, g) for R in (174, 586) for g in grids]))
        s = known.result()
    ok = abs(s[0] / -2.766 - 1) < 0.1 and abs(s[1] / -1.651 - 1) < 0.1
    print("(3a) exchange at the similar state %.3f %.3f, known -2.766 -1.651:" % tuple(s), "holds" if ok else "FAILS")
    for R, g, st, got, diss, out in res:
        for h, (tot, mid, c) in out.items():
            print("R_lambda %4.0f grid %d steady %s eps L/u'^3 %.3f  %s  q/(u' L) %.3f   compensated flux spectrum, mean over 0.005 to 0.02: %.3f; at k eta 0.005 0.01 0.02 0.05: %s" % (got, g[0], st, diss, h, tot, mid, " ".join("%.2f" % x for x in c)))
    d = max(abs(res[i][5][h][j] / res[i + 1][5][h][j] - 1) for i in (0, 2) for h in ("H0", "H4") for j in ((0,) if i == 0 else (0, 1)))
    print("(3b) two grids: worst %.1f%%:" % (100 * d), "holds" if d < 0.02 else "FAILS")
    for h in ("H0", "H4"):
        a, b = res[1][5][h][0], res[3][5][h][1]
        print("%s  (1) total flux %.3f in 0.60 to 0.80: %s   (2) plateau %.2f in 1.2 to 1.9: %s" % (h, a, "holds" if 0.6 <= a <= 0.8 else "FAILS", b, "holds" if 1.2 <= b <= 1.9 else "FAILS"))
