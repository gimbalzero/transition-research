"""Algebraic structure-based model (ASBM) of Langer & Reynolds (TF-85, 2003) for the 1-D benchmark's flows with one
strain plane.  Statement, readings and choices: reports/turbmom_ops/b1d/baseline_asbm.md (the page).  A comparison
column, not a reference model.  No frozen row is solved here: `solve` refuses one.

Not built: the rotating pipe (two strain planes).

Frame of the closure: x1 along the flow, x2 across the layer (y or r), x3 = x1 x x2.  `sig` = 2 S12, `om` = dU1/dx2 -
dU2/dx1 (= sig in a parallel flow; w' + w/r in curved flow, sig = w' - w/r), `wf` = frame vorticity (twice the frame's
angular velocity), positive where it destabilises a positive `sig`.

Numerics: finite volumes on nodes, closure of the momentum and diffusive fluxes at faces, of the sources at nodes
(second order, 3-point stencil).  Unknowns u (all nodes), ln k (nodes off walls), ln w2 (all nodes; at a wall it
follows from k = dk/dn = 0), and the scalars G (when a bulk or shear condition sets it) and u_tau (blocking length).
Pseudo-time marching to Newton.
"""
import json
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

ROOT = Path(__file__).resolve().parents[2]

# ------------------------------------------------------------------ constants (page, section 2.6)
A0, CB = 1.6, -1.0
B0, B1C, B2, B3 = 1.0, 100.0, 0.8, 1.0
P0, P1EXP = 1.3, 1.0
LPLUS = 23.0
CTAU, CEPS = 2.0, 0.3
CT, CP = 2.56 * CEPS, 1.73 * CEPS
CNU = 5.0 / 6.0
CL1, CL2 = 0.1, 20.0
ALPHA, SIGK, SIGW = 0.25, 1.0, 1.45
DIFF = 2.0  # reading R3 of the page
S3 = np.sqrt(3.0)

# readings of the page that a test may switch: not options of any result
# diff: reading R3; fexp: the power of (3 fd) in F (R4); ct_with_f: C_T, C_P proportional to F instead of constant
DEFAULTS = dict(diff=DIFF, fexp=1.0 / 6.0, ct_with_f=False)


# ------------------------------------------------------------------ structure model
def strained(sig, tau):
    """eq. 3.15 in closed form for plane strain: m = a11 = a22, d = a12 (signed), D = denominator."""
    s = 0.5 * np.abs(sig) * tau
    lo, hi = np.zeros_like(s), np.minimum(0.5, s / A0)
    q = np.minimum(s / (A0 + 2 * s * np.sqrt(2.0 / 3.0)), hi)
    for _ in range(60):  # Newton with bisection safeguard on q (A0 + 2 s sqrt(2/(3-4q^2))) = s
        root = np.sqrt(2.0 / (3.0 - 4.0 * q * q))
        g = q * (A0 + 2 * s * root) - s
        hi = np.where(g > 0, q, hi)
        lo = np.where(g <= 0, q, lo)
        dg = A0 + 2 * s * root + q * 2 * s * root * 4 * q / (3.0 - 4.0 * q * q)
        new = q - g / dg
        new = np.where((new > lo) & (new < hi), new, 0.5 * (lo + hi))
        new = np.where(g == 0, q, new)
        if np.all(np.abs(new - q) <= 2e-15):
            q = new
            break
        q = new
    m = 1.0 / (3.0 - 4.0 * q * q)
    D = A0 + 2 * s * np.sqrt(2 * m)
    return m, 0.5 * sig * tau * 2 * m / D, D


def rotated(sig, om, tau):
    """eqs. 3.16-3.23 with the final a in r (reading R1): homogeneous a11, a22, a33, a12."""
    m, d, D = strained(sig, tau)
    P = np.abs(om) * tau / D  # = |om/sig| d_abs/m
    small = P <= 1.0
    Pbig = np.maximum(P, 1.0)
    s2 = np.where(small, P, Pbig ** (-1.0 / 3.0))
    c2 = np.where(small, np.sqrt(np.clip(1 - P * P, 0, None)), -np.sqrt(np.clip(1 - Pbig ** (-2.0 / 3.0), 0, None)))
    half = d * np.sign(om) * s2
    return m + half, m - half, 1 - 2 * m, d * c2


def line1(ef, a2):
    """phi1, beta1, chi1 along eta_m = 1 (eqs. 3.46-3.48)."""
    A = np.maximum(1 - a2, 1e-12)
    Q = np.sqrt(np.clip(a2 - 1.0 / 3.0, 0, None))
    neg, big = ef < 0, ef > 1
    en = np.where(neg, ef, -1.0)
    eb = np.where(big, ef, 2.0)
    em = np.where(neg | big, 0.5, ef)
    phn = (en - 1) / (3 * en - 1)
    ben = 1 / (1 - B0 * en / A * (1 + Q))
    beb = 1 / (1 + B2 * (eb - 1) / A * eb * Q)
    chb = 1 - (1 - beb) * (eb - 1) / (A + eb - 1)
    chm = 0.5 + 0.5 * (1 - (1 - em) ** 2 / (1 + B1C * em / A))
    ph = np.where(neg, phn, np.where(big, (eb - 1) / (3 * eb - 1), 1 - em))
    be = np.where(neg, ben, np.where(big, beb, 1.0))
    ch = np.where(neg, 0.5 * ben, np.where(big, chb, chm))
    return ph, be, ch


def line0(ef, a2):
    """phi0, beta0, chi0 along eta_m = 0 (eqs. 3.50-3.55), even in eta_f (reading R7)."""
    A = np.maximum(1 - a2, 1e-12)
    Q = np.sqrt(np.clip(a2 - 1.0 / 3.0, 0, None))
    ef = np.abs(ef)
    low = ef <= S3 / 4
    z = np.where(low, ef, 0.0) ** 2 * 16.0 / 3.0
    eh = np.where(low, 1.0, ef)
    beh = 1 / (1 + B3 * (eh - S3 / 4) / A * eh * Q)
    ph = np.where(low, 0.145 * (z - z ** 9), (1 - beh) / 3)
    be = np.where(low, 1.0, beh)
    ch = np.where(low, -(0.342 * z + 0.658 * z ** 6), -beh)
    return ph, be, ch


