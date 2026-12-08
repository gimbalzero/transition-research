"""Result 38: one rule for system rotation and streamline curvature (stabilised + destabilised sides).

RULE (fixed before any solve; the same code path for every flow)
----------------------------------------------------------------
Principle unchanged (kappa, A, p; two-wall solver, flow split at the zero-stress surface, each
region uses the distance d to, and the stress tau_w = u_tau,w^2 of, its own wall; Results 17, 32).
Rotation enters through one signed rate Omega_s, the rotation component along the mean-shear
vorticity, with Bradshaw's analogy for curvature:
    spanwise-rotating channel  Omega_s = -Omega            (system rotation; stress tau = U')
    curved channel / annulus   Omega_s = +U/r              (streamline rotation; tau ~ dU/dr - U/r)
With g the strain (U' or dU/dr - U/r) and B = 2 Omega_s / g, Bradshaw's Ri = B (1 + B), and the
mean absolute vorticity is g + 2 Omega_s.
A wall's stress region is STABILISED when sign(tau_w) * Omega_s > 0 (convex wall; stable wall of
the rotating channel), DESTABILISED otherwise (concave wall; unstable wall).
  destabilised region:  l -> l / (1 + beta Ri), beta = 2.299 (frozen, Result 17b),
                        and marginal stability: the absolute vorticity may not change sign,
                        sign(tau_w) (g + 2 Omega_s) >= 0  (U' >= 2 Omega; dU/dr <= -U/r)
                        (Results 28, 29a, 30; no constant), met by lowering nu_t, which may
                        not go below zero: |g| <= |tau|/nu. (Results 28/30 imposed the cap
                        without this limit; the first pass of this script did too, see the
                        report: at high Ro it gave a velocity gradient steeper than tau_w/nu
                        at the wall, i.e. a wall stress inconsistent with the profile.)
  stabilised region:    l -> l * G(X),  G = (1 + a X)^(-m),
                        X = 2 |Omega_s| d / u_tau,w   (local: rotation rate over the eddy turnover
                        rate u_tau,w/d of the wall that owns the eddy).
                        This replaces the Ri factor on that side. The form of G is the Result 29
                        collapse; X is its local version, with h -> d and U_b/r_wall -> U/r.
Constants a, m: fitted ONLY on the designated training subset
    Brethouwer (2017) rotating channel, Re_b = 5000 and 20000, all Ro > 0 (14 rows),
by least squares of ln(tau_w model / DNS) over BOTH walls of those rows. Then frozen.
Held out (never used in the fit):
    Brethouwer rows at Re_b = 3000, 10000, 30000/31600 (19 rotating rows),
    Porpora et al. 2026 curved channels (25), Soldati et al. 2025 R40 / R1 (18),
    Moser & Moin 1987 (1), Orlandi et al. 2025 azimuthal annuli (18).
Caveat stated in advance: beta = 2.299 was fitted on Porpora R10/Re_b 40000, so the destabilised
side of Porpora data is not fully held out for beta (it is for a, m).
Comparison column "B0": the earlier rule (Ri factor on both sides + marginal cap), no new constant.
Out of scope: the axially rotating pipe. Its rotation axis lies along the flow, perpendicular to
the mean-shear vorticity, so Omega_s = 0 and the rule reduces to the plain principle there
(Result 20, "no curvature term" column). Its drag reduction acts through the swirl and its
stresses (Result 29c), a different mechanism.
Not part of the rule: the transverse factor (r/r_wall)^q, as in Results 17, 26, 30.

    python validation/turbmom_rotcurv_rule.py            -> .log  (fit + held-out tables)
"""
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve, minimize
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
BETA = 2.299
TRAIN_REB = (5000, 20000)


def f_ri(Ri):
    """Bradshaw factor, identical to Results 17b/28 (clipped to [0.2, 3])."""
    s = 1 + BETA * Ri
    return np.where(s <= 1 / 3, 3.0, np.clip(1 / np.maximum(s, 1e-3), 0.2, 3.0))


