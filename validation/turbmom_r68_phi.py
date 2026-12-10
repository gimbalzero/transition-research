"""Result 68: can phi = v'^2/k be predicted? Data-first test of stress-model predictors.

Rule committed in reports/turbmom_results/R68.md (c9b608e) before this script was run.
  1a  LRR-IP / Rodi weak-equilibrium ASM, thin shear, c1 1.8, c2 0.6 (channel also with Gibson-Launder echo, f = 1)
  1b  the same, integral form with measured normal strains
  2a  SSG weak equilibrium (homogeneous shear form, P/eps measured)
  2b  SSG integral form with measured normal strains and measured |b12|
  3   integral normal-stress budgets with MEASURED advection of each component (IP and SSG redistribution)
  4   class test: any monotone phi = f(X) within 10% of all five flows
  plus the integral u'^2, v'^2, w'^2 budgets per flow (redistribution inferred as residual).

    .venv/bin/python validation/turbmom_r68_phi.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import fsolve

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_round_wake_budget as R64  # noqa: E402
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_r66_amend1 as A1  # noqa: E402,F401  (imported per the task; its hats are not needed here)
from turbmom_unify_invariant import _tecplot_curves  # noqa: E402

LOG, OUT = [], {}
trap = R66.trap
TOL = 0.10
C1, C2 = 1.8, 0.6                                   # LRR-IP (Launder, Reece & Rodi 1975)
C1W, C2W = 0.5, 0.3                                 # Gibson & Launder 1978 wall echo
SSG = dict(C1=3.4, C1s=1.8, C2=4.2, C3=0.8, C3s=1.3, C4=1.25, C5=0.4)   # Speziale, Sarkar & Gatski 1991
S_PJ, S_RJ, S_PW = 0.100, 0.094, 0.085
I3 = np.eye(3)


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


# ------------------------------------------------------------------------------------------------ extra components
def plane_jet_u2(eta):
    """u'^2 of the Gutmark & Wygnanski plane jet on the R66 grid (small helper; R66's loader returns k and v'^2)."""
    blocks, cur = {}, None
    for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]
            blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    b = np.array(blocks["u'"])
    return np.interp(eta, b[:, 1], b[:, 2]) ** 2


def ml_u2(z):
    allc = _tecplot_curves(D / "free_shear_agard" / "SHL01_C01.dat")
    return np.mean([np.interp(z, c[:, 0], c[:, 1]) for c in allc[10:17]], axis=0)


