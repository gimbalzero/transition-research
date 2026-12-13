"""D54 frozen data test: normal-stress anisotropy at matched local state, channel against plane Couette.

Data only (committed DNS); no solver, no law. Frozen in reports/turbmom_derivations.md, D54 section 6, before the
first run on the blind cases. The rule below is a copy of that text; the derivation text governs if they differ.

Point quantities (wall units, nu = 1; tau = -uv sign(dU/dy) > 0, S = |dU/dy|):
  sigma = S k/eps,  pi = P/eps = tau S/eps,  Re_t = k^2/eps,  N/k = (uu - vv)/k,  -uv/k = tau/k.
  Pipe: u axial, v radial (uu = uz^2, vv = ur^2). Boundary layer: thin-layer P = tau dU/dy (reported only).
Band (every case): y+ >= 30, 0.1 <= y/delta <= 0.95 (delta: channel half-height, Couette half-gap, pipe radius,
  boundary-layer delta_99); Couette lower half only.
Matching of a point i of case A and a point j of case B:
  M1 |sigma_i/sigma_j - 1| < 0.05;  M2 M1 and |pi_i - pi_j| < 0.05;  M3 M2 and |Re_t,i/Re_t,j - 1| < 0.10.
Pair statistic: rho = median over matched point pairs of (N/k)_B/(N/k)_A (B Couette for cross pairs).
A case pair COUNTS in a matching if it has >= 10 matched point pairs, >= 3 distinct points in each case, and rho on
  the native grid and on every second point agree within 2%.
Sets: channels CH = LM1000, LM5200, HJ550, HJ950, HJ2000; Couette CO = LMC500-20pi, LMC500-100pi, HO2000.
  Semi-blind (seen by the scout, M2-type match): LM1000/LM5200 x LMC500 boxes (reported, not in the verdict).
  Decisive D = CH x CO minus the semi-blind four (11 pairs); D_HO = CH x HO2000 (5 pairs, Couette blind).
  Controls (noise floor): all channel-channel and Couette-Couette pairs (13).
  Reported only: pipe (El Khoury 180-1000) pairs, channel x pipe, Couette x pipe, Sillero boundary layer rows,
  the M1 ratio of -uv/k on D (a b12 check), and the identity -uv/k = pi/sigma.
  Excluded: Pirozzoli Couette (digitised eps), Lozano-Jimenez 4200 and HJ180 (no k budget), Xiao hills.
Verdict, for M in (M2, M3) separately (M2: the nu-free sub-class with arguments sigma and P/eps; M3: the class with
  Re_t as well):
  F_M = max |ln rho| over counted controls (undefined if none -> INCONCLUSIVE).
  STANDS_M  if counted D pairs >= 3 (M2) or >= 2 (M3), at least one of them in D_HO, and every counted D pair has
            |ln rho| > max(2 F_M, ln 1.25).
  REFUTED_M if counted D pairs >= 3 (M2) or >= 2 (M3) and the median |ln rho| over them <= max(F_M, ln 1.10).
  PARTIAL_M otherwise (reason printed).
  Statement as worded: STANDS if STANDS_M2 and STANDS_M3; REFUTED if REFUTED_M2 or REFUTED_M3; otherwise PARTIAL.
Run once, after the coordinator's acknowledgement of the freeze commit:
  python3 validation/turbmom_d54_matched_state.py > validation/turbmom_d54_matched_state.log
Structure probe (no tested quantity printed; used before the freeze): add --structure.
"""
import itertools
import math
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
D = os.path.join(ROOT, "data")
STRUCTURE = "--structure" in sys.argv
print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

YP_MIN, ETA_LO, ETA_HI = 30.0, 0.1, 0.95
TOL_SIG, TOL_PE, TOL_RET = 0.05, 0.05, 0.10
N_MIN, DISTINCT_MIN, RES_TOL = 10, 3, 0.02