def solve(geom, Re_b, par, rule, consts=(None, None), n=1500, outer=400):
    """geom = ('rot', Ro) on y in [0, 2] (h = 1, Re_b = U_b h/nu), unstable wall at y = 0;
              ('curv', Rc) on y in [0, 1] (gap = 1, Re_b = U_b gap/nu), convex wall at y = 0.
    rule: 'R38' (this result), 'B0' (Ri both sides + marginal cap), 'none'.
    Returns (tau_w at y = 0, tau_w at far wall, converged)."""
    kind = geom[0]
    nu = 1.0 / Re_b
    a_, m_ = consts
    if kind == "rot":
        Om = 0.5 * par; H = 2.0
        y = 1 - np.cos(np.linspace(0, np.pi, n)); r = None
    else:
        Rc = par; H = 1.0
        y = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n))); r = Rc - 0.5 + y
    idx = np.arange(n)

    def stress(x):
        if kind == "rot":
            return x[0] - (x[0] + x[1]) * y / 2
        return x[0] * r + x[1] / r**2

    def profile(x, F, Oms, cap_on):
        tau = stress(x)
        tw0, tw1 = abs(tau[0]), abs(tau[-1])
        j0 = np.argmin(np.abs(tau)); near0 = idx <= j0
        d = np.where(near0, y, H - y); tw = np.where(near0, tw0, tw1)
        t = np.maximum(np.abs(tau) / np.maximum(tw, 1e-30), 1e-12)
        l = K * d * (1 - np.exp(-d * np.sqrt(tw * t) / (nu * A))) * t**P * F
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        if cap_on is not None:                      # marginal stability on destabilised region
            # the cap can only be met by lowering nu_t, never below 0: |g| <= |tau|/nu
            s = np.sign(tau)
            c = np.minimum(np.maximum(-2 * s * Oms, 0.0), np.abs(tau) / nu)
            g = np.where(cap_on, s * np.maximum(s * g, c), g)
        if kind == "rot":
            U = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(y))])
        else:
            ur = np.concatenate([[0], np.cumsum(0.5 * (g[1:] / r[1:] + g[:-1] / r[:-1]) * np.diff(r))])
            U = r * ur
        return U, tau, g, near0, d, tw

    if kind == "rot":
        tw_g = (0.09 * (2 * Re_b) ** 0.88 / Re_b) ** 2
        x = np.array([tw_g, tw_g])
    else:
        ri, ro = Rc - 0.5, Rc + 0.5
        tw_g = 0.5 * 0.073 * (Re_b / 2) ** -0.25
        x = np.linalg.solve(np.array([[ri, 1 / ri**2], [ro, 1 / ro**2]]), [tw_g, -tw_g])
    F = np.ones(n)
    Oms = np.full(n, -Om) if kind == "rot" else np.zeros(n)
    cap_on = None
    active = rule != "none" and not (kind == "rot" and Om == 0)
    conv = True
    xs = []
    for it in range(outer):
        res = lambda z: [profile(z, F, Oms, cap_on)[0][-1] * 10, np.trapezoid(profile(z, F, Oms, cap_on)[0], y) / H - 1]
        x = fsolve(res, x, xtol=1e-12)
        U, tau, g, near0, d, tw = profile(x, F, Oms, cap_on)
        xs.append((abs(tau[0]), abs(tau[-1])))
        if not active:
            break
        Oms_n = np.full(n, -Om) if kind == "rot" else U / r
        B = 2 * Oms_n / np.where(np.abs(g) > 1e-30, g, 1e-30)
        Ri = B * (1 + B)
        sw = np.where(near0, np.sign(tau[0]), np.sign(tau[-1]))       # sign of the owning wall stress
        # region classification: sign(tau_w) * Omega_s at the middle of the region
        mid0 = Oms_n[np.argmin(np.abs(y - 0.5 * y[near0].max()))]
        mid1 = Oms_n[np.argmin(np.abs(y - 0.5 * (y[~near0].min() + H)))] if (~near0).any() else 0.0
        stab = np.where(near0, np.sign(tau[0]) * mid0 > 0, np.sign(tau[-1]) * mid1 > 0)
        Fr = f_ri(Ri)
        if rule == "R38":
            X = 2 * np.abs(Oms_n) * d / np.sqrt(np.maximum(tw, 1e-30))
            Gs = (1 + a_ * X) ** (-m_)
            Fn = np.where(stab, Gs, Fr)
        else:                                                           # B0
            Fn = Fr
        cap_n = ~stab
        ch = np.max(np.abs(Fn - F))
        if kind == "curv":
            ch = max(ch, np.max(np.abs(Oms_n - Oms)) / max(np.max(np.abs(Oms_n)), 1e-12))
        if ch < 1e-6 and it > 3:
            break
        F = 0.7 * F + 0.3 * Fn
        Oms = Oms_n if kind == "rot" or it == 0 else 0.7 * Oms + 0.3 * Oms_n
        cap_on = cap_n
    else:
        # no fixed point of the factor field (typically a 2-cycle at the zero-stress point):
        # accept if the wall stresses of the last 20 iterations agree to 0.5%
        last = np.array(xs[-20:])
        conv = bool(np.all(last.max(0) / last.min(0) - 1 < 5e-3))
    U, tau, g, near0, d, tw = profile(x, F, Oms, cap_on)
    return abs(tau[0]), abs(tau[-1]), conv