def scalars(em, ef, a2):
    """phi*, beta*, chi* (eqs. 3.58-3.64, reading R2)."""
    inner = em <= 1.0
    emi = np.where(inner, em, 1.0)
    efi = np.where(inner, ef, 0.0)
    es = -emi + (4 / S3 + (2 - 4 / S3) * emi) * efi
    ph1, be1, ch1 = line1((es + 1) / 2, a2)
    ph0, be0, ch0 = line0(S3 * es / 4, a2)
    w2, w4 = emi ** 2, emi ** 4  # written so that eta_m = 1 takes the eta_m = 1 line exactly
    phi_i = ph0 * (1 - w2) + ph1 * w2
    bei = be0 * (1 - w2) + be1 * w2
    chi_i = ch0 * (1 - w4) + ch1 * w4
    pho, beo, cho = line1(ef, a2)
    g = 1 + (np.where(inner, 1.0, em) - 1) / np.maximum(1 - a2, 1e-12)
    return (np.where(inner, phi_i, 1 / 3 + (pho - 1 / 3) / g), np.where(inner, bei, beo / g),
            np.where(inner, chi_i, cho / g))


def closure(sig, om, wf, tau, psi):
    """Blocked stresses and structure.  psi = 1 - Phi.  Returns dict of r11, r22, r33, r12, fd, rdf, f12, and parts."""
    sig, om, tau, psi = np.broadcast_arrays(np.asarray(sig, float), om, np.asarray(tau, float), psi)
    a11, a22, a33, a12 = rotated(sig, om, tau)
    a2 = a11 ** 2 + a22 ** 2 + a33 ** 2 + 2 * a12 ** 2
    asig = np.maximum(np.abs(sig), 1e-200)
    par = (np.abs(om - sig) == 0)
    em = np.where(par, 1.0, np.abs(om) / asig)
    ef = np.clip(np.sign(om) * wf / asig, -1e30, 1e30)
    ef = np.where((om == 0) & (sig == 0), 0.0, ef)
    ps, be, cs = scalars(em, ef, a2)
    D = np.minimum(np.abs(em - ef), 1e30)
    A = 1 - a2
    q = np.sqrt(np.clip(1.5 * (a2 - 1.0 / 3.0), 0, None))
    phih = ps * (D * D / (D * D + A * A)) * (D * q / (D * q + P0 * A + 1e-300))
    chi = cs * (q * q) ** P1EXP
    gamh = be * np.sqrt(np.clip(2 * phih * (1 - phih) / (1 + chi), 0, None))
    # wall blocking
    Phi = 1 - psi
    Da2 = 1 - (2 - Phi) * a22 * Phi
    b11, b22, b33, b12 = a11 / Da2, psi ** 2 * a22 / Da2, a33 / Da2, psi * a12 / Da2
    phi = 1 + (phih - 1) * psi ** 2
    gam = gamh * psi
    # stresses (eq. 3.13 with b = e3 e3)
    u = 1 - phi

    def diag(a):
        return u * (1 - a) / 2 + phi * a + u * chi * ((1 - b33) / 2 - (1 + b33) * a / 2)

    M = (1 + chi * (1 - b33)) / 2
    sw = np.sign(om - wf)
    hel = gam * sw * M
    r11 = diag(b11) + 2 * b12 * hel
    r22 = diag(b22) - 2 * b12 * hel
    r33 = diag(b33) + u * chi * (2 * b33 - 1)
    r12 = u * (-b12 / 2) + phi * b12 - u * chi * (1 + b33) * b12 / 2 + (b22 - b11) * hel
    # dimensionality (eq. 3.12) and circulicity (eq. 3.14)
    c0, c1 = (1 - chi * (1 - b33)) / 2, (1 - chi * (1 + b33)) / 2
    d11, d22, d33, d12 = c0 - c1 * b11, c0 - c1 * b22, c0 - c1 * b33 + chi * (1 - 2 * b33), -c1 * b12
    f11, f22, f33, f12 = 1 - r11 - d11, 1 - r22 - d22, 1 - r33 - d33, -r12 - d12
    fd = f11 * d11 + f22 * d22 + f33 * d33 + 2 * f12 * d12
    # tr(r d f)
    x11, x12, x21, x22 = r11 * d11 + r12 * d12, r11 * d12 + r12 * d22, r12 * d11 + r22 * d12, r12 * d12 + r22 * d22
    rdf = x11 * f11 + x12 * f12 + x21 * f12 + x22 * f22 + r33 * d33 * f33
    return dict(r11=r11, r22=r22, r33=r33, r12=r12, fd=fd, rdf=rdf, f12=f12, d11=d11, d22=d22, d33=d33, d12=d12,
                a11=b11, a22=b22, a33=b33, a12=b12, phi=phi, chi=chi, beta=be, gam=gam, etam=em, etaf=ef, a2=a2)


# ------------------------------------------------------------------ frozen rows
def is_frozen(flow, inputs):
    """is what would be solved a frozen row?  By content, as tools/b1d_run_rows.py decides it."""
    frozen = json.loads((ROOT / "reports/turbmom_ops/b1d/frozen_inputs.json").read_text(encoding="utf-8"))
    given = dict(inputs)
    if "Re_D" in given:
        given.setdefault("Re_b", given["Re_D"])
    for f in frozen["wall"]:
        if f["flow"] != flow:
            continue
        need = {("Re_b" if k == "Re_D" else k): v for k, v in f["inputs"].items() if k != "note"}
        if all(k in given and abs(given[k] - v) <= 1e-9 * max(1.0, abs(v)) for k, v in need.items()):
            return True
    return False


