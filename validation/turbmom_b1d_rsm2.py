"""Independent second solver for the reference EB-RSM (Manceau 2015, Appendix C, g2 = 0) in 1-D.

Self-contained (numpy, scipy, sympy). Discretisation: continuous Galerkin finite elements of
degree 4 (Gauss-Lobatto nodes, 6-point Gauss quadrature) on element edges clustered at the walls
by a tanh map; all unknowns solved together by Newton iteration with a fixed pseudo-time ramp.
The Jacobian is taken by complex-step differentiation of the pointwise terms.

Run:  OMP_NUM_THREADS=1 python validation/turbmom_b1d_rsm2.py
"""
import sys

import numpy as np
import scipy.sparse as sp
import sympy as sy
from scipy.sparse.linalg import splu

# Appendix C (i)
G1, G1S, G3, G3S, G4, G5 = 3.4, 1.8, 0.8, 1.3, 1.25, 0.4
CMU, SIGK, CT, CL, CETA = 0.21, 1.0, 6.0, 0.133, 80.0
CE1, CE2, A1, SIGE = 1.44, 1.83, 0.065, 1.15

# e_{i3m}: the Coriolis matrix about axis 3, also the turning matrix of (e_r, e_theta)
LAM = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
PAIRS = {"rr": (0, 0), "tt": (1, 1), "zz": (2, 2), "rt": (0, 1), "rz": (0, 2), "tz": (1, 2),
         "xx": (0, 0), "yy": (1, 1), "ww": (2, 2), "xy": (0, 1)}


# ---------------------------------------------------------------- derivation check
def derivation_check():
    """Cylindrical forms used by the solver, against Cartesian operators (no curvature terms)."""
    x, y, z = sy.symbols("x y z", real=True)
    r = sy.symbols("r", positive=True)
    nu, Om = sy.symbols("nu Om")
    X = (x, y, z)
    rad = sy.sqrt(x**2 + y**2)
    er = sy.Matrix([x / rad, y / rad, 0])
    et = sy.Matrix([-y / rad, x / rad, 0])
    ez = sy.Matrix([0, 0, 1])
    E = [er, et, ez]
    names = [["rr", "rt", "rz"], ["rt", "tt", "tz"], ["rz", "tz", "zz"]]
    fr = {n: sy.Function("R" + n) for n in ("rr", "tt", "zz", "rt", "rz", "tz")}
    U, V, q, c = (sy.Function(n) for n in ("U", "V", "q", "c"))

    def cart_tensor(arg):
        out = sy.zeros(3, 3)
        for a in range(3):
            for b in range(3):
                out += fr[names[a][b]](arg) * E[a] * E[b].T
        return out

    R = cart_tensor(rad)
    u = V(rad) * et + U(rad) * ez

    def at(expr):
        return expr.subs(y, 0).doit().subs(x, r).doit()

    Rc = sy.Matrix(3, 3, lambda a, b: fr[names[a][b]](r))
    lam = sy.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])

    def L(M):
        return lam * M + M * lam.T

    def zero(M):
        M = sy.Matrix(M)
        return all(sy.simplify(e.doit()) == 0 for e in M)

    # velocity gradient, convection
    Gx = sy.Matrix(3, 3, lambda i, j: sy.diff(u[i], X[j]))
    Gc = sy.Matrix([[0, -V(r) / r, 0], [V(r).diff(r), 0, 0], [U(r).diff(r), 0, 0]])
    assert zero(at(Gx) - Gc)
    conv = sy.Matrix(3, 3, lambda i, j: sum(u[l] * sy.diff(R[i, j], X[l]) for l in range(3)))
    assert zero(at(conv) - (V(r) / r) * L(Rc))
    # diffusion of the stresses: d_l (D_lm d_m R_ij), D = nu I + c R
    D = nu * sy.eye(3) + c(rad) * R
    flux = [[[sum(D[l, m] * sy.diff(R[i, j], X[m]) for m in range(3)) for l in range(3)]
             for j in range(3)] for i in range(3)]
    diff = sy.Matrix(3, 3, lambda i, j: sum(sy.diff(flux[i][j][l], X[l]) for l in range(3)))
    Dc = nu * sy.eye(3) + c(r) * Rc
    Gr = Dc[0, 0] * Rc.diff(r) + Dc[0, 1] * L(Rc) / r
    Gt = Dc[0, 1] * Rc.diff(r) + Dc[1, 1] * L(Rc) / r
    mine = (r * Gr).diff(r) / r + L(Gt) / r
    assert zero(at(diff) - mine)
    # scalar diffusion (eps, and alpha with D = I)
    sflux = [sum(D[l, m] * sy.diff(q(rad), X[m]) for m in range(3)) for l in range(3)]
    sdiff = sum(sy.diff(sflux[l], X[l]) for l in range(3))
    assert sy.simplify(at(sdiff) - ((r * Dc[0, 0] * q(r).diff(r)).diff(r) / r).doit()) == 0
    # mean momentum, theta and z: viscous minus stress divergence
    visc = sy.Matrix([nu * sum(sy.diff(u[i], X[j], 2) for j in range(3))
                      - sum(sy.diff(R[i, j], X[j]) for j in range(3)) for i in range(3)])
    vc = at(visc)
    th = (r**2 * (nu * (V(r).diff(r) - V(r) / r) - fr["rt"](r))).diff(r) / r**2
    ax = (r * (nu * U(r).diff(r) - fr["rz"](r))).diff(r) / r
    assert sy.simplify((vc[1] - th).doit()) == 0 and sy.simplify((vc[2] - ax).doit()) == 0
    # Coriolis term of the fluctuating momentum, -2 Om x u', in the stress equation
    A = sy.Matrix(3, 3, lambda i, m: -2 * Om * sy.LeviCivita(i + 1, 3, m + 1))
    S = sy.Matrix(3, 3, lambda i, j: sy.Symbol("s%d%d" % (min(i, j), max(i, j))))
    F = sy.Matrix(3, 3, lambda i, j: -2 * Om * sum(sy.LeviCivita(i + 1, 3, m + 1) * S[j, m]
                                                    + sy.LeviCivita(j + 1, 3, m + 1) * S[i, m]
                                                    for m in range(3)))
    assert zero(A * S + S * A.T - F)
    assert zero(sy.Matrix(3, 3, lambda i, m: sy.LeviCivita(i + 1, 3, m + 1)) - lam)


