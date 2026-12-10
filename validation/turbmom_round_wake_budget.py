"""Result 64: is the self-similar round wake freely decaying turbulence? A-priori k-budget test on data.

Method (committed in reports/turbmom_results/R64.md before this script was run):
  self-similar scales u_s (centre deficit / centre velocity), L = half-width, xi = y/L.
  Wakes, linearised momentum balance with the measured shape f:  -uv/u0^2 = S xi f  (plane and round alike:
    U_inf du_d/dx = (1/r^j) d(r^j uv)/dr with u_d = u0 f(r/L), u0 ~ x^-(1+j)/3... gives r^j uv = -U_inf u0 L^(j+1)/x' ...
    -> -uv = S u0^2 xi f, S = (U_inf/u0) dL/dx; checked numerically below).
  nu_t = -uv/(dU/dy);  N = nu_t/(u_s L);  M = nu_t/(sqrt(k) L)  (core medians over |uv| >= 0.15 peak).
  Integral k budget (transport integrates to zero):  eps_int = P_int + A_int,  A_int = -d/dx (k flux)
    plane wake  A = S u0^3 ∫k^ dxi                       round wake  A = 2 S u0^3 L 2pi∫k^ eta deta
    plane jet   A = (1/2) L' u_s^3 ∫U^k^ dxi              round jet   A = L' u_s^3 L 2pi∫U^k^ eta deta
  L_eps = ∫k^1.5 dA / eps_int.
  Centreline eps of the round wake from the measured -5/3 range, E11 = C1 eps^(2/3) k1^(-5/3), C1 = 0.49.

    .venv/bin/python validation/turbmom_round_wake_budget.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
sys.path.insert(0, str(ROOT / "validation"))
from turbmom_unify_invariant import _round_fit  # noqa: E402  (HCG curve fits, Result 51 loader)

LOG = []
OUT = {}


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def trap(y, x):
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


def csv(name):
    return np.loadtxt(D / "round_wake_johansson2003" / name, delimiter=",", comments="#", dtype=object)


MASK = 0.15
C1 = 0.49           # one-sided longitudinal Kolmogorov constant (Pope 2000, eq. 6.243, C = 1.5)
CK = (1.0, 1.25, 1.5)
LN2 = np.log(2.0)

# ---------------------------------------------------------------------------------------- round wake
A_DISK, B_DISK = 1.14, 0.77
A_DNS, B_DNS = 0.84, 1.44


def f_c7(es):                      # es = r/delta*
    return (1 + 0.049 * es ** 2 + 0.128 * es ** 4) * np.exp(-0.345 * es ** 2 - 0.134 * es ** 4)


es_f = np.linspace(0, 6, 6001)
fs = f_c7(es_f)
R12 = float(np.interp(-0.5, -fs, es_f))          # r_1/2/delta*
prof_u = csv("u_rms_profile_disk.csv").astype(float)
umax = csv("u_rms_max.csv")


def round_wake(S, uscale, ck, eta):
    """Profiles on eta = r/r_1/2 for the round wake. uscale multiplies the disk u'/Uo profile."""
    f = f_c7(eta * R12)
    df = np.gradient(f, eta)
    uv = S * eta * f                                       # -uv/u0^2
    up = np.interp(eta * R12, prof_u[:, 0], prof_u[:, 3]) * uscale
    k = ck * up ** 2
    return f, df, uv, k


def plane_wake(S, eta, kpk, shape):
    f = np.exp(-LN2 * eta ** 2)
    df = np.gradient(f, eta)
    uv = S * eta * f
    if shape == "A":          # round-wake u'^2 shape in r/r_1/2, peak normalised
        s = np.interp(eta * R12, prof_u[:, 0], prof_u[:, 3]) ** 2
        s = s / s.max()
    else:                     # Gaussian of width 1.6 L
        s = np.exp(-LN2 * (eta / 1.6) ** 2)
    return f, df, uv, kpk * s