# ------------------------------------------------------------------------------------------------ flows
def flows(nw, nj):
    """Per flow: grid x, weight w, profiles k, u2, v2, w2, |uv|, velocity-gradient components, and the integral
    k budget (P shear, normal-strain production, advection supply A, E) in each flow's similarity units."""
    F = {}
    # plane wake (asymptotic: no normal strain; uniform anisotropy from the W&M far-wake peaks)
    pk = R66.wm_peaks()
    eta = np.linspace(0, 4.0, nw)
    f, df, uv, k = R64.plane_wake(S_PW, eta, pk["k"], "A")
    mt = R64.wake_metrics(eta, f, df, uv, k, S_PW, "plane")
    F["plane wake"] = dict(x=eta, w=np.ones_like(eta), k=k, u2=k * pk["u2"] / pk["k"], v2=k * pk["v2"] / pk["k"],
                           w2=k * pk["w2"] / pk["k"], uv=uv, Uy=df, Ux=0 * eta, Vy=0 * eta, hoop=0 * eta,
                           adv=lambda q, e=eta: S_PW * trap(q, e), geom="plane", P_sh=mt["P"])
    # plane jet
    e, U, dU, uv, k, v2 = R66.plane_jet(nj)
    u2 = plane_jet_u2(e)
    Ux = S_PJ * (-0.5 * U - e * dU)
    F["plane jet"] = dict(x=e, w=np.ones_like(e), k=k, u2=u2, v2=v2, w2=2 * k - u2 - v2, uv=uv, Uy=dU, Ux=Ux,
                          Vy=-Ux, hoop=0 * e, adv=lambda q, e=e, U=U: 0.5 * S_PJ * trap(U * q, e), geom="plane",
                          P_sh=trap(uv * (-dU), e))
    # round jet (x, r, theta); R64 convention Lp = 0.094 on eta = r/r_1/2
    e, U, dU, uv, k, v2 = R66.round_jet(nj)
    eS = np.linspace(0, 0.25, nj)
    u2 = R64._round_fit("u^2", eS)
    w2 = R64._round_fit("w^2", eS)
    w = 2 * np.pi * e
    Ux = S_RJ * (-U - e * dU)
    rV = -np.concatenate([[0.0], np.cumsum(0.5 * ((Ux * e)[1:] + (Ux * e)[:-1]) * np.diff(e))])
    V = np.where(e > 0, rV / np.maximum(e, 1e-300), 0.0)
    hoop = np.where(e > 0, V / np.maximum(e, 1e-300), -0.5 * Ux[0])
    F["round jet"] = dict(x=e, w=w, k=k, u2=u2, v2=v2, w2=w2, uv=uv, Uy=dU, Ux=Ux, Vy=-Ux - hoop, hoop=hoop,
                          adv=lambda q, e=e, U=U, w=w: S_RJ * trap(U * q * w, e), geom="round",
                          P_sh=trap(uv * (-dU) * w, e), V=V)
    # mixing layer (Bell & Mehta, z of SHL01; growth S_ml = (d delta_m/dx)/delta_m,z, R66)
    z, U, dU, uv, k, v2 = R66.mixing_layer(nj)
    u2 = ml_u2(z)
    Uc = np.clip(U, 0, 1)
    dm = trap(Uc * (1 - Uc), z)
    Sml = R66.R_BM * (1 - R66.LAM) / (0.5 * (1 + R66.LAM)) / dm
    Ux = -Sml * z * dU
    F["mixing layer"] = dict(x=z, w=np.ones_like(z), k=k, u2=u2, v2=v2, w2=2 * k - u2 - v2, uv=uv, Uy=dU, Ux=Ux,
                             Vy=-Ux, hoop=0 * z,
                             adv=lambda q, z=z, U=U, S=Sml: -S * trap((R66.LAM / (1 - R66.LAM) + U) * q, z),
                             geom="plane", P_sh=trap(uv * np.abs(dU), z), Sml=Sml)
    for fl, d in F.items():
        x, w = d["x"], d["w"]
        I = lambda g, w=w, x=x: trap(g * w, x)  # noqa: E731
        d["I"] = I
        # normal-strain production of k: -(u2 Ux + v2 Vy + w2 hoop)
        d["P_n"] = I(-(d["u2"] * d["Ux"] + d["v2"] * d["Vy"] + d["w2"] * d["hoop"]))
        d["A"] = d["adv"](d["k"])
        d["P"] = d["P_sh"] + d["P_n"]
        d["E"] = d["P"] + d["A"]
        d["Ai"] = [d["adv"](d[c]) for c in ("u2", "v2", "w2")]      # supply of each normal stress (= 2x half)
        m = d["uv"] >= R66.MASK * d["uv"].max()
        IR = lambda g, w=w, x=x, m=m: trap(np.where(m, g * w, 0.0), x)  # noqa: E731
        d["phi_R"] = IR(d["v2"]) / IR(d["k"])
        d["phi_full"] = I(d["v2"]) / I(d["k"])
        d["pair_full"] = I(d["v2"] + d["w2"]) / (2 * I(d["k"]))
        d["pair_R"] = IR(d["v2"] + d["w2"]) / (2 * IR(d["k"]))
        d["a1_R"] = IR(d["uv"]) / IR(d["k"])
        d["b12"] = I(d["uv"]) / (2 * I(d["k"]))                        # magnitude, integral (k-weighted)
        d["b_meas"] = [I(d[c]) / (2 * I(d["k"])) - 1 / 3 for c in ("u2", "v2", "w2")]
        d["Wk_Wuv"] = trap(d["k"] * w, x) / d["k"].max() / (trap(d["uv"] * w, x) / d["uv"].max())
    return F


