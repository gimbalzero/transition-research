"""SSG/LRR-omega Reynolds-stress model, independent second 1-D code.

Written from reports/turbmom_ops/b1d/baseline_rsm.md (sections 3-6, 8), SPEC.md sections 4 and 8 and
solver_equations.md section 6, without reading any first-code file.

Discretisation: hp Galerkin finite elements (Lagrange basis on Lobatto points, Gauss quadrature, so no coefficient is
ever evaluated on a wall or on the axis), natural conditions for zero gradient, essential ones by elimination.
Iteration: coupled pseudo-transient continuation (implicit Euler on all fields and the unknown drive) that turns into
Newton as the step grows; the Jacobian is the complex-step derivative of the pointwise terms.

Terms are written with 3x3 tensors. Coordinates: plane (x, y, z), y the variable; cylindrical (r, theta, z).
    production + Coriolis - swirl convection  =  A R + R A^T,   A = -grad U + M - (V/r) Lam
    stress diffusion, plane        (T_y)',                     T_y = D_yy R'
    stress diffusion, cylindrical  (r T_r)'/r + Lam(T_th)/r,   T_l = D_lr R' + D_lth Lam(R)/r
with Lam(X) = Lam X + X Lam^T (derivative of the basis vectors in theta).  The unknown for omega is s = omega^(-1/2).
"""
from dataclasses import dataclass

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from numpy.polynomial import legendre as npleg

CMU = 0.09
C2LRR = 0.52
# (omega set, near wall; epsilon set, outer)
COEF = {
    "alpha": (0.5556, 0.44), "beta": (0.075, 0.0828), "sigma": (0.5, 0.856), "sigd": (0.0, 1.712),
    "C1": (1.8, 1.7), "C1s": (0.0, 0.9), "C2": (0.0, 1.05), "C3": (0.8, 0.8), "C3s": (0.0, 0.65),
    "C4": ((18 * C2LRR + 12) / 22, 0.625), "C5": ((20 - 14 * C2LRR) / 22, 0.2), "D": (0.75 * CMU, 0.22),
}
PLANE_R = {"uu": (0, 0), "vv": (1, 1), "ww": (2, 2), "uv": (0, 1)}
CYL_R = {"rr": (0, 0), "tt": (1, 1), "zz": (2, 2), "rt": (0, 1), "rz": (0, 2), "tz": (1, 2)}
LAM = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])


@dataclass
class Case:
    flow: str
    nu: float
    utau: float
    y0: float
    y1: float
    cyl: bool
    fields: tuple
    walls: tuple          # ("lo", "hi") ends that are walls
    omega: float = 0.0    # frame rotation
    drive: str = ""       # field carrying the unknown drive ("" = drive given)
    G: float = 0.0
    K: float = 0.0


def make_case(flow, p):
    plane = ("U", "uu", "vv", "ww", "uv", "s")
    if flow == "channel":
        return Case(flow, 1.0 / p["Re_tau"], p["utau"], 0.0, 1.0, False, plane, ("lo",), G=1.0)
    if flow == "pipe":
        return Case(flow, 2.0 / p["Re_b"], p["utau"], 0.0, 1.0, True, ("U", "rr", "tt", "zz", "rz", "s"), ("hi",),
                    drive="U")
    if flow == "couette":
        return Case(flow, 1.0 / p["Re_c"], p["utau"], 0.0, 1.0, False, plane, ("lo",))
    if flow == "rotating_channel":
        return Case(flow, 1.0 / p["Re_b"], p["utau"], 0.0, 2.0, False, plane, ("lo", "hi"), omega=p["Ro"] / 2.0,
                    drive="U")
    if flow == "rotating_pipe":
        return Case(flow, 2.0 / p["Re_b"], p["utau"], 0.0, 1.0, True,
                    ("U", "V", "rr", "tt", "zz", "rt", "rz", "tz", "s"), ("hi",), omega=p["N"], drive="U")
    if flow == "curved_channel":
        R = p["R"]
        return Case(flow, 1.0 / p["Re_b"], p["utau"], R - 0.5, R + 0.5, True, ("V", "rr", "tt", "zz", "rt", "s"),
                    ("lo", "hi"), drive="V")
    raise ValueError(flow)