# ---------------------------------------------------------------- finite elements
P = 4
NQ = 6


def lobatto_nodes(p):
    inner = np.polynomial.legendre.Legendre.basis(p).deriv().roots()
    return np.concatenate(([-1.0], np.sort(inner.real), [1.0]))


def lagrange(nodes, x):
    n = len(nodes)
    val = np.ones((len(x), n))
    der = np.zeros((len(x), n))
    for j in range(n):
        for m in range(n):
            if m == j:
                continue
            val[:, j] *= (x - nodes[m]) / (nodes[j] - nodes[m])
            term = np.ones(len(x)) / (nodes[j] - nodes[m])
            for k in range(n):
                if k not in (j, m):
                    term *= (x - nodes[k]) / (nodes[j] - nodes[k])
            der[:, j] += term
    return val, der


class Mesh:
    def __init__(self, edges):
        ref = lobatto_nodes(P)
        xq, wq = np.polynomial.legendre.leggauss(NQ)
        self.N, self.dN = lagrange(ref, xq)
        self.ne = len(edges) - 1
        h = np.diff(edges)
        self.x = np.zeros(self.ne * P + 1)
        for e in range(self.ne):
            self.x[e * P:(e + 1) * P + 1] = edges[e] + 0.5 * h[e] * (ref + 1.0)
        self.conn = np.array([np.arange(e * P, (e + 1) * P + 1) for e in range(self.ne)])
        self.xq = edges[:-1, None] + 0.5 * h[:, None] * (xq + 1.0)
        self.wq = 0.5 * h[:, None] * wq
        self.dNx = self.dN[None, :, :] * (2.0 / h)[:, None, None]
        self.nn = len(self.x)


def stretched(n, gamma=3.0):
    """Wall distance / half width, clustered at the wall (0) end."""
    s = np.linspace(0.0, 1.0, n + 1)
    d = 1.0 - np.tanh(gamma * (1.0 - s)) / np.tanh(gamma)
    d[0], d[-1] = 0.0, 1.0
    return d


def channel_edges(a, b, n):
    d = stretched(n) * 0.5 * (b - a)
    return np.concatenate((a + d, (b - d)[::-1][1:]))


def pipe_edges(n):
    return (1.0 - stretched(n))[::-1]


# ---------------------------------------------------------------- pointwise model
def cmax(a, b):
    return np.where(a.real >= b.real, a, b)