# ------------------------------------------------------------------------------------------------ models
def ssg_phi(b, S, W, P, eps, k=1.0):
    c = SSG
    II = float(np.sum(b * b))
    BW = b @ W.T
    return (-(c["C1"] * eps + c["C1s"] * P) * b + c["C2"] * eps * (b @ b - II / 3 * I3)
            + (c["C3"] - c["C3s"] * np.sqrt(II)) * k * S
            + c["C4"] * k * (b @ S + S @ b - 2 / 3 * np.sum(b * S) * I3)
            + c["C5"] * k * (BW + BW.T))


def ip_phi(b, Pij, P, eps):
    return -2 * C1 * eps * b - C2 * (Pij - 2 / 3 * P * I3)


def gl_echo(tau, Phi2, eps, k, n=np.array([0.0, 1.0, 0.0]), f=1.0):
    def refl(A):
        Ann = n @ A @ n
        An = A @ n
        return Ann * I3 - 1.5 * (np.outer(An, n) + np.outer(n, An))
    return f * (C1W * eps / k * refl(tau) + C2W * refl(Phi2))


def homog(model, x_target, normal=0.0):
    """Weak-equilibrium homogeneous shear (k = eps = 1): unknowns b11, b22, b12, sigma; P/eps = x_target.
    normal = dV/dy / dU/dy (plane strain with dU/dx = -dV/dy). Returns phi = v'^2/k, a1, sigma."""
    def G_of(sig):
        G = np.zeros((3, 3))
        G[0, 1] = sig
        G[1, 1] = normal * sig
        G[0, 0] = -normal * sig
        return G

    def unpack(z):
        b11, b22, b12, sig = z
        b = np.array([[b11, b12, 0], [b12, b22, 0], [0, 0, -b11 - b22]])
        return b, G_of(sig), sig

    def res(z):
        b, G, sig = unpack(z)
        tau = 2 * (b + I3 / 3)
        Pij = -(tau @ G.T + G @ tau)
        P = 0.5 * np.trace(Pij)
        S, W = 0.5 * (G + G.T), 0.5 * (G - G.T)
        if model == "IP":
            Phi = ip_phi(b, Pij, P, 1.0)
        elif model == "IPGL":
            Phi2 = -C2 * (Pij - 2 / 3 * P * I3)
            Phi = ip_phi(b, Pij, P, 1.0) + gl_echo(tau, Phi2, 1.0, 1.0)
        else:
            Phi = ssg_phi(b, S, W, P, 1.0)
        R = 2 * b * (P - 1.0) - (Pij - 2 / 3 * P * I3) - Phi
        return [R[0, 0], R[1, 1], R[0, 1], P - x_target]

    best = None
    for g in ([0.15, -0.1, -0.15, 3.0], [0.2, -0.15, -0.16, 5.0], [0.1, -0.05, -0.1, 1.5]):
        z, info, ier, _ = fsolve(res, g, full_output=True, xtol=1e-13)
        r = np.max(np.abs(res(z)))
        if ier == 1 and r < 1e-10 and z[3] > 0 and (best is None or r < best[1]):
            best = (z, r)
    if best is None:
        return dict(phi=np.nan, a1=np.nan, sigma=np.nan, res=np.nan)
    b, G, sig = unpack(best[0])
    return dict(phi=2 * (b[1, 1] + 1 / 3), a1=-2 * b[0, 1], sigma=sig, res=best[1])


def phi_1a(x):
    return (2 / 3) * (C1 - 1 + C2 * x) / (C1 - 1 + x)