# ------------------------------------------------------------------ cases
# inputs name the flow as frozen_inputs.json does, with values that are not rows
def case(flow, **p):
    """geometry and boundary conditions of one case (lengths, speeds in the units of solver_equations.md section 6).
    end: 'wall' (no slip for turbulence; `u` given), 'free' (wall for turbulence, zero shear), 'sym'."""
    c = dict(flow=flow, inputs=dict(p), m=0, y=(0.0, 1.0), ends=("wall", "sym"), u=(0.0, None), G=None, bulk=None,
             wf=0.0, V=0.0, mode="axial", bulk_weight="area")
    if flow in ("channel", "open_channel"):
        if "Re_tau" in p:
            c.update(nu=1.0 / p["Re_tau"], G=1.0, utau0=1.0)
        else:
            c.update(nu=1.0 / p["Re_b"] if flow == "open_channel" else 1.0 / p["Re_b"], bulk=1.0, utau0=0.055)
    elif flow == "pipe":
        c.update(m=1, ends=("sym", "wall"), u=(None, 0.0))
        if "Re_tau" in p:
            c.update(nu=1.0 / p["Re_tau"], G=2.0, utau0=1.0)
        else:
            c.update(nu=2.0 / p["Re_b"], bulk=1.0, utau0=0.055)
    elif flow == "annulus_axial":
        ri = p["alpha"] / (1 - p["alpha"])
        c.update(m=1, y=(ri, ri + 1.0), ends=("wall", "wall"), u=(0.0, 0.0), nu=1.0 / p["R_b"], bulk=1.0, utau0=0.06)
    elif flow == "couette":
        c.update(u=(0.0, 1.0), nu=1.0 / p["Re_c"], G=0.0, utau0=0.05)
    elif flow == "cp_kkh":
        c.update(y=(0.0, 2.0), ends=("wall", "wall"), u=(0.0, 1.0), nu=1.0 / p["Uw_delta_over_nu"],
                 G=p["minus_dP_dx_delta_over_rhoUw2"], utau0=0.05)
    elif flow == "cp_cpqs":
        c.update(y=(0.0, 2.0), ends=("wall", "wall"), u=(0.0, 1.0), nu=1.0 / p["Re_Uw_h_over_nu"], G=p["P"], utau0=0.05)
    elif flow == "cp_corenflos":
        c.update(ends=("wall", "wall"), u=(p["Re_w"] / p["Re_q"], 0.0), nu=1.0 / p["Re_q"], bulk=1.0, utau0=0.06)
    elif flow == "cp_cheng":
        c.update(y=(0.0, 2.0), ends=("wall", "free"), u=(0.0, None), nu=None, utau0=0.05)
    elif flow == "rotating_channel":
        c.update(y=(0.0, 2.0), ends=("wall", "wall"), u=(0.0, 0.0))
        if "Re_tau" in p:  # Ro = 2 Om h / U_b is not known beforehand: Ro_tau = 2 Om h / u_tau
            c.update(nu=1.0 / p["Re_tau"], G=1.0, wf=p["Ro_tau"], utau0=1.0)
        else:
            c.update(nu=1.0 / p["Re_b"], bulk=1.0, wf=p["Ro"], utau0=0.055)
    elif flow == "curved_channel":
        R = p["r_c_over_H"]
        c.update(m=1, y=(R - 0.5, R + 0.5), ends=("wall", "wall"), u=(0.0, 0.0), nu=1.0 / p["Re_b"], bulk=1.0,
                 mode="azimuthal", bulk_weight="rc", utau0=0.055)
    elif flow == "injection":
        Um = 1.0
        c.update(y=(0.0, 2.0), ends=("wall", "wall"), u=(0.0, 0.0), nu=2.0 * Um / p["Re_m"], bulk=Um,
                 V=p["v0_over_Um"] * Um, utau0=0.065)
    else:
        raise ValueError(f"cannot run: no statement for flow {flow!r}")
    if flow == "cp_cheng":  # Re = sqrt(Re_c^2 + Re_M^2), h = 1; the velocities are outcomes, nu sets the unit
        c.update(nu=1.0 / p["Re"], bulk=None, cheng=True)
    return c


def grid(c, n, stretch):
    """n intervals, clustered at walls (exponential map of each half, or of the whole layer with one wall)."""
    y0, y1 = c["y"]
    wall = [e != "sym" for e in c["ends"]]

    def side(x):  # 0..1 -> 0..1 clustered at 0
        return np.expm1(stretch * x) / np.expm1(stretch)

    if all(wall):
        x = np.linspace(0, 1, n + 1)
        half = np.where(x <= 0.5, 0.5 * side(np.minimum(2 * x, 1)), 1 - 0.5 * side(np.minimum(2 - 2 * x, 1)))
        return y0 + (y1 - y0) * half
    x = np.linspace(0, 1, n + 1)
    return y0 + (y1 - y0) * side(x) if wall[0] else y1 - (y1 - y0) * side(x)[::-1]