def wake_metrics(eta, f, df, uv, k, S, geom):
    j = 1 if geom == "round" else 0
    w = (2 * np.pi * eta) if j else np.ones_like(eta)
    nut = uv / np.maximum(-df, 1e-12)                      # nu_t/(u0 L)
    m = uv >= MASK * uv.max()
    N = float(np.median(nut[m]))
    M = float(np.median((nut / np.sqrt(np.maximum(k, 1e-12)))[m]))
    P = trap(uv * (-df) * w, eta)                          # /u0^3 (L^j)
    A = (2 * S if j else S) * trap(k * w, eta)
    eps = P + A
    Le = trap(k ** 1.5 * w, eta) / eps
    kc = float(k[0])
    q = float(np.sqrt(k.max())); kh = k / k.max()
    hat = dict(q=q, m=float(np.median((uv / S / np.maximum(-df, 1e-12) / np.sqrt(np.maximum(kh, 1e-12)))[m])),
               a=(2 if j else 1) * trap(kh * w, eta), b=P / S, g=trap(kh ** 1.5 * w, eta))
    return dict(hat=hat, N=N, M=M, P=P, A=A, eps=eps, P_over_eps=P / eps, A_over_eps=A / eps, A_over_P=A / P,
                Leps_over_L=Le, sqrtk_peak=float(np.sqrt(k.max())), sqrtk_axis=float(np.sqrt(kc)))


def jet_metrics(eta, U, dU, uv, k, Lp, geom):
    j = 1 if geom == "round" else 0
    w = (2 * np.pi * eta) if j else np.ones_like(eta)
    nut = uv / np.maximum(-dU, 1e-12)
    m = uv >= MASK * uv.max()
    N = float(np.median(nut[m]))
    M = float(np.median((nut / np.sqrt(np.maximum(k, 1e-12)))[m]))
    P = trap(uv * (-dU) * w, eta)
    A = (Lp if j else 0.5 * Lp) * trap(U * k * w, eta)
    eps = P + A
    Le = trap(k ** 1.5 * w, eta) / eps
    q = float(np.sqrt(k.max())); kh = k / k.max()
    hat = dict(q=q, m=float(np.median((nut / Lp / np.sqrt(np.maximum(kh, 1e-12)))[m])),
               a=(1 if j else 0.5) * trap(U * kh * w, eta), b=P / Lp, g=trap(kh ** 1.5 * w, eta))
    return dict(hat=hat, N=N, M=M, P=P, A=A, eps=eps, P_over_eps=P / eps, A_over_eps=A / eps, A_over_P=A / P,
                Leps_over_L=Le, sqrtk_peak=float(np.sqrt(k.max())), sqrtk_axis=float(np.sqrt(k[0])))