# ---------------------------------------------------------------- data
BR = _numeric_rows(DATA / "rotating_channel_dns" / "brethouwer2017_table1.dat")   # Re_b Ro Re_tau Re_u Re_s
ROT = [(Reb, Ro, Ru, Rs) for Reb, Ro, Rt, Ru, Rs in BR if Ro > 0]
TRAIN = [c for c in ROT if c[0] in TRAIN_REB]
ROT_HELD = [c for c in ROT if c[0] not in TRAIN_REB]


def rot_err(c, rule, consts, n=1500):
    Reb, Ro, Ru, Rs = c
    tu, ts, cv = solve(("rot", Ro), Reb, Ro, rule, consts, n=n)
    return (tu * Reb**2 / Ru**2 - 1), (ts * Reb**2 / Rs**2 - 1), cv, np.sqrt(tu) * Reb, np.sqrt(ts) * Reb


def fit():
    hist = []

    def cost(z):
        a_, m_ = np.exp(z[0]), np.exp(z[1])
        s = 0.0
        for c in TRAIN:
            eu, es, cv, _, _ = rot_err(c, "R38", (a_, m_), n=800)
            s += np.log1p(eu) ** 2 + np.log1p(es) ** 2
        hist.append((a_, m_, s)); print(f"  fit a={a_:.4f} m={m_:.4f} cost={s:.5f}", flush=True)
        return s

    r = minimize(cost, np.log([2.0, 0.5]), method="Nelder-Mead",
                 options=dict(xatol=2e-3, fatol=1e-5, maxiter=120))
    return np.exp(r.x[0]), np.exp(r.x[1]), r.fun, len(hist)


def pct(e):
    return f"{100 * e:+6.1f}%"