class Case:
    """kind: 'plane' (x stream, y normal, z span), 'pipe' or 'curved' (r, theta, z)."""

    def __init__(self, kind, edges, nu, Om=0.0, drive=None, Ub=None, wallV=0.0, laminar=False):
        self.kind, self.nu, self.Om, self.Ub, self.drive0 = kind, nu, Om, Ub, drive
        self.wallV, self.laminar = wallV, laminar
        self.mesh = Mesh(edges)
        self.cyl = kind != "plane"
        self.nidx = 0 if self.cyl else 1
        stresses = {"plane": ["xx", "yy", "ww", "xy"], "pipe": ["rr", "tt", "zz", "rt", "rz", "tz"],
                    "curved": ["rr", "tt", "zz", "rt"]}[kind]
        vel = {"plane": ["U"], "pipe": ["U", "V"], "curved": ["V"]}[kind]
        self.stresses = [] if laminar else stresses
        self.fields = vel + ([] if laminar else stresses + ["eps", "al"])
        self.idx = {f: i for i, f in enumerate(self.fields)}
        self.nf = len(self.fields)

    # returns (S, F): the weak residual is  int ( w S + w' F )
    def point(self, q, dq, r, g):
        i = self.idx
        nu, Om = self.nu, self.Om
        zero = 0.0 * q[0]
        m = r if self.cyl else np.ones_like(r)
        S = [None] * self.nf
        F = [None] * self.nf
        R = np.zeros((3, 3) + q[0].shape, dtype=q.dtype)
        dR = np.zeros_like(R)
        for name in self.stresses:
            a, b = PAIRS[name]
            R[a, b] = R[b, a] = q[i[name]]
            dR[a, b] = dR[b, a] = dq[i[name]]
        grad = np.zeros_like(R)
        if self.kind == "plane":
            U, dU = i["U"], dq[i["U"]]
            grad[0, 1] = dU
            F[U] = nu * dU - R[0, 1]
            S[U] = -g + zero
        else:
            if "U" in i:
                U, dU = i["U"], dq[i["U"]]
                grad[2, 0] = dU
                F[U] = r * (nu * dU - R[0, 2])
                S[U] = -r * g + zero
            V, v, dv = i["V"], q[i["V"]], dq[i["V"]]
            grad[1, 0] = dv
            grad[0, 1] = -v / r
            F[V] = r**2 * (nu * (dv - v / r) - R[0, 1])
            S[V] = -(r * g if self.kind == "curved" else 0.0 * r) + zero
        if self.laminar:
            return S, F

        def mm(a, b):
            return np.einsum("ik...,kj...->ij...", a, b)

        def T_(a):
            return np.swapaxes(a, 0, 1)

        def tr(a):
            return a[0, 0] + a[1, 1] + a[2, 2]

        ident = np.zeros_like(R)
        for a in range(3):
            ident[a, a] = 1.0
        lam = LAM.reshape((3, 3) + (1,) * q[0].ndim)
        k = cmax(0.5 * tr(R), 1e-14 + zero)
        eps = cmax(q[i["eps"]], 1e-10 + zero)
        al, dal = q[i["al"]], dq[i["al"]]
        a3 = al**3
        Pij = -(mm(R, T_(grad)) + mm(grad, R))
        Pk = 0.5 * tr(Pij)
        ER = mm(lam + 0 * R, R)
        cor = -2.0 * Om * (ER + T_(ER))
        b = R / (2.0 * k) - ident / 3.0
        St = 0.5 * (grad + T_(grad))
        W = 0.5 * (grad - T_(grad)) + Om * (lam + 0 * R)
        bS = mm(b, St)
        inv = np.sqrt(tr(mm(b, b)) + 1e-30)
        bWt = mm(b, T_(W))
        phih = (-(G1 * eps + G1S * Pk) * b + (G3 - G3S * inv) * k * St
                + G4 * k * (bS + T_(bS) - (2.0 / 3.0) * tr(bS) * ident)
                + G5 * k * (bWt + T_(bWt)))
        N = np.zeros_like(R)
        N[self.nidx, self.nidx] = 1.0
        RN = mm(R, N)
        Rnn = R[self.nidx, self.nidx]
        phiw = -5.0 * eps / k * (RN + T_(RN) - 0.5 * Rnn * (N + ident))
        epsij = (1.0 - a3) * R / k * eps + a3 * (2.0 / 3.0) * eps * ident
        T = cmax(k / eps, CT * np.sqrt(nu / eps))
        Lt = CL * cmax(k * np.sqrt(k) / eps, CETA * nu**0.75 / eps**0.25)
        src = Pij + cor + (1.0 - a3) * phiw + a3 * phih - epsij
        ct = CMU / SIGK * T
        Drr = nu + ct * R[self.nidx, self.nidx]
        if self.cyl:
            def Lop(X):
                Y = mm(lam + 0 * X, X)
                return Y + T_(Y)
            LR = Lop(R)
            src = src - q[i["V"]] / r * LR
            Drt = ct * R[0, 1]
            Dtt = nu + ct * R[1, 1]
            Gr = Drr * dR + Drt * LR / r
            Gt = Drt * dR + Dtt * LR / r
            turn = Lop(Gt) / r
        else:
            Gr = Drr * dR
            turn = 0.0 * R
        for name in self.stresses:
            a, c = PAIRS[name]
            F[i[name]] = m * Gr[a, c]
            S[i[name]] = -m * (src[a, c] + turn[a, c])
        e = i["eps"]
        ce1 = CE1 * (1.0 + A1 * (1.0 - a3) * Pk / eps)
        F[e] = m * (nu + CMU / SIGE * T * Rnn) * dq[e]
        S[e] = -m * (ce1 * Pk - CE2 * eps) / T
        j = i["al"]
        F[j] = m * dal
        S[j] = m * (al - 1.0) / Lt**2
        return S, F