class Problem:
    def __init__(self, c, n, stretch=None, opts=None, source=None, phi_exact=None, wall_w2=None):
        self.c, self.n = c, n
        self.o = dict(DEFAULTS, **(opts or {}))
        nu_re = c["utau0"] / c["nu"] * (c["y"][1] - c["y"][0]) / (2 if all(e != "sym" for e in c["ends"]) else 1)
        self.stretch = stretch if stretch is not None else float(np.clip(np.log(max(nu_re, 2.0) / 3.0) + 1.0, 2.0, 8.0))
        y = self.y = grid(c, n, self.stretch)
        self.h = np.diff(y)
        self.yf = 0.5 * (y[1:] + y[:-1])
        m = c["m"]
        self.Af = self.yf ** m
        # cell volumes: exact integrals of r^m between faces
        edges = np.concatenate(([y[0]], self.yf, [y[-1]]))
        self.vol = np.diff(edges ** (m + 1)) / (m + 1)
        self.iswall = np.zeros(n + 1, bool)
        self.iswall[0] = c["ends"][0] != "sym"
        self.iswall[-1] = c["ends"][1] != "sym"
        self.wallidx = [i for i in (0, n) if self.iswall[i]]
        self.source = source  # manufactured sources: (u, k, w) callables at nodes
        self.phi_exact = phi_exact
        self.kset = ~self.iswall
        self.nglob = 0
        self.gG = c["G"] is None
        self.nglob += int(self.gG) + 1  # G (if unknown), u_tau
        self._psi_cache = {}

    # -- blocking -------------------------------------------------------
    def psi(self, utau):
        """1 - Phi at the nodes: L^2 (Phi'' + m Phi'/r) = Phi, Phi = 1 on walls, zero slope elsewhere."""
        if self.phi_exact is not None:
            return 1 - self.phi_exact(self.y)
        key = float(utau)
        if key in self._psi_cache:
            return self._psi_cache[key]
        L = LPLUS * self.c["nu"] / max(utau, 1e-12)
        n, h = self.n, self.h
        cond = self.Af / h * L * L
        main = -self.vol.copy()
        main[:-1] -= cond
        main[1:] -= cond
        rhs = -self.vol.copy()  # for psi = 1 - Phi: L^2 lap psi - psi = -1
        lo, up = cond.copy(), cond.copy()
        for i in self.wallidx:
            main[i], rhs[i] = 1.0, 0.0
            if i == 0:
                up[0] = 0.0
            else:
                lo[-1] = 0.0
        A = sp.diags([lo, main, up], [-1, 0, 1], shape=(n + 1, n + 1), format="csc")
        out = splu(A).solve(rhs)
        if len(self._psi_cache) > 4:
            self._psi_cache.clear()
        self._psi_cache[key] = out
        return out

    # -- unknown vector -------------------------------------------------
    def unpack(self, x):
        n1 = self.n + 1
        v = x[:3 * n1].reshape(n1, 3)
        u = v[:, 0]
        k = np.where(self.kset, np.exp(np.clip(v[:, 1], -200, 50)), 0.0)
        w2 = np.exp(np.clip(v[:, 2], -200, 80))
        glob = x[3 * n1:]
        G = glob[0] if self.gG else self.c["G"]
        utau = glob[-1]
        return u, k, w2, G, utau

    def rates(self, sig_, u, r):
        """sig and om at points of radius r where the velocity is u and its derivative sig_."""
        if self.c["mode"] == "axial":
            return sig_, sig_
        return sig_ - u / r, sig_ + u / r

    def parts(self, sig, om, k, w2, psi, lh, dlh):
        """length scale, dissipation, time scale and structure at a set of points (k > 0)."""
        nu = self.c["nu"]
        l2 = lh * lh / (1 + CL1) * (1 + CL1 / np.maximum(psi, 1e-12) ** 2) * (1 + CL2 * dlh * dlh)
        l = np.sqrt(l2)
        # eps depends on F, F on the structure, the structure on tau(eps): fixed point
        F = np.full_like(k, CEPS)
        for _ in range(40):
            eps = F * k ** 1.5 / l + nu * w2
            tau = np.sqrt((k / eps) ** 2 + CTAU ** 2 * nu / eps)
            S = closure(sig, om, self.c["wf"], tau, psi)
            Fn = CEPS * np.clip(3 * S["fd"], 1e-12, None) ** self.o["fexp"]
            done = np.max(np.abs(Fn - F)) < 1e-12
            F = Fn
            if done:
                break
        else:
            eps = F * k ** 1.5 / l + nu * w2
        eps = F * k ** 1.5 / l + nu * w2
        tau = np.sqrt((k / eps) ** 2 + CTAU ** 2 * nu / eps)
        S = closure(sig, om, self.c["wf"], tau, psi)
        S.update(l=l, F=F, eps=eps, tau=tau)
        return S

    def evaluate(self, x):
        u, k, w2, G, utau = self.unpack(x)
        psi = self.psi(utau)
        y, h, yf = self.y, self.h, self.yf
        lh = np.sqrt(k / w2)
        # faces
        kf = 0.5 * (k[1:] + k[:-1])
        wf2 = 0.5 * (w2[1:] + w2[:-1])
        psif = 0.5 * (psi[1:] + psi[:-1])
        du = np.diff(u) / h
        uf = 0.5 * (u[1:] + u[:-1])
        sigf, omf = self.rates(du, uf, yf)
        lhf = 0.5 * (lh[1:] + lh[:-1])
        dlhf = np.diff(lh) / h
        face = self.parts(sigf, omf, kf, wf2, psif, lhf, dlhf)
        # nodes (turbulence sources); wall nodes are not used
        dn = np.zeros_like(u)
        dlh = np.zeros_like(u)
        hm, hp = h[:-1], h[1:]
        for f, out in ((u, dn), (lh, dlh)):
            out[1:-1] = (hm ** 2 * (f[2:] - f[1:-1]) + hp ** 2 * (f[1:-1] - f[:-2])) / (hm * hp * (hm + hp))
        # symmetry ends
        for i, e in ((0, self.c["ends"][0]), (-1, self.c["ends"][1])):
            if e == "sym":
                dlh[i] = 0.0
                if self.c["u"][0 if i == 0 else 1] is None:
                    dn[i] = 0.0
                else:  # Couette centre: antisymmetric velocity
                    j, hh = (1, h[0]) if i == 0 else (-2, h[-1])
                    dn[i] = (u[j] - u[i]) / hh * (1 if i == 0 else -1)
        idx = self.kset
        r = np.where(y == 0, 1.0, y)
        sign_, omn = self.rates(dn, u, r)
        node = self.parts(sign_[idx], omn[idx], k[idx], w2[idx], psi[idx], lh[idx], dlh[idx])
        return dict(u=u, k=k, w2=w2, G=G, utau=utau, psi=psi, face=face, node=node, sigf=sigf, omf=omf,
                    signode=sign_, du=du, uf=uf)

    def residual(self, x):
        """rates of change (u), of ln k and ln w2, and the algebraic conditions."""
        e = self.evaluate(x)
        c, nu = self.c, self.c["nu"]
        u, k, w2, G, utau = e["u"], e["k"], e["w2"], e["G"], e["utau"]
        face, node = e["face"], e["node"]
        h, yf, m, vol, Af, y = self.h, self.yf, c["m"], self.vol, self.Af, self.y
        n = self.n
        kf = 0.5 * (k[1:] + k[:-1])
        R12 = 2 * kf * face["r12"]
        tauf = nu * e["sigf"] - R12  # total shear stress at faces
        src = self.source
        ru = np.zeros(n + 1)
        if c["mode"] == "axial":
            flux = Af * tauf
            ru[:-1] += flux
            ru[1:] -= flux
            ru += G * vol
            ru /= vol
            conv = np.zeros(n + 1)
            if c["V"] != 0:
                conv[1:-1] = c["V"] * (u[2:] - u[:-2]) / (h[1:] + h[:-1])
            ru -= conv
        else:  # (1/r^2) d(r^2 tau)/dr + G/r = 0
            flux = yf ** 2 * tauf
            ru[1:-1] = (flux[1:] - flux[:-1]) / (0.5 * (h[1:] + h[:-1])) / y[1:-1] ** 2 + G / y[1:-1]
        # diffusivities at faces
        Dt = self.o["diff"] * ALPHA * face["r22"] * np.sqrt(kf) * face["l"] / face["F"]
        idx = np.nonzero(self.kset)[0]

        def diffuse(f, sig_c):
            fl = Af * (nu + Dt / sig_c) * np.diff(f) / h
            out = np.zeros(n + 1)
            out[:-1] += fl
            out[1:] -= fl
            return out / vol

        conv_k = np.zeros(n + 1)
        conv_w = np.zeros(n + 1)
        if c["V"] != 0:
            conv_k[1:-1] = c["V"] * (k[2:] - k[:-2]) / (h[1:] + h[:-1])
            conv_w[1:-1] = c["V"] * (0.5 * w2[2:] - 0.5 * w2[:-2]) / (h[1:] + h[:-1])
        sig = e["signode"][idx]
        kk, ww = k[idx], w2[idx]
        Pk = -2 * kk * node["r12"] * sig
        rk = Pk - node["eps"] + diffuse(k, SIGK)[idx] - conv_k[idx]
        C0 = CT - 9 * node["rdf"] * CP
        if self.o["ct_with_f"]:
            C0 = C0 * node["F"] / CEPS
        rw = (ww * node["f12"] * sig - C0 * ww * np.sqrt(kk) / node["l"] - CNU * nu * ww / node["l"] ** 2
              + diffuse(0.5 * w2, SIGW)[idx] - conv_w[idx])
        if src is not None:
            su, sk, sw = src
            ru += su(y)
            rk = rk + sk(y[idx])
            rw = rw + sw(y[idx])
        R = np.zeros(3 * (n + 1) + self.nglob)
        Rv = R[:3 * (n + 1)].reshape(n + 1, 3)
        Rv[:, 0] = ru
        Rv[idx, 1] = rk / kk
        Rv[idx, 2] = 2 * rw / ww
        # velocity boundary rows
        for end, i in ((0, 0), (1, n)):
            if c["u"][end] is not None:
                Rv[i, 0] = c["u"][end] - u[i]
            elif c["ends"][end] == "sym":
                pass  # half cell balance: zero flux at the symmetry end
            else:  # zero shear wall (Cheng): half cell balance with tau = 0 there
                pass
        if c["mode"] == "azimuthal":
            for end, i in ((0, 0), (1, n)):
                Rv[i, 0] = c["u"][end] - u[i]
        # wall rows of turbulence: ln k unused; w2 = k''(0) from k = dk/dn = 0.  sqrt(k)/d is extrapolated to the wall
        # in its logarithm (second order, and positive whatever the iterate: a polynomial fit can return zero)
        for i in self.wallidx:
            j1, j2 = (1, 2) if i == 0 else (n - 1, n - 2)
            d1, d2 = abs(y[j1] - y[i]), abs(y[j2] - y[i])
            g1 = 0.5 * x[3 * j1 + 1] - np.log(d1)
            g2 = 0.5 * x[3 * j2 + 1] - np.log(d2)
            lw = np.log(2.0) + 2 * (d2 * g1 - d1 * g2) / (d2 - d1)
            Rv[i, 1] = -x[3 * i + 1]  # dummy
            Rv[i, 2] = lw - x[3 * i + 2]
            if src is not None:
                Rv[i, 2] += src[2](y[i:i + 1])[0]
        # scalar conditions
        pos = 3 * (n + 1)
        tw = self.wall_stress(e)
        area = {i: y[i] ** m for i in self.wallidx}
        mean_tw = sum(area[i] * abs(tw[i]) for i in self.wallidx) / sum(area.values())
        if self.gG:
            if c.get("cheng"):
                U2 = u[-1]
                um = np.sum(vol * u) / np.sum(vol)
                Rec, ReM = U2 / (2 * nu), (um - U2 / 2) / nu
                R[pos] = 1.0 - np.sqrt(Rec ** 2 + ReM ** 2) * nu
            else:
                if c["bulk_weight"] == "rc":
                    ub = np.trapezoid(u * y, y) / (0.5 * (y[0] + y[-1]) * (y[-1] - y[0]))
                else:
                    ub = np.sum(vol * u) / np.sum(vol)
                R[pos] = c["bulk"] - ub
            pos += 1
        R[pos] = (mean_tw - utau ** 2) / max(utau, 1e-6)
        return R

    def wall_stress(self, e):
        """wall shear stress (magnitude with sign of du/dn into the fluid), from the wall half cell's balance."""
        c, nu = self.c, self.c["nu"]
        kf = 0.5 * (e["k"][1:] + e["k"][:-1])
        tauf = nu * e["sigf"] - 2 * kf * e["face"]["r12"]
        y, yf, n = self.y, self.yf, self.n
        out = {}
        for i in self.wallidx:
            j = 0 if i == 0 else n - 1
            sgn = 1.0 if i == 0 else -1.0
            if c["mode"] == "axial":
                vol = self.vol[i]
                face = self.Af[j] * tauf[j]
                extra = e["G"] * vol
                if c["V"] != 0:
                    extra -= 0.0  # u = const on the wall: its half cell convection is V (u_1 - u_0)/2
                    extra -= c["V"] * 0.5 * abs(e["u"][1 if i == 0 else n - 1] - e["u"][i]) * sgn
                A = y[i] ** c["m"]
                out[i] = sgn * (face + sgn * extra) / A
            else:
                half = abs(yf[j] - y[i])
                out[i] = (yf[j] ** 2 * tauf[j] + sgn * e["G"] * y[i] * half) / y[i] ** 2 * sgn
        if c.get("cheng"):
            out[n] = 0.0
        return out