def integral_model(d, model, adv):
    """Integral normal-stress equations with uniform anisotropy magnitudes, measured |b12| and strains.
    adv = 'rodi' (advection of tau_ii = (tau_ii/k) x advection of k) or 'meas' (measured shape of each component).
    Plane flows: unknowns b11, b22 from the 11 and 22 equations. Round jet: unknown b11 from the 11 equation, the
    cross-stream pair from trace-free b (b22 = b33 in II only), so the geometric triple terms never enter."""
    x, w, k = d["x"], d["w"], d["k"]
    s = -np.sign(d["Uy"])
    s[s == 0] = 1.0
    n = len(x)
    G = np.zeros((n, 3, 3))
    G[:, 0, 0], G[:, 0, 1], G[:, 1, 1], G[:, 2, 2] = d["Ux"], d["Uy"], d["Vy"], d["hoop"]
    Gt = np.transpose(G, (0, 2, 1))
    Sg, Wg = 0.5 * (G + Gt), 0.5 * (G - Gt)
    E, A = d["E"], d["A"]
    bm = d["b_meas"]
    alpha = [d["Ai"][i] / (2 * (bm[i] + 1 / 3) * A) if abs(A) > 0 else 1.0 for i in range(3)]

    def bfield(bd):
        B = np.zeros((n, 3, 3))
        for i in range(3):
            B[:, i, i] = bd[i]
        B[:, 0, 1] = B[:, 1, 0] = d["b12"] * s    # uv = 2k b12 has the sign of -dU/dy
        return B

    def eqs(bd):
        B = bfield(bd)
        tau = 2 * k[:, None, None] * (B + I3 / 3)
        Pij = -(tau @ Gt + G @ tau)
        Pint = np.array([[trap(Pij[:, i, j] * w, x) for j in range(3)] for i in range(3)])
        P = 0.5 * np.trace(Pint)
        b0 = B[n // 2] * 0 + np.diag(bd)
        b0[0, 1] = b0[1, 0] = -d["b12"]
        if model == "IP":
            Phi = -2 * C1 * E * np.diag(bd) - C2 * (Pint - 2 / 3 * P * I3)
        else:
            c = SSG
            II = float(np.sum(b0 * b0))
            kS = np.array([[trap(k * Sg[:, i, j] * w, x) for j in range(3)] for i in range(3)])
            bS = np.einsum("nik,nkj->nij", B, Sg)
            kbS = np.array([[trap(k * (bS[:, i, j] + bS[:, j, i]) * w, x) for j in range(3)] for i in range(3)])
            kbs_tr = trap(k * np.einsum("nij,nij->n", B, Sg) * w, x)
            BW = np.einsum("nik,njk->nij", B, Wg)
            kbW = np.array([[trap(k * (BW[:, i, j] + BW[:, j, i]) * w, x) for j in range(3)] for i in range(3)])
            Phi = (-(c["C1"] * E + c["C1s"] * P) * np.diag(bd) + c["C2"] * E * (b0 @ b0 - II / 3 * I3)
                   + (c["C3"] - c["C3s"] * np.sqrt(II)) * kS + c["C4"] * (kbS - 2 / 3 * kbs_tr * I3) + c["C5"] * kbW)
        lhs = [-2 * (bd[i] + 1 / 3) * A * (alpha[i] if adv == "meas" else 1.0) for i in range(3)]
        R = [lhs[i] - (Pint[i, i] - 2 / 3 * E) - Phi[i, i] for i in range(3)]
        return R, P

    if d["geom"] == "round":
        def f1(z):
            b11 = z[0]
            return [eqs([b11, -b11 / 2, -b11 / 2])[0][0]]
        b11 = fsolve(f1, [bm[0]], xtol=1e-13)[0]
        R, P = eqs([b11, -b11 / 2, -b11 / 2])
        return dict(pair=2 / 3 - b11, phi=np.nan, res=abs(R[0]), P_model=P)

    def f2(z):
        R, _ = eqs([z[0], z[1], -z[0] - z[1]])
        return [R[0], R[1]]
    z = fsolve(f2, [bm[0], bm[1]], xtol=1e-13)
    R, P = eqs([z[0], z[1], -z[0] - z[1]])
    return dict(phi=2 * (z[1] + 1 / 3), pair=2 / 3 - z[0], res=max(abs(R[0]), abs(R[1])), P_model=P,
                trace_res=abs(sum(R)))


# ------------------------------------------------------------------------------------------------ class test
def monotone_feasible(X, lo, hi):
    """Is there a monotone f with lo_i <= f(X_i) <= hi_i? (equal X must share one value). Returns (inc, dec)."""
    o = np.argsort(X, kind="stable")
    groups = []
    for i in o:
        if groups and abs(X[i] - groups[-1][0]) < 1e-12:
            g = groups[-1]
            groups[-1] = (g[0], max(g[1], lo[i]), min(g[2], hi[i]))
        else:
            groups.append((X[i], lo[i], hi[i]))
    if any(g[1] > g[2] for g in groups):
        return False, False

    def ok(gs):
        cur = -np.inf
        for _, a, b in gs:
            cur = max(cur, a)
            if cur > b:
                return False
        return True
    return ok(groups), ok([(g[0], -g[2], -g[1]) for g in groups])


# ------------------------------------------------------------------------------------------------ main
def run(nw, nj, stride, verbose):
    F = flows(nw, nj)
    ch = R66.channel_rows(stride)
    res = {}
    names = ["plane wake", "plane jet", "round jet", "mixing layer"]
    for fl in names:
        d = F[fl]
        x = d["P"] / d["E"]
        r = dict(phi_R=d["phi_R"], phi_full=d["phi_full"], pair_full=d["pair_full"], pair_R=d["pair_R"],
                 P_over_eps=x, P_over_eps_shear=d["P_sh"] / (d["P_sh"] + d["A"]), A_over_P=d["A"] / d["P"],
                 N_over_P=d["P_n"] / d["P"], a1_R=d["a1_R"], sigma=x / d["a1_R"], Wk_Wuv=d["Wk_Wuv"])
        r["1a"] = phi_1a(x)
        h = homog("SSG", x)
        r["2a"], r["2a_a1"], r["2a_sigma"], r["2a_res"] = h["phi"], h["a1"], h["sigma"], h["res"]
        hi = homog("IP", x)
        r["1a_check"] = hi["phi"]
        for mdl, tag in (("IP", "1b"), ("SSG", "2b")):
            o = integral_model(d, mdl, "rodi")
            r[tag], r[tag + "_pair"], r[tag + "_res"] = o["phi"], o["pair"], o["res"]
            o = integral_model(d, mdl, "meas")
            t3 = "3i" if mdl == "IP" else "3ii"
            r[t3], r[t3 + "_pair"], r[t3 + "_res"] = o["phi"], o["pair"], o["res"]
        # budgets (units of E): supply A_i, production P_ii, dissipation 2/3 E, redistribution = residual
        I = d["I"]
        Pii = [I(2 * d["uv"] * np.abs(d["Uy"]) - 2 * d["u2"] * d["Ux"]), I(-2 * d["v2"] * d["Vy"]),
               I(-2 * d["w2"] * d["hoop"])]
        Ai = d["Ai"]
        Phi = [2 / 3 * d["E"] - Ai[i] - Pii[i] for i in range(3)]
        r["budget"] = dict(A=[a / d["E"] for a in Ai], P=[p / d["E"] for p in Pii], Phi=[p / d["E"] for p in Phi],
                           sumPhi=sum(Phi) / d["E"], P_over_E=d["P"] / d["E"], A_over_E=d["A"] / d["E"])
        # effective IP return coefficient from the inferred Phi_22 (plane) / Phi_11 (all)
        phi_m = d["phi_full"]
        P22 = Pii[1]
        r["c1_eff_22"] = (Phi[1] - C2 * (2 / 3 * d["P"] - P22)) / (d["E"] * (2 / 3 - phi_m))
        b11 = d["b_meas"][0]
        r["c1_eff_11"] = (Phi[0] + C2 * (Pii[0] - 2 / 3 * d["P"])) / (-2 * d["E"] * b11)
        res[fl] = r
    for lab in ("channel Re950", "channel Re2000", "channel Re4200"):
        c = ch[lab]
        x = 1 / c["epsP_logmed"]
        r = dict(phi_R=c["v2k_logmed"], phi_full=c["v2k_logmed"], P_over_eps=x, A_over_P=0.0, N_over_P=0.0,
                 a1_R=c["a1_logmed"], sigma=x / c["a1_logmed"], Wk_Wuv=np.nan)
        r["1a"] = phi_1a(x)
        g = homog("IPGL", x)
        r["1aGL"], r["1aGL_a1"] = g["phi"], g["a1"]
        h = homog("SSG", x)
        r["2a"], r["2a_a1"], r["2a_sigma"], r["2a_res"] = h["phi"], h["a1"], h["sigma"], h["res"]
        r["1a_check"] = homog("IP", x)["phi"]
        for t in ("1b", "3i"):
            r[t] = r["1a"]
        for t in ("2b", "3ii"):
            r[t] = r["2a"]
        res[lab] = r
    res["_F"] = {fl: dict(E=F[fl]["E"], P=F[fl]["P"], P_sh=F[fl]["P_sh"], P_n=F[fl]["P_n"], A=F[fl]["A"],
                          b12=F[fl]["b12"], b_meas=F[fl]["b_meas"]) for fl in names}
    return res


def main():
    emit("Result 68: predictors of phi = v'^2/k (rule committed in R68.md, c9b608e)")
    emit(f"LRR-IP c1 {C1} c2 {C2}; GL c1' {C1W} c2' {C2W} (f = 1, log region); SSG {SSG}")
    emit(f"pass: |phi_pred/phi_meas - 1| <= {TOL}; channel = log-region medians (100 <= y+, y/h <= 0.3)")
    A = run(2001, 400, 2, False)
    B = run(4001, 800, 1, True)
    e, U, *_ = R66.round_jet(800)
    emit(f"round jet r_1/2 in xi units (r12) = {float(np.interp(-0.5, -U, np.linspace(0, 0.25/0.094, 800))):.4f}")
    flows_all = ["plane wake", "plane jet", "round jet", "mixing layer", "channel Re950", "channel Re2000",
                 "channel Re4200"]
    keys = ["1a", "1aGL", "1b", "2a", "2b", "3i", "3ii"]

    emit("\n== Inputs (fine grid; free shear integral over the full width, units of each flow) ==")
    for fl in flows_all[:4]:
        f = B["_F"][fl]
        emit(f"{fl:13s} P_shear {f['P_sh']:.5f}  P_normal {f['P_n']:+.6f} ({f['P_n']/f['P']:+.4f} P)  A {f['A']:+.5f}"
             f"  E {f['E']:.5f}  |b12| {f['b12']:.4f}  b_meas (11,22,33) " + ", ".join(f"{v:+.4f}" for v in f['b_meas']))
    emit("\n== Measured phi and scalar descriptors ==")
    emit(f"{'flow':15s} {'phi_R':>6s} {'phi_full':>8s} {'pair_R':>6s} {'pair_full':>9s} {'P/eps':>6s} {'sigma':>6s} {'A/P':>7s}"
         f" {'N/P':>8s} {'Wk/Wuv':>7s}")
    for fl in flows_all:
        r = B[fl]
        emit(f"{fl:15s} {r['phi_R']:6.3f} {r['phi_full']:8.3f} {r.get('pair_R', np.nan):6.3f} {r.get('pair_full', np.nan):9.3f} {r['P_over_eps']:6.3f}"
             f" {r['sigma']:6.3f} {r['A_over_P']:+7.3f} {r['N_over_P']:+8.4f} {r['Wk_Wuv']:7.3f}")

    emit("\n== Predictions (ratio pred/meas in brackets; 1a, 1aGL, 1b, 2a, 2b against phi_R; 3 against phi_full) ==")
    emit(f"{'flow':15s} " + " ".join(f"{k_:>14s}" for k_ in keys))
    verdict = {k_: True for k_ in keys}
    tab = {}
    for fl in flows_all:
        r = B[fl]
        cells = []
        for k_ in keys:
            v = r.get(k_, np.nan)
            if k_ == "1aGL" and not fl.startswith("channel"):
                v = r["1a"]                                    # echo vanishes away from walls
            if fl == "round jet" and k_ in ("1b", "2b", "3i", "3ii"):
                v = r[k_ + "_pair"]
                ref = r["pair_full"] if k_.startswith("3") else r["pair_R"]
            else:
                ref = r["phi_full"] if k_.startswith("3") else r["phi_R"]
            rat = v / ref
            ok = abs(rat - 1) <= TOL
            verdict[k_] &= bool(ok)
            tab[(fl, k_)] = (v, rat)
            cells.append(f"{v:6.3f}({rat:5.2f}){'*' if ok else ' '}")
        emit(f"{fl:15s} " + " ".join(f"{c:>14s}" for c in cells))
    emit("  (* = within 10%; round jet 1b/2b/3 predict the cross-stream pair (v'^2+w'^2)/2k)")
    emit("  checks: homogeneous IP solver vs closed form 1a: max |diff| = "
         f"{max(abs(B[fl]['1a_check'] - B[fl]['1a']) for fl in flows_all):.2e}; SSG residuals max "
         f"{max(B[fl]['2a_res'] for fl in flows_all):.1e}; integral-model residuals max "
         f"{max(B[fl].get(t + '_res', 0) for fl in flows_all[:4] for t in ('1b', '2b', '3i', '3ii')):.1e}")
    emit("  model-implied a1 (2a SSG; measured a1_R): " + ", ".join(
        f"{fl.replace('channel ', 'ch')} {B[fl]['2a_a1']:.3f}/{B[fl]['a1_R']:.3f}" for fl in flows_all))
    emit("  2a SSG shear parameter sigma (model) vs measured: " + ", ".join(
        f"{fl.replace('channel ', 'ch')} {B[fl]['2a_sigma']:.2f}/{B[fl]['sigma']:.2f}" for fl in flows_all))
    h = homog("SSG", 1.89)
    emit(f"  SSG homogeneous shear check at P/eps 1.89: b22 {h['phi'] / 2 - 1 / 3:+.4f}, b12 {-h['a1'] / 2:+.4f}, "
         f"Sk/eps {h['sigma']:.3f}")
    emit("  LRR-IP thin shear bound: phi_1a <= 2/3 (equality only at P = 0; c2 < 1): max over P/eps in [0, 10] = "
         f"{max(phi_1a(np.linspace(0, 10, 1001))):.4f}")
    emit("  v'^2/w'^2 (full width; round jet radial/azimuthal): " + ", ".join(
        f"{fl} {B[fl]['phi_full'] / (2 * B[fl]['pair_full'] - B[fl]['phi_full']):.2f}" for fl in flows_all[:4]))
    emit("  1aGL channel a1: " + ", ".join(f"{fl} {B[fl]['1aGL_a1']:.3f}" for fl in flows_all[4:]))

    emit("\n== Class test 4: any monotone phi = f(X) within 10% of all flows (5 flows; channel at 3 Re) ==")
    cls = {}
    for X, lab in (("P_over_eps", "X1 P/eps"), ("sigma", "X2 sigma = Sk/eps"), ("A_over_P", "X3 A/P"),
                   ("N_over_P", "X4 N/P"), ("Wk_Wuv", "X6 Wk/Wuv")):
        for sub, fls in (("all", flows_all), ("no ML", [f for f in flows_all if f != "mixing layer"]),
                         ("free shear", flows_all[:4])):
            xs = np.array([B[f][X] for f in fls])
            if np.any(np.isnan(xs)):
                emit(f"  {lab:20s} [{sub:10s}] undefined for the channel -> fails the channel row")
                cls[(X, sub)] = None
                continue
            ph = np.array([B[f]["phi_R"] for f in fls])
            inc, dec = monotone_feasible(xs, 0.9 * ph, 1.1 * ph)
            cls[(X, sub)] = inc or dec
            emit(f"  {lab:20s} [{sub:10s}] increasing {'feasible' if inc else 'infeasible'}, decreasing "
                 f"{'feasible' if dec else 'infeasible'}")
    emit("  X5 spread rate: undefined for the channel (and the flows' width definitions differ) -> fails")

    emit("\n== Integral normal-stress budgets (units of E; supply A_i, production P_ii, dissipation 2/3, "
         "redistribution Phi_ii = residual) ==")
    for fl in flows_all[:4]:
        b = B[fl]["budget"]
        emit(f"{fl:13s} P/E {b['P_over_E']:.3f} A/E {b['A_over_E']:+.3f} | " + " | ".join(
            f"{c}: A {b['A'][i]:+.3f} P {b['P'][i]:+.4f} Phi {b['Phi'][i]:+.3f}" for i, c in enumerate(("u2", "v2", "w2")))
            + f" | sum Phi {b['sumPhi']:+.1e}")
        emit(f"{'':13s} c1_eff (IP, from Phi_22) {B[fl]['c1_eff_22']:.2f}   from Phi_11 {B[fl]['c1_eff_11']:.2f}"
             "   (literature 1.8)")
    emit("  round jet: v and w rows include the geometric triple term 2<v w^2>/r (unmeasured) with opposite signs; "
         "their sum and the u row are exact")
    for lab in flows_all[4:]:
        emit(f"{lab}: log region, local equilibrium: Phi_22/eps = 2/3 (no production of v'^2, advection 0, "
             "diffusion neglected)")

    # resolution
    worst = 0.0
    for fl in flows_all:
        for k_ in keys + ["phi_R", "phi_full", "P_over_eps", "sigma", "A_over_P"]:
            a, b = A[fl].get(k_), B[fl].get(k_)
            if a is None or b is None or not np.isfinite(a) or not np.isfinite(b) or abs(b) < 1e-3:
                continue
            worst = max(worst, abs(a / b - 1))
    emit(f"\n== Resolution (wake 2001 -> 4001, jets/ML 400 -> 800, channel every 2nd -> every point) ==")
    emit(f"largest relative change: {100 * worst:.2f}% (criterion 2%) -> {'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")
    emit(f"  N/P worst-case absolute change: "
         f"{max(abs(A[f]['N_over_P'] - B[f]['N_over_P']) for f in flows_all):.1e}")

    emit("\n== Wake normal-strain bound (sensitivity; rule: asymptotically zero) ==")
    d = flows(4001, 800)["plane wake"]
    eta = d["x"]
    f = np.exp(-R64.LN2 * eta ** 2)
    for us in (0.05, 0.1):
        Ux = S_PW * us * (f + eta * np.gradient(f, eta))
        d2 = dict(d, Ux=Ux, Vy=-Ux)
        PN = trap(-(d["u2"] - d["v2"]) * Ux, eta)
        N = trap(-2 * d["v2"] * (-Ux), eta)
        emit(f"  u_s/U_inf {us}: P_normal/P {PN / d['P_sh']:+.4f}, P_22/E {N / d['E']:+.4f}")
        del d2

    emit("\n== Decisive ==")
    for k_ in keys:
        emit(f"  {k_:5s}: {'PASS' if verdict[k_] else 'FAIL'} (all five flows within 10%)")
    any4 = any(v for (X, sub), v in cls.items() if sub == "all" and v)
    emit(f"  class 4 (any monotone law in X1-X6, all flows): {'some X FEASIBLE' if any4 else 'none feasible'}")
    dec = any(verdict.values()) or any4
    emit(f"DECISIVE: {'PASS' if dec else 'FAIL'}")

    OUT.update(fine={fl: {k_: (v if not isinstance(v, dict) else v) for k_, v in B[fl].items()} for fl in flows_all},
               verdict=verdict, class4={f"{X}|{sub}": v for (X, sub), v in cls.items()}, resolution_worst=worst,
               decisive="PASS" if dec else "FAIL")
    p = Path(__file__).with_suffix("")
    p.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    p.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
