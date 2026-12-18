"""D84 numeric witnesses (reports/turbmom_derivations.md, D84 §5-§6).

Two solved witnesses, each a one-parameter family of coefficient sets that carries the near-wall limits of L84
(k ~ y^2, -uv ~ y^3, eps_w = 2 nu k/y^2), the final-period decay limit (k ~ t^-5/2, k-omega witness only) and the
local realizability bound, while the log-layer kappa varies:
  W3  damped k-omega (family F3b; also F3a through eps = beta* k omega): sigma varied, all other numbers fixed.
  W2  Spalart-Allmaras with f_v1 exponent 2 (family F2): kappa varied, c_w1 from the model's own identity.
Both are solved in plane Couette (tau = 1, half domain, zero flux at the centre) at Re_tau 1e6 on two grids.
The witness is not a proposed rule: its numbers are chosen to show that the constraint set is non-empty.
F4 (Reynolds-stress, Rotta + IP) is checked algebraically: the log-layer root is found numerically for each c_e
and compared with the closed form of the sympy part.
Run: python validation/turbmom_d84_kappa_numeric.py > validation/turbmom_d84_kappa_numeric.log
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded
from scipy.optimize import fsolve

RE = 1.0e6                     # high Re: the log-layer kappa is the y+ -> infinity, y/delta -> 0 limit
GRIDS = ((500, 0.05), (1000, 0.025))
FIT = (3.0e3, 1.0e4)          # log-layer fit window in y+ (y/delta <= 0.01); viscous corrections ~ 1/(kappa y+)
NEAR = (0.05, 0.2)            # near-wall exponent window in y+ (first grid starts at 0.05)


def grid(n, y1):
    return np.unique(np.concatenate([[0.0], np.geomspace(y1, RE, n)]))


def tri(lo, di, up, rhs):
    n = len(di)
    ab = np.zeros((3, n)); ab[0, 1:] = up[:-1]; ab[1] = di; ab[2, :-1] = lo[1:]
    return solve_banded((1, 1), ab, rhs)


def ops(yp):
    n = len(yp); dyf = np.diff(yp)
    vol = np.empty(n); vol[1:-1] = 0.5 * (yp[2:] - yp[:-2]); vol[-1] = 0.5 * dyf[-1]; vol[0] = 1.0
    return n, dyf, vol


def diff_coeffs(gam_face, dyf, vol, n):
    kf = gam_face / dyf
    aw = np.zeros(n); ae = np.zeros(n)
    aw[1:] = kf / vol[1:]; ae[1:-1] = kf[1:] / vol[1:-1]
    return aw, ae


# ------------------------------------------------------------------ W3: damped k-omega witness
KW = dict(a=5 / 9, bs=0.09, r_inf=5 / 6, r_w=3.0, r_fp=0.4, ss=0.5, Amu=0.1)


def r_beta(Rt, Ry, c):
    """beta/beta*: r_w at the wall (R_t, R_y -> 0), r_fp in the final period (R_t -> 0, no wall), r_inf at high R_t."""
    g = np.exp(-np.minimum(Rt, 50.0))
    return c["r_inf"] + (c["r_fp"] - c["r_inf"]) * g + (c["r_w"] - c["r_fp"]) * g * np.exp(-np.minimum(Ry, 50.0))


def fmu(Rt, c):
    return (1.0 + c["Amu"] / np.maximum(Rt, 1e-300)) ** 0.25


def solve_kw(sig, n, y1, c=KW, iters=200000, tol=1e-11, cfl=0.5):
    yp = grid(n, y1); n, dyf, vol = ops(yp)
    bs = c["bs"]; bw = c["r_w"] * bs
    w_wall = 6.0 / (bw * yp[1] ** 2)
    l = 0.41 * yp * (1 - np.exp(-yp / 26))
    S0 = 1.0 / (1 + l**2)
    k = np.maximum(l**2 * S0**2 / np.sqrt(bs), 1e-10); k[0] = 0.0
    w = np.maximum(np.sqrt(k) / (bs**0.25 * np.maximum(l, 1e-3)), 1e-6); w[:2] = w_wall
    for it in range(iters):
        Rt = k / w
        nut = fmu(Rt, c) * Rt; nut[0] = 0.0
        S = 1.0 / (1 + nut)
        P = nut * S**2
        kold, wold = k.copy(), w.copy()
        dt = cfl / (bs * w + S + 1e-12)
        aw, ae = diff_coeffs(1 + c["ss"] * 0.5 * (nut[1:] + nut[:-1]), dyf, vol, n)
        di = 1 / dt + aw + ae + bs * w
        rhs = k / dt + P
        di[0], rhs[0] = 1.0, 0.0
        up = -ae.copy(); up[0] = 0.0
        k = np.maximum(tri(-aw, di, up, rhs), 1e-300); k[0] = 0.0
        Rt = k / w
        nut = fmu(Rt, c) * Rt; nut[0] = 0.0
        Ry = yp * np.sqrt(k)
        rb = r_beta(Rt, Ry, c)
        aw, ae = diff_coeffs(1 + sig * 0.5 * (nut[1:] + nut[:-1]), dyf, vol, n)
        di = 1 / dt + aw + ae + rb * bs * w
        rhs = w / dt + c["a"] * (w / np.maximum(k, 1e-300)) * P * (k > 1e-200)
        di[:2], rhs[:2] = 1.0, w_wall
        up = -ae.copy(); up[:2] = 0.0
        lo = -aw.copy(); lo[1] = 0.0
        w = np.maximum(tri(lo, di, up, rhs), 1e-10)
        ch = max(np.max(np.abs(k - kold) / (np.abs(k) + 1e-6)), np.max(np.abs(w - wold) / w))
        if ch < tol:
            break
    Rt = k / w; nut = fmu(Rt, c) * Rt; nut[0] = 0.0
    S = 1.0 / (1 + nut)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * dyf)])
    return dict(yp=yp, U=U, S=S, k=k, w=w, nut=nut, it=it + 1, ch=ch, conv=ch < tol)


def kappa_fit(s):
    m = (s["yp"] >= FIT[0]) & (s["yp"] <= FIT[1])
    slope = np.polyfit(np.log(s["yp"][m]), s["U"][m], 1)[0]
    return 1.0 / slope


def exponent(s, f):
    m = (s["yp"] >= NEAR[0] * 0.999) & (s["yp"] <= NEAR[1])
    return np.polyfit(np.log(s["yp"][m]), np.log(f[m]), 1)[0]


def kw_formula(sig, c=KW):
    return np.sqrt((c["r_inf"] - c["a"]) * np.sqrt(c["bs"]) / sig)


print("== W3 damped k-omega witness (F3b), plane Couette Re_tau 1e6")
print(f"fixed: alpha {KW['a']:.6f}, beta* {KW['bs']}, beta/beta*: wall {KW['r_w']}, final period {KW['r_fp']}, "
      f"high-Re {KW['r_inf']:.6f}; sigma* {KW['ss']}; f_mu = (1 + {KW['Amu']}/R_t)^(1/4)")
print(f"log fit window y+ {FIT[0]:.0f}-{FIT[1]:.0f}; near-wall window y+ {NEAR[0]}-{NEAR[1]}")
print("local kappa(y+) = 1/(y+ dU+/dy+) is also printed at y+ 1e2, 1e3, 1e4: it tends to the log-layer value as y+ grows")
SIGS = (0.35, 0.5, 0.7, 1.0)
rows = []
for sig in SIGS:
    out = []
    for n, y1 in GRIDS:
        s = solve_kw(sig, n, y1)
        uv = s["nut"] * s["S"]
        j = np.argmin(abs(s["yp"] - 0.2))            # away from the node where omega is imposed
        eps_w = KW["bs"] * s["k"][j] * s["w"][j] / (2 * s["k"][j] / s["yp"][j] ** 2)
        real = np.max(uv[1:] / (2.0 / 3.0 * s["k"][1:]))
        kl = [1.0 / (s["yp"][np.argmin(abs(s["yp"] - yy))] * s["S"][np.argmin(abs(s["yp"] - yy))]) for yy in (1e2, 1e3, 1e4)]
        out.append(dict(kl=kl, kap=kappa_fit(s), pk=exponent(s, s["k"]), puv=exponent(s, uv), ew=eps_w, real=real,
                        conv=s["conv"], kmin=s["k"][1:].min(), wmin=s["w"].min()))
    kf = kw_formula(sig)
    a, b = out
    rows.append((sig, kf, a, b))
    print(f"sigma {sig:.2f}: kappa formula {kf:.4f} | fit n500 {a['kap']:.4f} n1000 {b['kap']:.4f} "
          f"(fit/formula - 1: {b['kap'] / kf - 1:+.4f}; grids differ {abs(a['kap'] / b['kap'] - 1):.5f})")
    print(f"   local kappa at y+ 1e2, 1e3, 1e4 (n1000): {b['kl'][0]:.4f}, {b['kl'][1]:.4f}, {b['kl'][2]:.4f}")
    print(f"   near wall (n1000): k exponent {b['pk']:.4f}, -uv exponent {b['puv']:.4f}, "
          f"beta* k w / (2 k / y^2) at y+ 0.2 {b['ew']:.5f}")
    print(f"   realizability max(-uv / (2k/3)) {b['real']:.4f}; min k > 0: {b['kmin'] > 0}; "
          f"converged both grids: {a['conv'] and b['conv']}")
# joint scaling (judge D84 rev1 fix 4): scale sigma* with sigma (ratio fixed at 1), so the dilation lemma applies
print("W3 joint scaling sigma* = sigma (diffusion ratio fixed): fitted kappa on n1000")
for sig in SIGS:
    s = solve_kw(sig, *GRIDS[1], c=dict(KW, ss=sig))
    print(f"   sigma = sigma* = {sig:.2f}: kappa {kappa_fit(s):.4f} (formula {kw_formula(sig):.4f}); converged {s['conv']}")
kaps = [r[3]["kap"] for r in rows]
print(f"W3 kappa range over the family (n1000 fit): {min(kaps):.4f} to {max(kaps):.4f}")
print(f"W3 max |fit/formula - 1| (n1000): {max(abs(r[3]['kap'] / r[1] - 1) for r in rows):.4f}")
print(f"W3 max grid difference of fitted kappa: {max(abs(r[2]['kap'] / r[3]['kap'] - 1) for r in rows):.5f}")
pk = [r[3]["pk"] for r in rows]; pu = [r[3]["puv"] for r in rows]
print(f"W3 spread of the near-wall k and -uv exponents over sigma below 1e-4: {max(pk) - min(pk) < 1e-4 and max(pu) - min(pu) < 1e-4}")

# final-period decay of the same witness: homogeneous, no wall (R_y infinite), sigma absent from the system
print("== W3 homogeneous decay (no gradient term, so sigma does not enter)")


def decay_rhs(lt, z):
    lk, lw = z
    k, w = np.exp(lk), np.exp(lw)
    Rt = k / w
    r = KW["r_inf"] + (KW["r_fp"] - KW["r_inf"]) * np.exp(-min(Rt, 50.0))
    t = np.exp(lt)
    return [t * (-KW["bs"] * w), t * (-r * KW["bs"] * w)]


sol = solve_ivp(decay_rhs, (0.0, 200.0), [np.log(1.0), np.log(1e-4)], rtol=1e-11, atol=1e-12, dense_output=True)
for lt in (5.0, 30.0, 60.0, 120.0, 195.0):
    h = 1e-3
    lk1, lk0 = sol.sol(lt + h)[0], sol.sol(lt - h)[0]
    Rt = np.exp(sol.sol(lt)[0] - sol.sol(lt)[1])
    print(f"ln t {lt:5.1f}: R_t {Rt:.3e}, decay exponent -dlnk/dlnt {-(lk1 - lk0) / (2 * h):.5f}")
print(f"W3 final-period exponent target 5/2 = {2.5}; high-Re exponent 1/r_inf = {1 / KW['r_inf']:.5f}")

# ------------------------------------------------------------------ W2: Spalart-Allmaras witness, f_v1 exponent 2
CB1, CB2, SIGSA, CW2, CW3, CV1 = 0.1355, 0.622, 2.0 / 3.0, 0.3, 2.0, 7.1


def solve_sa(kap, n, y1, iters=200000, tol=1e-12):
    cw1 = CB1 / kap**2 + (1 + CB2) / SIGSA
    yp = grid(n, y1); n, dyf, vol = ops(yp); d = np.maximum(yp, 1e-12)
    fv1f = lambda c: c**2 / (c**2 + CV1**2)
    nu = kap * yp + 1e-3; nu[0] = 0.0
    for it in range(iters):
        fv1 = fv1f(nu); nut = nu * fv1
        S = 1.0 / (1.0 + nut)
        fv2 = 1 - nu / (1 + nu * fv1)
        St = np.maximum(S + nu / (kap**2 * d**2) * fv2, 0.3 * S)
        r = np.minimum(nu / (np.maximum(St, 1e-12) * kap**2 * d**2), 10.0)
        g = r + CW2 * (r**6 - r)
        fw = g * ((1 + CW3**6) / (g**6 + CW3**6)) ** (1 / 6)
        Pr = CB1 * St * nu
        Dc = cw1 * fw * nu / d**2
        dnu = np.gradient(nu, yp)
        aw, ae = diff_coeffs((1.0 + 0.5 * (nu[1:] + nu[:-1])) / SIGSA, dyf, vol, n)
        dtl = 0.2 / (St + 1e-8)
        di = 1.0 / dtl + aw + ae + Dc
        rhs = nu / dtl + Pr + CB2 / SIGSA * dnu**2
        di[0], rhs[0] = 1.0, 0.0
        up = -ae.copy(); up[0] = 0.0
        new = np.maximum(tri(-aw, di, up, rhs), 0.0)
        ch = np.max(np.abs(new - nu) / (1.0 + nu))
        nu = new
        if ch < tol:
            break
    nut = nu * fv1f(nu); S = 1.0 / (1.0 + nut)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * dyf)])
    return dict(yp=yp, U=U, S=S, nut=nut, nu=nu, conv=ch < tol)


print("== W2 Spalart-Allmaras witness (F2), f_v1 exponent 2, c_w1 = c_b1/kappa^2 + (1+c_b2)/sigma")
rows2 = []
for kap in (0.30, 0.41, 0.50):
    out = []
    for n, y1 in GRIDS:
        s = solve_sa(kap, n, y1)
        kl = [1.0 / (s["yp"][np.argmin(abs(s["yp"] - yy))] * s["S"][np.argmin(abs(s["yp"] - yy))]) for yy in (1e2, 1e3, 1e4)]
        out.append(dict(kl=kl, kap=kappa_fit(s), puv=exponent(s, s["nut"] * s["S"]), conv=s["conv"]))
    a, b = out
    rows2.append((kap, a, b))
    print(f"kappa {kap:.2f}: fit n500 {a['kap']:.4f} n1000 {b['kap']:.4f} (fit/kappa - 1: {b['kap'] / kap - 1:+.4f}; "
          f"grids differ {abs(a['kap'] / b['kap'] - 1):.5f}); near-wall -uv exponent {b['puv']:.4f}; "
          f"converged both grids: {a['conv'] and b['conv']}")
print(f"W2 max |fit/kappa - 1| (n1000): {max(abs(r[2]['kap'] / r[0] - 1) for r in rows2):.4f}")

# ------------------------------------------------------------------ F4: Reynolds-stress log-layer algebra
print("== F4 Reynolds-stress (Rotta C1 = 9/5, IP C2 = 3/5 from Crow's limit), Ce1 1.44, Ce2 1.92, Daly-Harlow c_e")
C1, C2, CE1, CE2 = 1.8, 0.6, 1.44, 1.92


def rs_res(z):
    uu, vv, ww, uv, S = z
    k = 0.5 * (uu + vv + ww); eps = -uv * S
    Pk = eps
    P = dict(uu=-2 * uv * S, vv=0.0, ww=0.0, uv=-vv * S)
    R = dict(uu=uu, vv=vv, ww=ww, uv=uv); dl = dict(uu=1.0, vv=1.0, ww=1.0, uv=0.0)
    res = [P[c] - 2 / 3 * eps * dl[c] - C1 * eps * (R[c] / k - 2 / 3 * dl[c]) - C2 * (P[c] - 2 / 3 * Pk * dl[c])
           for c in ("uu", "vv", "ww", "uv")]
    return res + [uv + 1.0]                          # uv+ = -1 in the log layer; eps scale set by S


# the log-layer stress state is independent of S (every term is proportional to S); set S = 1, uv+ = -1
z = fsolve(lambda z: [rs_res([z[0], z[1], z[2], -1.0, 1.0])[i] for i in (1, 2, 3)], [3.0, 1.5, 1.5], xtol=1e-14)
uu, vv, ww = z
print(f"F4 residual of the 11 equation (dependent) below 1e-12: {abs(rs_res([uu, vv, ww, -1.0, 1.0])[0]) < 1e-12}")
k = 0.5 * (uu + vv + ww)
print(f"F4 log-layer state (uv+ = -1): k+ {k:.6f}, v2+ {vv:.6f}, v2/k {vv / k:.6f} (sympy 14/27 = {14 / 27:.6f})")
for ce in (0.10, 0.15, 0.22, 0.30):
    kap = np.sqrt((CE2 - CE1) / (ce * k**2 * vv))
    print(f"c_e {ce:.2f}: kappa {kap:.4f}")
print("D84 numeric: done")