# ---------------------------------------------------------------- elements
def lobatto_points(p):
    c = np.zeros(p + 1)
    c[p] = 1.0
    inner = np.sort(npleg.legroots(npleg.legder(c)).real)
    return np.concatenate(([-1.0], inner, [1.0]))


def lagrange(nodes, x):
    n = len(nodes)
    B = np.ones((len(x), n))
    dB = np.zeros((len(x), n))
    for j in range(n):
        others = [m for m in range(n) if m != j]
        den = np.prod([nodes[j] - nodes[m] for m in others])
        for m in others:
            B[:, j] *= x - nodes[m]
        for m in others:
            term = np.ones(len(x))
            for l in others:
                if l != m:
                    term *= x - nodes[l]
            dB[:, j] += term
        B[:, j] /= den
        dB[:, j] /= den
    return B, dB


def edges(case, nel, b):
    """Element edges, clustered geometrically to each wall; nel elements per wall-to-centre half."""
    xi = np.linspace(0.0, 1.0, nel + 1)
    g = np.expm1(b * xi) / np.expm1(b)
    L = case.y1 - case.y0
    if case.walls == ("lo",):
        return case.y0 + L * g
    if case.walls == ("hi",):
        return (case.y1 - L * g)[::-1]
    half = 0.5 * L * g
    return np.concatenate((case.y0 + half, (case.y1 - half)[::-1][1:]))


class Mesh:
    def __init__(self, case, nel, p, b=5.0, nq_extra=1):
        e = edges(case, nel, b)
        ref = lobatto_points(p)
        xq, wq = npleg.leggauss(p + nq_extra)
        B, dB = lagrange(ref, xq)
        ne = len(e) - 1
        h = np.diff(e)
        self.ne, self.p = ne, p
        self.n = ne * p + 1
        self.conn = np.arange(p + 1)[None, :] + p * np.arange(ne)[:, None]
        self.nodes = np.empty(self.n)
        for k in range(ne):
            self.nodes[self.conn[k]] = e[k] + 0.5 * h[k] * (ref + 1.0)
        self.B = B                                                  # (nq, p+1)
        self.dB = dB[None, :, :] * (2.0 / h)[:, None, None]         # (ne, nq, p+1)
        self.xq = e[:-1, None] + 0.5 * h[:, None] * (xq + 1.0)      # (ne, nq)
        self.wq = 0.5 * h[:, None] * wq[None, :]

    def at_quad(self, v):
        loc = v[self.conn]
        return loc @ self.B.T, np.einsum("eqj,ej->eq", self.dB, loc)


# ---------------------------------------------------------------- pointwise terms
def wall_distance(case, y):
    d = np.full(y.shape, np.inf)
    if "lo" in case.walls:
        d = np.minimum(d, y - case.y0)
    if "hi" in case.walls:
        d = np.minimum(d, case.y1 - y)
    return d


def rmax(a, b):
    return np.where(np.real(a) >= np.real(b), a, b)


def rmin(a, b):
    return np.where(np.real(a) <= np.real(b), a, b)


def tensors(case, y, u, du):
    """R, dR (3x3 fields) and velocity pieces from the dict of fields."""
    comp = CYL_R if case.cyl else PLANE_R
    shape = y.shape + (3, 3)
    R = np.zeros(shape, dtype=complex)
    dR = np.zeros(shape, dtype=complex)
    for name, (i, j) in comp.items():
        if name in u:
            R[..., i, j] = R[..., j, i] = u[name]
            dR[..., i, j] = dR[..., j, i] = du[name]
    G = np.zeros(shape, dtype=complex)          # G_ij = dU_i/dx_j
    M = np.zeros((3, 3))
    M[0, 1], M[1, 0] = 2 * case.omega, -2 * case.omega
    zero = np.zeros(y.shape, dtype=complex)
    if case.cyl:
        V = u.get("V", zero)
        dV = du.get("V", zero)
        G[..., 1, 0] = dV
        G[..., 0, 1] = -V / y
        G[..., 2, 0] = du.get("U", zero)
        conv = (V / y)[..., None, None] * LAM
    else:
        G[..., 0, 1] = du["U"]
        conv = 0.0
    A = -G + M - conv
    S = 0.5 * (G + np.swapaxes(G, -1, -2))
    W = 0.5 * (G - np.swapaxes(G, -1, -2)) - 0.5 * M
    return R, dR, G, A, S, W