# ---------------------------------------------------------------- assembly and Newton
class System:
    def __init__(self, case):
        self.c = case
        msh = case.mesh
        nf, nn = case.nf, msh.nn
        self.n = nf * nn
        self.free_drive = case.Ub is not None
        loc = P + 1
        dof = msh.conn[:, :, None] * nf + np.arange(nf)[None, None, :]   # ne, loc, nf
        self.dof = dof
        self.rows = np.broadcast_to(dof[:, :, :, None, None], (msh.ne, loc, nf, loc, nf)).ravel()
        self.cols = np.broadcast_to(dof[:, None, None, :, :], (msh.ne, loc, nf, loc, nf)).ravel()
        m = msh.xq if case.cyl else np.ones_like(msh.xq)
        self.mq = m
        self.massloc = np.einsum("eq,qa,qb->eab", msh.wq * m, msh.N, msh.N)
        M = np.zeros((msh.ne, loc, nf, loc, nf))
        for f in range(nf):
            if case.fields[f] != "al":
                M[:, :, f, :, f] = self.massloc
        self.M = sp.csr_matrix((M.ravel(), (self.rows, self.cols)), shape=(self.n, self.n))
        # flow-rate constraint
        self.cvec = np.zeros(self.n)
        if self.free_drive:
            f = case.idx["V" if case.kind == "curved" else "U"]
            w = np.zeros(nn)
            np.add.at(w, msh.conn, np.einsum("eq,qa->ea", msh.wq * m, msh.N))
            self.cvec[f::nf] = w / np.sum(msh.wq * m)

    def interp(self, Q):
        msh = self.c.mesh
        loc = Q[msh.conn]                                   # ne, loc, nf
        q = np.einsum("qa,eaf->feq", msh.N, loc)
        dq = np.einsum("eqa,eaf->feq", msh.dNx, loc)
        return q, dq

    def assemble(self, Q, g, jac=True):
        c, msh = self.c, self.c.mesh
        nf = c.nf
        q, dq = self.interp(Q)
        S, F = c.point(q, dq, msh.xq, g)
        S, F = np.array(S), np.array(F)
        Re = (np.einsum("eq,feq,qa->eaf", msh.wq, S, msh.N)
              + np.einsum("eq,feq,eqa->eaf", msh.wq, F, msh.dNx))
        res = np.zeros(self.n)
        np.add.at(res, self.dof, Re)
        if not jac:
            return res
        h = 1e-30
        Je = np.zeros((msh.ne, P + 1, nf, P + 1, nf))
        for var in range(2 * nf):
            qc, dqc = q.astype(complex), dq.astype(complex)
            fld = var % nf
            (qc if var < nf else dqc)[fld] += 1j * h
            Sc, Fc = c.point(qc, dqc, msh.xq, g)
            dS = np.array(Sc).imag / h
            dF = np.array(Fc).imag / h
            trial = np.broadcast_to(msh.N, (msh.ne, NQ, P + 1)) if var < nf else msh.dNx
            Je[:, :, :, :, fld] += np.einsum("eq,feq,qa,eqb->eafb", msh.wq, dS, msh.N, trial, optimize=True)
            Je[:, :, :, :, fld] += np.einsum("eq,feq,eqa,eqb->eafb", msh.wq, dF, msh.dNx, trial, optimize=True)
        J = sp.csr_matrix((Je.ravel(), (self.rows, self.cols)), shape=(self.n, self.n))
        dg = None
        if self.free_drive:
            gS, _ = c.point(q.astype(complex), dq.astype(complex), msh.xq, g + 1j * h)
            gS = np.array(gS).imag / h
            dg = np.zeros(self.n)
            np.add.at(dg, self.dof, np.einsum("eq,feq,qa->eaf", msh.wq, gS, msh.N))
        return res, J, dg

    def constraints(self, Q):
        """Essential conditions as linear rows: dict row -> (cols, coefs, value); and row merges."""
        c, msh = self.c, self.c.mesh
        nf, nn, i = c.nf, msh.nn, c.idx
        rows, merges = {}, []
        axis = c.kind == "pipe"
        walls = [(nn - 1, -1)] if axis else [(0, 1), (nn - 1, -1)]
        for node, step in walls:
            base = node * nf
            for name in c.fields:
                if name == "eps":
                    # eps = 2 nu lim k / y^2: linear extrapolation of k/y^2 from two interior nodes
                    j1, j2 = node + step, node + 2 * step
                    y1 = abs(msh.x[j1] - msh.x[node])
                    y2 = abs(msh.x[j2] - msh.x[node])
                    cols, coefs = [base + i["eps"]], [1.0]
                    for j, w, y in ((j1, y2 / (y2 - y1), y1), (j2, -y1 / (y2 - y1), y2)):
                        for s in c.stresses:
                            if PAIRS[s][0] == PAIRS[s][1]:
                                cols.append(j * nf + i[s])
                                coefs.append(-2.0 * c.nu * 0.5 * w / y**2)
                    rows[base + i["eps"]] = (cols, coefs, 0.0)
                else:
                    val = c.wallV if (name == "V" and c.kind == "pipe") else 0.0
                    rows[base + i[name]] = ([base + i[name]], [1.0], val)
        if axis:
            for name in ("V", "rt", "rz", "tz"):
                if name in i:
                    rows[i[name]] = ([i[name]], [1.0], 0.0)
            if not c.laminar:
                merges.append((i["rr"], i["tt"]))       # test function for rr = tt on the axis
                rows[i["tt"]] = ([i["tt"], i["rr"]], [1.0, -1.0], 0.0)
        return rows, merges

    def solve(self, Q, g, dt0, maxit=500):
        c = self.c
        dt = dt0
        rel = np.inf
        nf = c.nf
        floor_fields = [c.idx[s] for s in c.stresses if PAIRS[s][0] == PAIRS[s][1]]
        for it in range(maxit):
            res, J, dg = self.assemble(Q, g)
            x = Q.ravel()
            A = (J + self.M / dt).tocsr()
            rows, merges = self.constraints(Q)
            T = sp.identity(self.n, format="lil")
            for a, b in merges:
                T[a, b] = 1.0
            T = T.tocsr()
            A = T @ A
            res = T @ res
            if dg is not None:
                dg = T @ dg
            keep = np.ones(self.n)
            rr, cc, vv = [], [], []
            for row, (cols, coefs, val) in rows.items():
                keep[row] = 0.0
                rr += [row] * len(cols)
                cc += cols
                vv += coefs
                res[row] = np.dot(coefs, x[cols]) - val
                if dg is not None:
                    dg[row] = 0.0
            A = sp.diags(keep) @ A + sp.csr_matrix((vv, (rr, cc)), shape=A.shape)
            rhs = -res
            if self.free_drive:
                A = sp.bmat([[A, sp.csr_matrix(dg[:, None])], [sp.csr_matrix(self.cvec[None, :]), None]])
                rhs = np.append(rhs, -(self.cvec @ x - c.Ub))
            # row equilibration
            A = A.tocsr()
            sc = 1.0 / np.maximum(abs(A).max(axis=1).toarray().ravel(), 1e-300)
            lu = splu((sp.diags(sc) @ A).tocsc())
            d = lu.solve(sc * rhs)
            dQ = d[:self.n].reshape(Q.shape)
            dgv = d[self.n] if self.free_drive else 0.0
            # limit the step early in the march
            rel = 0.0
            for f in range(nf):
                scale = max(np.max(np.abs(Q[:, f])), 1e-12)
                rel = max(rel, np.max(np.abs(dQ[:, f])) / scale)
            if self.free_drive:
                rel = max(rel, abs(dgv) / max(abs(g), 1e-6))
            om = 1.0 if (c.laminar or rel < 0.5) else 0.5 / rel
            Q = Q + om * dQ
            g = g + om * dgv
            for f in floor_fields:
                Q[:, f] = np.where(Q[:, f] < 0.0, 0.0, Q[:, f])
            if not c.laminar:
                Q[:, c.idx["eps"]] = np.maximum(Q[:, c.idx["eps"]], 1e-10)
            if not np.all(np.isfinite(Q)):
                return Q, g, np.inf, False
            if rel < 1e-9 and (dt > 1e7 or c.laminar):
                return Q, g, rel, True
            dt = min(dt * 1.1, 1e12)
        return Q, g, rel, False

    def wall_stress(self, Q, g):
        """Variationally consistent wall fluxes of the driven momentum equation, and pointwise ones."""
        c, msh = self.c, self.c.mesh
        res = self.assemble(Q, g, jac=False)
        name = "V" if c.kind == "curved" else "U"
        f = c.idx[name]
        ref = lobatto_nodes(P)
        out = {}
        walls = [("upper", msh.nn - 1, msh.ne - 1, P)]
        if c.kind != "pipe":
            walls.insert(0, ("lower", 0, 0, 0))
        for label, node, e, a in walls:
            m = 1.0 if c.kind == "plane" else (msh.x[node] if c.kind == "pipe" else msh.x[node]**2)
            cons = abs(res[node * c.nf + f]) / m
            h = msh.x[msh.conn[e, -1]] - msh.x[msh.conn[e, 0]]
            _, d = lagrange(ref, np.array([ref[a]]))
            point = abs(c.nu * np.dot(d[0], Q[msh.conn[e], f]) * 2.0 / h)
            out[label] = (cons, point)
        return out


