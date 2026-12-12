"""D49 check script: what the linear operator of the measured mean flow supplies, and what it does not.

  1  Exact (sympy): the inviscid streak operator about a log layer, U' = u_tau/(kappa y), is invariant under
     y -> l y, z -> l z, t -> l t, and kappa enters only through t -> kappa t. Hence the optimal disturbance's size
     over its height is a pure number of the log profile, free of wall distance and of kappa.
  2  Exact (sympy): uniform-nu_t similarity relations S R_T = k (plane jet, round jet, plane wake), R_T on y_1/2.
  3  Inviscid spatial amplification of the self-similar plane jet (sech^2, sinuous) and round jet (Schlichting,
     n = 1): J = int (-alpha_i b) dOmega/Omega and the peak spatial rate (profile units), and the spreading ratio
     round/plane that any criterion S = J/(p N) with one N would give.
  4  Channel, measured mean (Hoyas & Jimenez 2008, Re_tau 550 and 2000), molecular viscosity only, alpha = 0: the
     optimal-response map T+ -> (y_c, w, lambda_z) at two resolutions each, against the DNS mixing length
     l_m = sqrt(-uv)/|dU/dy| from the same file.
No benchmark row is solved. Run: python validation/turbmom_d49_operator_scale.py (about 20-30 min, 4 processes).
"""
import os
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import warnings
import numpy as np
import sympy as sp
from scipy.interpolate import CubicSpline

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import meanop as M  # noqa: E402


def part1():
    print("1. Scale invariance of the inviscid streak operator about a log layer")
    y, z, t, l, kap, ut, b = sp.symbols("y z t lambda kappa u_tau beta", positive=True)
    u, v, w, p = [sp.Function(n) for n in "uvwp"]
    Up = ut / (kap * y)
    # alpha = 0, inviscid: u_t = -U' v; v_t = -p_y; w_t = -p_z; v_y + w_z = 0
    eqs = lambda Y, Z, Tt, f: [sp.diff(f[0](Y, Z, Tt), Tt) + Up.subs(y, Y) * f[1](Y, Z, Tt),
                               sp.diff(f[1](Y, Z, Tt), Tt) + sp.diff(f[3](Y, Z, Tt), Y),
                               sp.diff(f[2](Y, Z, Tt), Tt) + sp.diff(f[3](Y, Z, Tt), Z),
                               sp.diff(f[1](Y, Z, Tt), Y) + sp.diff(f[2](Y, Z, Tt), Z)]
    Y, Z, T = sp.symbols("Y Z T", positive=True)
    # solution family: u, v, w, p evaluated at (y/l, z/l, t/l): check each equation scales homogeneously
    U_, V_, W_, P_ = [sp.Function(n.upper() + "s") for n in "uvwp"]
    sub = [lambda a, bb, c, F=F: F(a / l, bb / l, c / l) for F in (U_, V_, W_, P_)]
    res = eqs(y, z, t, sub)
    base = [e.subs({y: l * Y, z: l * Z, t: l * T}) for e in res]
    ref = eqs(Y, Z, T, [U_, V_, W_, lambda a, bb, c: P_(a, bb, c)])
    ratios = [sp.simplify(sp.expand(base[k].doit()) * l - sp.expand(ref[k].doit())) for k in range(4)]
    print("   residuals after y,z,t -> lambda(y,z,t) (times lambda), each must be 0:", [sp.simplify(r) for r in ratios])
    tk = sp.symbols("tau", positive=True)
    ut_, vt_ = sp.Function("ut"), sp.Function("vt")          # u(y, t) = ut(y, t/kappa)
    e0 = sp.diff(ut_(y, t / kap), t) + Up * vt_(y, t / kap)
    e0k = sp.simplify((kap * e0).subs(t, kap * tk).doit())
    print("   kappa * (u-equation) with t = kappa tau:", e0k, "-> free of kappa: kappa rescales time, not length")