def lam_op(X):
    return LAM @ X + X @ LAM.T


def terms(case, y, u, du, drive):
    """F0 (multiplies the test function) and F1 (multiplies its derivative) for every field."""
    nu = case.nu
    R, dR, G, A, S, W = tensors(case, y, u, du)
    I = np.eye(3)
    k = 0.5 * np.trace(R, axis1=-1, axis2=-2)
    dk = 0.5 * np.trace(dR, axis1=-1, axis2=-2)
    s, ds = u["s"], du["s"]
    om = 1.0 / s**2
    d = wall_distance(case, y)

    # blending
    z1 = rmax(np.sqrt(k) / (CMU * om * d), 500.0 * nu / (om * d**2))
    cross = rmax(-2.0 * dk * ds / s, 0.0 * s)           # max(k' omega', 0)/omega
    CD = COEF["sigd"][1] * cross
    pos = np.real(CD) > 0
    z2 = np.where(pos, 4.0 * COEF["sigma"][1] * k / (np.where(pos, CD, 1.0) * d**2), 1e300)
    zeta = rmin(z1, z2)
    F1 = np.tanh(rmin(zeta, 50.0 + 0 * zeta) ** 4)
    c = {n: F1 * v[0] + (1.0 - F1) * v[1] for n, v in COEF.items()}

    P = -np.sum(R * G, axis=(-1, -2))
    eps = CMU * k * om
    a = R / k[..., None, None] - (2.0 / 3.0) * I
    aa = a @ a
    II = np.trace(aa, axis1=-1, axis2=-2)
    rootII = np.sqrt(II + 1e-30)
    aS = a @ S + S @ a
    trS = np.sum(a * S, axis=(-1, -2))
    aW = a @ np.swapaxes(W, -1, -2)

    def t(x):
        return x[..., None, None]

    Pi = (-t(c["C1"] * eps + c["C1s"] * P) * a
          + t(c["C2"] * eps) * (aa - t(II) * I / 3.0)
          + t((c["C3"] - c["C3s"] * rootII) * k) * S
          + t(c["C4"] * k) * (aS - (2.0 / 3.0) * t(trS) * I)
          + t(c["C5"] * k) * (aW + np.swapaxes(aW, -1, -2)))
    prod = A @ R + R @ np.swapaxes(A, -1, -2)
    src = prod + Pi - t((2.0 / 3.0) * eps) * I

    cD = c["D"] / CMU / om
    F0, Fd = {}, {}
    if case.cyl:
        LR = lam_op(R) / y[..., None, None]
        Drr = nu + cD * R[..., 0, 0]
        Drt = cD * R[..., 0, 1]
        Dtt = nu + cD * R[..., 1, 1]
        Tr = t(Drr) * dR + t(Drt) * LR
        Tt = t(Drt) * dR + t(Dtt) * LR
        S0 = src * y[..., None, None] + lam_op(Tt)
        S1 = -Tr * y[..., None, None]
        comp, metric = CYL_R, y
    else:
        Dyy = nu + cD * R[..., 1, 1]
        S0 = src
        S1 = -t(Dyy) * dR
        comp, metric = PLANE_R, np.ones_like(y)
    for name, (i, j) in comp.items():
        if name in u:
            F0[name], Fd[name] = S0[..., i, j], S1[..., i, j]

    Gam = nu + c["sigma"] * k * s**2
    F0["s"] = metric * (-3.0 * Gam * ds**2 / s - c["alpha"] * P * s / (2.0 * k) + c["beta"] / (2.0 * s)
                        - c["sigd"] * s**2 * rmax(-dk * ds, 0.0 * s))
    Fd["s"] = -metric * Gam * ds

    if "U" in u:
        force = drive if case.drive == "U" else case.G
        shear = R[..., 2, 0] if case.cyl else R[..., 0, 1]
        F0["U"] = metric * (force + 0 * s)
        Fd["U"] = -metric * (nu * du["U"] - shear)
    if "V" in u:
        force = drive if case.drive == "V" else case.K
        F0["V"] = y * (force + 0 * s)
        Fd["V"] = -y**2 * (nu * (du["V"] - u["V"] / y) - R[..., 0, 1])
    return F0, Fd


