"""Free-shear similarity flows of the 1-D benchmark (jets, small-deficit wakes, mixing layers).

Equations: reports/turbmom_ops/b1d/rows_f7_f5t.md section 2; ambient sequence, domain, starts and laminar test: SPEC.md
section 4 ("Free shear").  No molecular viscosity.  Reads no reference value.

Discretisation: uniform grid in eta, central diffusion, second-order upwind advection (the entrainment flow carries
information towards the layer and the diffusivity is tiny at the edges), Newton with pseudo-time damping.
Unknowns: f, F (F' = eta^m f; jets and mixing layers), k and w, or n for S-A; the wake eigenvalue S.
Momentum of jets and wakes (Layer.balance): control-volume balances of (eta^m g f')' + (A f)' = 0 with the axis cell
included, f(0) = 1, no condition at eta_e.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

from .b1d import BSTAR, CB1, CB2, SIG, SW2, BE2, AL2

CLIM = 7.0 / 8.0                     # k-omega 2006 stress-limiter constant (the off-row check changes it)
FINE_N = 3200                        # SPEC section 4: after an accepted pair every solve goes on to at least this
MOVED = "finer grid moved more than the limit"
FAILED = "finer grid failed"

FLOWS = {"plane_jet": ("jet", 0, None), "round_jet": ("jet", 1, None), "plane_wake": ("wake", 0, None),
         "round_wake": ("wake", 1, None), "mixing_r0": ("mixing", 0, 0.0), "mixing_r06": ("mixing", 0, 0.6),
         "mixing_r09": ("mixing", 0, 0.9), "mixing_r03": ("mixing", 0, 0.3)}       # r = 0.3: verification only


@dataclass
class Edge:
    omega: float
    k: float
    nt: float


def singular(exc):
    """SPEC section 4: only a named numerical failure may become a status.  splu reports a singular matrix as a
    RuntimeError; anything else it or the machine raises (memory, disk) goes up and ends the run."""
    if "singular" not in str(exc).lower():
        raise exc


class Layer:
    """one flow, one model, one grid: eta in [lo, hi] with n intervals (mixing layers: n over the whole domain)."""

    def __init__(self, flow, model, half_width, n):
        self.kind, self.m, self.r = FLOWS[flow]
        self.model = model
        lo = -half_width if self.kind == "mixing" else 0.0
        n = n + (n % 2)
        self.x = np.linspace(lo, half_width, n + 1)
        self.h = self.x[1] - self.x[0]
        self.n = n + 1
        self.mid = n // 2 if self.kind == "mixing" else 0
        self.p = (self.m + 1) / 2
        turb = {"sa": ["nt"], "kw": ["k", "w"], "sst": ["k", "w"], "lam": []}[model]
        self.names = ["f"] + (["F"] if self.kind != "wake" else []) + turb
        self.gnames = ["S"] if self.kind == "wake" else []
        self.frozen = None                  # constant eddy viscosity (exact-solution check)

    @property
    def edge_f(self):
        if self.kind == "mixing":
            return self.r / (1 - self.r), 1 / (1 - self.r)
        return None, 0.0

    # ---- differences -----------------------------------------------------------------------------------------------
    def central(self, f):
        g = np.zeros_like(f)
        g[1:-1] = (f[2:] - f[:-2]) / (2 * self.h)
        if self.kind == "mixing":
            g[0] = (-3 * f[0] + 4 * f[1] - f[2]) / (2 * self.h)
        g[-1] = (3 * f[-1] - 4 * f[-2] + f[-3]) / (2 * self.h)
        return g

    def upwind(self, f, speed):
        """f' for the term +speed * f' of the left-hand side: forward where speed > 0, backward where < 0."""
        h = self.h
        sym = self.kind != "mixing"
        e = np.r_[f[2] if sym else f[0], f[1] if sym else f[0], f, f[-1], f[-1]]
        fwd = (-3 * e[2:-2] + 4 * e[3:-1] - e[4:]) / (2 * h)
        bwd = (3 * e[2:-2] - 4 * e[1:-3] + e[:-4]) / (2 * h)
        fwd[-2:] = (f[-1] - f[-3]) / (2 * h), (f[-1] - f[-2]) / h
        if not sym:
            bwd[:2] = (f[1] - f[0]) / h, (f[2] - f[0]) / (2 * h)
        return np.where(speed > 0, fwd, bwd)

    def diffusion(self, gam, f):
        """(eta^m gam f')' / eta^m; at the axis the limit (m + 1) gam f''."""
        x, h, m = self.x, self.h, self.m
        xf = 0.5 * (x[1:] + x[:-1])
        flux = (np.abs(xf) if m else 1.0) * 0.5 * (gam[1:] + gam[:-1]) * np.diff(f) / h
        out = np.zeros_like(f)
        out[1:-1] = np.diff(flux) / h / (x[1:-1] ** m if m else 1.0)
        if self.kind != "mixing":
            out[0] = (m + 1) * 0.5 * (gam[0] + gam[1]) * 2 * (f[1] - f[0]) / h**2
        return out

    def balance(self, f, F, S, nut):
        """jets and wakes: (eta^m g f')' + (A f)' = 0, A = p F (jet) or S eta^(m+1) (wake), as control-volume balances
        of nodes 0 .. N-1, the axis cell included (no flux through the axis).  A point value f(0) = 1 cannot replace
        the axis balance: in r it leaves a momentum source on the axis free.  No condition is set on f at eta_e."""
        x, h, m = self.x, self.h, self.m
        xf = 0.5 * (x[1:] + x[:-1])
        ff = np.empty_like(xf)
        ff[:-1] = 1.5 * f[1:-1] - 0.5 * f[2:]                        # second order, taken from the outer side
        ff[-1] = 0.5 * (f[-1] + f[-2])
        if self.kind == "jet":                                        # F at the face, exact for f linear in the cell
            x0, df = x[:-1], np.diff(f)
            if m:
                half = f[:-1] * (x0 * h / 2 + h * h / 8) + df / h * (x0 * h * h / 8 + h**3 / 24)
            else:
                half = f[:-1] * h / 2 + df * h / 8
            A = self.p * (F[:-1] + half)
        else:
            A = S * xf ** (m + 1)
        flux = (xf**m) * 0.5 * (nut[1:] + nut[:-1]) * np.diff(f) / h + A * ff
        volume = x[:-1] ** m * h
        volume[0] = (h / 2) ** (m + 1) / (m + 1)
        return np.diff(np.r_[0.0, flux]) / volume

    # ---- eddy viscosity ---------------------------------------------------------------------------------------------
    def eddy(self, U, df):
        if self.frozen is not None:
            return np.full(self.n, self.frozen)
        if self.model == "lam":
            return np.zeros(self.n)
        if self.model == "sa":
            return U["nt"]
        k, w = U["k"], np.maximum(U["w"], 1e-30)
        if self.model == "kw":
            return k / np.maximum(w, CLIM * np.abs(df) / math.sqrt(BSTAR))
        return k / w

    # ---- residual -----------------------------------------------------------------------------------------------
    def residual(self, U, g, edge):
        x, m, p, h = self.x, self.m, self.p, self.h
        f = U["f"]
        df = self.central(f)
        nut = self.eddy(U, df)
        F = U.get("F")
        S = g.get("S", 0.0)
        xm = np.where(x != 0, x, 1.0) ** m
        if self.kind == "jet":
            a = p * np.where(x != 0, F / xm, 0.0)
            src_m = p * f**2
        elif self.kind == "wake":
            a = S * x
            src_m = S * (m + 1) * f
        else:
            a = F.copy()
            src_m = 0.0
        R = {}
        R["f"] = self.diffusion(nut, f) + a * self.upwind(f, a) + src_m
        lo, hi = self.edge_f
        if self.kind == "mixing":
            R["f"][-1] = hi - f[-1]
            R["f"][0] = lo - f[0]
        else:
            # row 0: the normalisation; row i: the balance of node i - 1 (see balance)
            R["f"] = np.r_[1.0 - f[0], self.balance(f, F, S, nut)]
        if F is not None:
            integrand = (np.abs(x) ** m if m else 1.0) * f
            cell = 0.5 * (integrand[1:] + integrand[:-1]) * h
            if m:                                   # exact for f linear in the cell, so that F is right at the axis
                x0, x1, f0, f1 = x[:-1], x[1:], f[:-1], f[1:]
                cell = h * (f0 * (2 * x0 + x1) + f1 * (x0 + 2 * x1)) / 6
            step = np.diff(F) - cell
            RF = np.zeros(self.n)
            j = self.mid
            RF[j] = -F[j]
            RF[j + 1:] = -step[j:]
            RF[:j] = step[:j]
            R["F"] = RF
        jet, wake = self.kind == "jet", self.kind == "wake"
        if self.model == "sa":
            n_ = U["nt"]
            decay = -(1 - p) * f if jet else (S * m + 0 * x if wake else -f)
            R["nt"] = (CB1 * np.abs(df) * n_ + (self.diffusion(n_, n_) + CB2 * self.central(n_) ** 2) / SIG
                       + decay * n_ + a * self.upwind(n_, a))
            ends = [("nt", edge.nt)]
        elif self.model in ("kw", "sst"):
            k, w = U["k"], np.maximum(U["w"], 1e-30)
            dk_, dw_ = self.central(k), self.central(w)
            if self.model == "kw":
                gk, gw = 0.6 * k / w, 0.5 * k / w
                Pk = np.minimum(nut * df**2, 20 * BSTAR * w * k)
                Pw = 13.0 / 25.0 * df**2 * w / np.maximum(w, CLIM * np.abs(df) / math.sqrt(BSTAR))
                beta = 0.0708 * np.ones(self.n)
                if jet and m == 1:                  # vortex stretching, thin-layer form (section 2.4)
                    v_r = f - p * np.where(x != 0, F / np.where(x != 0, x, 1.0) ** 2, 0.5 * f)
                    chi = np.abs(0.25 * df**2 * v_r / (BSTAR * w) ** 3)
                    beta = beta * (1 + 85 * chi) / (1 + 100 * chi)
                X = 0.125 * np.maximum(dk_ * dw_, 0.0) / w
            else:
                gk, gw = 1.0 * k / w, SW2 * k / w
                Pk = np.minimum(nut * df**2, 20 * BSTAR * w * k)
                Pw = AL2 * df**2
                beta = BE2 * np.ones(self.n)
                X = 2 * SW2 * dk_ * dw_ / w
            if jet:
                ck, cw = 2 * p * f, (1 + p) * f
            elif wake:
                ck, cw = S * 2 * (m + 1) + 0 * x, S * (m + 2) + 0 * x
            else:
                ck, cw = 0 * x, f
            R["k"] = self.diffusion(gk, k) + Pk - BSTAR * w * k + ck * k + a * self.upwind(k, a)
            R["w"] = self.diffusion(gw, w) + Pw - beta * w**2 + X + cw * w + a * self.upwind(w, a)
            ends = [("k", edge.k), ("w", edge.omega)]
        else:
            ends = []
        for name, value in ends:
            R[name][-1] = value - U[name][-1]
            if self.kind == "mixing":
                R[name][0] = value - U[name][0]
        return np.stack([R[v] for v in self.names], axis=1)

    def constraint(self, U, g):
        """wake: f = 1/2 at eta = 1 (quadratic interpolation)."""
        j = int(np.clip(round((1.0 - self.x[0]) / self.h), 1, self.n - 2))
        t = (1.0 - self.x[j]) / self.h
        wts = np.array([t * (t - 1) / 2, 1 - t * t, t * (t + 1) / 2])
        return float(wts @ U["f"][j - 1:j + 2] - 0.5), j, wts

    # ---- Newton ---------------------------------------------------------------------------------------------------
    def newton(self, U, g, edge, tol=1e-8, maxit=1500, cfl=1.0, freeze=(), source=None, damp=False, check_only=False):
        n, nv = self.n, len(self.names)
        N = n * nv
        act = [i for i, v in enumerate(self.names) if v not in freeze]
        keep = np.concatenate([(np.arange(n)[:, None] * nv + np.array(act)).ravel(), N + np.arange(len(self.gnames))])
        idx = np.arange(n)
        pending, refused = False, 0             # pending: the step test has passed, the equations are tested next
        if check_only:                          # no step: only the test of the equations at the given state
            pending, maxit = True, 0
        for it in range(maxit + 1):
            if it == maxit and not pending:
                break
            R = self.residual(U, g, edge)
            rows, cols, vals = [], [], []
            for v in act:
                name = self.names[v]
                f0 = U[name]
                step = 1e-7 * (np.abs(f0) + (1.0 if name in ("f", "F") else 1e-6 * np.max(np.abs(f0))) + 1e-30)
                for c in range(7):
                    sel = idx[c::7]
                    f1 = f0.copy()
                    f1[sel] += step[sel]
                    U1 = dict(U)
                    U1[name] = f1
                    dR = self.residual(U1, g, edge) - R
                    for off in (-3, -2, -1, 0, 1, 2, 3):
                        i = sel + off
                        ok = (i >= 0) & (i < n)
                        i, j = i[ok], sel[ok]
                        for w in act:
                            rows.append(i * nv + w)
                            cols.append(j * nv + v)
                            vals.append(dR[i, w] / (f1 - f0)[j])
            if "F" in self.names and self.names.index("F") in act:
                # F_i depends on F_(i-1) only one node away: already inside the stencil
                pass
            b = (R if source is None else R + source).ravel()       # source: manufactured solutions only
            M = N + len(self.gnames)
            if self.gnames:
                c, j, wts = self.constraint(U, g)
                col = (self.residual(U, {"S": g["S"] + 1e-7}, edge) - R).ravel() / 1e-7
                nz = np.nonzero(col)[0]
                rows.append(nz)
                cols.append(np.full(nz.size, N))
                vals.append(col[nz])
                rows.append(np.full(3, N))
                cols.append(np.arange(j - 1, j + 2) * nv)
                vals.append(wts)
                b = np.r_[b, c]
            J = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(M, M))
            if pending:
                pending = False
                if self.accepts(J, b, keep, U, g, edge, tol):
                    return True, it
                if check_only:
                    return False, it
                refused += 1
                if refused >= 5 or it == maxit:
                    return False, it
            # pseudo-time = marching downstream in similarity variables: the mass of a transport equation is the local
            # streamwise velocity (uniform for a small-deficit wake); F' = eta^m f is a constraint and has none
            if self.kind == "jet":
                mass = np.maximum(U["f"], 0.0) + 0.01
            elif self.kind == "mixing":
                mass = np.maximum(U["f"], 0.0) + 0.01
            else:
                mass = np.ones(n)
            diag = np.zeros(M)
            for i, v in enumerate(self.names):
                if v != "F" and not (v == "f" and self.kind != "mixing"):   # momentum of jets and wakes: no pseudo-time
                    diag[i:N:nv] = mass / cfl
            A = (sp.diags(diag) - J).tocsc()[keep][:, keep]
            try:
                d = splu(A.tocsc()).solve(b[keep])
            except RuntimeError as exc:
                singular(exc)
                return False, it
            if not np.all(np.isfinite(d)):
                cfl *= 0.1
                if cfl < 1e-8:
                    return False, it
                continue
            full = np.zeros(M)
            full[keep] = d
            dU = full[:N].reshape(n, nv)
            theta = 1.0
            if damp:        # no k, w or n~ changes by more than itself (plus 1 % of its maximum), f by no more than 0.05
                for v in act:
                    name = self.names[v]
                    if name in ("k", "w", "nt"):
                        size = U[name] + 0.01 * np.max(U[name])
                        theta = min(theta, 1.0 / max(float(np.max(np.abs(dU[:, v]) / size)), 1e-30))
                    elif name == "f":
                        theta = min(theta, 0.05 / max(float(np.max(np.abs(dU[:, v]))), 1e-30))
                dU, full = theta * dU, theta * full
            change = 0.0
            for v in act:
                name = self.names[v]
                old = U[name]
                new = old + dU[:, v]
                if name in ("nt", "k", "w"):
                    new = np.where(new < 0.2 * old, 0.2 * old, new)
                    new = np.minimum(new, 5 * old + 0.2 * np.max(old))
                change = max(change, float(np.max(np.abs(new - old)) / (np.max(np.abs(old)) + 1e-30)))
                U[name] = new
            if self.gnames:
                g["S"] += full[N]
                change = max(change, abs(full[N]) / (abs(g["S"]) + 1e-12))
            if not np.isfinite(change):
                return False, it
            if change < tol and cfl >= 1e5 and theta == 1.0:
                pending = True
            if change < 0.05:
                cfl = min(cfl * 2, 1e12)
            elif change < 0.3:
                cfl = min(cfl * 1.3, 1e12)
            elif change >= 1.0:
                cfl = max(cfl * 0.5, 1e-3)
        return False, maxit

    # ---- warm-up for the two-equation models -------------------------------------------------------------------------
    def _march(self, gam, a, sink, rhs, ends):
        """solve sink f - diffusion(gam, f) - a upwind(f) = rhs with Dirichlet values `ends` (None: none)."""
        n = self.n
        rows, cols, vals = [], [], []
        idx = np.arange(n)
        zero = np.zeros(n)
        for c in range(5):
            e = zero.copy()
            e[idx[c::5]] = 1.0
            out = sink * e - self.diffusion(gam, e) - a * self.upwind(e, a)
            for off in (-2, -1, 0, 1, 2):
                i = idx[c::5] + off
                ok = (i >= 0) & (i < n)
                i, j = i[ok], idx[c::5][ok]
                rows.append(i)
                cols.append(j)
                vals.append(out[i])
        A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tolil()
        b = rhs.copy()
        for i, value in ends:
            if value is not None:
                A[i, :] = 0.0
                A[i, i] = 1.0
                b[i] = value
        return splu(A.tocsc()).solve(b)

    def warm(self, U, g, edge, iters=1500, tol=1e-4):
        x, m, p = self.x, self.m, self.p
        jet, wake = self.kind == "jet", self.kind == "wake"
        frozen = [v for v in self.names if v not in ("f", "F")]
        dtau = 0.05
        for it in range(iters):
            f = U["f"]
            df = self.central(f)
            self.frozen = self.eddy(U, df) if it else self.eddy(U, df)
            self.newton(U, g, edge, tol=1e-9, maxit=1 if not wake else 3, cfl=1e12 if it > 20 else 0.2,
                        freeze=frozen)
            self.frozen = None
            f = U["f"]
            df = self.central(f)
            F, S = U.get("F"), g.get("S", 0.0)
            k, w = U["k"], U["w"]
            nut = self.eddy(U, df)
            if jet:
                a = p * np.where(x != 0, F / (np.where(x != 0, x, 1.0) ** m), 0.0)
                mass, ck, cw = np.maximum(f, 0) + 0.01, 2 * p * np.maximum(f, 0), (1 + p) * np.maximum(f, 0)
            elif wake:
                a, mass = S * x, np.ones(self.n)
                ck, cw = S * 2 * (m + 1) + 0 * x, S * (m + 2) + 0 * x
            else:
                a, mass = F, np.maximum(f, 0) + 0.01
                ck, cw = 0 * x, np.maximum(f, 0)
            dk_, dw_ = self.central(k), self.central(w)
            if self.model == "kw":
                gk, gw = 0.6 * k / w, 0.5 * k / w
                Pk = np.minimum(nut * df**2, 20 * BSTAR * w * k)
                Pw = 13.0 / 25.0 * df**2 * w / np.maximum(w, CLIM * np.abs(df) / math.sqrt(BSTAR))
                beta = 0.0708 * np.ones(self.n)
                if jet and m == 1:
                    v_r = f - p * np.where(x != 0, F / np.where(x != 0, x, 1.0) ** 2, 0.5 * f)
                    chi = np.abs(0.25 * df**2 * v_r / (BSTAR * w) ** 3)
                    beta = beta * (1 + 85 * chi) / (1 + 100 * chi)
                X = 0.125 * np.maximum(dk_ * dw_, 0.0) / w
            else:
                gk, gw = k / w, SW2 * k / w
                Pk = np.minimum(nut * df**2, 20 * BSTAR * w * k)
                Pw = AL2 * df**2
                beta = BE2 * np.ones(self.n)
                X = 2 * SW2 * dk_ * dw_ / w
            lo = self.kind == "mixing"
            kn = self._march(gk, a, BSTAR * w + mass / dtau, Pk + ck * k + mass / dtau * k,
                             [(self.n - 1, edge.k), (0, edge.k if lo else None)])
            wn = self._march(gw, a, 2 * beta * w + mass / dtau + np.maximum(-X, 0) / w,
                             Pw + beta * w**2 + np.maximum(X, 0) + cw * w + mass / dtau * w,
                             [(self.n - 1, edge.omega), (0, edge.omega if lo else None)])
            kn = np.maximum(kn, np.maximum(0.3 * k, 0.5 * edge.k))
            wn = np.maximum(wn, np.maximum(0.3 * w, 0.5 * edge.omega))
            ch = max(np.max(np.abs(kn - k)) / (np.max(k) + 1e-30), np.max(np.abs(wn - w)) / (np.max(w) + 1e-30))
            U["k"], U["w"] = kn, wn
            if not np.all(np.isfinite(kn)) or not np.all(np.isfinite(wn)):
                return False
            if it > 20:
                dtau = min(dtau * 1.05, 2.0)
            if it > 100 and ch / dtau < tol:
                return True
        return False

    def accepts(self, J, b, keep, U, g, edge, tol):
        """Do the discrete equations hold at EVERY node (solver_verification_plan.md, third round)?  The full Newton
        step, unclipped and undamped, below 100 tol of each value's scale, and the scaled residual
        |R_i| / sum_j |J_ij| scale_j below tol.  Scale: |value| + ambient value for k, omega, n~; |value| + 1 for f, F.
        Without it a node whose k is driven to zero passes the step test, its step being clipped and then measured
        against the field maximum."""
        nv = len(self.names)
        e = dict(f=1.0, F=1.0, nt=edge.nt, k=edge.k, w=edge.omega)
        scale = np.stack([np.abs(U[v]) + e[v] for v in self.names], axis=1).ravel()
        scale = np.r_[scale, [abs(g[v]) for v in self.gnames]]
        Jk = J.tocsr()[keep]
        total = abs(Jk) @ scale
        resid = np.abs(b[keep]) / np.where(total > 0, total, 1.0)
        try:
            d = splu((-J.tocsr()[keep][:, keep]).tocsc()).solve(b[keep])
            step = float(np.max(np.abs(d) / scale[keep]))
        except RuntimeError as exc:
            singular(exc)
            step = float("inf")
        self.last_check = (step, float(np.max(resid)))
        return bool(step < 100 * tol and self.last_check[1] < tol)

    # ---- time march: the path to Newton's starting state ----------------------------------------------------------------
    def march(self, U, g, edge, steps=6000, stop=1e-3, relax=1.0, dtmax=100.0):
        """Linearised implicit Euler in the similarity equations (mass = local streamwise velocity, 1 in wakes): momentum
        with the eddy viscosity held, then the turbulence variables, with the positive source diagonal left out of the
        implicit operator.  A step that changes a turbulence field by more than half its local value is halved and
        redone.  Changes the path only: the answer is Newton's.  True once the change per step is below `stop`."""
        x, m, p, n = self.x, self.m, self.p, self.n
        jet, wake, mix = self.kind == "jet", self.kind == "wake", self.kind == "mixing"
        turb = [v for v in self.names if v not in ("f", "F")]
        floor = dict(nt=edge.nt, k=edge.k, w=edge.omega)
        ends = [n - 1] + ([0] if mix else [])
        for name in turb:                       # a new ambient level first: the jump at the edges is not a step's change
            U[name] = U[name].copy()
            U[name][ends] = floor[name]
        dt = 0.05
        for it in range(steps):
            old = {k: v.copy() for k, v in U.items()}, dict(g)
            self.frozen = self.eddy(U, self.central(U["f"]))
            self.newton(U, g, edge, tol=1e-9, maxit=3 if wake else 1, cfl=0.2 if mix and it < 20 else 1e12, freeze=turb)
            self.frozen = None
            f, F, S = U["f"], U.get("F"), g.get("S", 0.0)
            df = self.central(f)
            if jet:
                a = p * np.where(x != 0, F / (np.where(x != 0, x, 1.0) ** m), 0.0)
                mass = np.maximum(f, 0) + 0.01
            elif wake:
                a, mass = S * x, np.ones(n)
            else:
                a, mass = F, np.maximum(f, 0) + 0.01
            new = {}
            if self.model == "sa":
                nt = U["nt"]
                add = (1 - p) * f if jet else (-S * m + 0 * x if wake else f)    # the similarity decay term as a sink
                src = CB1 * np.abs(df) * nt + CB2 * self.central(nt) ** 2 / SIG + np.maximum(-add, 0) * nt
                new["nt"] = self._march(nt / SIG, a, np.maximum(add, 0) + mass / dt, src + mass / dt * nt,
                                        [(i, edge.nt) for i in ends])
            else:
                k, w = U["k"], np.maximum(U["w"], 1e-30)
                nut = self.eddy(U, df)
                dk_, dw_ = self.central(k), self.central(w)
                if self.model == "kw":
                    gk, gw = 0.6 * k / w, 0.5 * k / w
                    Pw = 13.0 / 25.0 * df**2 * w / np.maximum(w, CLIM * np.abs(df) / math.sqrt(BSTAR))
                    beta = 0.0708 * np.ones(n)
                    if jet and m == 1:
                        v_r = f - p * np.where(x != 0, F / np.where(x != 0, x, 1.0) ** 2, 0.5 * f)
                        chi = np.abs(0.25 * df**2 * v_r / (BSTAR * w) ** 3)
                        beta = beta * (1 + 85 * chi) / (1 + 100 * chi)
                    X = 0.125 * np.maximum(dk_ * dw_, 0.0) / w
                else:
                    gk, gw = k / w, SW2 * k / w
                    Pw = AL2 * df**2
                    beta = BE2 * np.ones(n)
                    X = 2 * SW2 * dk_ * dw_ / w
                Pk = np.minimum(nut * df**2, 20 * BSTAR * w * k)
                if jet:
                    ck, cw = 2 * p * f, (1 + p) * f
                elif wake:
                    ck, cw = S * 2 * (m + 1) + 0 * x, S * (m + 2) + 0 * x
                else:
                    ck, cw = 0 * x, f
                new["k"] = self._march(gk, a, BSTAR * w + mass / dt + np.maximum(-ck, 0), Pk + np.maximum(ck, 0) * k
                                       + mass / dt * k, [(i, edge.k) for i in ends])
                new["w"] = self._march(gw, a, 2 * beta * w + mass / dt + np.maximum(-X, 0) / w + np.maximum(-cw, 0),
                                       Pw + beta * w**2 + np.maximum(X, 0) + np.maximum(cw, 0) * w + mass / dt * w,
                                       [(i, edge.omega) for i in ends])
            change = 0.0
            for name, v in new.items():
                if not np.all(np.isfinite(v)):
                    change = np.inf
                    break
                # against the local value plus 0.1 % of the field's maximum: a front entering ambient fluid must be able to
                size = np.maximum(U[name], floor[name]) + 1e-3 * np.max(U[name])
                change = max(change, float(np.max(np.abs(v - U[name]) / size)))
            if not (change <= 0.5 and np.all(np.isfinite(U["f"]))):          # redo the whole step with half the dt
                for name, v in old[0].items():
                    U[name] = v
                g.update(old[1])
                dt *= 0.5
                if dt < 1e-14:
                    return False
                continue
            for name, v in new.items():
                U[name] = np.maximum(U[name] + relax * (v - U[name]), 0.5 * floor[name])
            if change < stop * min(dt, 1.0) and dt >= min(1.0, dtmax):      # per unit time, so a capped step is fair
                return True
            dt = min(dt * 1.2, dtmax)
        return False

    # ---- start and scales ------------------------------------------------------------------------------------------
    def start(self, mult):
        x = self.x
        L0 = 1.0 if self.kind == "wake" else 0.1
        if self.kind == "mixing":
            f = self.r / (1 - self.r) + 0.5 * (1 + np.array([math.erf(1.8124 * v / L0) for v in x]))
        else:
            f = np.exp(-math.log(2) * (x / L0) ** 2)
        inside = np.abs(x) < 2 * L0
        nut0 = 0.02 * L0 * mult
        k_in = 0.01
        edge = Edge(omega=1e-2 / L0, nt=1e-3 * nut0, k=1e-3 * nut0 * 1e-2 / L0)
        U, g = {"f": f}, {}
        if self.kind != "wake":
            m = self.m
            integrand = (np.abs(x) ** m if m else 1.0) * f
            F = np.r_[0.0, np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * self.h)]
            U["F"] = F - F[self.mid]
        else:
            g["S"] = nut0 * 2 * math.log(2) / L0**2
        if self.model == "sa":
            U["nt"] = np.where(inside, nut0, edge.nt)
        elif self.model in ("kw", "sst"):
            U["k"] = np.where(inside, k_in, edge.k)
            U["w"] = np.where(inside, k_in / nut0, edge.omega)
        return U, g, edge

    def measure(self, U):
        """S of rows_f7_f5t.md section 4, the length L and max nu_t."""
        x, f = self.x, U["f"]

        def crossing(target, side):
            d = f - target
            idx = np.nonzero(d[:-1] * d[1:] <= 0)[0]
            if not len(idx):
                return float("nan")
            i = idx[-1] if side > 0 else idx[0]
            return float(x[i] - d[i] * (x[i + 1] - x[i]) / (d[i + 1] - d[i])) if d[i + 1] != d[i] else float(x[i])

        nut = float(np.max(self.eddy(U, self.central(f))))
        if self.kind == "jet":
            y = crossing(0.5, 1)
            return y, y, nut
        if self.kind == "wake":
            return None, 1.0, nut
        base = self.r / (1 - self.r)
        w = abs(crossing(base + 0.1, -1) - crossing(base + 0.9, 1))
        return (1 + self.r) / (2 * (1 - self.r)) * w, w, nut

    def one_percent(self, U):
        """largest |eta| at which |f - f_edge| is 1 % of the velocity scale."""
        x, f = self.x, U["f"]
        lo, hi = self.edge_f
        ref = np.where(x < 0, lo if lo is not None else 0.0, hi)
        if self.kind == "mixing":
            ref = np.where(x < 0, lo, hi)
        away = np.abs(f - ref) > 0.01
        return float(np.max(np.abs(x[away]))) if away.any() else float(abs(x[-1]))


def interpolate(layer_from, U, g, layer_to, edge):
    V = {}
    for name, v in U.items():
        V[name] = np.interp(layer_to.x, layer_from.x, v)
    if "F" in V:                                                  # outside the old domain F keeps growing with f
        f, x, m = V["f"], layer_to.x, layer_to.m
        integrand = (np.abs(x) ** m if m else 1.0) * f
        F = np.r_[0.0, np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * layer_to.h)]
        V["F"] = F - F[layer_to.mid]
    return V, dict(g)