def load(p):
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if not line.strip() or line.lstrip()[:1] in ("%", "#", "*"):
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def point_set(eta, yp, uu, vv, ww, uv, dudy, eta_e, eps_e, st):
    """Decimate the stress grid and the dissipation grid by st, interpolate eps onto the stress grid, apply the band."""
    s = slice(None, None, st)
    eta, yp, uu, vv, ww, uv, dudy = (np.asarray(x, float)[s] for x in (eta, yp, uu, vv, ww, uv, dudy))
    eta_e, eps_e = np.asarray(eta_e, float)[s], np.asarray(eps_e, float)[s]
    o = np.argsort(eta_e)
    eps = np.interp(eta, eta_e[o], eps_e[o], left=np.nan, right=np.nan)
    S = np.abs(dudy); tau = -uv * np.sign(dudy); k = 0.5 * (uu + vv + ww)
    ok = ((yp >= YP_MIN) & (eta >= ETA_LO) & (eta <= ETA_HI) & (S > 0) & (tau > 0) & (k > 0)
          & np.isfinite(eps) & (eps > 0))
    k, eps, S, tau = k[ok], eps[ok], S[ok], tau[ok]
    return dict(eta=eta[ok], yp=yp[ok], sig=S * k / eps, pe=tau * S / eps, ret=k ** 2 / eps,
                nk=(uu[ok] - vv[ok]) / k, tk=tau / k, uuk=uu[ok] / k, vvk=vv[ok] / k, wwk=ww[ok] / k)


# ------------------------------------------------------------------------------------------------ loaders
def lm_channel(re_, st):
    pre = os.path.join(D, f"wall_budget_dns/channel_lee_moser/LM_Channel_{re_}_")
    m, f, b = (load(pre + x) for x in ("mean_prof.dat", "vel_fluc_prof.dat", "RSTE_k_prof.dat"))
    assert np.allclose(m[:, 0], f[:, 0]) and np.allclose(m[:, 0], b[:, 0])
    return point_set(f[:, 0], f[:, 1], f[:, 2], f[:, 3], f[:, 4], f[:, 5], m[:, 3], b[:, 0], b[:, 7], st)   # LM k-budget dissipation is stored positive