def mass_weight(case, name, y):
    if not case.cyl:
        return np.ones_like(y)
    return y**2 if name == "V" else y


# ---------------------------------------------------------------- discrete problem
class Problem:
    def __init__(self, case, mesh):
        self.case, self.mesh = case, mesh
        self.names = case.fields
        self.nf = len(self.names)
        self.N = self.nf * mesh.n
        self.has_drive = bool(case.drive)
        self.ntot = self.N + int(self.has_drive)
        self._pattern()
        self._constraints()
        self._mass()
        self._bulk()

    def idx(self, name, node):
        return node * self.nf + self.names.index(name)

    def _pattern(self):
        m = self.mesh
        nloc = m.p + 1
        dofs = m.conn[:, None, :] * self.nf + np.arange(self.nf)[None, :, None]   # (ne, nf, nloc)
        self.dofs = dofs
        rows = np.broadcast_to(dofs[:, :, None, :, None], (m.ne, self.nf, self.nf, nloc, nloc))
        cols = np.broadcast_to(dofs[:, None, :, None, :], (m.ne, self.nf, self.nf, nloc, nloc))
        self.rows, self.cols = rows.ravel(), cols.ravel()

    def _constraints(self):
        """Z maps free unknowns to all unknowns; lift holds the prescribed values."""
        case, n = self.case, self.mesh.n
        fixed = {}
        lo, hi = 0, n - 1
        for end, node in (("lo", lo), ("hi", hi)):
            if end in case.walls:
                for name in self.names:
                    fixed[self.idx(name, node)] = 0.0
        tie = None
        if case.flow == "channel":
            fixed[self.idx("uv", hi)] = 0.0
        if case.flow == "couette":
            fixed[self.idx("U", hi)] = 1.0
        if case.flow in ("pipe", "rotating_pipe"):
            for name in ("V", "rt", "rz", "tz"):
                if name in self.names:
                    fixed[self.idx(name, lo)] = 0.0
            tie = (self.idx("tt", lo), self.idx("rr", lo))     # slave, master
        lift = np.zeros(self.ntot)
        for i, v in fixed.items():
            lift[i] = v
        col_of = -np.ones(self.ntot, dtype=int)
        free = [i for i in range(self.ntot) if i not in fixed and (tie is None or i != tie[0])]
        col_of[free] = np.arange(len(free))
        r = list(free)
        cc = list(range(len(free)))
        if tie is not None:
            r.append(tie[0])
            cc.append(col_of[tie[1]])
        self.Z = sp.csr_matrix((np.ones(len(r)), (r, cc)), shape=(self.ntot, len(free)))
        self.free = np.array(free)
        self.lift = lift

    def _mass(self):
        m = self.mesh
        rows, cols, vals = [], [], []
        for f, name in enumerate(self.names):
            w = m.wq * mass_weight(self.case, name, m.xq)
            Me = np.einsum("eq,qi,qj->eij", w, m.B, m.B)
            d = self.dofs[:, f, :]
            rows.append(np.broadcast_to(d[:, :, None], Me.shape).ravel())
            cols.append(np.broadcast_to(d[:, None, :], Me.shape).ravel())
            vals.append(Me.ravel())
        M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                          shape=(self.ntot, self.ntot))
        self.M = (self.Z.T @ M @ self.Z).tocsc()

    def _bulk(self):
        """Row c with c.x = bulk velocity."""
        self.bulk = np.zeros(self.ntot)
        if not self.has_drive:
            return
        case, m = self.case, self.mesh
        if case.cyl:
            w = m.wq * m.xq
            total = 0.5 * (case.y1**2 - case.y0**2)
        else:
            w = m.wq
            total = case.y1 - case.y0
        ce = np.einsum("eq,qi->ei", w, m.B) / total
        np.add.at(self.bulk, self.dofs[:, self.names.index(case.drive), :], ce)

    # -- evaluation
    def quad_fields(self, x):
        m = self.mesh
        u, du = {}, {}
        for f, name in enumerate(self.names):
            v, dv = m.at_quad(x[:self.N][f::self.nf])
            u[name], du[name] = v.astype(complex), dv.astype(complex)
        return u, du

    def admissible(self, x):
        u, _ = self.quad_fields(x)
        comp = CYL_R if self.case.cyl else PLANE_R
        k = 0.5 * sum(u[n].real for n, (i, j) in comp.items() if i == j)
        return bool(np.all(u["s"].real > 0) and np.all(k > 0))

    def residual(self, x, jac=True):
        m, case = self.mesh, self.case
        u, du = self.quad_fields(x)
        drive = x[self.N] if self.has_drive else 0.0
        F0, F1 = terms(case, m.xq, u, du, drive)
        F = np.zeros(self.ntot)
        for f, name in enumerate(self.names):
            Fe = (np.einsum("eq,qi->ei", m.wq * F0[name].real, m.B)
                  + np.einsum("eq,eqi->ei", m.wq * F1[name].real, m.dB))
            np.add.at(F, self.dofs[:, f, :], Fe)
        if self.has_drive:
            F[self.N] = self.bulk @ x - 1.0
        if not jac:
            return F
        h = 1e-30
        nloc = m.p + 1
        vals = np.zeros((m.ne, self.nf, self.nf, nloc, nloc))
        phi = np.broadcast_to(m.B[None, :, :], m.dB.shape)
        for g, gname in enumerate(self.names):
            for deriv in (False, True):
                up, dup = dict(u), dict(du)
                if deriv:
                    dup[gname] = du[gname] + 1j * h
                    trial = m.dB
                else:
                    up[gname] = u[gname] + 1j * h
                    trial = phi
                G0, G1 = terms(case, m.xq, up, dup, drive)
                for f, name in enumerate(self.names):
                    c0 = m.wq * G0[name].imag / h
                    c1 = m.wq * G1[name].imag / h
                    if np.any(c0):
                        vals[:, f, g] += np.einsum("eq,qi,eqj->eij", c0, m.B, trial, optimize=True)
                    if np.any(c1):
                        vals[:, f, g] += np.einsum("eq,eqi,eqj->eij", c1, m.dB, trial, optimize=True)
        rows, cols, data = [self.rows], [self.cols], [vals.ravel()]
        if self.has_drive:
            D0, _ = terms(case, m.xq, u, du, drive + 1j * h)
            f = self.names.index(case.drive)
            col = np.zeros(self.ntot)
            np.add.at(col, self.dofs[:, f, :], np.einsum("eq,qi->ei", m.wq * D0[case.drive].imag / h, m.B))
            nz = np.nonzero(col)[0]
            rows.append(nz)
            cols.append(np.full(len(nz), self.N))
            data.append(col[nz])
            nz = np.nonzero(self.bulk)[0]
            rows.append(np.full(len(nz), self.N))
            cols.append(nz)
            data.append(self.bulk[nz])
        J = sp.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
                          shape=(self.ntot, self.ntot))
        return F, J

    # -- change measure
    def change(self, x, dx):
        X = x[:self.N].reshape(-1, self.nf)
        D = dx[:self.N].reshape(-1, self.nf)
        comp = CYL_R if self.case.cyl else PLANE_R
        kk = 0.5 * sum(X[:, self.names.index(n)] for n, (i, j) in comp.items() if i == j and n in self.names)
        out = 0.0
        for f, name in enumerate(self.names):
            if name == "s":
                den = np.abs(X[:, f]) + 1e-8 * np.abs(X[:, f]).max()
            elif name in ("U", "V"):
                den = max(np.abs(X[:, f]).max(), 1.0)
            else:
                den = np.abs(kk) + 1e-3 * np.abs(kk).max()
            out = max(out, float(np.max(np.abs(D[:, f]) / den)))
        if self.has_drive:
            out = max(out, abs(dx[self.N]) / (abs(x[self.N]) + 1e-12))
        return out