# ---------------------------------------------------------------- initial fields
def initial(case, utau):
    msh = case.mesh
    x = msh.x
    Q = np.zeros((msh.nn, case.nf))
    a, b = x[0], x[-1]
    if case.kind == "pipe":
        d, half = b - x, b - a
        sgn = -np.ones_like(x) * np.minimum(x / (0.2 * half), 1.0)
    else:
        d, half = np.minimum(x - a, b - x), 0.5 * (b - a)
        sgn = np.clip((0.5 * (a + b) - x) / half * 4.0, -1.0, 1.0)
    yp = d * utau / case.nu
    up = (np.log1p(0.41 * yp) / 0.41
          + 7.8 * (1.0 - np.exp(-yp / 11.0) - yp / 11.0 * np.exp(-yp / 3.0)))
    name = "V" if case.kind == "curved" else "U"
    vel = utau * up
    if case.Ub is not None:
        m = x[msh.conn] if case.cyl else np.ones_like(x[msh.conn])
        mq = msh.xq if case.cyl else np.ones_like(msh.xq)
        ubar = np.sum(msh.wq * mq * np.einsum("qa,ea->eq", msh.N, vel[msh.conn])) / np.sum(msh.wq * mq)
        vel = vel * case.Ub / ubar
    Q[:, case.idx[name]] = vel
    if case.kind == "pipe":
        Q[:, case.idx["V"]] = case.wallV * x / b
    k = utau**2 * 0.1 * yp**2 / (1.0 + 0.1 * yp**2 / (1.0 + 3.5 * np.exp(-d / half * 3.0)))
    frac = ({"xx": 1.1, "yy": 0.4, "ww": 0.5, "xy": 0.3} if case.kind == "plane" else
            {"rr": 0.4, "tt": 1.1, "zz": 0.5, "rt": 0.3} if case.kind == "curved" else
            {"rr": 0.4, "tt": 0.5, "zz": 1.1, "rt": 0.0, "rz": 0.3, "tz": 0.0})
    for s in case.stresses:
        if PAIRS[s][0] == PAIRS[s][1]:
            Q[:, case.idx[s]] = frac[s] * k
        elif s in ("xy", "rz", "rt"):
            # uv has the sign opposite to the wall-normal gradient of the driven velocity
            Q[:, case.idx[s]] = -sgn * frac[s] * k * np.minimum(d / half * 5.0, 1.0)
    Q[:, case.idx["eps"]] = utau**4 / case.nu * np.minimum(0.2, 1.0 / (0.41 * yp + 1.0))
    Q[0, case.idx["eps"]] = max(Q[0, case.idx["eps"]], 1e-8)
    Q[:, case.idx["al"]] = 1.0 - np.exp(-yp / 30.0)
    if case.kind != "pipe":
        Q[0, case.idx["al"]] = 0.0
    Q[-1, case.idx["al"]] = 0.0
    return Q