# ------------------------------------------------------------------ solver
def jacobian(P, x, R0):
    n1 = P.n + 1
    nv = 3 * n1
    rows, cols, vals = [], [], []
    node = np.arange(n1)
    for var in range(3):
        for col in range(3):
            sel = node[node % 3 == col]
            dx = np.zeros_like(x)
            ix = 3 * sel + var
            dx[ix] = 1e-7 * (np.maximum(np.abs(x[ix]), 1e-2) if var == 0 else 1.0)
            dR = P.residual(x + dx) - R0
            for off in (-1, 0, 1):
                nb = sel + off
                ok = (nb >= 0) & (nb < n1)
                for eq in range(3):
                    rows.append(3 * nb[ok] + eq)
                    cols.append(ix[ok])
                    vals.append(dR[3 * nb[ok] + eq] / dx[ix[ok]])
    J = sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nv, nv)).tocsc()
    C = np.zeros((len(x), P.nglob))  # columns of the scalars
    for j in range(P.nglob):
        dx = np.zeros_like(x)
        dx[nv + j] = 1e-7 * max(abs(x[nv + j]), 1e-3)
        C[:, j] = (P.residual(x + dx) - R0) / dx[nv + j]
    # rows of the scalar conditions (they depend on many unknowns)
    D = np.zeros((P.nglob, nv))
    probe = scalar_rows(P, x)
    D[:, probe[0]] = probe[1]
    return J, C[:nv], D, C[nv:]