def solve(prob, x0, tol=1e-10, maxit=1500, dt0=0.05, verbose=False):
    """Pseudo-transient continuation.  Returns (x, converged, iterations, last change)."""
    x = x0.copy()
    x[prob.free] = x0[prob.free]
    dt = dt0
    last = np.inf
    for it in range(1, maxit + 1):
        F, J = prob.residual(x)
        Fr = prob.Z.T @ F
        Jr = (prob.Z.T @ J @ prob.Z).tocsc()
        A = (prob.M / dt - Jr).tocsc()
        dy = spl.splu(A).solve(Fr)
        dx = prob.Z @ dy
        if not np.all(np.isfinite(dx)):
            dt *= 0.25
            continue
        ch = prob.change(x, dx)
        trial = x + dx
        if ch > 0.6 or not prob.admissible(trial):
            dt *= 0.4
            if dt < 1e-9:
                return x, False, it, ch
            continue
        x = trial
        last = ch
        if verbose and it % 20 == 0:
            print(f"    it {it} dt {dt:.2e} change {ch:.2e}")
        if dt >= 1e5 and ch < tol:
            return x, True, it, ch
        dt = min(dt * (2.0 if ch < 0.15 else 1.0 if ch < 0.3 else 0.7), 1e9)
    return x, False, maxit, last