def part2():
    print("2. Uniform-nu_t similarity relations S R_T = k (R_T = U_s y_1/2 / nu_t)")
    xi, S = sp.symbols("xi S", positive=True)
    a = sp.atanh(1 / sp.sqrt(2))
    F = sp.tanh(a * xi) / a
    f = sp.diff(F, xi)
    Sj = 4 * a**2
    assert sp.simplify(sp.diff(f, xi) + Sj * F * f / 2) == 0 and sp.simplify(f.subs(xi, 1) - sp.Rational(1, 2)) == 0
    c = sp.sqrt(2) - 1
    fr = (1 + c * xi**2) ** -2
    G = sp.integrate(xi * fr, (xi, 0, xi))
    Sr = 8 * c
    assert sp.simplify(sp.diff(fr, xi) + Sr * G * fr / xi) == 0 and sp.simplify(fr.subs(xi, 1) - sp.Rational(1, 2)) == 0
    Sw = 2 * sp.log(2)
    fw = sp.exp(-Sw * xi**2 / 2)
    assert sp.simplify(sp.diff(fw, xi) + Sw * xi * fw) == 0 and sp.simplify(fw.subs(xi, 1) - sp.Rational(1, 2)) == 0
    print(f"   plane jet k = 4 atanh(1/sqrt2)^2 = {float(Sj):.4f}; round jet k = 8(sqrt2-1) = {float(Sr):.4f}; "
          f"plane wake k = 2 ln 2 = {float(Sw):.4f}")


def part3():
    print("3. Inviscid spatial amplification of the self-similar jets (Rayleigh, continuation in frequency)")
    cl = lambda q: np.clip(q, -300, 300)
    sech2 = (lambda q: 1 / np.cosh(cl(q)) ** 2, lambda q: -2 * np.sinh(cl(q)) / np.cosh(cl(q)) ** 3)
    schl = (lambda r: (1 + r * r) ** -2, lambda r: -4 * r * (1 + r * r) ** -3)
    out = {}
    for name, prof, kind, a0, g, Y in (("plane jet, sinuous", sech2, "sinuous", 1.0, 0.4751 + 0.1590j, 14.0),
                                       ("round jet, n = 1", schl, 1, 0.7, 0.3692 + 0.0332j, 40.0)):
        for npts in (20, 40):
            J, gmax = M.spatial_gain_integral(*prof, kind, a0, g, Y, npts=npts)
            print(f"   {name:20s} {npts} pts/e-fold: J = {J:.4f}, peak -alpha_i b = {gmax:.4f}")
        out[name] = (J, gmax)
    h_p, h_r = 0.8814, np.sqrt(np.sqrt(2) - 1)        # y_1/2 in profile units
    Sp = out["plane jet, sinuous"][0] / 1.5 * h_p
    Sr = out["round jet, n = 1"][0] / 2.0 * h_r
    print(f"   S N (half-width units): plane jet {Sp:.4f}, round jet {Sr:.4f}; ratio round/plane {Sr/Sp:.3f} "
          f"(public bands give 0.78-1.02)")
    print(f"   peak spatial rate per half-width, round/plane: {out['round jet, n = 1'][1]/h_r/(out['plane jet, sinuous'][1]/h_p):.3f}")


def load(re_):
    rows = [l.split() for l in (ROOT / f"data/channel_dns/hoyas_jimenez_Re{re_}.prof").read_text().splitlines()
            if l.strip() and not l.lstrip().startswith("%")]
    a = np.array(rows, float)
    return a[:, 0], a[:, 1], a[:, 2], a[:, 10]


def channel_case(args):
    re_, N = args
    eta, yp, U, uv = load(re_)
    sp_ = CubicSpline(eta, U)
    betas = np.geomspace(0.8, 2 * np.pi * re_ / 30, 26)
    Tp = np.geomspace(5, 2e5, 34)
    out = M.optimal_map(lambda e: sp_(np.clip(e, 0, 1), 1), float(re_), N, betas, Tp)
    dU = CubicSpline(yp, U)(yp, 1)
    lm = np.sqrt(np.maximum(-uv, 0)) / np.maximum(dU, 1e-12) / re_
    return re_, N, out, CubicSpline(eta, lm), sp_


