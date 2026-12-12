"""D49 check script: what the linear operator of the measured mean flow supplies, and what it does not.

  1  Exact (sympy): the inviscid streak equations about a log layer, U' = u_tau/(kappa y), are invariant under
     (y, z, t) -> lambda (y, z, t). A symmetry only: for alpha = 0 and no viscosity the pressure vanishes, v and w are
     frozen and u grows as U' v0 t, so the gain is unbounded as the initial v0 moves to the wall: no inviscid optimum
     exists, and viscosity is what selects one.
  3  Inviscid spatial amplification of the self-similar plane jet (sech^2, sinuous) and round jet (Schlichting,
     n = 1): J and the peak spatial rate, at two continuation densities and two far-field truncations.
  4  Channel, measured mean (Hoyas & Jimenez 2008, Re_tau 550 and 2000), molecular viscosity only, alpha = 0: the
     optimal-response map T+ -> (y_c, w, lambda_z), with the first-reach filter and without it, at two resolutions,
     two beta grids and two mode truncations, against l_m = sqrt(-uv)/|dU/dy| from the same file.
No benchmark row is solved. Run: python validation/turbmom_d49_operator_scale.py (about 30-40 min, 4 processes).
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
    print("   kappa * (u-equation) with t = kappa tau:", e0k, "-> kappa rescales time in the u-equation (v, w equations")
    print("   need p rescaled by kappa as well; not used below)")
    # no inviscid optimum: alpha = 0 => p'' - beta^2 p = 0 with p_y = 0 at the wall and p -> 0: p = 0
    P = sp.Function("P")
    sol = sp.dsolve(sp.diff(P(y), y, 2) - b**2 * P(y), P(y))
    print("   alpha = 0, inviscid: pressure equation solution", sol.rhs, "; p_y(0) = 0 and decay give p = 0")
    y0, tt = sp.symbols("y_0 t", positive=True)
    ugain = (Up.subs(y, y0) * tt) ** 2
    print("   then v, w are frozen and u = u0 - U'(y0) v0 t: energy gain >=", ugain,
          "-> unbounded as y_0 -> 0 at any fixed t: no finite inviscid optimum")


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
        for npts, YY in ((20, Y), (40, Y), (20, 1.5 * Y)):
            J, gmax = M.spatial_gain_integral(*prof, kind, a0, g, YY, npts=npts)
            print(f"   {name:20s} {npts} pts/e-fold, far field at {YY:.0f}: J = {J:.4f}, peak -alpha_i b = {gmax:.4f}")
        out[name] = (J, gmax)
    h_p, h_r = 0.8814, np.sqrt(np.sqrt(2) - 1)        # y_1/2 in profile units
    Sp = out["plane jet, sinuous"][0] / 1.5 * h_p
    Sr = out["round jet, n = 1"][0] / 2.0 * h_r
    print(f"   J ratio round/plane (profile units) {out['round jet, n = 1'][0]/out['plane jet, sinuous'][0]:.3f}")
    print(f"   S N (half-width units): plane jet {Sp:.4f}, round jet {Sr:.4f}; ratio round/plane {Sr/Sp:.3f} "
          f"(public bands, Result 90: 0.78-1.02)")
    print(f"   peak spatial rate per half-width, round/plane: {out['round jet, n = 1'][1]/h_r/(out['plane jet, sinuous'][1]/h_p):.3f}")


def load(fname):
    """Columns located by the header names (the Hoyas & Jimenez and Lozano-Duran & Jimenez files differ in width)."""
    text = (ROOT / "data/channel_dns" / fname).read_text().splitlines()
    head = [l for l in text if l.lstrip().startswith("%") and "y/h" in l][-1].lstrip("% ").split()
    rows = np.array([l.split() for l in text if l.strip() and not l.lstrip().startswith("%")], float)
    col = {n: k for k, n in enumerate(head)}
    re_ = rows[-1, col["y+"]] / rows[-1, col["y/h"]]
    return re_, rows[:, col["y/h"]], rows[:, col["y+"]], rows[:, col["U+"]], rows[:, col["uv'+"]]


CASES = [("hoyas_jimenez_Re550.prof", 120, 48), ("hoyas_jimenez_Re550.prof", 160, 48), ("hoyas_jimenez_Re550.prof", 160, 32),
         ("hoyas_jimenez_Re2000.prof", 200, 48), ("hoyas_jimenez_Re2000.prof", 260, 48), ("hoyas_jimenez_Re2000.prof", 260, 32)]


def channel_case(args):
    fname, N, nb = args
    re_, eta, yp, U, uv = load(fname)
    sp_ = CubicSpline(eta, U)
    betas = np.geomspace(0.8, 2 * np.pi * re_ / 30, nb)
    TA = np.geomspace(5, 150 * re_, 60)                      # horizons to 150 h/u_tau, grid A
    TB = np.geomspace(6, 150 * re_, 41)                      # grid B (different points)
    Tu = np.unique(np.concatenate([TA, TB]))
    outs = {}
    for keep in ((200, 300) if nb == 48 else (200,)):
        full = M.optimal_map(lambda e: sp_(np.clip(e, 0, 1), 1), re_, N, betas, Tu, keep=keep)
        for tag, grid in (("A", TA), ("B", TB)):
            if tag == "B" and keep != 200:
                continue
            gs = set(np.round(grid, 9))
            outs[(keep, tag)] = [r for r in full if round(r[0], 9) in gs]
    dU = CubicSpline(yp, U)(yp, 1)
    lm = np.sqrt(np.maximum(-uv, 0)) / np.maximum(dU, 1e-12) / re_
    return fname, re_, N, nb, outs, CubicSpline(eta, lm), sp_


def table(re_, out, lmsp, Usp, filt):
    rows, last = [], -1.0
    for T, b, G, yc, wd in out:
        if filt and yc <= last:
            continue
        last = max(last, yc)
        lz = 2 * np.pi / b
        lm = float(lmsp(yc))
        rows.append((T, b, yc, yc * re_, wd / yc, lz / yc, T * float(Usp(yc, 1)) / re_, lm / wd, lm / lz))
    return np.array(rows)


def windows(R, re_):
    logw = (R[:, 3] >= 60) & (R[:, 2] <= 0.15)
    core = (R[:, 2] >= 0.35) & (R[:, 2] <= 0.55)
    p1 = (R[:, 3] >= 60) & (R[:, 2] <= 0.5)
    m = lambda k, w: R[w, k].mean() if w.any() else np.nan
    return dict(nlog=int(logw.sum()), ncore=int(core.sum()), log_lw=m(7, logw), core_lw=m(7, core),
                log_wy=m(4, logw), core_wy=m(4, core), lz_min=R[p1, 5].min() if p1.any() else np.nan,
                lz_max=R[p1, 5].max() if p1.any() else np.nan, ycmax=R[:, 2].max())


def part4():
    print("4. Channel: optimal streak map on the measured mean, molecular viscosity only (alpha = 0)")
    with Pool(4) as pool:
        results = pool.map(channel_case, CASES)
    S = {}
    for fname, re_, N, nb, outs, lmsp, Usp in results:
        for (keep, tg), out in outs.items():
            for filt in (True, False):
                R = table(re_, out, lmsp, Usp, filt)
                key = (round(re_), N, nb, keep, tg, filt)
                S[key] = windows(R, re_)
                if filt and keep == 200 and nb == 48 and tg == "A":
                    print(f"   Re_tau {re_:.0f}, N {N}, {nb} beta values, keep {keep}, first-reach filter")
                    print("        T+     beta* h   y_c/h    y_c+   w/y_c  lz/y_c  T U'(y_c)   l_m/w   l_m/lz")
                    for r in R:
                        print(f"   {r[0]:9.1f} {r[1]:8.3f} {r[2]:7.4f} {r[3]:7.1f} {r[4]:6.3f} {r[5]:6.2f} {r[6]:8.1f} {r[7]:7.3f} {r[8]:7.4f}")
    print("   summaries (log window y+ >= 60, y/h <= 0.15; core y/h 0.35-0.55; P1 window y+ >= 60, y/h <= 0.5)")
    for key in sorted(S):
        s = S[key]
        print(f"   Re {key[0]} N {key[1]} beta {key[2]} keep {key[3]} T-grid {key[4]} filter {'on ' if key[5] else 'off'}: "
              f"n_log {s['nlog']}, n_core {s['ncore']}, l_m/w log {s['log_lw']:.3f} core {s['core_lw']:.3f} "
              f"ratio {s['log_lw']/s['core_lw']:.3f}; w/y_c log {s['log_wy']:.3f} core {s['core_wy']:.3f}; "
              f"lambda_z/y_c {s['lz_min']:.2f}-{s['lz_max']:.2f}; max y_c/h {s['ycmax']:.3f}")
    qs = ("log_lw", "core_lw", "log_wy", "core_wy", "lz_min", "lz_max")
    print("   convergence: largest relative change of each quantity against the reference (finest N, 48 beta, keep 200,")
    print("   T-grid A, filter on) over the four axes N, beta grid, T-grid, mode count")
    for re_ref, nref, nlow in ((546, 160, 120), (2004, 260, 200)):
        ref = [k for k in S if abs(k[0] - re_ref) < 10 and k[1] == nref and k[2] == 48 and k[3] == 200 and k[4] == "A" and k[5]][0]
        alts = {"N": (nlow, 48, 200, "A"), "beta": (nref, 32, 200, "A"), "T": (nref, 48, 200, "B"), "keep": (nref, 48, 300, "A")}
        for q in qs:
            parts = []
            for ax, (n_, b_, kp, tg) in alts.items():
                k = [kk for kk in S if abs(kk[0] - re_ref) < 10 and kk[1] == n_ and kk[2] == b_ and kk[3] == kp and kk[4] == tg and kk[5]][0]
                parts.append((ax, 100 * (S[k][q] / S[ref][q] - 1)))
            worst = max(abs(v) for _, v in parts)
            print(f"   Re ~{re_ref} {q:8s} ref {S[ref][q]:.3f}  " + "  ".join(f"{a} {v:+.1f}%" for a, v in parts)
                  + f"  -> {'PASS 2%' if worst <= 2 else 'FAIL 2%'}")


if __name__ == "__main__":
    print("D49 check script (operators of the mean flow), revision 2")
    part1()
    part3()
    part4()