# ---------------------------------------------------------------- starts
def cumulative(yf, f):
    return np.concatenate(([0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(yf))))


def start_state(prob, factor):
    """SPEC start: nu_t = factor min(0.41 u_tau d, 0.09 u_tau L); U, V from a damped mixing-length momentum solve."""
    case, m = prob.case, prob.mesh
    nu, ut = case.nu, case.utau
    y = m.nodes
    L = case.y1 - case.y0 if len(case.walls) == 1 else 0.5 * (case.y1 - case.y0)
    beta = COEF["beta"][0]
    yf = np.unique(np.concatenate([np.linspace(y[i], y[i + 1], 40) for i in range(m.n - 1)]))
    yf_in = yf.copy()
    yf_in[0] += 1e-9 * L
    yf_in[-1] -= 1e-9 * L
    df = wall_distance(case, yf_in)
    nutf = factor * np.minimum(0.41 * ut * df, 0.09 * ut * L)
    nutm = nutf * (1.0 - np.exp(-df * ut / nu / 26.0)) ** 2
    ne = nu + nutm
    U = np.zeros_like(yf)
    V = np.zeros_like(yf)
    drive = 0.0
    if case.flow == "channel":
        U = cumulative(yf, case.G * (case.y1 - yf) / ne)
    elif case.flow == "couette":
        U = cumulative(yf, 1.0 / ne)
        U /= U[-1]
    elif case.flow == "rotating_channel":
        # nu_e U' = c - G y, with U(0) = U(2) = 0 and unit bulk
        c1, cy = cumulative(yf, 1.0 / ne), cumulative(yf, yf / ne)
        U = c1 * (cy[-1] / c1[-1]) - cy
        ub = np.trapezoid(U, yf) / (case.y1 - case.y0)
        drive = 1.0 / ub
        U *= drive
    elif case.flow in ("pipe", "rotating_pipe"):
        U = cumulative(yf, yf / 2.0 / ne)
        U = U[-1] - U
        ub = 2.0 * np.trapezoid(U * yf, yf)
        drive = 1.0 / ub
        U *= drive
    else:  # curved: nu_e r^3 (V/r)' = C - K r^2/2
        c1 = cumulative(yf, 1.0 / (ne * yf**3))
        c2 = cumulative(yf, 1.0 / (ne * yf))
        V = yf * (c1 * (c2[-1] / c1[-1]) - c2) * 0.5
        rc = 0.5 * (case.y0 + case.y1)
        ub = np.trapezoid(V * yf, yf) / (rc * (case.y1 - case.y0))
        drive = 1.0 / ub
        V *= drive

    dn = wall_distance(case, np.clip(y, case.y0 + 1e-12, case.y1 - 1e-12))
    inner = np.where(dn > 1e-9 * L, dn, 1e-9 * L)
    nut = factor * np.minimum(0.41 * ut * inner, 0.09 * ut * L)
    # the d^2 foot is made wide enough to be resolved by the first element, or its interpolant dips below zero
    h1 = min(m.nodes[m.conn[e, -1]] - m.nodes[m.conn[e, 0]] for e in (0, m.ne - 1))
    d1 = max(nu / (factor * 0.41 * ut), 4.0 * h1)
    k = ut**2 / 0.3 * (inner / d1) ** 2 / (1.0 + (inner / d1) ** 2)
    om = np.maximum(k / nut, 6.0 * nu / (beta * inner**2))
    vals = {n: np.zeros(m.n) for n in prob.names}
    vals["s"] = np.where(dn > 1e-9 * L, om**-0.5, 0.0)
    for n in ("uu", "vv", "ww", "rr", "tt", "zz"):
        if n in vals:
            vals[n] = (2.0 / 3.0) * k

    def shear(strain_twice):
        return np.clip(-nut * strain_twice, -0.6 * k, 0.6 * k)

    dUf = np.gradient(U, yf)
    if "U" in vals:
        vals["U"] = np.interp(y, yf, U)
    if "V" in vals:
        vals["V"] = np.interp(y, yf, V)
    if "uv" in vals:
        vals["uv"] = shear(np.interp(y, yf, dUf))
    if "rz" in vals:
        vals["rz"] = shear(np.interp(y, yf, dUf))
    if "rt" in vals:
        vals["rt"] = shear(np.interp(y, yf, np.gradient(V, yf) - V / np.maximum(yf, 1e-12)))
    x = np.zeros(prob.ntot)
    for f, n in enumerate(prob.names):
        x[:prob.N][f::prob.nf] = vals[n]
    if prob.has_drive:
        x[prob.N] = drive
    x[np.setdiff1d(np.arange(prob.ntot), prob.free)] = prob.lift[np.setdiff1d(np.arange(prob.ntot), prob.free)]
    if case.flow in ("pipe", "rotating_pipe"):
        x[prob.idx("tt", 0)] = x[prob.idx("rr", 0)]
    return x