def run(case, utau, dt0):
    sysm = System(case)
    g = case.drive0 if case.Ub is None else (utau**2 if case.kind != "curved" else utau**2 * 2.0 * 20.0)
    Q, g, rel, ok = sysm.solve(initial(case, utau), g, dt0)
    return sysm, Q, g, ok, rel


def run_path(cases, utau, dt0):
    """Steady solution followed along a fixed list of cases (secant predictor, then Newton)."""
    sysm, Q, g, ok, rel = run(cases[0][1], utau, dt0)
    hist = [(cases[0][0], Q, g)]
    for value, case in cases[1:]:
        if not ok:
            break
        sysm = System(case)
        v1, Q1, g1 = hist[-1]
        Qp, gp = Q1.copy(), g1
        if len(hist) > 1:
            v0, Q0, g0 = hist[-2]
            w = (value - v1) / (v1 - v0)
            Qp, gp = Q1 + w * (Q1 - Q0), g1 + w * (g1 - g0)
        Q, g, rel, ok = sysm.solve(Qp, gp, 1e7, maxit=40)
        hist.append((value, Q, g))
    return sysm, Q, g, ok, rel


# ---------------------------------------------------------------- verification
def laminar_checks():
    print("Laminar exact solutions (turbulence off, same assembly)")
    nu = 0.01

    def go(case, exact_vel, name, exact_tau):
        sysm = System(case)
        Q = np.zeros((case.mesh.nn, case.nf))
        if "V" in case.idx and case.kind == "pipe":
            Q[:, case.idx["V"]] = 0.3 * case.mesh.x**2
        g = 1.0 if case.Ub is None else 0.1
        Q, g, rel, ok = sysm.solve(Q, g, 1e14, maxit=8)
        x = case.mesh.x
        f = case.idx["V" if case.kind == "curved" else "U"]
        err = np.max(np.abs(Q[:, f] - exact_vel(x)))
        if case.kind == "pipe":
            err = max(err, np.max(np.abs(Q[:, case.idx["V"]] - case.wallV * x)))
        tau = sysm.wall_stress(Q, g)
        terr = max(abs(v[0] / e - 1.0) for v, e in zip(tau.values(), exact_tau))
        print("  %-34s converged=%s  max profile error %s  wall stress error %s"
              % (name, ok, below(err), below(terr)))
        assert ok and err < 1e-7 and terr < 1e-7

    go(Case("plane", channel_edges(-1.0, 1.0, 16), nu, Ub=1.0, laminar=True),
       lambda y: 1.5 * (1.0 - y**2), "plane channel, fixed flow rate", [3 * nu, 3 * nu])
    go(Case("pipe", pipe_edges(16), nu, Ub=1.0, wallV=0.7, laminar=True),
       lambda r: 2.0 * (1.0 - r**2), "rotating pipe (axial + solid body)", [4 * nu])
    ri, ro = 1.5, 2.5
    # V = A r + B / r - K r ln r / (2 nu)
    Mx = np.array([[ri, 1 / ri], [ro, 1 / ro]])
    AB = np.linalg.solve(Mx, np.array([ri * np.log(ri), ro * np.log(ro)]) / (2 * nu))

    def shape(r):
        return AB[0] * r + AB[1] / r - r * np.log(r) / (2 * nu)

    def dshape(r):
        return AB[0] - AB[1] / r**2 - (np.log(r) + 1.0) / (2 * nu)

    xq, wq = np.polynomial.legendre.leggauss(60)
    rq = 0.5 * (ri + ro) + 0.5 * (ro - ri) * xq
    K = 1.0 / (np.sum(wq * rq * shape(rq)) / np.sum(wq * rq))
    go(Case("curved", channel_edges(ri, ro, 16), nu, Ub=1.0, laminar=True),
       lambda r: K * shape(r), "curved channel, fixed flow rate",
       [nu * abs(K * dshape(ri)), nu * abs(K * dshape(ro))])