def plane_jet_profiles():
    blocks, cur = {}, None
    for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]
            blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    b = {kk: np.array(v) for kk, v in blocks.items()}
    xmax = min(b["U"][:, 1].max(), b["u'v'"][:, 1].max(), b["w'"][:, 1].max())
    eta = np.linspace(0, xmax, 400)
    U = np.interp(eta, b["U"][:, 1], b["U"][:, 2])
    U = U / U[0]
    uv = np.abs(np.interp(eta, b["u'v'"][:, 1], b["u'v'"][:, 2]))
    k = 0.5 * sum(np.interp(eta, b[c][:, 1], b[c][:, 2]) ** 2 for c in ("u'", "v'", "w'"))
    # light smoothing of the tabulated U before differentiating (5-point running mean)
    Us = np.convolve(np.pad(U, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    return eta, U, np.gradient(Us, eta), uv, k


def round_jet_profiles(S=0.094):
    xi = np.linspace(0, 0.25 / S, 400)          # r/(x-x0) = xi*S ; r_1/2 = 0.094 (x-x0)
    e = xi * S
    U = _round_fit("U", e)
    U = U / U[0]
    uv = np.abs(_round_fit("uv", e))
    k = 0.5 * (_round_fit("u^2", e) + _round_fit("v^2", e) + _round_fit("w^2", e))
    r12 = float(np.interp(-0.5, -U, xi))
    eta = xi / r12
    return eta, U, np.gradient(U, eta), uv, k


def main():
    emit("Result 64: a-priori k budget, round wake vs plane wake and jets (method committed in R64.md)")
    emit(f"Round-wake fit C7: r_1/2/delta* = {R12:.4f};  momentum check int f eta* d eta* = "
         f"{trap(fs * es_f, es_f):.4f} (paper: 1.026 with the eq. 1 normalisation)")
    S_disk = R12 * A_DISK / (3 * B_DISK)
    S_dns = R12 * A_DNS / (3 * B_DNS)
    emit(f"S (r_1/2 based): disk {S_disk:.3f}, DNS {S_dns:.3f}")
    umx = {s: np.array([float(r[2]) for r in umax if r[0] == s and float(r[1]) >= (110 if s == "disk" else 1000)])
           for s in ("disk", "dns")}
    emit(f"u'max/Uo in the similarity range: disk {umx['disk'].mean():.3f} (n={len(umx['disk'])}, sd "
         f"{umx['disk'].std():.3f}); DNS {umx['dns'].mean():.3f} (n={len(umx['dns'])}, sd {umx['dns'].std():.3f})")
    pk = prof_u[:, 3].max()
    sc_dns = umx["dns"].mean() / pk
    OUT["S_disk"], OUT["S_dns"] = S_disk, S_dns

    # --- numerical check of the momentum-balance stress on the round wake (finite differences in x)
    x = np.array([300.0, 300.0 * 1.001])
    r = np.linspace(0, 5, 2001)
    L = R12 * A_DISK * x ** (1 / 3)
    u0 = B_DISK * x ** (-2 / 3)
    ud = np.array([u0[i] * f_c7(r / (A_DISK * x[i] ** (1 / 3))) for i in range(2)])
    dudx = (ud[1] - ud[0]) / (x[1] - x[0])
    ruv = np.array([trap(dudx[:i + 1] * r[:i + 1], r[:i + 1]) for i in range(len(r))])   # U_inf = 1
    uv_num = -np.divide(ruv, r, out=np.zeros_like(r), where=r > 0)
    eta = r / L.mean()
    uv_an = S_disk * eta * f_c7(eta * R12) * u0.mean() ** 2
    i = np.argmax(uv_an)
    emit(f"Momentum-balance check (round wake, x/theta 300): peak -uv/u0^2 numerical {uv_num[i]/u0.mean()**2:.4f}"
         f" vs S eta f {uv_an[i]/u0.mean()**2:.4f}")

    eta = np.linspace(0, 4.0, 4001)
    rows = {}
    emit("")
    emit("== Per-flow quantities (u_s, L = half-width; k-budget eps_int = P + A) ==")
    hdr = (f"{'flow':38s} {'N':>6s} {'M':>6s} {'sqrtk_pk':>8s} {'A/P':>6s} {'P/eps':>6s} {'A/eps':>6s} "
           f"{'Leps/L':>7s}")
    emit(hdr)

    def show(name, d):
        rows[name] = d
        emit(f"{name:38s} {d['N']:6.3f} {d['M']:6.3f} {d['sqrtk_peak']:8.3f} {d['A_over_P']:6.2f} "
             f"{d['P_over_eps']:6.3f} {d['A_over_eps']:6.3f} {d['Leps_over_L']:7.3f}")

    for ck in CK:
        f, df, uv, k = round_wake(S_disk, 1.0, ck, eta)
        show(f"round wake disk S={S_disk:.3f} k/u'2={ck}", wake_metrics(eta, f, df, uv, k, S_disk, "round"))
    for ck in CK:
        f, df, uv, k = round_wake(S_dns, sc_dns, ck, eta)
        show(f"round wake DNS  S={S_dns:.3f} k/u'2={ck}", wake_metrics(eta, f, df, uv, k, S_dns, "round"))
    kpk = float(np.mean([0.5 * (r[1] + r[2] + r[3]) for r in
                         np.loadtxt(D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat") if r[0] > 400]))
    emit(f"(plane wake peak k/U0^2 = {kpk:.4f}, W&M x/theta > 400)")
    for S in (0.072, 0.085, 0.103):
        for shp in ("A", "B"):
            f, df, uv, k = plane_wake(S, eta, kpk, shp)
            show(f"plane wake S={S:.3f} k-shape {shp}", wake_metrics(eta, f, df, uv, k, S, "plane"))
    e, U, dU, uv, k = plane_jet_profiles()
    for Lp in (0.100, 0.110):
        show(f"plane jet G&W L'={Lp:.3f}", jet_metrics(e, U, dU, uv, k, Lp, "plane"))
    e, U, dU, uv, k = round_jet_profiles()
    show("round jet HCG L'=0.094", jet_metrics(e, U, dU, uv, k, 0.094, "round"))

    # --- collapse table: central representatives
    rep = {"round wake disk": f"round wake disk S={S_disk:.3f} k/u'2=1.25",
           "round wake DNS": f"round wake DNS  S={S_dns:.3f} k/u'2=1.25",
           "plane wake": "plane wake S=0.085 k-shape A",
           "plane jet": "plane jet G&W L'=0.100",
           "round jet": "round jet HCG L'=0.094"}
    emit("")
    emit("== Collapse across classes (central representatives; max/min over the five flows) ==")
    for q in ("N", "M", "Leps_over_L", "P_over_eps"):
        v = np.array([rows[rep[c]][q] for c in rep])
        emit(f"{q:12s} " + "  ".join(f"{c} {rows[rep[c]][q]:.3f}" for c in rep) + f"   max/min {v.max()/v.min():.2f}")
    # ranges over all brackets per flow
    emit("")
    emit("== Bracketed ranges (all c_k, S and k-shape variants) ==")
    for c, key in (("round wake disk", "round wake disk"), ("round wake DNS", "round wake DNS"),
                   ("plane wake", "plane wake"), ("plane jet", "plane jet"), ("round jet", "round jet")):
        sel = [d for n, d in rows.items() if n.startswith(key)]
        for q in ("P_over_eps", "Leps_over_L", "M"):
            v = [d[q] for d in sel]
            emit(f"  {c:16s} {q:12s} {min(v):.3f} - {max(v):.3f}")

    # --- hypothesis tests
    emit("")
    emit("== Hypothesis tests (criteria declared in R64.md) ==")
    rw = [d for n, d in rows.items() if n.startswith("round wake")]
    pw = [d for n, d in rows.items() if n.startswith("plane wake")]
    h1 = max(d["P_over_eps"] for d in rw) < 0.3 and min(d["P_over_eps"] for d in pw) > 0.5
    emit(f"H1 free decay: round-wake P/eps max {max(d['P_over_eps'] for d in rw):.3f} (< 0.3?), plane-wake P/eps "
         f"min {min(d['P_over_eps'] for d in pw):.3f} (> 0.5?)  -> {'PASS' if h1 else 'FAIL'}")
    rdisk = [d for n, d in rows.items() if n.startswith("round wake")]
    lr_min = min(d["Leps_over_L"] for d in rdisk)
    lr_max = max(d["Leps_over_L"] for d in rdisk)
    lp_max = max(d["Leps_over_L"] for d in pw)
    lp_min = min(d["Leps_over_L"] for d in pw)
    h2 = lr_min > 1.0 and lr_min > 1.5 * lp_max
    emit(f"H2 large dissipation length: round wake L_eps/L {lr_min:.3f}-{lr_max:.3f} (> 1 and > 1.5 x plane "
         f"{lp_min:.3f}-{lp_max:.3f}?) -> {'PASS' if h2 else 'FAIL'}")
    emit("H3 decay exponent: round wake n = 4/3 = 1.333 lies in grid-turbulence 1.2-1.4 -> PASS (declared "
         "non-discriminating: plane wake n = 1 with L ~ x^1/2 is equally self-consistent)")

    # --- centreline check from the spectrum
    emit("")
    emit("== Centreline dissipation of the disk wake from the measured -5/3 range ==")
    sp = csv("spectrum_centreline.csv").astype(float)
    kk, F = sp[:, 0], sp[:, 1]
    m = (kk >= 3) & (kk <= 15)
    Acomp = float(np.median(F[m] * kk[m] ** (5 / 3)))
    slope = float(np.polyfit(np.log(kk[m]), np.log(F[m]), 1)[0])
    integ = trap(F, kk) + F[0] * kk[0] + Acomp * 1.5 * kk[-1] ** (-2 / 3)
    emit(f"fit k1 delta* 3-15: slope {slope:.3f}, compensated level F k^5/3 = {Acomp:.4f}; integral of the "
         f"plotted spectrum (plateau below the first point, -5/3 tail beyond the last) = {integ:.3f}")
    emit(f"integral scale L11 = pi F(0)/2 (one-sided, renormalised) = {np.pi*F[0]/(2*integ):.3f} delta* = "
         f"{np.pi*F[0]/(2*integ)/R12:.3f} r_1/2")
    ua = prof_u[0, 3]
    adv_coef = (4 / 3) * (A_DISK / B_DISK)          # U_inf |dk/dx| = adv_coef k u0/delta*
    emit(f"axis u'/Uo = {ua:.2f}; axis advection U_inf|dk/dx| = {adv_coef:.3f} k u0/delta*")
    cent = {}
    for lab, Aone in (("as plotted, one-sided", Acomp), ("renormalised to unit integral", Acomp / integ),
                      ("as plotted, two-sided", 2 * Acomp)):
        eps_hat = (Aone / C1) ** 1.5                 # eps delta*/u'^3
        Lu = 1 / eps_hat                             # u'^3/eps in delta*
        for ck in CK:
            kax = ck * ua ** 2
            ratio = eps_hat * ua ** 3 / (adv_coef * kax)          # eps / advection on the axis
            Le = (ck ** 1.5) * Lu / R12                           # k^1.5/eps over r_1/2
            cent[(lab, ck)] = (ratio, Le)
            emit(f"  {lab:30s} k/u'2={ck}: u'^3/eps = {Lu:.3f} delta*, L_eps = k^1.5/eps = {Le:.3f} r_1/2, "
                 f"eps/axis-advection = {ratio:.3f}")
    OUT["centreline"] = {f"{a}|{b}": v for (a, b), v in cent.items()}

    # --- the free-decay identity: what S would pure decay with the integral L_eps imply
    emit("")
    emit("== Sensitivity of the self-similar intensity to the closure constants (degeneracy margin) ==")
    emit("For nu_t = c sqrt(k) l and eps = k^1.5/L_eps, the integral k budget reads S(alpha q^2 + beta) = q^3/l_eps")
    emit("and momentum S = (c l) q: so q^2 = c l l_eps beta/(1 - D) with D = A/eps. d ln q^2 / d ln(c l l_eps) = 1/(1-D).")
    for c in rep:
        d = rows[rep[c]]
        emit(f"  {c:16s} D = A/eps = {d['A_over_eps']:.3f}   amplification 1/(1-D) = eps/P = {1/d['P_over_eps']:.2f}")

    # --- resolution check: halve the quadrature grid of every wake integral
    emit("")
    emit("== Resolution check (wake grids 4001 -> 2001 points; quantities P/eps, L_eps/L, M) ==")
    e2 = np.linspace(0, 4.0, 2001)
    worst = 0.0
    for lab, S, sc in (("round wake disk", S_disk, 1.0), ("round wake DNS", S_dns, sc_dns)):
        f, df, uv, k = round_wake(S, sc, 1.25, e2)
        d2 = wake_metrics(e2, f, df, uv, k, S, "round")
        for qn in ("P_over_eps", "Leps_over_L", "M"):
            worst = max(worst, abs(d2[qn] / rows[rep[lab]][qn] - 1))
    f, df, uv, k = plane_wake(0.085, e2, kpk, "A")
    d2 = wake_metrics(e2, f, df, uv, k, 0.085, "plane")
    for qn in ("P_over_eps", "Leps_over_L", "M"):
        worst = max(worst, abs(d2[qn] / rows[rep["plane wake"]][qn] - 1))
    emit(f"largest relative change over the wakes: {100*worst:.3f}% (criterion 2%)")

    # --- Amendment 1: integral closed-form screen of nu_t = c sqrt(k) L, eps = k^1.5/(C L), measured shapes
    emit("")
    emit("== Amendment 1: integral screen, nu_t = c sqrt(k) L (core), eps_int = int k^1.5 dA/(C L), measured shapes ==")
    emit("S = c q/m^,  q^2 = (c b^/m^)/(g^/C - c a^/m^);  no bounded state if D = c C a^/(m^ g^) >= 1")
    for n in rep.values():
        h = rows[n]["hat"]
        emit(f"  shapes {n:38s} q {h['q']:.3f} m^ {h['m']:.4f} a^ {h['a']:.4f} b^ {h['b']:.4f} g^ {h['g']:.4f}")

    def predict(h, c, C):
        Dg = c * C * h["a"] / (h["m"] * h["g"])
        if Dg >= 1:
            return Dg, float("nan"), float("nan")
        q = np.sqrt((c * h["b"] / h["m"]) / (h["g"] / C - c * h["a"] / h["m"]))
        return Dg, q, c * q / h["m"]

    scr = {}
    for cal in ("plane wake", "plane jet"):
        d = rows[rep[cal]]
        c0, C0 = d["M"], d["Leps_over_L"]
        emit(f"calibration on the {cal}: c = {c0:.4f}, C = {C0:.4f}")
        for fac in (0.9, 1.0, 1.1):
            C = C0 * fac
            out = []
            for fl in rep:
                Dg, q, S = predict(rows[rep[fl]]["hat"], c0, C)
                out.append((fl, Dg, q, S))
                scr[f"{cal}|{fac}|{fl}"] = (Dg, q, S)
            spw = [o for o in out if o[0] == "plane wake"][0][3]
            spj = [o for o in out if o[0] == "plane jet"][0][3]
            emit(f"  C x {fac:.1f}: " + "; ".join(f"{fl} D {Dg:.2f} q {q:.3f} S {S:.3f}" for fl, Dg, q, S in out))
            emit(f"           round(disk shapes)/plane wake {out[0][3]/spw:.2f}; plane wake/plane jet {spw/spj:.2f}")
    emit("q taken as an input (the measured intensity ratio), constants from the plane wake:")
    c0, C0 = rows[rep["plane wake"]]["M"], rows[rep["plane wake"]]["Leps_over_L"]
    for fl in ("round wake disk", "round wake DNS"):
        h = rows[rep[fl]]["hat"]
        S_mom = c0 * h["q"] / h["m"]
        S_bud = h["q"] ** 3 * h["g"] / (C0 * (h["a"] * h["q"] ** 2 + h["b"]))
        emit(f"  {fl:16s} q {h['q']:.3f}: S from momentum (c) {S_mom:.3f}; S from the k budget (C) {S_bud:.3f};"
             f" measured {OUT['S_disk'] if 'disk' in fl else OUT['S_dns']:.3f}")
        scr[f"q_input|{fl}"] = (S_mom, S_bud)
    emit("C_mu proxy = M/(L_eps/L) = nu_t eps/k^2 (single-length closures hold it fixed):")
    for fl in rep:
        d = rows[rep[fl]]
        emit(f"  {fl:16s} {d['M']/d['Leps_over_L']:.3f}")
    OUT["screen"] = scr
    OUT["rows"] = rows
    OUT["H1"], OUT["H2"] = h1, h2
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