def part4():
    print("4. Channel: optimal streak map on the measured mean, molecular viscosity only")
    cases = [(550, 120), (550, 160), (2000, 200), (2000, 260)]
    with Pool(4) as pool:
        results = pool.map(channel_case, cases)
    summary = {}
    for re_, N, out, lmsp, Usp in results:
        print(f"   Re_tau {re_}, N {N}")
        print("      T+        beta h   y_c/h   y_c+    w/y_c  lz/y_c  T/t_s   l_m/w   l_m/lz")
        rows = []
        last = -1.0
        for T, b, G, yc, wd in out:
            # keep the first horizon that reaches each new height: past it the optimum stalls at one y_c
            # while its wavelength keeps growing (the global long-time optimum), which is not a map to height
            if yc <= last:
                continue
            last = yc
            lz = 2 * np.pi / b
            lm = float(lmsp(yc))
            ts = re_ / float(Usp(yc, 1))
            rows.append((yc, yc * re_, wd / yc, lz / yc, T / ts, lm / wd, lm / lz))
            print(f"   {T:9.1f} {b:8.2f} {yc:7.4f} {yc*re_:7.1f} {wd/yc:6.2f} {lz/yc:6.2f} {T/ts:6.1f} {lm/wd:7.3f} {lm/lz:7.4f}")
        R = np.array(rows)
        logw = (R[:, 1] >= 60) & (R[:, 0] <= 0.15)
        core = (R[:, 0] >= 0.35) & (R[:, 0] <= 0.55)
        wide = (R[:, 1] >= 60) & (R[:, 0] <= 0.5)
        s = dict(log_lw=R[logw, 5].mean() if logw.any() else np.nan, core_lw=R[core, 5].mean() if core.any() else np.nan,
                 log_wy=R[logw, 2].mean() if logw.any() else np.nan, core_wy=R[core, 2].mean() if core.any() else np.nan,
                 lz_min=R[wide, 3].min(), lz_max=R[wide, 3].max(), ycmax=R[:, 0].max(),
                 ts_min=R[logw, 4].min() if logw.any() else np.nan, ts_max=R[logw, 4].max() if logw.any() else np.nan)
        summary[(re_, N)] = s
        print(f"      summary: max y_c/h {s['ycmax']:.3f}; lambda_z/y_c over y+ >= 60, y/h <= 0.5 (P1 window): "
              f"{s['lz_min']:.2f}-{s['lz_max']:.2f}; mean l_m/w log (y+ >= 60, y/h <= 0.15) {s['log_lw']:.3f}, "
              f"core (y/h 0.35-0.55) {s['core_lw']:.3f}; mean w/y_c log {s['log_wy']:.2f}, core {s['core_wy']:.2f}; "
              f"T/t_s in log window {s['ts_min']:.1f}-{s['ts_max']:.1f}")
    for re_, (n1, n2) in ((550, (120, 160)), (2000, (200, 260))):
        a, b = summary[(re_, n1)], summary[(re_, n2)]
        print(f"   resolution change Re_tau {re_} (N {n1} -> {n2}): core l_m/w {a['core_lw']:.3f} -> {b['core_lw']:.3f}; "
              f"log l_m/w {a['log_lw']:.3f} -> {b['log_lw']:.3f}")
    for key in ((550, 120), (550, 160), (2000, 200), (2000, 260)):
        s = summary[key]
        print(f"   statement check (Re_tau {key[0]}, N {key[1]}): log/core ratio of l_m/w = {s['log_lw']/s['core_lw']:.3f} "
              f"(> 1: the operator's size grows faster than the mixing length toward the centre, i.e. no outer cap)")


if __name__ == "__main__":
    print("D49 check script (operators of the mean flow), draft 3")
    part1()
    part2()
    part3()
    part4()