class FreeRun:
    """one flow, one model, one start, on one grid level: ambient sequence and domain of SPEC section 4."""

    def __init__(self, flow, model, mult, limit, n=400, tol=1e-8, level=None, path="march"):
        self.path = path                    # "march", or "warm" (the first version's warm-up, kept to compare)
        self.fixed = level                  # code comparison: stop at this ambient level, no domain doubling
        self.flow, self.model, self.mult, self.limit, self.tol = flow, model, mult, limit, tol
        self.n = n
        self.status, self.why = "turbulent", ""
        self.history = []                   # (stage, relative change of S): never S itself
        self.record = []                    # one dict per solve, failed ones too (it holds S: do not print it)
        self.stage = ""
        self.level_now = 0
        # what SPEC section 4 is judged from, filled as the run goes (values of S: do not print them)
        self.ambient_sequence = []          # [(level j, S)] on the base grid
        self.domain_sequence = []           # [(domain factor, S)] at the last level
        self.pair = None                    # dict(grids, values) of the accepted pair
        self.value_tight = None             # S at the tenfold tighter tolerance
        self.finer_grids = None             # after an accepted pair: {start, grids, values (None: failed), labels}

    def solve(self, layer, U, g, edge, cold=False):
        layer.last_check = (None, None)                       # never that of an earlier solve
        ok = self._solve(layer, U, g, edge, cold)
        value = residual = None
        step, scaled = layer.last_check
        if ok:
            value = float(self.S(layer, U, g))
            ok = bool(np.isfinite(value))                     # a non-finite value is a failed solve
        if ok:
            residual = float(np.max(np.abs(layer.residual(U, g, edge))))
        grid = self.checked if self.stage.startswith("domain") else layer.n - 1      # a domain solve: the grid checked
        self.record.append(dict(stage=self.stage, grid=grid, status="converged" if ok else "failed",
                                value=value, residual=residual, start=self.mult, newton_step=step,
                                scaled_residual=scaled, tol=self.tol, width=float(layer.x[-1]),
                                ambient_level=self.level_now))
        return ok

    def _solve(self, layer, U, g, edge, cold=False):
        if self.path == "march":
            return self.solve_march(layer, U, g, edge, cold)
        if cold and self.model in ("kw", "sst"):
            layer.warm(U, g, edge)
        keep = {k: v.copy() for k, v in U.items()}, dict(g)
        for k, opts in enumerate((dict(cfl=1e3), dict(cfl=0.3, maxit=4000), dict(cfl=0.3, maxit=4000, damp=True))):
            if k:                                         # a failed attempt may have left nonsense behind
                for name, v in keep[0].items():
                    U[name] = v.copy()
                g.update(keep[1])
            ok, _ = layer.newton(U, g, edge, tol=self.tol, **opts)
            if ok:
                return True
        return False

    def solve_march(self, layer, U, g, edge, cold):
        """Newton from the present state; else march from it and Newton again, damped at last."""
        keep = {k: v.copy() for k, v in U.items()}, dict(g)

        def back():
            for name, v in keep[0].items():
                U[name] = v.copy()
            g.update(keep[1])

        if not cold:                          # from a start profile Newton can fall onto zero turbulence: march first
            if layer.newton(U, g, edge, tol=self.tol, cfl=1e3, maxit=200)[0]:
                return True
            back()
        # further and more cautiously each time it is not enough (under-relaxation and a step cap stop the chatter of
        # the limiter switches; neither moves the fixed point)
        def march(**how):
            if self.base > self.n:                # a repeated pass (path only): smaller budgets on the finer grids
                how = dict(how, steps=max(1000, how.get("steps", 6000) * self.n // self.base))
            before = {k: v.copy() for k, v in U.items()}, dict(g)
            try:
                layer.march(U, g, edge, **how)
            except RuntimeError as exc:           # a singular step: the stage is dropped
                singular(exc)
                layer.frozen = None
                for name, v in before[0].items():
                    U[name] = v
                g.update(before[1])

        for how in (dict(stop=1e-2), dict(stop=1e-7, relax=0.3), dict(stop=1e-7, dtmax=0.01),
                    dict(stop=1e-8, relax=0.5, dtmax=0.1, steps=20000)):
            march(**how)                                              # each stage goes on from the last march
            marched = {k: v.copy() for k, v in U.items()}, dict(g)
            for opts in (dict(cfl=1e3, maxit=300), dict(cfl=0.3, maxit=1500, damp=True)):
                for name, v in marched[0].items():
                    U[name] = v.copy()
                g.update(marched[1])
                if layer.newton(U, g, edge, tol=self.tol, **opts)[0]:
                    return True
            for name, v in marched[0].items():
                U[name] = v.copy()
            g.update(marched[1])
        back()
        return False

    def S(self, layer, U, g):
        return g["S"] if layer.kind == "wake" else layer.measure(U)[0]

    def edge_values(self, layer, U, j):
        _, L, nut = layer.measure(U)
        we = 10.0 ** -(2 + j) / L
        ne = 10.0 ** -(3 + j) * nut
        return Edge(omega=we, k=ne * we, nt=ne)

    def run(self, base=None):
        """level 0, ambient sequence and domain on the base grid.  A check solve that fails to iterate gives that grid
        no accepted pair: the whole procedure repeats from level 0 on the next grid (SPEC section 4 step 3)."""
        n = base or self.n
        while True:
            why = self.procedure(n)
            if why is None:
                return self
            if 2 * n > 25600:
                return self.fail("unconverged", f"no grid up to 25600 passes its check solves; last: {why}")
            n *= 2

    def procedure(self, n):
        """None when it ran to an end (self.status says which); else why a check solve gives this grid no pair."""
        self.base = self.checked = n
        self.status, self.why = "turbulent", ""
        self.ambient_sequence, self.domain_sequence, self.pair, self.value_tight = [], [], None, None
        self.finer_grids = None
        L0 = 1.0 if FLOWS[self.flow][0] == "wake" else 0.1
        width = 6 * L0
        layer = Layer(self.flow, self.model, width, n)
        U, g, edge = layer.start(self.mult)
        # level 0, with the domain at three times the 1 % distance
        for trip in range(20):
            self.stage = "level 0"
            if not self.solve(layer, U, g, edge, cold=trip == 0):
                return "level 0 did not converge"
            want = 3 * layer.one_percent(U)
            edge = self.edge_values(layer, U, 0)
            if abs(want / width - 1) < 0.02:
                break
            width = want
            new = Layer(self.flow, self.model, width, n)
            (U, g), layer = interpolate(layer, U, g, new, edge), new
        else:
            return "the domain did not settle at level 0"
        prev = None
        for j in range(9 if self.fixed is None else self.fixed + 1):
            edge = self.edge_values(layer, U, j)
            self.stage, self.level_now = f"ambient {j}", j
            if not self.solve(layer, U, g, edge):
                return f"ambient level {j} did not converge"
            s = self.S(layer, U, g)
            self.ambient_sequence.append((j, float(s)))
            if prev is not None:
                self.history.append((f"ambient {j}", abs(s - prev) / abs(s)))
            if self.fixed is None and prev is not None and abs(s - prev) <= self.limit(s):
                break
            prev = s
        else:
            if self.fixed is None:
                self.fail("cannot run", "S still changes at ambient level 8")
                return None
        self.level = j
        self.domain_sequence = [(1, float(self.S(layer, U, g)))]
        for doubling in range(0 if self.fixed is not None else 4):
            s = self.S(layer, U, g)
            new = Layer(self.flow, self.model, 2 * width, 2 * (layer.n - 1) if layer.kind != "mixing" else 2 * (layer.n - 1))
            V, h = interpolate(layer, U, g, new, edge)
            self.stage = f"domain x{2 ** (doubling + 1)}"
            if not self.solve(new, V, h, edge):
                return "doubled domain did not converge"
            self.domain_sequence.append((2 ** (doubling + 1), float(self.S(new, V, h))))
            self.history.append((f"domain x{2 ** (doubling + 1)}", abs(self.S(new, V, h) / s - 1)))
            if abs(self.S(new, V, h) - s) <= self.limit(s):
                break
            if doubling == 3:
                self.fail("unconverged", "S still changes with the domain")
                return None
            width, layer, U, g = 2 * width, new, V, h
        self.layer, self.U, self.g, self.edge, self.width = layer, U, g, edge, width
        _, L, nut = layer.measure(U)
        self.value = self.S(layer, U, g)
        if self.model != "lam" and nut / L < 1e-4:
            self.status = "laminar"
        return None

    def raw(self):
        """every quantity of this start as the solver had it (nothing to be matched against the history strings)."""
        return dict(start=self.mult, status=self.status, why=self.why, value=getattr(self, "value", None),
                    ambient_sequence=self.ambient_sequence, domain_sequence=self.domain_sequence, pair=self.pair,
                    value_tight=self.value_tight, finer_grids=self.finer_grids, solves=self.record)

    def fail(self, status, why):
        self.status, self.why, self.value = status, why, None
        return self

    def refine(self, nmax=25600):
        """SPEC section 4 steps 2 and 3 at the last ambient level and domain.  If the tighter solve fails to iterate,
        the procedure repeats from level 0 on the next grid, whose value may pair with the failed grid's ordinary one."""
        coarse = None
        while self.status in ("turbulent", "laminar"):
            failed = self.refine_pass(nmax, coarse)
            if failed is None:
                break
            if 2 * failed[0] > nmax:
                return self.fail("unconverged", "no grid up to 25600 passes its check solves; last: tighter tolerance")
            coarse = failed
            self.run(base=2 * failed[0])
        return self

    def refine_pass(self, nmax, coarse):
        """None when done; (grid, value) when the tighter solve of the accepted pair failed to iterate."""
        layer, U, g, s = self.layer, self.U, self.g, self.value
        grids, values, failures = [layer.n - 1], [float(s)], []
        self.stage = "grid"
        t = None
        if coarse is not None and layer.n - 1 == 2 * coarse[0] and abs(s - coarse[1]) <= self.limit(s):
            self.pair = dict(grids=[coarse[0], layer.n - 1], values=[float(coarse[1]), float(s)])
            t = float(s)
        while t is None:                              # SPEC section 4 step 2: n and 2n, both solved, up to nmax
            if 2 * (layer.n - 1) > nmax:
                self.fail("unconverged", "grid doubling to 25600 not met")
                return None
            new = Layer(self.flow, self.model, self.width, 2 * (layer.n - 1))
            V, h = interpolate(layer, U, g, new, self.edge)
            solved = self.solve(new, V, h, self.edge)
            grids.append(new.n - 1)
            values.append(float(self.S(new, V, h)) if solved else None)
            if not solved:
                failures.append(f"{new.n - 1} intervals: iteration did not converge")
                # a failed grid does not end the sequence: the next one starts from the last solution, interpolated,
                # and needs its own pair
                W, q = interpolate(layer, U, g, new, self.edge)
                layer, U, g, s = new, W, q, None
                continue
            u = self.S(new, V, h)
            layer, U, g = new, V, h
            if s is not None:
                self.history.append((f"grid n={layer.n - 1}", abs(s / u - 1)))
                if abs(u - s) <= self.limit(u):
                    self.pair = dict(grids=[(layer.n - 1) // 2, layer.n - 1], values=[float(s), float(u)])
                    t = u
            s = u
        keep, self.tol = self.tol, self.tol / 10
        self.stage = "tolerance / 10"
        V, h = {k: v.copy() for k, v in U.items()}, dict(g)
        ok = self.solve(layer, V, h, self.edge)
        self.tol = keep
        if not ok:
            return layer.n - 1, float(t)
        self.value_tight = float(self.S(layer, V, h))
        self.history.append(("tolerance /10", abs(self.value_tight / t - 1)))
        moved = abs(self.value_tight - t) > self.limit(t) / 10
        self.layer, self.U, self.g, self.value = layer, U, g, t
        self.refine_finer(layer, U, g, t, grids, values, failures)          # also when step 3 fails
        if moved:
            self.fail("unconverged", "iteration tolerance (step 3)")
        return None

    def refine_finer(self, layer, U, g, accepted, grids, values, failures):
        """SPEC section 4: go on to at least FINE_N intervals whatever the pair said.  A label compares a later grid
        with the accepted value, which stays the score; no status changes."""
        labels = set()
        self.stage = "finer grid"
        while layer.n - 1 < FINE_N:
            new = Layer(self.flow, self.model, self.width, 2 * (layer.n - 1))
            V, h = interpolate(layer, U, g, new, self.edge)
            solved = self.solve(new, V, h, self.edge)
            grids.append(new.n - 1)
            if solved:
                t = float(self.S(new, V, h))
                values.append(t)
                if not abs(t - accepted) <= self.limit(t):
                    labels.add(MOVED)
            else:
                values.append(None)
                failures.append(f"{new.n - 1} intervals: iteration did not converge")
                labels.add(FAILED)
                V, h = interpolate(layer, U, g, new, self.edge)       # go on from the last solution
            layer, U, g = new, V, h
        self.finer_grids = dict(start=self.mult, grids=grids, values=values,
                                labels=[x for x in (FAILED, MOVED) if x in labels])
        if failures:
            self.finer_grids["failures"] = failures


def two_starts(flow, model, limit, n=400):
    a = FreeRun(flow, model, 1.0, limit, n).run().refine()
    b = FreeRun(flow, model, 10.0, limit, n).run().refine()
    st = (a.status, b.status)
    if "cannot run" in st:
        status = "cannot run"
    elif "unconverged" in st:
        status = "unconverged"
    elif st == ("laminar", "laminar"):
        status = "laminar"
    elif "laminar" in st or abs(a.value - b.value) > limit(a.value):
        status = "not unique"
    else:
        status = "turbulent"
    return dict(status=status, value=a.value,
                starts=[dict(status=s.status, value=s.value, why=s.why, record=s.record) for s in (a, b)],
                finer_grids=[a.finer_grids, b.finer_grids], raw=[a.raw(), b.raw()])