def below(v):
    """Order-of-magnitude bound, so that round-off does not change the log."""
    if v <= 1e-12:
        return "< 1e-12"
    return "< 1e%d" % int(np.ceil(np.log10(v)))


# ---------------------------------------------------------------- the points
def solve_point(kind, n, **p):
    if kind == "A":
        case = Case("plane", channel_edges(-1.0, 1.0, n), 1.0 / 392.2, drive=1.0)
        sysm, Q, g, ok, rel = run(case, 1.0, 0.01)
        x, msh = case.mesh.x, case.mesh
        Ub = np.sum(msh.wq * np.einsum("qa,ea->eq", msh.N, Q[msh.conn, case.idx["U"]])) / 2.0
        tau = sysm.wall_stress(Q, g)
        vals = {"C_f": 2.0 / Ub**2}
        check = max(abs(v[0] - 1.0) for v in tau.values())
        pw = max(abs(v[1] / v[0] - 1.0) for v in tau.values())
    elif kind == "B":
        # Ro = 2 Om h / U_b
        path = p.get("path", [p["Ro"]])
        cases = [(ro, Case("plane", channel_edges(-1.0, 1.0, n), 1.0 / 20000.0, Om=0.5 * ro, Ub=1.0))
                 for ro in path]
        sysm, Q, g, ok, rel = run_path(cases, 0.05, 0.2)
        tau = sysm.wall_stress(Q, g)
        # Om > 0: the y = -h wall is anticyclonic (unstable)
        vals = {"unstable": tau["lower"][0], "stable": tau["upper"][0]}
        check = abs((tau["lower"][0] + tau["upper"][0]) / (2.0 * g) - 1.0)
        pw = max(abs(v[1] / v[0] - 1.0) for v in tau.values())
    elif kind == "C":
        frame = p.get("frame", "inertial")
        N = p["N"]
        case = Case("pipe", pipe_edges(n), 2.0 / p["Re"], Om=0.0 if frame == "inertial" else N, Ub=1.0,
                    wallV=N if frame == "inertial" else 0.0)
        sysm, Q, g, ok, rel = run(case, 0.05, 0.2)
        tau = sysm.wall_stress(Q, g)
        vals = {"lambda": 8.0 * tau["upper"][0]}
        check = abs(tau["upper"][0] / (0.5 * g) - 1.0)
        pw = abs(tau["upper"][1] / tau["upper"][0] - 1.0)
    else:
        case = Case("curved", channel_edges(19.5, 20.5, n), 1.0 / 40000.0, Ub=1.0)
        sysm, Q, g, ok, rel = run(case, 0.05, 0.2)
        tau = sysm.wall_stress(Q, g)
        vals = {"Cf_inner": 2.0 * tau["lower"][0], "Cf_outer": 2.0 * tau["upper"][0]}
        # global angular momentum balance: ro^2 tau_o + ri^2 tau_i = K int r dr
        check = abs((20.5**2 * tau["upper"][0] + 19.5**2 * tau["lower"][0]) / (g * 20.0) - 1.0)
        pw = max(abs(v[1] / v[0] - 1.0) for v in tau.values())
    return vals, ok, check, pw, rel