def transfer(src, xs, dst):
    """Interpolate a state from one mesh to another of the same case."""
    ms, md = src.mesh, dst.mesh
    ref = lobatto_points(ms.p)
    lo = ms.nodes[ms.conn[:, 0]]
    hi = ms.nodes[ms.conn[:, -1]]
    e = np.clip(np.searchsorted(lo, md.nodes, side="right") - 1, 0, ms.ne - 1)
    xi = 2.0 * (md.nodes - lo[e]) / (hi[e] - lo[e]) - 1.0
    B, _ = lagrange(ref, xi)
    x = np.zeros(dst.ntot)
    for f in range(src.nf):
        v = xs[:src.N][f::src.nf]
        x[:dst.N][f::dst.nf] = np.einsum("ij,ij->i", B, v[ms.conn[e]])
    if dst.has_drive:
        x[dst.N] = xs[src.N]
    return x


# ---------------------------------------------------------------- outputs
def wall_stress(prob, x):
    """Wall shear tau = nu du/dn-type at each wall: (weak-form reaction, direct derivative), signed as d/dy."""
    case, m = prob.case, prob.mesh
    F = prob.residual(x, jac=False)
    name = "V" if case.flow == "curved_channel" else "U"
    out = {}
    for end in case.walls:
        node, e, qx, y = ((0, 0, -1.0, case.y0) if end == "lo" else (m.n - 1, m.ne - 1, 1.0, case.y1))
        metric = 1.0 if not case.cyl else (y**2 if name == "V" else y)
        react = F[prob.idx(name, node)] / metric * (1.0 if end == "lo" else -1.0)
        ref = lobatto_points(m.p)
        _, dB = lagrange(ref, np.array([qx]))
        nodes = m.nodes[m.conn[e]]
        deriv = dB[0] @ x[:prob.N][prob.names.index(name)::prob.nf][m.conn[e]] * 2.0 / (nodes[-1] - nodes[0])
        out[end] = (react, case.nu * deriv)
    return out


def outputs(prob, x):
    case, m = prob.case, prob.mesh
    tau = wall_stress(prob, x)
    nu = case.nu
    res, alt = {}, {}
    for store, i in ((res, 0), (alt, 1)):
        t = {end: abs(v[i]) for end, v in tau.items()}
        if case.flow == "channel":
            U = x[:prob.N][0::prob.nf]
            Uq, _ = m.at_quad(U)
            store["Ub_plus"] = float(np.sum(m.wq * Uq) / np.sqrt(t["lo"]))
        elif case.flow == "pipe" or case.flow == "rotating_pipe":
            store["lambda"] = float(8.0 * t["hi"])
        elif case.flow == "couette":
            store["Cf"] = float(2.0 * t["lo"])
        elif case.flow == "rotating_channel":
            store["Retau_unstable"] = float(np.sqrt(t["lo"]) / nu)
            store["Retau_stable"] = float(np.sqrt(t["hi"]) / nu)
        else:
            store["Cf_convex"] = float(2.0 * t["lo"])
            store["Cf_concave"] = float(2.0 * t["hi"])
    return res, alt