if __name__ == "__main__":
    t0 = time.time()
    L = ["Result 38: one rule for rotation and streamline curvature (rule and training subset: see docstring).",
         "Errors are in wall friction tau_w (= C_f), model/DNS - 1. 'R38' = this rule; 'B0' = Ri factor on both",
         "sides + marginal cap (Results 28/30, no new constant).", ""]
    a_, m_, J, nev = fit()
    L.append(f"FIT on Brethouwer Re_b in {TRAIN_REB}, Ro > 0 ({len(TRAIN)} rows, both walls, n = 800 grid): "
             f"a = {a_:.3f}, m = {m_:.3f}  (cost {J:.4f}, {nev} evaluations). FROZEN below.")
    C = (a_, m_)
    stats = {}

    def add(set_, wall, e):
        stats.setdefault((set_, wall), []).append(e)

    # 1. rotating channel, training and held-out rows
    for label, rows in (("rotating channel TRAINING rows (Re_b 5000, 20000)", TRAIN),
                        ("rotating channel HELD-OUT rows (Re_b 3000, 10000, 30000-31600)", ROT_HELD)):
        L += ["", f"== {label}",
              "Re_b   Ro   | unstable wall: Re_tau DNS  R38  tau_w err R38 | B0 | stable wall: Re_tau DNS  R38  err R38 | B0 | conv"]
        for c in rows:
            eu, es, cv, mu, ms = rot_err(c, "R38", C)
            bu, bs, _, _, _ = rot_err(c, "B0", C)
            tag = "train" if c in TRAIN else "rot-held"
            add(tag, "unstable", (eu, bu)); add(tag, "stable", (es, bs))
            L.append(f"{c[0]:6.0f} {c[1]:4.2f} | {c[2]:5.0f} {mu:7.1f} {pct(eu)} | {pct(bu)} | "
                     f"{c[3]:5.0f} {ms:7.1f} {pct(es)} | {pct(bs)} | {'ok' if cv else 'NOT CONVERGED (>0.5% cycle)'}")
            print(L[-1], flush=True)

    # 2. curved channels
    def curved(label, tag, cases):
        L.extend(["", f"== {label}",
                  "case                | convex: DNS tau_w  R38  B0 | concave: DNS tau_w  R38  B0 | conv"])
        for name, Rc, Re, ti, to in cases:
            i1, o1, cv = solve(("curv", Rc), Re, Rc, "R38", C)
            i0, o0, _ = solve(("curv", Rc), Re, Rc, "B0", C)
            ei, eo, bi, bo = i1 / ti - 1, o1 / to - 1, i0 / ti - 1, o0 / to - 1
            add(tag, "convex", (ei, bi)); add(tag, "concave", (eo, bo))
            L.append(f"{name:19s} | {ti:.3e} {pct(ei)} {pct(bi)} | {to:.3e} {pct(eo)} {pct(bo)} | {'ok' if cv else 'NOT CONVERGED (>0.5% cycle)'}")
            print(L[-1], flush=True)

    PC = []
    for Rn in (40, 20, 10, 6, 3):
        for Re in (5000, 10000, 20000, 40000, 87000):
            arr = _numeric_rows(DATA / "curved_channel_dns" / f"R{Rn}_Re{Re}_stats_out.dat")
            Rc = 40.5 if Rn == 40 else float(Rn)
            PC.append((f"Porpora R{Rc:g} Re{Re}", Rc, Re, abs(arr[0, 9]) / Re, abs(arr[-1, 9]) / Re))
    curved("Porpora et al. 2026 curved channels (r_c/gap 3-40.5; beta fitted on R10 Re40000)", "porpora", PC)

    S = []
    for rc, Re, Rid, Rod in _numeric_rows(DATA / "curved_channel_dns" / "soldati2025_table1.dat"):
        S.append((f"Soldati R{rc:g} Re{Re:.0f}", rc, Re, (Rid / (Re / 2)) ** 2, (Rod / (Re / 2)) ** 2))
    curved("Soldati et al. 2025 (R40 and R1; R40 at Re_b 1e4-8.7e4 repeat Porpora)", "soldati", S)

    curved("Moser & Moin 1987 (r_c/gap 39.5, Re_b ~ 5200; Re_tau 155 / 180)", "moser",
           [("Moser-Moin", 39.5, 5200.0, (155 / 2600) ** 2, (180 / 2600) ** 2)])

    O = []
    for ri, al, Rb, Ci, Co in _numeric_rows(DATA / "annulus_dns" / "orlandi2025_azimuthal.dat"):
        O.append((f"Orlandi ri={ri:g}", ri + 0.5, Rb, Ci / 2, Co / 2))
    curved("Orlandi et al. 2025 azimuthal annuli (R_b ~ 5000; r_i/gap 0.025-95.5)", "orlandi", O)

    # summary
    L += ["", "== SUMMARY: median |err| / max |err| / n within +-10%   (R38 | B0)"]
    for (s_, w), v in stats.items():
        v = np.array(v)
        f = lambda e: f"{100*np.median(np.abs(e)):5.1f}% / {100*np.max(np.abs(e)):6.1f}% / {np.sum(np.abs(e) <= 0.10):2d} of {len(e)}"
        L.append(f"{s_:9s} {w:9s}: R38 {f(v[:, 0])} | B0 {f(v[:, 1])}")
    L.append(f"(run time {time.time() - t0:.0f} s)")
    print("\n".join(L[-12:]))
    Path(__file__).with_suffix(".log").write_text("\n".join(L) + "\n")