def scalar_rows(P, x):
    """derivatives of the scalar conditions with respect to the node unknowns they use."""
    n = P.n
    nv = 3 * (n + 1)
    used = set()
    if P.gG:
        used.update(3 * np.arange(n + 1))  # bulk: all velocities
    for i in P.wallidx:
        for j in ((0, 1) if i == 0 else (n - 1, n)):
            used.update(range(3 * j, 3 * j + 3))
    used = np.array(sorted(used))
    R0 = P.residual(x)[nv:]
    D = np.zeros((P.nglob, len(used)))
    local = []
    for t, ix in enumerate(used):
        if P.gG and ix % 3 == 0 and not (ix // 3 <= 1 or ix // 3 >= n - 1):
            continue
        local.append((t, ix))
    for t, ix in local:
        dx = np.zeros_like(x)
        dx[ix] = 1e-7 * (max(abs(x[ix]), 1e-2) if ix % 3 == 0 else 1.0)
        D[:, t] = (P.residual(x + dx)[nv:] - R0) / dx[ix]
    if P.gG:  # interior velocities enter the bulk condition linearly (Cheng: through the mean)
        inner = [t for t, ix in enumerate(used) if ix % 3 == 0 and 1 < ix // 3 < n - 1]
        base = x.copy()
        e_u = base[0:nv:3]
        for t in inner:
            i = used[t] // 3
            D[0, t] = dbulk(P, e_u, i)
    return used, D


def dbulk(P, u, i):
    c, y, vol, nu = P.c, P.y, P.vol, P.c["nu"]
    if c.get("cheng"):
        U2 = u[-1]
        um = np.sum(vol * u) / np.sum(vol)
        Rec, ReM = U2 / (2 * nu), (um - U2 / 2) / nu
        return -ReM / np.sqrt(Rec ** 2 + ReM ** 2) * vol[i] / np.sum(vol)
    if c["bulk_weight"] == "rc":
        w = 0.5 * (y[i + 1] - y[i - 1]) * y[i] / (0.5 * (y[0] + y[-1]) * (y[-1] - y[0]))
        return -w
    return -vol[i] / np.sum(vol)


def initial(P, factor=1.0, utau=None):
    """the start of SPEC section 4 step 4 (page section 4)."""
    c, y, n = P.c, P.y, P.n
    nu = c["nu"]
    ut = utau or c["utau0"]
    walls = [y[i] for i in P.wallidx]
    d = np.min([np.abs(y - w) for w in walls], axis=0)
    L = (y[-1] - y[0]) / (2 if len(walls) == 2 else 1)
    nut = factor * np.minimum(0.41 * ut * d, 0.09 * ut * L)
    k = np.full(n + 1, ut ** 2 / 0.3)
    low = nut < nu
    if low.any() and (~low).any():
        d0 = np.min(d[~low])
        k = np.where(low, ut ** 2 / 0.3 * (d / d0) ** 2, k)
    nut = np.maximum(nut, 0.01 * nu)
    eps = 0.09 * k ** 2 / nut
    with np.errstate(divide="ignore", invalid="ignore"):
        l = CEPS * k ** 1.5 / eps
        w2 = k / l ** 2
    # near a wall the k equation needs w2 = k''(0) = 2 k/d^2; k/l^2 alone falls to zero there
    with np.errstate(divide="ignore", invalid="ignore"):
        w2 = np.fmax(w2, 2 * k / d ** 2)
    for i in P.wallidx:
        j = 1 if i == 0 else n - 1
        w2[i] = 2 * k[j] / (y[j] - y[i]) ** 2
    k_in = np.where(P.kset, k, 1.0)
    w2 = np.where(np.isfinite(w2) & (w2 > 0), w2, 1.0)
    # velocity: a log-law shape scaled to the boundary values
    if c["mode"] == "axial" and c["bulk"] is not None:
        u = np.full(n + 1, c["bulk"])
    else:
        u = np.zeros(n + 1)
    yp = d * ut / nu
    law = ut * np.where(yp < 11, yp, np.log(np.maximum(yp, 11)) / 0.41 + 5.2)
    u0, u1 = c["u"]
    if c["G"] is not None and c["G"] > 0 and c["mode"] == "axial":
        u = law
        if len(walls) == 2:
            s = (y - y[0]) / (y[-1] - y[0])
            u = u + (u0 or 0) * (1 - s) + (u1 or 0) * s
    elif c["flow"] == "couette":
        u = law / law[-1]
    elif c.get("cheng"):
        u = law * 0.7 + (y - y[0]) / (y[-1] - y[0]) * 0.3
    else:
        s = (y - y[0]) / (y[-1] - y[0])
        shape = law / np.max(law)
        u = (1.15 * shape if c["bulk"] is not None else 0 * shape)
        if len(walls) == 2:
            u = u + (u0 or 0) * (1 - s) * (1 - shape) + (u1 or 0) * s * (1 - shape)
    if u0 is not None:
        u[0] = u0
    if u1 is not None:
        u[-1] = u1
    x = np.zeros(3 * (n + 1) + P.nglob)
    v = x[:3 * (n + 1)].reshape(n + 1, 3)
    v[:, 0], v[:, 1], v[:, 2] = u, np.log(k_in), np.log(w2)
    v[~P.kset, 1] = 0.0
    if P.gG:
        x[-2] = ut ** 2 / L if c["mode"] == "axial" else ut ** 2
    x[-1] = ut
    return x


def iterate(P, x, tol=1e-9, maxit=600, dt0=None, verbose=False, uw=1.0):
    """pseudo-transient continuation on the rates, ending in Newton.  Returns (x, converged, iterations)."""
    nv = 3 * (P.n + 1)
    tflow = (P.y[-1] - P.y[0]) / max(P.c["utau0"], 1e-3)
    dt = dt0 or 0.002 * tflow
    time = np.zeros(nv)
    time[0::3], time[1::3], time[2::3] = 1.0, 1.0, 1.0
    time[0::3][[i for i, end in ((0, 0), (P.n, 1)) if P.c["u"][end] is not None]] = 0.0
    time[1::3][P.wallidx] = 0.0
    time[2::3][P.wallidx] = 0.0
    R = P.residual(x)

    def norm(x, R):
        e = P.unpack(x)
        us = max(np.max(np.abs(e[0])), 1e-3)
        a = np.max(np.abs(R[:nv:3])) * tflow / us
        b = max(np.max(np.abs(R[1:nv:3])), np.max(np.abs(R[2:nv:3]))) * tflow
        return a, b

    cap, history = 1.0, []
    for it in range(maxit):
        # r12 goes as sqrt|shear| where blocked at a shear zero; Newton then cycles x -> -x, half steps end it
        a, b = norm(x, R)
        history.append(a + b)
        if cap == 1.0 and len(history) > 30 and min(history[-10:]) > 0.5 * min(history[:-10]) and dt > 10 * tflow:
            cap = 0.5
        J, C, D, E = jacobian(P, x, R)
        A = sp.diags(time / dt) - J
        lu = splu(A.tocsc())
        # bordered system: [A, -C; D, E] [dx; dg] = [R; -Rg]
        Z = lu.solve(C)
        z = lu.solve(R[:nv])
        S = E + D @ Z
        dg = np.linalg.solve(S, -R[nv:] - D @ z)
        dv = z + Z @ dg
        step = np.concatenate((dv, dg))
        if not np.all(np.isfinite(step)):
            dt *= 0.2
            continue
        us = max(np.max(np.abs(x[:nv:3])), 1e-3)
        lim = max(np.max(np.abs(dv[1::3])), np.max(np.abs(dv[2::3])), 4 * np.max(np.abs(dv[0::3])) / us,
                  4 * abs(dg[-1]) / max(x[-1], 1e-3))
        # each logarithm moves by at most 1, so one stiff node does not stall the field; u and the scalars together
        common = min(1.0, us / (4 * max(np.max(np.abs(dv[0::3])), 1e-30)), max(x[-1], 1e-3) / (4 * max(abs(dg[-1]), 1e-30)))
        sv = dv * common
        sv[0::3] *= uw  # under-relaxation of the velocity (sqrt|shear| stress at a shear zero)
        sv[1::3], sv[2::3] = np.clip(dv[1::3], -1, 1), np.clip(dv[2::3], -1, 1)
        xn = x + cap * np.concatenate((sv, common * dg))
        xn[-1] = max(xn[-1], 0.3 * x[-1])
        Rn = P.residual(xn)
        if not np.all(np.isfinite(Rn)) or lim > 200:
            dt *= 0.3
            if dt < 1e-9 * tflow:
                return x, False, it
            continue
        x, R = xn, Rn
        change = max(lim, abs(dg[-1]) / x[-1])
        if verbose and it % 20 == 0:
            e = P.unpack(x)
            print(f"   it {it:4d} cap {cap} dt {dt / tflow:8.2e} step {lim:8.2e} res {norm(x, R)[0]:8.2e} {norm(x, R)[1]:8.2e} "
                  f"utau {e[4]:.5f} umax {e[0].max():.3f} kmax {e[1].max():.3e}")
        if change < tol and dt > 1e3 * tflow:
            return x, True, it + 1
        dt = dt * (2.0 if lim < 0.3 else 1.3 if lim < 1 else 0.8 if lim < 10 else 0.5)
        dt = min(dt, 1e8 * tflow)
    return x, False, maxit


def interpolate(P_from, x_from, P_to):
    """a solution on one grid as the start on another."""
    u, k, w2, _, utau = P_from.unpack(x_from)
    y0, y1 = P_from.y, P_to.y
    x = np.zeros(3 * (P_to.n + 1) + P_to.nglob)
    v = x[:3 * (P_to.n + 1)].reshape(P_to.n + 1, 3)
    v[:, 0] = np.interp(y1, y0, u)
    pos = P_from.kset
    lk = np.log(np.where(pos, k, 1.0))
    if pos.sum() > 2:
        v[:, 1] = np.interp(y1, y0[pos], lk[pos])
        for i in P_to.wallidx:
            j = 1 if i == 0 else P_to.n - 1
            j0 = 1 if i == 0 else P_from.n - 1
            d_new, d_old = abs(y1[j] - y1[i]), abs(y0[j0] - y0[0 if i == 0 else P_from.n])
            if d_new < d_old:  # k ~ d^2 below the old first node
                near = np.abs(y1 - y1[i]) < d_old
                near[i] = False
                v[near, 1] = lk[j0] + 2 * np.log(np.abs(y1[near] - y1[i]) / d_old)
    v[~P_to.kset, 1] = 0.0
    v[:, 2] = np.interp(y1, y0, np.log(w2))
    if P_to.gG:
        x[-2] = x_from[-2]
    x[-1] = utau
    return x


def outputs(P, x):
    e = P.evaluate(x)
    c, y, vol, nu = P.c, P.y, P.vol, P.c["nu"]
    u = e["u"]
    tw = P.wall_stress(e)
    ut = {i: np.sqrt(abs(tw[i])) for i in tw}
    ub = float(np.sum(vol * u) / np.sum(vol))
    if c["bulk_weight"] == "rc":
        ub = float(np.trapezoid(u * y, y) / (0.5 * (y[0] + y[-1]) * (y[-1] - y[0])))
    face = e["face"]
    with np.errstate(divide="ignore", invalid="ignore"):
        kf = 0.5 * (e["k"][1:] + e["k"][:-1])
        big = np.abs(e["sigf"]) > 1e-3 * np.max(np.abs(e["sigf"]))
        nut = -2 * kf * face["r12"] / np.where(e["sigf"] == 0, 1e-30, e["sigf"])
    out = dict(utau_mean=float(e["utau"]), G=float(e["G"]), ub=ub, nut_over_nu=float(np.max(nut[big]) / nu),
               utau={("lower" if i == 0 else "upper"): float(v) for i, v in ut.items()},
               u_end=float(u[-1]), u_max=float(u.max()))
    flow = c["flow"]
    if flow in ("channel", "open_channel", "pipe"):
        w = P.wallidx[0]
        out["Ub_plus"] = ub / ut[w]
        out["Re_tau"] = ut[w] / nu
        out["lambda"] = 8 * (ut[w] / ub) ** 2
        out["Cf"] = 2 * (ut[w] / ub) ** 2
    if flow == "couette":
        out["Cf"] = 2 * (ut[0] / 1.0) ** 2
        out["Re_tau"] = ut[0] / nu
    if flow == "rotating_channel":
        out["Retau_unstable"] = ut[0] / nu
        out["Retau_stable"] = ut[P.n] / nu
    if flow in ("annulus_axial", "curved_channel", "injection"):
        out["Cf_lower"] = 2 * (ut[0] / ub) ** 2
        out["Cf_upper"] = 2 * (ut[P.n] / ub) ** 2
    if flow.startswith("cp_"):
        out["Retau_lower"] = ut[0] * (y[-1] - y[0]) / 2 / nu
        if P.n in ut:
            out["Retau_upper"] = ut[P.n] * (y[-1] - y[0]) / 2 / nu
    return out


def solve(flow, n=200, factor=1.0, x0=None, opts=None, tol=1e-9, verbose=False, stretch=None, **inputs):
    """one grid.  Without x0 = (Problem, x) the SPEC start (factor 1 or 10) is solved on 100 intervals and carried up by
    doubling (a fine grid does not converge from the start itself).  An attempt that does not converge is repeated with
    the velocity under-relaxed (0.5, 0.25).  Returns dict with P, x, converged, iterations, out, path."""
    if is_frozen(flow, inputs):
        raise RuntimeError("refused: this is a frozen row; the ASBM column has no permission to solve rows")
    c = case(flow, **inputs)
    P = Problem(c, n, stretch=stretch, opts=opts)
    path = []

    def attempt(P, x):
        for uw in (1.0, 0.5, 0.25):
            y, ok, its = iterate(P, x, tol=tol, verbose=verbose, uw=uw)
            path.append((P.n, uw, ok, its))
            if ok:
                break
        return y, ok, its

    if x0 is None:
        levels = [n]
        while levels[0] > 100 and levels[0] % 2 == 0:
            levels.insert(0, levels[0] // 2)
        prev = None
        for m in levels:
            Q = P if m == n else Problem(c, m, stretch=P.stretch, opts=opts)
            x = initial(Q, factor) if prev is None else interpolate(prev[0], prev[1], Q)
            x, ok, its = attempt(Q, x)
            prev = (Q, x)
    else:
        x, ok, its = attempt(P, interpolate(x0[0], x0[1], P))
    return dict(P=P, x=x, converged=ok, iterations=its, out=outputs(P, x), path=path)