def lm_couette(box, st):
    pre = os.path.join(D, f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_")
    m, f, b = (load(pre + x) for x in ("mean_prof.txt", "vel_fluc_prof.txt", "RSTE_k_prof.txt"))
    assert np.allclose(m[:, 0], f[:, 0]) and np.allclose(m[:, 0], b[:, 0])
    return point_set(f[:, 0], f[:, 1], f[:, 2], f[:, 3], f[:, 4], f[:, 5], m[:, 3], b[:, 0], b[:, 7], st)   # LM k-budget dissipation is stored positive


def hj_channel(re_, st):
    p = load(os.path.join(D, f"channel_dns/hoyas_jimenez_Re{re_}.prof"))
    b = load(os.path.join(D, f"channel_dns/hoyas_jimenez_Re{re_}.bal.kbal"))
    return point_set(p[:, 0], p[:, 1], p[:, 3] ** 2, p[:, 4] ** 2, p[:, 5] ** 2, p[:, 10], p[:, 6], b[:, 0], -b[:, 2], st)


def ho_couette(st):
    m = load(os.path.join(D, "couette_dns/Cou2000.16pi.avg.txt"))
    bud = {c: load(os.path.join(D, f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt")) for c in ("uu", "vv", "ww")}
    yb = bud["vv"][:, 0]
    assert all(np.allclose(bud[c][:, 0], yb) for c in bud)
    eps = -0.5 * sum(bud[c][:, 2] for c in bud)
    lo_m = m[:, 0] <= 1.0 + 1e-9; lo_b = yb <= 1.0 + 1e-9
    m = m[lo_m]
    return point_set(m[:, 0], m[:, 1], m[:, 3] ** 2, m[:, 4] ** 2, m[:, 5] ** 2, m[:, 6], m[:, 7], yb[lo_b], eps[lo_b], st)


def ek_pipe(re_, st):
    a = load(os.path.join(D, f"wall_budget_dns/pipe_el_khoury/pipe_{re_}.dat"))
    eps = -(a[:, 7] + a[:, 8] + a[:, 9]) / 2
    # wall-coordinate shear dU/dy = -dUz/dr; -uv (wall coordinates) = uzur; pass uv = -uzur so tau = uzur
    return point_set(a[:, 0], a[:, 1], a[:, 4] ** 2, a[:, 2] ** 2, a[:, 3] ** 2, -a[:, 5], -a[:, 6], a[:, 0], eps, st)


def sjm_bl(re_th, st):
    pre = os.path.join(D, f"wall_budget_dns/zpg_sillero/Re_theta.{re_th}.")
    p = load(pre + "prof")
    bud = {c: load(pre + f"bal.{c}") for c in ("uu", "vv", "ww")}
    yb = bud["uu"][:, 0]
    assert all(np.allclose(bud[c][:, 0], yb) for c in bud)
    eps = -0.5 * sum(bud[c][:, 6] for c in bud)
    return point_set(p[:, 0], p[:, 1], p[:, 2] ** 2, p[:, 3] ** 2, p[:, 4] ** 2, p[:, 5], p[:, 17], yb, eps, st)


CASES = {
    "LM1000": ("channel", lambda st: lm_channel(1000, st)), "LM5200": ("channel", lambda st: lm_channel(5200, st)),
    "HJ550": ("channel", lambda st: hj_channel(550, st)), "HJ950": ("channel", lambda st: hj_channel(950, st)),
    "HJ2000": ("channel", lambda st: hj_channel(2000, st)),
    "LMC500-20pi": ("Couette", lambda st: lm_couette("020PI", st)),
    "LMC500-100pi": ("Couette", lambda st: lm_couette("100PI", st)),
    "HO2000": ("Couette", ho_couette),
    "EK180": ("pipe", lambda st: ek_pipe(180, st)), "EK360": ("pipe", lambda st: ek_pipe(360, st)),
    "EK550": ("pipe", lambda st: ek_pipe(550, st)), "EK1000": ("pipe", lambda st: ek_pipe(1000, st)),
    "SJM4000": ("BL", lambda st: sjm_bl(4000, st)), "SJM6500": ("BL", lambda st: sjm_bl(6500, st)),
}
CH = ["LM1000", "LM5200", "HJ550", "HJ950", "HJ2000"]
CO = ["LMC500-20pi", "LMC500-100pi", "HO2000"]
PI = ["EK180", "EK360", "EK550", "EK1000"]
BL = ["SJM4000", "SJM6500"]
SEMI = {(c, u) for c in ("LM1000", "LM5200") for u in ("LMC500-20pi", "LMC500-100pi")}
DEC = [(c, u) for c in CH for u in CO if (c, u) not in SEMI]
DEC_HO = [(c, "HO2000") for c in CH]
CTRL = list(itertools.combinations(CH, 2)) + list(itertools.combinations(CO, 2))
REPORTED = (list(itertools.combinations(PI, 2)) + [(c, p) for c in CH for p in PI] + [(u, p) for u in CO for p in PI]
            + [(c, b) for c in CH for b in BL] + [(u, b) for u in CO for b in BL] + [tuple(BL)])


def match(A, B, mode):
    ds = np.abs(A["sig"][:, None] / B["sig"][None, :] - 1) < TOL_SIG
    if mode in ("M2", "M3"):
        ds &= np.abs(A["pe"][:, None] - B["pe"][None, :]) < TOL_PE
    if mode == "M3":
        ds &= np.abs(A["ret"][:, None] / B["ret"][None, :] - 1) < TOL_RET
    return np.nonzero(ds)


def pair_stat(A, B, mode, key="nk"):
    i, j = match(A, B, mode)
    n, da, db = len(i), len(set(i.tolist())), len(set(j.tolist()))
    if n == 0:
        return dict(n=0, da=0, db=0, rho=np.nan)
    r = B[key][j] / A[key][i]
    out = dict(n=n, da=da, db=db, rho=float(np.median(r)), rmin=float(r.min()), rmax=float(r.max()),
               etaA=(float(A["eta"][i].min()), float(A["eta"][i].max())), etaB=(float(B["eta"][j].min()), float(B["eta"][j].max())),
               retA=float(np.median(A["ret"][i])), retB=float(np.median(B["ret"][j])),
               sig=float(np.median(A["sig"][i])), pe=float(np.median(A["pe"][i])))
    for q in ("tk", "uuk", "vvk", "wwk"):
        out["r_" + q] = float(np.median(B[q][j] / A[q][i]))
    return out


# ------------------------------------------------------------------------------------------------ self-test
def _selftest():
    """Matching and statistic on synthetic sets with a known answer (no data)."""
    sig = np.linspace(1.0, 4.0, 61); pe = 0.2 + 0.25 * sig; ret = 100 * sig
    mk = lambda f: dict(eta=np.linspace(0.1, 0.9, 61), sig=sig, pe=pe, ret=ret, nk=f * 0.3 * sig, tk=pe / sig,
                        uuk=f * np.ones(61), vvk=np.ones(61), wwk=np.ones(61))
    s = pair_stat(mk(1.0), mk(1.7), "M3")
    assert abs(s["rho"] - 1.7) < 1e-12 and s["n"] >= 61, s
    B = mk(1.0); B["ret"] = 2 * ret
    assert pair_stat(mk(1.0), B, "M3")["n"] < pair_stat(mk(1.0), B, "M2")["n"]
    print("self-test: synthetic rho 1.7 recovered exactly; Re_t mismatch removes M3 pairs: ok")


_selftest()
SETS = {st: {nm: fn(st) for nm, (_, fn) in CASES.items()} for st in (1, 2)}

print("\ncase points in band (native | every second point), y/delta and y+ ranges of the band")
for nm, (fl, _) in CASES.items():
    a, b = SETS[1][nm], SETS[2][nm]
    print(f"  {nm:13} {fl:8} n {len(a['eta']):3d} | {len(b['eta']):3d}   y/delta {a['eta'].min():.3f}-{a['eta'].max():.3f}"
          f"   y+ {a['yp'].min():7.1f}-{a['yp'].max():7.1f}")
if STRUCTURE:
    print("structure probe only: no tested quantity computed")
    sys.exit(0)

# identity check: -uv/k = pi/sigma at every band point (exact by construction; caution of section 3)
idmax = max(float(np.max(np.abs(SETS[1][nm]["tk"] - SETS[1][nm]["pe"] / SETS[1][nm]["sig"]) / SETS[1][nm]["tk"])) for nm in CASES)
print(f"\nidentity -uv/k = (P/eps)/sigma, max relative residual over all band points: {idmax:.1e}")
lo, hi = (1 - TOL_PE / 0.3) / (1 + TOL_SIG), (1 + TOL_PE / 0.3) * (1 + TOL_SIG)
print(f"  so in M2 the -uv/k ratio is fixed to within the match tolerances (at P/eps >= 0.3: {lo:.3f}-{hi:.3f})")

ROWS = {}


def row(a, b, mode, label):
    s1, s2 = pair_stat(SETS[1][a], SETS[1][b], mode), pair_stat(SETS[2][a], SETS[2][b], mode)
    conv = bool(s1["n"] and s2["n"] and abs(s1["rho"] / s2["rho"] - 1) <= RES_TOL)
    counted = bool(s1["n"] >= N_MIN and s1["da"] >= DISTINCT_MIN and s1["db"] >= DISTINCT_MIN and conv)
    ROWS[(a, b, mode)] = dict(s1=s1, s2=s2, counted=counted)
    if not s1["n"]:
        print(f"  {label:6} {mode} {a:13} -> {b:13} no matched points")
        return
    print(f"  {label:6} {mode} {a:13} -> {b:13} n {s1['n']:4d} ({s1['da']:3d},{s1['db']:3d})  rho N/k {s1['rho']:.3f} "
          f"[half {s2['rho'] if s2['n'] else float('nan'):.3f}] range {s1['rmin']:.2f}-{s1['rmax']:.2f} |ln| {abs(math.log(s1['rho'])):.3f}"
          f"  vv/k {s1['r_vvk']:.3f} uu/k {s1['r_uuk']:.3f} ww/k {s1['r_wwk']:.3f} -uv/k {s1['r_tk']:.3f}"
          f"  sigma {s1['sig']:.2f} P/eps {s1['pe']:.2f} Re_t {s1['retA']:.0f}/{s1['retB']:.0f}"
          f"  y/d {s1['etaA'][0]:.2f}-{s1['etaA'][1]:.2f}/{s1['etaB'][0]:.2f}-{s1['etaB'][1]:.2f}  {'COUNTS' if counted else 'not counted'}")


for mode in ("M2", "M3"):
    print(f"\n=== matching {mode} ===")
    print("  controls (same flow; noise floor)")
    for a, b in CTRL:
        row(a, b, mode, "ctrl")
    print("  semi-blind (scout's pairs; not in the verdict)")
    for a, b in sorted(SEMI):
        row(a, b, mode, "semi")
    print("  decisive (D; HO2000 rows are D_HO)")
    for a, b in DEC:
        row(a, b, mode, "D")
    print("  reported only (pipe, boundary layer)")
    for a, b in REPORTED:
        row(a, b, mode, "rep")

print("\n=== reported: M1 (sigma only), ratio of -uv/k on D (a b12 check, not in the verdict) ===")
for a, b in DEC:
    s = pair_stat(SETS[1][a], SETS[1][b], "M1", key="tk")
    if s["n"]:
        sn = pair_stat(SETS[1][a], SETS[1][b], "M1")
        print(f"  M1 {a:13} -> {b:13} n {s['n']:4d}  -uv/k ratio {s['rho']:.3f}  N/k ratio {sn['rho']:.3f}"
              f"  P/eps {np.median(SETS[1][a]['pe']):.2f}/{np.median(SETS[1][b]['pe']):.2f} (band medians)")
    else:
        print(f"  M1 {a:13} -> {b:13} no matched points")

print("\n=== verdict ===")
sub = {}
for mode in ("M2", "M3"):
    ctrl = [abs(math.log(ROWS[(a, b, mode)]["s1"]["rho"])) for a, b in CTRL if ROWS[(a, b, mode)]["counted"]]
    dec = [(a, b, abs(math.log(ROWS[(a, b, mode)]["s1"]["rho"]))) for a, b in DEC if ROWS[(a, b, mode)]["counted"]]
    need = 3 if mode == "M2" else 2
    if not ctrl:
        sub[mode] = "INCONCLUSIVE"; why = "no counted control pair (floor undefined)"; F = float("nan")
    else:
        F = max(ctrl); ts, tr = max(2 * F, math.log(1.25)), max(F, math.log(1.10))
        ho = any(b == "HO2000" for a, b, _ in dec)
        if len(dec) >= need and ho and all(v > ts for _, _, v in dec):
            sub[mode] = "STANDS"; why = f"all {len(dec)} counted D pairs have |ln rho| > {ts:.3f}"
        elif len(dec) >= need and float(np.median([v for _, _, v in dec])) <= tr:
            sub[mode] = "REFUTED"; why = f"median |ln rho| over {len(dec)} counted D pairs <= {tr:.3f}"
        else:
            sub[mode] = "PARTIAL"
            why = (f"counted D pairs {len(dec)} (need {need}), HO2000 among them: {ho}; "
                   f"pairs at or below {ts:.3f}: {[f'{a}->{b}' for a, b, v in dec if v <= ts]}")
    print(f"  {mode}: counted controls {len(ctrl)}, floor F {F:.3f}; counted D pairs {len(dec)}"
          f" (|ln rho| {', '.join(f'{v:.3f}' for _, _, v in dec)}) -> {sub[mode]} ({why})")
overall = ("STANDS" if sub["M2"] == sub["M3"] == "STANDS" else
           "REFUTED" if "REFUTED" in (sub["M2"], sub["M3"]) else "PARTIAL")
print(f"\nFROZEN-RULE VERDICT: D54 statement {overall} (nu-free sub-class [M2] {sub['M2']}; with Re_t [M3] {sub['M3']})")