def diagnostics(prob, x):
    """max nu_t/nu and realisability of the stress tensor at all quadrature points."""
    u, du = prob.quad_fields(x)
    case = prob.case
    R = tensors(case, prob.mesh.xq, u, du)[0].real
    k = 0.5 * np.trace(R, axis1=-1, axis2=-2)
    nut = float(np.max(k * u["s"].real ** 2) / case.nu)
    kmax = k.max()
    ev = np.linalg.eigvalsh(R)
    rel = ev[..., 0] / k
    diag = np.min(np.stack([R[..., i, i] for i in range(3)]), axis=0)
    off = np.zeros_like(k)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        off = np.maximum(off, (R[..., i, j] ** 2 - R[..., i, i] * R[..., j, j]) / k**2)
    big = k > 1e-8 * kmax
    return {"nut_over_nu": nut, "min_normal_over_k": float(np.min(diag / k)),
            "min_eigen_over_k": float(rel.min()), "max_schwarz_excess_over_k2": float(off.max()),
            "violations": int(np.sum(big & (rel < -1e-10))), "points": int(k.size)}


# ---------------------------------------------------------------- laminar check
def laminar(flow, p, nel=20, order=4):
    """Momentum rows of the same residual and Jacobian with all stresses zero, against the exact solution."""
    case = make_case(flow, p)
    mesh = Mesh(case, nel, order)
    prob = Problem(case, mesh)
    name = "V" if flow == "curved_channel" else "U"
    x = np.zeros(prob.ntot)
    x[:prob.N][prob.names.index("s")::prob.nf] = 1.0
    keep = [prob.idx(name, n) for n in range(mesh.n)] + ([prob.N] if prob.has_drive else [])
    free = np.intersect1d(prob.free, keep)
    if flow == "couette":
        x[prob.idx("U", mesh.n - 1)] = 1.0
    # k = 0 makes the stress rows undefined; only the momentum rows (linear) are used
    with np.errstate(all="ignore"):
        for _ in range(2):
            F, J = prob.residual(x)
            x[free] -= spl.spsolve(J[free][:, free].tocsc(), F[free])
        got, _ = outputs(prob, x)
    return got, laminar_exact(flow, p, case)


def laminar_exact(flow, p, case):
    if flow == "channel":
        return {"Ub_plus": p["Re_tau"] / 3.0}
    if flow == "pipe":
        return {"lambda": 64.0 / p["Re_b"]}
    if flow == "rotating_pipe":
        return {"lambda": 64.0 / p["Re_b"]}
    if flow == "couette":
        return {"Cf": 2.0 / p["Re_c"]}
    if flow == "rotating_channel":
        r = np.sqrt(3.0 * p["Re_b"])
        return {"Retau_unstable": r, "Retau_stable": r}
    # curved: V = c r ln r + A r + B/r with c = -K/(2 nu); solve V(a) = V(b) = 0 for unit K-scale, then normalise
    a, b = case.y0, case.y1
    c = 1.0
    A, B = np.linalg.solve([[a, 1 / a], [b, 1 / b]], [-c * a * np.log(a), -c * b * np.log(b)])
    r, w = npleg.leggauss(60)
    r = a + 0.5 * (b - a) * (r + 1)
    w = 0.5 * (b - a) * w
    ub = np.sum(w * (c * r * np.log(r) + A * r + B / r) * r) / (0.5 * (a + b) * (b - a))
    c, A, B = c / ub, A / ub, B / ub

    def tau(x):
        V = c * x * np.log(x) + A * x + B / x
        dV = c * (np.log(x) + 1) + A - B / x**2
        return case.nu * (dV - V / x)

    return {"Cf_convex": float(2 * abs(tau(a))), "Cf_concave": float(2 * abs(tau(b)))}