def main():
    print("EB-RSM (Manceau 2015 Appendix C, g2 = 0), second solver: degree-%d finite elements, Newton" % P)
    derivation_check()
    print("Derivation check (cylindrical forms against Cartesian operators, sympy): all differences zero")
    laminar_checks()
    res = (32, 48)
    print("Resolutions: %d and %d elements per wall-to-centre (channels) or axis-to-wall (pipe), "
          "%d nodes per element" % (res[0], res[1], P + 1))
    print("Converged: largest relative Newton update < 1e-9 with a pseudo-time step above 1e7 (h/U units)")
    print("'momentum balance': global force balance of the wall stresses; 'pointwise wall stress': relative")
    print("difference of nu dU/dn at the wall node from the variationally consistent flux that is reported")
    points = [("A  plane channel Re_tau=392.2", "A", {}),
              ("B  rotating channel Ro=0.15 (reached from Ro = 0.12, 0.13, 0.14, 0.145)", "B",
               {"Ro": 0.15, "path": [0.12, 0.13, 0.14, 0.145, 0.15]}),
              ("B  rotating channel Ro=0.45", "B", {"Ro": 0.45}),
              ("C  rotating pipe N=0.5", "C", {"N": 0.5, "Re": 44000.78}),
              ("C  rotating pipe N=1", "C", {"N": 1.0, "Re": 44000.82}),
              ("D  curved channel r_c/H=20", "D", {})]
    allok = True
    for title, kind, p in points:
        print(title)
        out = []
        for n in res:
            vals, ok, check, pw, rel = solve_point(kind, n, **p)
            out.append((vals, ok))
            if ok:
                print("  n=%-3d converged, update %s  %s | momentum balance %s | pointwise wall stress %s"
                      % (n, below(rel), "  ".join("%s=%.5g" % kv for kv in vals.items()),
                         below(check), below(pw)))
            else:
                print("  n=%-3d NOT CONVERGED, no value reported" % n)
            sys.stdout.flush()
        ok = out[0][1] and out[1][1]
        if not ok:
            allok = False
            continue
        diff = max(abs(out[0][0][k] / out[1][0][k] - 1.0) for k in out[0][0])
        good = diff < 3e-3
        allok &= good
        print("  largest friction difference between resolutions %s: %s"
              % (below(diff), "OK (< 0.3%)" if good else "NOT GRID-INDEPENDENT"))
    print("Frame check: N=1 pipe solved in the wall frame (Coriolis) against the inertial frame, n=32")
    a = solve_point("C", 32, N=1.0, Re=44000.82)
    b = solve_point("C", 32, N=1.0, Re=44000.82, frame="rotating")
    d = abs(a[0]["lambda"] / b[0]["lambda"] - 1.0)
    print("  converged=%s/%s  lambda %.5g / %.5g  relative difference %s"
          % (a[1], b[1], a[0]["lambda"], b[0]["lambda"], below(d)))
    print("All points converged and grid-independent" if allok else "SOME POINTS NOT CONVERGED (see above)")


if __name__ == "__main__":
    main()
