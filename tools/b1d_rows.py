#!/usr/bin/env python3
"""B1D stage two: generate reports/turbmom_ops/b1d/rows.json from committed data.

Rules: reports/turbmom_ops/b1d/SPEC.md governs; it keeps the thinning and floors of
reports/turbmom_ops/benchmark_1d_design.md (93ff30f), sections 3-4 and 16-17 (amendment 1: floors A1.2).  Nothing here runs a turbulence model.  F7 (free shear) and F5 transitional
roughness are outside this stage and are not read.

    python -I tools/b1d_rows.py            # writes rows.json, prints a summary
    python -I tools/b1d_rows.py --check    # builds the rows and compares with the committed rows.json

Thinning (design section 3): step 1 exclusions, step 2 duplicates (first in file order), step 3 six or fewer keeps
all, step 4 two parameters (10% groups on the input Re, most distinct q, tie larger Re, equal q keeps larger Re),
step 5 one parameter (6 targets, log-spaced when every p > 0, nearest unused, ascending, tie smaller p; fewer
candidates than targets keeps all, N3).
Bands: SPEC section 5, set by tools/b1d_bands.py (w_i source, w_ii independent sources, w_c own data, w_iii floor of
amendment 1, A1.2).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "reports" / "turbmom_ops" / "b1d" / "rows.json"
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from turbmom import data as D  # noqa: E402  (profile readers shared with the scorecard)

NMAX = 6
DESIGN = "reports/turbmom_ops/b1d/SPEC.md (thinning and floors from benchmark_1d_design.md @ 93ff30f and its amendment 1)"

# ---------------------------------------------------------------------------------------------------------
# floors (section 4.1 table with amendment 1, A1.2).  (value, kind)
FLOORS = {
    ("Ub+", "DNS"): 0.005,
    ("Cf", "DNS"): 0.01, ("Cf", "exp"): 0.02,
    ("Retau", "DNS"): 0.005, ("Retau", "exp"): 0.01,          # A1.2 (was 1% / 2%)
    ("lambda", "DNS"): 0.01, ("lambda", "exp"): 0.02,
    ("dU+", "DNS"): 0.3,                                      # absolute
    ("Re_theta", "DNS"): 0.03,
    ("H", "DNS"): 0.01,
}
ABSOLUTE = {"dU+"}

# ---------------------------------------------------------------------------------------------------------
# flows: row source, band-only sources, family
FLOWS = {
    "channel":        dict(family="F1", dirs=["channel_dns"], band_only=["wall_budget_dns/channel_lee_moser"]),
    "pipe":           dict(family="F1", dirs=["pipe_dns", "superpipe_mckeon2004"],
                           band_only=["wall_budget_dns/pipe_el_khoury"], excluded=["wall_budget_dns/pipe_pirozzoli2021"]),
    "open_channel":   dict(family="F1", dirs=["open_channel_dns"], band_only=[]),
    "annulus_axial":  dict(family="F1", dirs=["annulus_dns"], band_only=["annulus_wang2026"]),
    "couette":        dict(family="F2", dirs=["couette_dns"], band_only=["couette_dns_lee_moser2018"]),
    "couette_poiseuille": dict(family="F2", dirs=["couette_poiseuille_kkh", "couette_poiseuille_corenflos",
                                                  "couette_poiseuille_cpqs", "couette_poiseuille_cheng2023"],
                               band_only=["couette_poiseuille"]),
    "rotating_channel": dict(family="F3", dirs=["rotating_channel_dns"], band_only=[]),
    "rotating_pipe":  dict(family="F3", dirs=["rotating_pipe_dns"], band_only=[]),
    "curved_channel": dict(family="F3", dirs=["curved_channel_dns"], band_only=["annulus_dns"]),
    "injection_suction": dict(family="F4", dirs=["channel_injection_suction"], band_only=[]),
    "rough_wall":     dict(family="F5", dirs=["rough_wall"], band_only=[]),
    "compressible_channel": dict(family="F6", dirs=["compressible_dns"], band_only=[]),
    "compressible_pipe":    dict(family="F6", dirs=["compressible_dns"], band_only=[]),
    "sink_flow":      dict(family="F8", dirs=["sink_flow_spalart1986"], band_only=[]),
}

# ---------------------------------------------------------------------------------------------------------
# references: type, independence group, year, whether the source states an uncertainty for the quantity
REFS = {
    "HJ2006":   dict(cite="Hoyas & Jimenez 2006/2008 (Phys. Fluids 18, 011702; 20, 101511)", type="DNS", group="UPM-Jimenez", year=2008, code="spectral channel (UPM)"),
    "LDJ2014":  dict(cite="Lozano-Duran & Jimenez 2014 (Phys. Fluids 26, 011702)", type="DNS", group="UPM-Jimenez", year=2014, code="spectral channel (UPM)"),
    "LM2015":   dict(cite="Lee & Moser 2015 (J. Fluid Mech. 774, 395)", type="DNS", group="Lee-Moser", year=2015, code="Fourier-Chebyshev (UT Austin)"),
    "P2024":    dict(cite="Pirozzoli 2024 (J. Fluid Mech. 989, A5); Pirozzoli & Wei 2025", type="DNS", group="Pirozzoli-Rome", year=2024, code="finite difference, cylindrical"),
    "EK2013":   dict(cite="El Khoury et al. 2013 (Flow Turb. Combust. 91, 475)", type="DNS", group="KTH-Schlatter", year=2013, code="Nek5000"),
    "McK2004":  dict(cite="McKeon et al. 2004 (J. Fluid Mech. 501, 135)", type="exp", group="Princeton-Smits", year=2004, code="Princeton Superpipe"),
    "P2023":    dict(cite="Pirozzoli 2023 (J. Fluid Mech. 971, A15)", type="DNS", group="Pirozzoli-Rome", year=2023, code="finite difference MAC"),
    "O2025":    dict(cite="Orlandi, Soldati & Pirozzoli 2025 (J. Fluid Mech. 1009, A29)", type="DNS", group="Pirozzoli-Rome", year=2025, code="finite difference, cylindrical"),
    "W2026":    dict(cite="Wang, Zhang & Zhao 2026 (J. Fluid Mech. 1037, A18)", type="DNS", group="Zhao-Wang", year=2026, code="HiPSTAR"),
    "P2014":    dict(cite="Pirozzoli, Bernardini & Orlandi 2014 (J. Fluid Mech. 758, 327)", type="DNS", group="Pirozzoli-Rome", year=2014, code="finite difference"),
    "HO2024":   dict(cite="Hoyas & Oberlack 2024 (J. Fluid Mech. 987, R9)", type="DNS", group="Hoyas-Oberlack", year=2024, code="spectral"),
    "LM2018":   dict(cite="Lee & Moser 2018 (J. Fluid Mech. 842, 128)", type="DNS", group="Lee-Moser", year=2018, code="Fourier-Chebyshev (UT Austin)"),
    "KKH1993":  dict(cite="Kuroda, Kasagi & Hirata 1993 (9th Symp. Turb. Shear Flows); ERCOFTAC case 046", type="DNS", group="Tokyo-Kasagi", year=1993, code="Fourier-Chebyshev"),
    "Cor1993":  dict(cite="Corenflos et al. 1993 (5th Int. Symp. Refined Flow Modelling); ERCOFTAC case 036", type="exp", group="Lille-Stanislas", year=1993, code="hot-wire, Lille facility"),
    "CPQS2017": dict(cite="Coleman, Pirozzoli, Quadrio & Spalart 2017 (Flow Turb. Combust. 99, 553), code C", type="DNS", group="CPQS", year=2017, code="spectral code C"),
    "Cheng2023": dict(cite="Cheng, Pullin, Samtaney & Luo 2023 (J. Fluid Mech. 955, A4)", type="DNS", group="Cheng-KAUST", year=2023, code="Cheng et al."),
    "B2017":    dict(cite="Brethouwer 2017 (J. Fluid Mech. 828, 424)", type="DNS", group="Brethouwer-KTH", year=2017, code="spectral"),
    "X2024":    dict(cite="Xiao, Ceci, Orlandi & Pirozzoli 2024 (J. Fluid Mech. 996, A24)", type="DNS", group="Pirozzoli-Rome", year=2024, code="finite difference, rotating pipe"),
    "Por2026":  dict(cite="Porpora et al. 2026 (AIAA J., doi:10.2514/1.J067160), stats files", type="DNS", group="Pirozzoli-Rome", year=2026, code="finite difference, cylindrical"),
    "Sol2025":  dict(cite="Soldati et al. 2025 (J. Fluid Mech. 1007, A28), Table 1", type="DNS", group="Pirozzoli-Rome", year=2025, code="finite difference, cylindrical"),
    "SK1995":   dict(cite="Sumitani & Kasagi 1995 (AIAA J. 33(12)); THTLAB CH122_BS.WL1", type="DNS", group="Tokyo-Kasagi", year=1995, code="Fourier-Chebyshev"),
    "Nik1933":  dict(cite="Nikuradse 1933 (VDI-Forschungsheft 361; NACA TM 1292)", type="exp", group="Gottingen-Nikuradse", year=1933, code="sand-roughened pipes"),
    "Y2022":    dict(cite="Yang, Stroh, Chung & Forooghi 2022 (J. Fluid Mech. 941, A47), G24 surface", type="DNS", group="Karlsruhe-Forooghi", year=2022, code="minimal-channel DNS"),
    "MP2016":   dict(cite="Modesti & Pirozzoli 2016 (Int. J. Heat Fluid Flow 59, 33)", type="DNS", group="Pirozzoli-Rome", year=2016, code="finite difference, compressible channel"),
    "MP2019":   dict(cite="Modesti & Pirozzoli 2019 (Int. J. Heat Fluid Flow 76, 100)", type="DNS", group="Pirozzoli-Rome", year=2019, code="compressible pipe"),
    "Sp1986":   dict(cite="Spalart 1986 (J. Fluid Mech. 172, 307; NASA TM-88220)", type="DNS", group="Spalart-NASA", year=1986, code="spectral sink flow"),
}


def f_(x):
    return None if x is None else float(x)


# ---------------------------------------------------------------------------------------------------------
# numerical table reading
def numeric(path, comment=("%", "#", "*")):
    return D._numeric_rows(path)


def read_lines_header(path, prefix="#"):
    return [l for l in Path(path).read_text(errors="replace").splitlines() if l.lstrip().startswith(prefix)]


def trap(y, x):
    return float(np.trapezoid(y, x))


def extrapolate_to_one(eta, U, n=4):
    """Linear extrapolation of the last n rows to eta = 1 (the README of couette_dns, target-definition check)."""
    p = np.polyfit(eta[-n:], U[-n:], 1)
    return float(np.polyval(p, 1.0))


# ---------------------------------------------------------------------------------------------------------
# candidate and thinning machinery
class Cand(dict):
    """One candidate row.  Keys: id, flow, qid, qty, label, value, ref (key into REFS), params, inputs, order,
    re (input Re for step 4), q (parameter for steps 4-5), p (one-parameter for step 5), dup_key, excl, t2, notes."""


EXCLUDED = []


def exclude(c, step, reason):
    EXCLUDED.append(dict(id=c["id"], flow=c["flow"], quantity=c["qid"], step=step, reason=reason))


def step2_duplicates(cands):
    """Keep the first in file order among candidates that share dup_key (every parameter value)."""
    seen, out = {}, []
    for c in sorted(cands, key=lambda c: c["order"]):
        k = c.get("dup_key")
        if k is not None and k in seen:
            exclude(c, 2, f"duplicate of {seen[k]} (shares every parameter value); the first in file order is kept")
            continue
        if k is not None:
            seen[k] = c["id"]
        out.append(c)
    return out


def groups_10pct(cands):
    cs = sorted(cands, key=lambda c: c["re"])
    groups, cur = [], []
    for c in cs:
        if cur and c["re"] <= cur[0]["re"] * 1.10 + 1e-12:
            cur.append(c)
        else:
            if cur:
                groups.append(cur)
            cur = [c]
    if cur:
        groups.append(cur)
    return groups


def step4(cands, log):
    gs = groups_10pct(cands)
    info = []
    best = None
    for g in gs:
        nq = len({round(c["q"], 12) for c in g})
        info.append((min(c["re"] for c in g), max(c["re"] for c in g), nq))
        key = (nq, max(c["re"] for c in g))
        if best is None or key > best[0]:
            best = (key, g)
    g = best[1]
    log.append("step4 groups (Re_min, Re_max, distinct q): " + "; ".join(f"({a:g}, {b:g}, {n})" for a, b, n in info)
               + f"; chosen group Re {min(c['re'] for c in g):g}-{max(c['re'] for c in g):g}")
    byq = {}
    for c in g:
        k = round(c["q"], 12)
        if k not in byq or c["re"] > byq[k]["re"]:
            if k in byq:
                exclude(byq[k], 4, "equal q inside the chosen group: the larger Re is kept")
            byq[k] = c
        else:
            exclude(c, 4, "equal q inside the chosen group: the larger Re is kept")
    kept = list(byq.values())
    for c in cands:
        if c not in g:
            exclude(c, 4, "not in the chosen 10% Re group")
    return kept


def step5(cands, log, pkey="p"):
    ps = [c[pkey] for c in cands]
    lo, hi = min(ps), max(ps)
    logscale = all(p > 0 for p in ps)
    tf = (lambda x: math.log(x)) if logscale else (lambda x: x)
    targets = [tf(lo) + (tf(hi) - tf(lo)) * i / (NMAX - 1) for i in range(NMAX)]
    unused = list(cands)
    kept = []
    for t in targets:
        if not unused:
            break
        c = min(unused, key=lambda c: (abs(tf(c[pkey]) - t), c[pkey]))
        unused.remove(c)
        kept.append(c)
    log.append(f"step5 {'log' if logscale else 'linear'}-spaced targets over {lo:g}..{hi:g} (6): kept "
               + ", ".join(f"{c[pkey]:g}" for c in kept))
    for c in unused:
        exclude(c, 5, "not the nearest unused candidate to any of the 6 targets")
    return kept


def thin(cands, mode, log, pkey="p"):
    """cands: after steps 1-2.  mode: 'one' (p), 'two' (Re and q; then step 5 on q) or 'auto' (<= 6 keeps all)."""
    cands = sorted(cands, key=lambda c: c["order"])
    if len(cands) <= NMAX:
        log.append(f"step3 {len(cands)} candidates <= 6: all kept")
        return cands
    if mode == "two":
        cands = step4(cands, log)
        if len(cands) <= NMAX:
            log.append(f"after step4 {len(cands)} candidates; fewer targets than 6 means all kept (N3)")
            return step5(cands, log, "q")
        return step5(cands, log, "q")
    return step5(cands, log, pkey)


# ---------------------------------------------------------------------------------------------------------
# T2 window points (section 4.2)
def windows(yp, eta, wall="", delta_note=""):
    """Wall flows, one wall: log window y+ >= 30 and y/delta <= 0.15 (skipped if fewer than 5 points);
    outer window 0.15 < y/delta <= 1."""
    yp, eta = np.asarray(yp, float), np.asarray(eta, float)
    ok = np.isfinite(yp) & np.isfinite(eta)
    lg = ok & (yp >= 30) & (eta <= 0.15)
    ou = ok & (eta > 0.15) & (eta <= 1.0)
    r = lambda a: [float(f"{v:.6g}") for v in a]
    out = dict(wall=wall, delta=delta_note,
               log=dict(n=int(lg.sum()), y_over_delta=r(eta[lg]), y_plus=r(yp[lg])),
               outer=dict(n=int(ou.sum()), y_over_delta=r(eta[ou]), y_plus=r(yp[ou])))
    if out["log"]["n"] < 5:
        out["log"] = dict(n=int(lg.sum()), skipped="fewer than 5 points in the log window")
    return out


def no_t2(why):
    return [dict(unavailable=why)]


def interp_zero(x, f):
    """First zero crossing of f(x) (linear interpolation), or None."""
    s = np.sign(f)
    idx = np.where(s[:-1] * s[1:] < 0)[0]
    if len(idx) == 0:
        return None
    i = idx[0]
    return float(x[i] - f[i] * (x[i + 1] - x[i]) / (f[i + 1] - f[i]))


def mk(**kw):
    kw.setdefault("notes", [])
    kw.setdefault("t2", None)
    kw.setdefault("dup_key", None)
    return Cand(kw)


# ---------------------------------------------------------------------------------------------------------
# flow builders: return {qid: dict(flow, qty, label, cands, mode, pkey, log)} (steps 1 done here)
GROUPS = []


def add_group(flow, qid, qty, label, cands, mode="auto", pkey="p", unit="frac", extra_notes=None, cap_note=None):
    GROUPS.append(dict(flow=flow, qid=qid, qty=qty, label=label, cands=cands, mode=mode, pkey=pkey, unit=unit,
                       notes=extra_notes or [], cap_note=cap_note))


def build_channel():
    files = [(DATA / "channel_dns" / f"hoyas_jimenez_Re{n}.prof", "HJ2006", n) for n in (180, 550, 950, 2000)]
    files.append((DATA / "channel_dns" / "lozano_jimenez_Re4200.prof", "LDJ2014", 4200))
    cs = []
    for i, (f, ref, nom) in enumerate(files):
        p = D._channel(f, ref, re_from_grid=True)
        ub = float(np.trapezoid(p.U, p.eta))
        eta = p.eta
        def t2(p=p):
            return [windows(p.yp, p.eta, "wall", "half-height h")]
        cs.append(mk(id=f"channel.Ub.Re{p.Re_tau:.0f}", flow="channel", qid="channel.Ub", qty="Ub+", ref=ref,
                     value=ub, order=i, pm=float(p.Re_tau), params=dict(Re_tau_grid=float(p.Re_tau), Re_tau_nominal=nom),
                     inputs=dict(Re_tau=float(p.Re_tau), note="Re_tau from the file's own y+/(y/h) grid (Result 37); header nominal "
                                 f"{nom}; Re_b is not tabulated, U_b+ is integrated from the profile"),
                     src=str(f.relative_to(ROOT)), t2=t2,
                     notes=[f"U_b+ = trapezoid integral of U+ over y/h in [0, {eta[-1]:.4g}] of the committed profile"]))
    add_group("channel", "channel.Ub", "Ub+", "U_b+ (bulk velocity in wall units)", cs)


def build_pipe():
    cs = []
    for i, f in enumerate(sorted((DATA / "pipe_dns").glob("Pipe_profiles_Retau*.dat"), key=lambda f: int(f.stem.split("Retau")[1]))):
        p = D._pipe(f)
        re_b, lam = p.meta["Re_b"], p.meta["friction_factor"]
        ub_hdr = re_b / (2.0 * p.Re_tau)
        ub_lam = math.sqrt(8.0 / lam)
        ub_int = float(2 * np.trapezoid(p.U * (1 - p.eta), p.eta))
        def t2(p=p):
            return [windows(p.yp, p.eta, "wall", "pipe radius R")]
        cs.append(mk(id=f"pipe.Ub.Re{p.Re_tau:.0f}", flow="pipe", qid="pipe.Ub", qty="Ub+", ref="P2024", value=ub_hdr,
                     order=i, pm=float(p.Re_tau),
                     params=dict(Re_tau=float(p.Re_tau), Re_b=re_b),
                     inputs=dict(Re_b=re_b, note="constant flow rate; Re_tau is an outcome"),
                     src=str(f.relative_to(ROOT)), t2=t2,
                     notes=[f"U_b+ = Re_b/(2 Re_tau) from the file header; sqrt(8/lambda) = {ub_lam:.4f}; profile integral "
                            f"(axis row missing) = {ub_int:.4f}"]))
    add_group("pipe", "pipe.Ub", "Ub+", "U_b+ (bulk velocity in wall units)", cs)

    # Superpipe lambda
    rows = [l.split(",") for l in (DATA / "superpipe_mckeon2004" / "friction.csv").read_text().splitlines()[1:]]
    pr = {}
    for l in (DATA / "superpipe_mckeon2004" / "profiles.csv").read_text().splitlines()[1:]:
        s_ = l.split(",")
        pr.setdefault(s_[0], []).append((float(s_[4]), float(s_[5])))      # (y/R, y+)
    kept = []
    for i, r in enumerate(rows):
        fid, survey, re_d, re_tau, lam = r[0], int(r[1]), float(r[2]), float(r[3]), float(r[4])
        pts = pr.get(fid, [])
        c = mk(id=f"superpipe.lambda.{fid}", flow="pipe", qid="pipe.lambda_superpipe", qty="lambda", ref="McK2004", value=lam, order=i,
               pm=re_tau, params=dict(survey=survey, file=fid, Re_D=re_d, Re_tau=re_tau), p=re_d,
               inputs=dict(Re_D=re_d, note="Re_D from the facility; Re_tau is derived from the pressure drop"),
               src="data/superpipe_mckeon2004/friction.csv", dup_key=(re_d, re_tau),
               t2=(lambda pts=pts: [windows([b for _, b in pts], [a for a, _ in pts], "wall", "pipe radius R")]),
               notes=["no lambda uncertainty at a stated level is in the committed README (it gives velocity +-0.3% and U+ +-0.57% at 95%, and a ~1% "
                      "reprocessing spread); the paper itself is not read, so w_i = 0 and the 2% experimental floor sets w"])
        if survey in (22, 23, 26):
            exclude(c, 1, "survey flagged possibly roughness-affected by the data README (surveys 22, 23, 26)")
        else:
            kept.append(c)
    add_group("pipe", "pipe.lambda_superpipe", "lambda", "lambda (Darcy friction factor, Superpipe)", kept, mode="one", pkey="p",
              extra_notes=["thinning variable p = Re_D (the judge's hand list is the same with p = Re_tau)"])


def build_open_channel():
    cs = []
    for i, f in enumerate(sorted((DATA / "open_channel_dns").glob("oc_Retau*_profiles.dat"), key=lambda f: int(f.stem.split("Retau")[1].split("_")[0]))):
        p = D._open_channel(f)
        re_b = p.meta["Re_b"]
        ub = re_b / p.Re_tau
        ub_prof = float(np.trapezoid(np.r_[0.0, p.U, p.U[-1]], np.r_[0.0, p.eta, 1.0])) if p.eta[0] > 0 else \
            float(np.trapezoid(np.r_[p.U, p.U[-1]], np.r_[p.eta, 1.0]))
        note = "U_b+ = Re_b/Re_tau from the flowprop file"
        if abs(ub / ub_prof - 1) > 0.002:                       # targets check, 2026-12-21
            note = (f"U_b+ from the profile: the flowprop Re_b = {re_b:.0f} disagrees with the profile by {100 * (ub / ub_prof - 1):+.2f}%, "
                    f"while the README's nominal Re_b = {round(ub_prof * p.Re_tau, -2):.0f} agrees with it")
            ub, re_b = ub_prof, ub_prof * p.Re_tau
        def t2(p=p):
            return [windows(p.yp, p.eta, "wall", "depth h (zero-stress surface)")]
        cs.append(mk(id=f"open_channel.Ub.Re{p.Re_tau:.0f}", flow="open_channel", qid="open_channel.Ub", qty="Ub+", ref="P2023",
                     value=ub, order=i, pm=float(p.Re_tau), params=dict(Re_tau=float(p.Re_tau), Re_b=re_b),
                     inputs=dict(Re_b=re_b, note="constant bulk velocity; Re_tau is an outcome"), src=str(f.relative_to(ROOT)),
                     t2=t2, notes=[note + "; four Re_tau~1000 sensitivity runs have no profile file and are not rows"]))
    add_group("open_channel", "open_channel.Ub", "Ub+", "U_b+", cs)


def build_annulus():
    rows = [l.split() for l in (DATA / "annulus_dns" / "orlandi2025_axial.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    for qid, key, qlab, col in (("annulus_axial.Cf_inner", "Cf_i", "C_f inner wall", 3), ("annulus_axial.Cf_outer", "Cf_o", "C_f outer wall", 4)):
        cs = []
        for i, r in enumerate(rows):
            ri, alpha, rb = float(r[0]), float(r[1]), float(r[2])
            cs.append(mk(id=f"annulus_axial.{key}.alpha{alpha:g}", flow="annulus_axial", qid=qid, qty="Cf", ref="O2025",
                         value=float(r[col]), order=i, pm=(alpha, rb / 2.0), re=rb, q=alpha, p=alpha,
                         params=dict(r_i_over_gap=ri, alpha=alpha, R_b=rb),
                         inputs=dict(alpha=alpha, R_b=rb, note="axial pressure-driven, constant flow rate; lengths in gap delta"),
                         src="data/annulus_dns/orlandi2025_axial.dat", dup_key=(alpha, rb), t2=lambda: no_t2("integral data only (C_f table)"),
                         notes=["q = alpha = r_i/r_o (section 16 N1)"]))
        add_group("annulus_axial", qid, "Cf", qlab, cs, mode="two")


def build_couette():
    cs = []
    files = sorted((DATA / "couette_dns").glob("coue*.dat"), key=lambda f: int(f.stem[4:])) + \
            sorted((DATA / "couette_dns").glob("Cou*.avg.txt"))
    for i, f in enumerate(files):
        p = D._couette(f)
        a = numeric(f)
        eta = a[:, 0]
        uc = extrapolate_to_one(eta, p.U)
        cf = 2.0 / uc ** 2
        ref = "HO2024" if f.name.startswith("Cou") else "P2014"
        def t2(p=p):
            return [windows(p.yp, p.eta, "wall (folded half channel)", "half-height h")]
        cs.append(mk(id=f"couette.Cf.Re{p.Re_tau:.0f}", flow="couette", qid="couette.Cf", qty="Cf", ref=ref, value=cf, order=i,
                     pm=float(p.Re_tau), params=dict(Re_tau=float(p.Re_tau), u_c_plus=uc),
                     inputs=dict(Re_c=float(p.Re_tau) * uc, note="Re_c = h u_c/nu (u_c = half the wall-speed difference); "
                                 "Re_c from Re_tau times the extrapolated u_c+"),
                     src=str(f.relative_to(ROOT)), t2=t2,
                     notes=["C_f = 2/u_c+^2, u_c+ = linear extrapolation of the last four rows to y/h = 1 (data README, target-definition check)"]))
    add_group("couette", "couette.Cf", "Cf", "C_f = 2 tau_w/(rho u_c^2)", cs)


def kkh_closure(a, uw, pp, ref_f, ref_m, wall):
    """How far the source's own numbers disagree (SPEC section 5): the largest relative difference between the printed Re_tau
    of this wall and the values implied by the force balance 2 P Re^2 = Re_f^2 + Re_m^2 (both walls) and by the wall slope of
    the profile (moving wall; the profile is in fixed-wall units, so the fixed-wall slope is 1 by construction)."""
    G = 2 * pp * uw ** 2
    me, other = (ref_f, ref_m) if wall == "fixed" else (ref_m, ref_f)
    alts = [math.sqrt(max(G - other ** 2, 0.0))]
    if wall == "moving":
        k = np.argsort(-a[:, 0])[:3]
        c = np.polyfit(a[k, 0] - a[k[0], 0], a[k, 1], 2)
        alts.append(ref_f * math.sqrt(abs(c[1]) / ref_f))
    return max(abs(v / me - 1) for v in alts)


def stress_closure(y, yp, u, rho, mu, uv, pipe):
    """Supersonic flows: |tau - 1|, tau the wall stress (in the file's own wall units) that the file's total stress implies.
    Total stress mu dU+/dy+ + rho uv+ is fitted by tau (1 - y/h), least squares over the layer.  The pipe file's stresses
    are first multiplied by rho_b/rho_w (its README: the balance closes only then)."""
    if pipe:
        wt = 1 - y
        uv = uv * np.trapezoid(rho * wt, y) / np.trapezoid(wt, y)
    t, g, dy = mu * np.gradient(u, yp) + rho * uv, 1 - y, np.gradient(y)
    return abs(float(np.sum(dy * t * g) / np.sum(dy * g * g)) - 1)


def build_cp():
    cp = DATA
    # --- KKH (both walls)
    for wall, key, lab in (("fixed", "f", "Re_tau, fixed wall"), ("moving", "m", "Re_tau, moving wall")):
        cs = []
        for i in (1, 2, 3):
            f = cp / "couette_poiseuille_kkh" / f"kkh_cp{i}.dat"       # header, force balance and wall slope disagree: w_c
            h = f.read_text().splitlines()[1]
            uw = float(h.split("Uw*delta/nu =")[1].split(",")[0])
            pp = float(h.split("dP/dx =")[1].split(",")[0])
            ref_f = float(h.split("u_tau_f*delta/nu =")[1].split("(")[0])
            ref_m = float(h.split("u_tau_m*delta/nu =")[1].split("(")[0])
            a = numeric(f)
            r = ref_m / ref_f
            y0 = 2.0 / (1.0 + r * r)                     # zero of the linear total stress, in delta from the fixed wall
            y = a[:, 0]
            if wall == "fixed":
                d, dl, ret = y, y0, ref_f
            else:
                d, dl, ret = 2.0 - y, 2.0 - y0, ref_m
            m = d <= dl + 1e-12
            def t2(d=d, dl=dl, ret=ret, m=m, wall=wall, y0=y0):
                return [windows((d * ret)[m], (d / dl)[m], wall, f"distance to the zero-stress point, {dl:.4f} half-widths (linear stress: 2/(1+r^2))")]
            cs.append(mk(id=f"cp_kkh.Retau_{wall}.CP{i}", flow="couette_poiseuille", qid=f"cp_kkh.Retau_{wall}", qty="Retau", ref="KKH1993",
                         value=ref_f if wall == "fixed" else ref_m, order=i, pm=None,
                         params=dict(Uw_delta_nu=uw, P=pp, Retau_fixed=ref_f, Retau_moving=ref_m, y_zero_stress_over_delta=round(y0, 4)),
                         inputs=dict(Uw_delta_over_nu=uw, minus_dP_dx_delta_over_rhoUw2=pp, note="moving wall at Uw, fixed wall at rest, pressure gradient imposed"),
                         src=str(f.relative_to(ROOT)), t2=t2, dup_key=(uw, pp), w_c=kkh_closure(a, uw, pp, ref_f, ref_m, wall),
                         notes=["Re_tau = u_tau delta/nu, delta = half gap; value as printed in the file header and README"]))
        add_group("couette_poiseuille", f"cp_kkh.Retau_{wall}", "Retau", f"KKH {lab}", cs)

    # --- Corenflos (both walls; experiment)
    hdr = [l.split() for l in (cp / "couette_poiseuille_corenflos" / "corenflos_cases.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    cases = {r[0]: dict(Re_q=float(r[1]), Re_w=float(r[2]), Uw=float(r[3]), um=float(r[4]), uf=float(r[5])) for r in hdr}
    # (case, file, order): the Couette-type case has two stations; step 2 keeps the first in file order, typcou4 (amendment 2, A2.5)
    filemap = [("pure_poiseuille", "poispur1"), ("poiseuille_type", "typpoi5"), ("intermediate_type", "typint5"),
               ("couette_type", "typcou4"), ("couette_type", "typcou5")]
    nu, hgap = 1.5e-5, 0.0297
    delta = hgap / 2.0
    for wall in ("fixed", "moving"):
        cs = []
        for i, (cn, fn) in enumerate(filemap):
            c = cases[cn]
            f = cp / "couette_poiseuille_corenflos" / f"corenflos_{fn}.dat"
            ut = c["uf"] if wall == "fixed" else c["um"]
            ret = ut * delta / nu
            cand = mk(id=f"cp_corenflos.Retau_{wall}.{cn}" + (f".{fn}" if cn == "couette_type" else ""), flow="couette_poiseuille", qid=f"cp_corenflos.Retau_{wall}", qty="Retau",
                      ref="Cor1993", value=ret, order=i, pm=None,
                      params=dict(case=cn, station_file=fn, Re_q=c["Re_q"], Re_w=c["Re_w"], u_tau_m_s=ut, delta_mm=delta * 1e3),
                      dup_key=(cn,),
                      inputs=dict(Re_q=c["Re_q"], Re_w=c["Re_w"], note="Re_q = Uq h/nu, Re_w = Uw h/nu, h = 29.7 mm full gap, nu = 1.5e-5"),
                      src="data/couette_poiseuille_corenflos/corenflos_cases.dat", file=str(f.relative_to(ROOT)),
                      notes=["quantity Re_tau = u_tau delta/nu with delta = h/2 = 14.85 mm; the experiment is stated in u_tau (m/s), 1% floor applies to either"])
            if cn == "intermediate_type" and wall == "moving":
                exclude(cand, 1, "zero-stress rule: Corenflos' intermediate moving wall has dU/dy ~ 0 (u_tau_m = 0.036 m/s is the source's near-zero value)")
                continue
            if cn == "pure_poiseuille":
                exclude(cand, 1, "Uw = 0 is a plain channel, which F1 covers (amendment 2, A2.5)")
                continue
            # T2: linear stress law from the two wall stresses; walls sign convention as the source's magnitudes
            same = cn == "couette_type"
            cand["notes"].append("couette-type: stations 4 (typcou4) and 5 (typcou5) share every parameter; step 2 keeps the first in file order, typcou4" if same else "station 5 profile file")
            r2 = (c["um"] / c["uf"]) ** 2
            if same:
                y0 = None
            else:
                y0 = 1.0 / (1.0 + r2)                 # distance from the FIXED wall as a fraction of h (stress changes sign)
            def t2(f=f, wall=wall, y0=y0, ret=ret, cn=cn, c=c):
                a = numeric(f)
                ymov = a[:, 0]                          # y/h from the moving wall
                ufix = a[:, 1]
                ok = np.isfinite(ufix)
                d = (1 - ymov) if wall == "fixed" else ymov     # distance from this wall, /h
                if y0 is None:
                    dl = 0.5
                    note = "no sign change of the stress in the gap (Couette-type): delta = half gap, each wall takes its own half"
                else:
                    dl = y0 if wall == "fixed" else 1.0 - y0
                    note = f"distance to the zero-stress point from the linear stress law, {dl:.4f} h"
                m = ok & (d <= dl + 1e-12)
                return [windows((2 * d * ret)[m], (d / dl)[m], wall, note)]
            cand["t2"] = t2
            cs.append(cand)
        add_group("couette_poiseuille", f"cp_corenflos.Retau_{wall}", "Retau", f"Corenflos Re_tau (u_tau), {wall} wall", cs)

    # --- CPQS (FPG wall only)
    tab = [l.split() for l in (cp / "couette_poiseuille" / "coleman2017_table1.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    codeC = [(float(r[0]), float(r[1]), float(r[2])) for r in tab if r[3] == "3"]
    cs = []
    for i, f in enumerate(sorted((cp / "couette_poiseuille_cpqs").glob("cpqs_C*.dat"), key=lambda f: (int(f.stem.split("_C")[1][:-1].replace("a", "")), f.stem[-1]))):
        a = numeric(f)
        re = float(f.stem.split("_C")[1][:-1])
        dudy0 = a[0, 6]
        ret = re * math.sqrt(abs(dudy0) / re)
        tau_ratio = None
        # tabulated input: Table 1 row of code C with this Re and the file's residual APG stress (README mapping)
        hdr3 = read_lines_header(f)[2]
        tau_apg = float(hdr3.split("tau_APG/tau_FPG =")[1].split(",")[0])
        P_file = float(hdr3.split("=")[-1])
        best = min((t for t in codeC if t[0] == re), key=lambda t: abs(t[2] - tau_apg))
        P = best[1]
        def t2(a=a, ret=ret):
            d = (a[:, 0] + 1.0)                          # distance from the FPG wall / h
            return [windows(d * ret, d / 2.0, "FPG wall", "distance to the zero-stress point = 2h (the APG wall carries ~zero stress)")]
        cs.append(mk(id=f"cp_cpqs.Retau_fpg.{f.stem.split('cpqs_')[1]}", flow="couette_poiseuille", qid="cp_cpqs.Retau_fpg", qty="Retau", ref="CPQS2017",
                     value=ret, order=i, pm=None,
                     params=dict(Re=re, P_table1=P, tau_APG_over_tau_FPG=tau_apg, P_fitted_in_file=P_file),
                     inputs=dict(Re_Uw_h_over_nu=re, P=P, note="P = -(dP/dx)h/(rho Uw^2) from Coleman 2017 Table 1 (tabulated input, section 14 P4); the file's fitted P is recorded, not used"),
                     src=str(f.relative_to(ROOT)), dup_key=(re, P), t2=t2,
                     notes=["Re_tau,FPG = Re * sqrt(|dU/dy h/Uw| / Re) at the wall row", f"APG wall (tau ratio {tau_apg:.2e}) is not a row: zero-stress rule"]))
    # C3000b: the source's own README calls it a second averaging of C3000 -> duplicate by step 2 (same Re and P)
    add_group("couette_poiseuille", "cp_cpqs.Retau_fpg", "Retau", "CPQS Re_tau on the FPG wall", cs)

    # --- Cheng (DNS-labelled rows)
    cs = []
    for i, l in enumerate([l.split() for l in (cp / "couette_poiseuille_cheng2023" / "cheng2023_table1.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]):
        re, meth, ret, th = float(l[0]), l[1], float(l[2]), float(l[3])
        c = mk(id=f"cp_cheng.Retau_top.Re{re:g}", flow="couette_poiseuille", qid="cp_cheng.Retau_top", qty="Retau", ref="Cheng2023",
               value=ret, order=i, pm=None, params=dict(Re=re, method=meth, theta_c_deg=th),
               inputs=dict(Re=re, note="Re = sqrt(Re_c^2 + Re_M^2); the zero-friction condition on the bottom wall fixes theta_c (an outcome, recorded as a target, never an input)"),
               src="data/couette_poiseuille_cheng2023/cheng2023_table1.dat", dup_key=(re,),
               t2=lambda: no_t2("integral data only (Table 1)"))
        if meth != "DNS":
            exclude(c, 1, f"method {meth}: only rows the source labels DNS are rows")
        elif re in (100, 300, 1000):
            exclude(c, 1, "source README_source.txt: laminar (Re 100, 300) or incipient turbulence (Re 1000)")
        else:
            cs.append(c)
    add_group("couette_poiseuille", "cp_cheng.Retau_top", "Retau", "Cheng Re_tau on the friction (top) wall", cs)


def build_rotating_channel():
    rows = [l.split() for l in (DATA / "rotating_channel_dns" / "brethouwer2017_table1.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    for qid, col, lab in (("rotating_channel.Retau_unstable", 3, "Re_tau on the unstable wall"), ("rotating_channel.Retau_stable", 4, "Re_tau on the stable wall")):
        cs = []
        for i, r in enumerate(rows):
            reb, ro = float(r[0]), float(r[1])
            c = mk(id=f"{qid}.Reb{reb:g}.Ro{ro:g}", flow="rotating_channel", qid=qid, qty="Retau", ref="B2017", value=float(r[col]), order=i,
                   pm=None, re=reb, q=ro, p=ro, params=dict(Re_b=reb, Ro=ro, Re_tau_mean=float(r[2])),
                   inputs=dict(Re_b=reb, Ro=ro, note="Re_b = U_b h/nu, Ro = 2 Omega h/U_b; Re_tau is an outcome"),
                   src="data/rotating_channel_dns/brethouwer2017_table1.dat", dup_key=(reb, ro),
                   t2=lambda: no_t2("integral data only (Table I)"))
            if ro == 0:
                exclude(c, 1, "Ro = 0 is the plain channel of F1, never an F3 row (step 1)")
                continue
            cs.append(c)
        add_group("rotating_channel", qid, "Retau", lab, cs, mode="two")


def build_rotating_pipe():
    lines = [l.split() for l in (DATA / "rotating_pipe_dns" / "summary_all_cases.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    cs = []
    for r in lines:
        idx, re0, N, reb, retau, lam = int(r[0]), float(r[1]), float(r[2]), float(r[8]), float(r[9]), float(r[11])
        c = mk(id=f"rotating_pipe.lambda.Re0_{re0:g}.N{N:g}" + f".case{idx}", flow="rotating_pipe", qid="rotating_pipe.lambda", qty="lambda", ref="X2024",
               value=lam * 1e-3, order=idx, pm=None, re=re0, q=N, p=N,
               params=dict(case_index=idx, Re_tau0_nominal=re0, N=N, Re_b=reb, Re_tau=retau, L_z_over_R=float(r[7])),
               inputs=dict(Re_b=reb, N=N, note="N = Omega R/u_b; Re_b nominal 5300..133000; Re_tau is an outcome"),
               src="data/rotating_pipe_dns/summary_all_cases.dat", dup_key=(re0, N),
               t2=(lambda re0=re0, N=N, retau=retau: [windows(*(lambda a: (a[:, 1], a[:, 1] / retau))(numeric(
                   DATA / "rotating_pipe_dns" / f"stats_inn_Retau{ {180.1: 180, 495.29: 500, 1136.59: 1140, 1979.32: 2000, 3020.16: 3000}[re0] }_N{N:g}.dat")),
                   "wall", "pipe radius R")]))
        if N == 0:
            exclude(c, 1, "N = 0 is the plain pipe of F1, never an F3 row (step 1)")
            continue
        cs.append(c)
    add_group("rotating_pipe", "rotating_pipe.lambda", "lambda", "lambda from the authors' file values (column 12)", cs, mode="two",
              extra_notes=["grouped by nominal Re_tau0 (column 2) per the table; same groups as Re_b (section 16 N4)"])


def build_curved():
    import re as _re
    files = sorted((DATA / "curved_channel_dns").glob("R*_Re*_stats_out.dat"))
    stats = {}
    for i, f in enumerate(files):
        m = _re.match(r"R(\d+)_Re(\d+)_stats_out", f.stem)
        R = 40.5 if m.group(1) == "40" else float(m.group(1))
        reb = float(m.group(2))
        a = numeric(f)
        stats[f] = (R, reb, a, i)
    for qid, side, lab in (("curved_channel.Cf_convex", "convex", "C_f on the convex (inner) wall"),
                           ("curved_channel.Cf_concave", "concave", "C_f on the concave (outer) wall")):
        cs = []
        for f, (R, reb, a, i) in stats.items():
            col10 = a[:, 9]
            cf = 2.0 * abs(col10[0] if side == "convex" else col10[-1]) / reb
            def t2(a=a, reb=reb, side=side, R=R, f=f):
                y = a[:, 1]
                cfx, cfv = [2.0 * abs(a[0, 9]) / reb, 2.0 * abs(a[-1, 9]) / reb]
                tau = a[:, 9] / reb + a[:, 8]          # (dU/dr - U/r)/Re_b + (-<u'v'>), U_b^2 units
                y0 = interp_zero(y, tau)
                basis = "zero of (dU/dr - U/r)/Re_b - <u'v'>"
                if y0 is None:
                    y0 = interp_zero(y, a[:, 10])
                    basis = "no zero of the stress; velocity peak used instead"
                if side == "convex":
                    d, dl, cfw = y, y0, cfx
                else:
                    d, dl, cfw = 1.0 - y, 1.0 - y0, cfv
                m = d <= dl
                yp = d * reb * math.sqrt(cfw / 2.0)
                return [windows(yp[m], (d / dl)[m], side, f"distance to the zero-stress point ({basis}) = {dl:.4f} H")]
            cs.append(mk(id=f"{qid}.R{R:g}.Re{reb:g}", flow="curved_channel", qid=qid, qty="Cf", ref="Por2026", value=cf, order=i, pm=None,
                         re=reb, q=R, p=R, params=dict(R_c_over_H=R, Re_b=reb), dup_key=(R, reb),
                         inputs=dict(Re_b=reb, r_c_over_H=R, note="constant flow rate in the azimuthal direction; H = gap; Dean cells averaged by the reference"),
                         src=str(f.relative_to(ROOT)), t2=t2,
                         notes=["C_f = 2 |col 10 at the wall row| / Re_b (the stats files, not the README's rounded table; section 3 table)"]))
        add_group("curved_channel", qid, "Cf", lab, cs, mode="two")


def build_injection():
    f = DATA / "channel_injection_suction" / "sumitani_kasagi_bs.dat"
    h = read_lines_header(f)
    num = lambda s: float(s)
    ret = num(h[1].split("Re_tau = delta u_tau/nu = ")[1].split(" ")[0])
    rem = num(h[2].split("Re_m = 2 delta Um/nu = ")[1].split(";")[0])
    ri = num(h[2].split("u_tau_i/u_tau = ")[1].split(",")[0])
    rs = num(h[2].split("u_tau_s/u_tau = ")[1].split(",")[0])
    ub_ratio = ret / (rem / 2.0)                     # u_tau(avg)/U_m, Um = Re_m nu/(2 delta)
    a = numeric(f)
    for qid, side, rat, lab in (("injection.Cf_blown", "blown", ri, "C_f on the blowing wall"), ("injection.Cf_suction", "suction", rs, "C_f on the suction wall")):
        cf = 2.0 * (rat * ub_ratio) ** 2
        def t2(a=a, rat=rat, side=side):
            y, uv = a[:, 0], a[:, 6]
            y0 = interp_zero(y[10:], uv[10:])        # zero of <u'v'> (data README), in average-u_tau wall units from the injection wall
            if side == "blown":
                d, dl, scale = y, y0, rat
            else:
                d, dl, scale = 2 * ret - y, 2 * ret - y0, rat
            m = d <= dl
            yp = d * scale                             # own-wall units: average-units distance times u_tau_wall/u_tau
            eta = d / dl
            return [windows(yp[m], eta[m], side, f"distance to the zero of <u'v'>, {dl:.2f} (average-u_tau wall units from this wall)")]
        c = mk(id=f"{qid}", flow="injection_suction", qid=qid, qty="Cf", ref="SK1995", value=cf, order=0, pm=None,
               params=dict(Re_tau_avg=ret, Re_m=rem, v0_over_u_tau=0.05, u_tau_wall_over_avg=rat, Re_tau_wall=rat * ret),
               inputs=dict(Re_m=rem, v0_over_Um=round(0.05 * ub_ratio, 6), note="uniform blowing/suction velocity v0 (v0/u_tau = 0.05 with the average u_tau; the source prints v0/Um = 0.0034, rounded); Re_tau is an outcome"),
               src=str(f.relative_to(ROOT)), t2=t2,
               notes=["C_f = 2 (u_tau,wall/U_m)^2, U_m = Re_m nu/(2 delta); header ratios u_tau,i/u_tau = 0.8146, u_tau,s/u_tau = 1.1570",
                      "one case; F4 turbulence values at transpiration markers are the declared SU2 smooth-wall choice (design section 7)"])
        add_group("injection_suction", qid, "Cf", lab, [c])


def rough_dU(ret, kp, lo=0.2, hi=0.3):
    """Smooth-minus-rough mean velocity over lo <= (y-d)/H <= hi at the same Re_tau: the reference measured as a model is."""
    a = np.array([[float(x) for x in l.split()] for l in (DATA / "rough_wall" / "yang2022_G24_profiles.dat").read_text().splitlines()
                  if l.strip() and not l.startswith("#")])
    b = a[(a[:, 0] == ret) & (a[:, 1] == kp)]
    eta = np.linspace(lo, hi, 21)
    sm = [D._channel(DATA / "channel_dns" / f"hoyas_jimenez_Re{n}.prof", "HJ2006", re_from_grid=True) for n in (180, 550, 950, 2000)]
    x = np.log([p.Re_tau for p in sm])
    us = np.array([np.interp(math.log(ret), x, [float(np.interp(e, p.eta, p.U)) for p in sm]) for e in eta])
    return float(np.mean(us - np.interp(eta, b[:, 4] / ret, b[:, 5])))


def build_rough():
    rows = [l.split() for l in (DATA / "rough_wall" / "nikuradse_friction.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    best = {}
    cs_all = []
    for i, r in enumerate(rows):
        rk, lre, l100, lks = float(r[0]), float(r[1]), float(r[2]), float(r[3])
        c = mk(id=f"rough_pipe.lambda.rk{rk:g}.logRe{lre:.3f}", flow="rough_wall", qid="rough_pipe.lambda", qty="lambda", ref="Nik1933",
               value=10 ** l100 / 100.0, order=i, pm=None, p=1.0 / rk,
               params=dict(r_over_k=rk, k_s_over_R=1.0 / rk, Re_D=10 ** lre, k_s_plus=10 ** lks),
               inputs=dict(r_over_k=rk, Re_D=10 ** lre, note="uniform sand grains, k = k_s (Nikuradse's definition); fully rough: lambda does not depend on Re"),
               src="data/rough_wall/nikuradse_friction.dat", t2=lambda: no_t2("integral data only (lambda); no profile in the committed file"))
        if 10 ** lks < 70:
            exclude(c, 1, f"k_s+ = {10 ** lks:.1f} < 70 (fully rough only)")
            continue
        k = rk
        if k in best:
            old = best[k]
            if c["params"]["Re_D"] > old["params"]["Re_D"]:
                exclude(old, 1, "fully rough: each k_s/R keeps only its largest-Re point")
                best[k] = c
            else:
                exclude(c, 1, "fully rough: each k_s/R keeps only its largest-Re point")
        else:
            best[k] = c
    add_group("rough_wall", "rough_pipe.lambda", "lambda", "lambda (Nikuradse sand-roughened pipe)", list(best.values()), mode="one",
              extra_notes=["Nikuradse rows are OCR-extracted (324 kept, 29 dropped by the data README); roughness extension of each model is what is tested"])
    # Yang 2022 channel, Delta U+
    ys = {}
    for l in (DATA / "rough_wall" / "yang2022_G24_profiles.dat").read_text().splitlines():
        if l.strip() and not l.startswith("#"):
            s = l.split()
            ys[(float(s[0]), float(s[1]))] = (float(s[2]), float(s[3]))
    cs = []
    printed = {}
    for i, ((ret, kp), (ksp, du)) in enumerate(sorted(ys.items())):
        printed[(ret, kp)] = du
        du = rough_dU(ret, kp)
        c = mk(id=f"rough_channel.dU.Retau{ret:g}.kplus{kp:g}", flow="rough_wall", qid="rough_channel.dU", qty="dU+", ref="Y2022", value=du,
               order=i, pm=None, p=ksp, params=dict(Re_tau=ret, k_plus=kp, k_s_plus=ksp),
               inputs=dict(Re_tau=ret, k_over_H=0.1, k_s_over_k=1.05, note="irregular Gaussian-PDF roughness G24; k_s = 1.05 k (authors' fit)"),
               src="data/rough_wall/yang2022_G24_profiles.dat", t2=lambda: no_t2("double-averaged profiles exist in the file; the rough-channel T2 windows need the displacement-height convention and are not defined by the design (reported later)"),
               notes=["Delta U+ = smooth DNS minus rough DNS at equal (y-d)/H, mean over 0.2-0.3 (SPEC section 4); smooth profile interpolated in "
                      f"log Re_tau from the channel rows' files. The authors print {printed[(ret, kp)]:.3f}: the shift from ln(y+)/0.4 + 5.2 at one "
                      "height, y_c = 0.4 L_z (their section on the roughness function), which no smooth profile obeys there"])
        if ksp < 70:
            exclude(c, 1, f"k_s+ = {ksp:.2f} < 70 (fully rough only)")
            continue
        cs.append(c)
    add_group("rough_wall", "rough_channel.dU", "dU+", "Delta U+ (rough channel)", cs, mode="one", unit="abs")


def build_compressible():
    base = DATA / "compressible_dns"
    mach = {"CH15A": 1.5, "CH15B": 1.5, "CH15C": 1.5, "CH3": 3.0, "P15A": 1.5, "P15B": 1.5, "P15C": 1.5, "P3": 3.0}
    for kind, pre, flow, ref, ylab, delta in (("channel", "supchan_", "compressible_channel", "MP2016", "h", "half-height h"),
                                             ("pipe", "suppipe_", "compressible_pipe", "MP2019", "R", "pipe radius R")):
        cs = []
        names = ["CH15A", "CH15B", "CH15C", "CH3"] if kind == "channel" else ["P15A", "P15B", "P15C", "P3"]
        for i, nm in enumerate(names):
            f = base / f"{pre}{nm}.dat"
            txt = f.read_text(errors="replace")
            import re as _re
            mcf = _re.search(r"Friction Coefficient\s*=\s*([\d.Ee+-]+)", txt)
            mrt = _re.search(r"Retau\s*=\s*([\d.Ee+-]+)", txt)
            mrb = _re.search(r"Rebulk\s*=\s*([\d.Ee+-]+)", txt)
            if kind == "pipe" and not mcf:
                c = mk(id=f"compressible_pipe.Cf.{nm}", flow=flow, qid=f"{flow}.Cf", qty="Cf", ref=ref, value=None, order=i)
                exclude(c, 1, "C_f is stated only in the README text for P15A-C; P3.dat has no header and its README row has no C_f: "
                        "no committed numeric value, so the row is not made (section 3, row sources)")
                continue
            cf, ret, reb = float(mcf.group(1)), float(mrt.group(1)), float(mrb.group(1))
            a = numeric(f)
            note = "C_f = 2 tau_w/(rho_b u_b^2) as printed in the file header (the profile gives the same within 0.1%)"
            if kind == "channel":
                yy, uu = np.r_[a[:, 0], 1.0], np.r_[a[:, 3], a[-1, 3]]
                rr = np.r_[a[:, 10] ** 2, a[-1, 10] ** 2]           # column 11 is sqrt(rho/rho_w)
                note = (f"C_f = 2 tau_w/(rho_b u_b^2) integrated from the profile; the header prints {cf:.6g}, whose definition is not "
                        "stated and which the profile does not reproduce (targets check, 2026-12-21)")
                cf = float(2 * np.trapezoid(rr, yy) / np.trapezoid(rr * uu, yy) ** 2)
            # the flow rate of the same profile: the stated Re_b is up to 1.7% higher, and input and target must come from one source
            wt = np.ones(len(a) + 1) if kind == "channel" else 2 * (1 - np.r_[a[:, 0], 1.0])
            rp = np.r_[a[:, 10] ** 2, a[-1, 10] ** 2] if kind == "channel" else np.r_[a[:, 10], a[-1, 10]]
            yq, uq = np.r_[a[:, 0], 1.0], np.r_[a[:, 3], a[-1, 3]]
            stated = reb
            reb = float(2 * np.trapezoid(rp * uq * wt, yq) * np.median(a[5:-1, 1] / a[5:-1, 0]))
            note += f"; Re_b from the profile (the source states {stated:.0f})"
            def t2(a=a, ret=ret, delta=delta):
                return [windows(a[:, 1], a[:, 0], "wall", delta)]
            cs.append(mk(id=f"{flow}.Cf.{nm}", flow=flow, qid=f"{flow}.Cf", qty="Cf", ref=ref, value=cf, order=i, pm=None,
                         params=dict(M_b=mach[nm], Re_b=reb, Re_tau=ret), p=mach[nm],
                         inputs=dict(M_b=mach[nm], Re_b=reb, note="isothermal wall, constant mass flow; Re_b = 2 rho_b u_b h/mu_w (h the half-height or the pipe radius); C_f = 2 tau_w/(rho_b u_b^2); Re_tau is an outcome"),
                         src=str(f.relative_to(ROOT)), t2=t2, notes=[note],
                         w_c=stress_closure(a[:, 0], a[:, 1], a[:, 3], a[:, 10] ** 2 if kind == "channel" else a[:, 10], a[:, 12], a[:, 9],
                                            kind == "pipe")))
        add_group(flow, f"{flow}.Cf", "Cf", f"C_f ({kind})", cs, mode="auto")


def build_sink():
    import csv
    rows = list(csv.DictReader((DATA / "sink_flow_spalart1986" / "targets_b1d.csv").read_text().splitlines()))
    # centres read again on 2026-12-22 (SPEC section 12); targets.csv keeps the values Result 86 used
    for qid, qty, lab in (("sink_flow.Re_theta", "Re_theta", "R_theta"), ("sink_flow.H", "H", "shape factor H")):
        cs = []
        for i, r in enumerate(rows):
            K = float(r["K"])
            val = float(r["Re_theta"] if qty == "Re_theta" else r["H"])
            unc = None
            if qty == "Re_theta" and "Fig." in r["source_Re_theta"]:
                unc = "our digitisation of Fig. 1 (log axis): +-4, about 1% (targets_b1d.csv); a flag, not w_i (amendment 2, A2.5)"
            if qty == "H":
                unc = "our digitisation of Fig. 2: +-0.005 in H (targets_b1d.csv); a flag, not w_i (amendment 2, A2.5)"
            wc = 0.0
            if qty == "H" and r["beta_printed"]:
                # the text's beta = -H/(1+H), printed to two digits: distance of the centre from the rounding interval
                b = [abs(float(r["beta_printed"])) + d for d in (-0.005, 0.005)]
                lo, hi = (x / (1 - x) for x in b)
                wc = max(lo - val, val - hi, 0.0) / val
            cs.append(mk(id=f"{qid}.K{K:g}", flow="sink_flow", qid=qid, qty=qty, ref="Sp1986", value=val, order=i, pm=None, p=K,
                         params=dict(K=K), inputs=dict(K=K, note="constant acceleration parameter K = nu (dU_e/dx)/U_e^2; C_f dropped (derived from R_theta and H in the source)"),
                         src="data/sink_flow_spalart1986/targets_b1d.csv", digit_flag=unc, w_c=wc, t2=lambda: no_t2("integral data only (targets_b1d.csv)"),
                         notes=[f"source: {r['source_Re_theta'] if qty == 'Re_theta' else r['source_H']}"]))
        add_group("sink_flow", qid, qty, lab, cs)


# ---------------------------------------------------------------------------------------------------------
# reference pools for w_ii: every committed reference of the same flow and quantity (row sources and band-only)
def lm_channel_pool():
    out = []
    for n in (1000, 5200):
        f = DATA / "wall_budget_dns" / "channel_lee_moser" / f"LM_Channel_{n}_mean_prof.dat"
        txt = f.read_text()
        ret = float([l for l in txt.splitlines() if "Re_tau              Re_tau" in l][0].split("=")[1])
        a = numeric(f)
        y, U = a[:, 0], a[:, 2]
        out.append(dict(ref="LM2015", dataset=str(f.relative_to(ROOT)), pm=ret, value=float(np.trapezoid(U, y)), qty="Ub+"))
    return out


def ek_pool():
    out = []
    for n in (180, 360, 550, 1000):
        f = DATA / "wall_budget_dns" / "pipe_el_khoury" / f"pipe_{n}.dat"
        a = numeric(f)
        yR, yp, dU = a[:, 0], a[:, 1], -a[:, 6]          # dU+/dy+ = -dUzdr+
        U = np.concatenate([[0.0], np.cumsum(0.5 * (dU[1:] + dU[:-1]) * np.diff(yp))])
        ret = float(yp[-1])
        eta = yp / ret
        ub = float(2 * np.trapezoid(U * (1 - eta), eta))
        out.append(dict(ref="EK2013", dataset=str(f.relative_to(ROOT)), pm=ret, value=ub, qty="Ub+"))
    return out


def lm2018_pool():
    out = []
    for n, ret in (("100PI", 501.37), ("020PI", 502.635)):
        f = DATA / "couette_dns_lee_moser2018" / f"LM_Couette_R0500_{n}_mean_prof.txt"
        a = numeric(f)
        # columns: y/delta, y+, U+ ...
        uc = extrapolate_to_one(a[:, 0], a[:, 2])
        out.append(dict(ref="LM2018", dataset=str(f.relative_to(ROOT)), pm=ret, value=2.0 / uc ** 2, qty="Cf", main=(n == "100PI"),
                        run=("R0500_100PI, the paper's main case (100 pi box)" if n == "100PI" else "R0500_020PI, 20 pi box (domain check)")))
    return out


def wang_pool():
    rows = [l.split() for l in (DATA / "annulus_wang2026" / "wang2026_cases.dat").read_text().splitlines() if l.strip() and not l.startswith("#")]
    out = []
    seen = set()
    for r in rows:
        eta, ref_ = float(r[1]), float(r[3])
        key = (eta, ref_)
        if key in seen or eta == 1.0:
            continue
        seen.add(key)
        for qty_id, col in (("Cf_i", 4), ("Cf_o", 5)):
            out.append(dict(ref="W2026", dataset="data/annulus_wang2026/wang2026_cases.dat", pm=(eta, ref_), qty=qty_id,
                            value=2.0 * (float(r[col]) / ref_) ** 2))
    return out


def match(pa, pb, tol=0.02):
    if pa is None or pb is None:
        return False
    if isinstance(pa, tuple):
        return all(abs(a - b) <= tol * abs(b) for a, b in zip(pa, pb))
    return abs(pa - pb) <= tol * abs(pb)


def near(pa, pb):
    if isinstance(pa, tuple):
        return max(abs(a - b) / abs(b) for a, b in zip(pa, pb))
    return abs(pa - pb) / abs(pb)


def build_pools(all_by_qid):
    """pools[(flow, qty-key)] = list of dict(ref, dataset, pm, value, id)."""
    P = {}
    def put(key, e):
        P.setdefault(key, []).append(e)
    for qid, cs in all_by_qid.items():
        for c in cs:
            if c.get("pm") is None:
                continue
            e = dict(ref=c["ref"], dataset=c["src"], pm=c["pm"], value=c["value"], id=c["id"])
            if qid == "channel.Ub":
                put(("channel", "Ub+"), e)
            elif qid == "pipe.Ub":
                put(("pipe", "Ub+"), e)
                put(("pipe", "lambda"), dict(e, value=8.0 / e["value"] ** 2))
            elif qid == "pipe.lambda_superpipe":
                put(("pipe", "lambda"), e)
                put(("pipe", "Ub+"), dict(e, value=math.sqrt(8.0 / e["value"])))
            else:
                put((c["flow"], qid), e)
    for e in lm_channel_pool():
        put(("channel", "Ub+"), e)
    for e in ek_pool():
        put(("pipe", "Ub+"), dict(e, id="EK"))
        put(("pipe", "lambda"), dict(e, value=8.0 / e["value"] ** 2, id="EK"))
    for e in lm2018_pool():
        put(("couette", "couette.Cf"), e)
    for e in wang_pool():
        put(("annulus_axial", "annulus_axial.Cf_inner" if e["qty"] == "Cf_i" else "annulus_axial.Cf_outer"), e)
    # couette rows' pool key must be the qid
    for c in all_by_qid.get("couette.Cf", []):
        P.setdefault(("couette", "couette.Cf"), [])
    return P


def pool_key(c):
    if c["qid"] == "channel.Ub":
        return ("channel", "Ub+")
    if c["qid"] == "pipe.Ub":
        return ("pipe", "Ub+")
    if c["qid"] == "pipe.lambda_superpipe":
        return ("pipe", "lambda")
    return (c["flow"], c["qid"])


RANK = {"DNS": 0, "LES": 1, "exp": 2}


def e_main(e):
    return bool(e.get("main"))


def wi_source(c):
    """Amendment 2, A2.5: where w_i comes from.  No row has a stated uncertainty that fits the band quantity, so w_i = 0 on every row."""
    q = c["qid"]
    if q == "pipe.lambda_superpipe":
        return ("none stated (paper read)", "McKeon et al. 2004 read (open copy, author page): states errors of about +-0.3% in U and +-0.57% in U+ "
                "(no level given at that passage) and kappa, B at 95%; no uncertainty for lambda. w_i = 0; the 2% experimental floor exceeds 2 x 0.57%")
    if q == "rough_pipe.lambda":
        return ("none stated (paper read)", "Nikuradse 1933 (NACA TM 1292 translation, NTRS 19930093938) read by text-layer search for accuracy/error/per cent: "
                "no uncertainty on lambda is stated (only gauge accuracies); the scan is OCR text, not read page by page. w_i = 0")
    if q == "cp_cpqs.Retau_fpg":
        return ("none stated (paper read)", "Coleman et al. 2017 read (Drive copy): no uncertainty on Re_tau; it reports the wall-to-wall momentum balance 0.998-1.006 "
                "and the residual APG-wall stress (Table 1), not an error bar. w_i = 0")
    if q.startswith("cp_corenflos"):
        return ("not read", "Corenflos et al. 1993 / Corenflos thesis not obtained; the ERCOFTAC case 036 page was read and states no uncertainty. w_i = 0 and "
                "the 1% experimental floor applies")
    return ("not read", "the primary paper was not read (data README and committed files only). w_i = 0 and the floor applies; counted in the v1 limit")


def band(c, pool):
    """Section 4.1.  Returns the dict of band fields and the (possibly reassigned) centre."""
    own = REFS[c["ref"]]
    qty = c["qty"]
    entries = []
    for e in pool.get(pool_key(c), []):
        if e.get("id") == c["id"]:
            continue
        if e["ref"] == "EK2013" or e["ref"] in REFS:
            entries.append(e)
    # matches: independent references (different group) whose parameter matches the row's within 2%
    matches, near_miss = [], []
    for e in entries:
        g = REFS[e["ref"]]["group"]
        if g == own["group"]:
            continue
        if c.get("pm") is None:
            continue
        d = near(e["pm"], c["pm"])
        (matches if d <= 0.02 else near_miss).append((d, e))
    best = {}
    # several runs of one group inside the window: the run the paper names as its main case (amendment 2, A2.5), else the nearest
    for d, e in sorted(matches, key=lambda t: (0 if e_main(t[1]) else 1, t[0])):
        best.setdefault(REFS[e["ref"]]["group"], e)
    members = [dict(ref=c["ref"], value=c["value"], pm=c["pm"], dataset=c["src"], own=True, unc=False)] + \
              [dict(ref=e["ref"], value=e["value"], pm=e["pm"], dataset=e["dataset"], own=False, unc=False, run=e.get("run")) for e in best.values()]
    def key(m):
        r = REFS[m["ref"]]
        return (RANK[r["type"]], 0 if m["unc"] else 1, -r["year"])
    members_sorted = sorted(members, key=key)
    primary = members_sorted[0]
    centre = primary["value"]
    if len(members) > 1:
        vals = [m["value"] for m in members]
        w_ii = 0.5 * (max(vals) - min(vals))
        w_ii = w_ii if qty in ABSOLUTE else w_ii / abs(centre)
    else:
        w_ii = 0.0
    # w_i from the primary's stated uncertainty (only the sink-flow digitisation notes carry one in committed files)
    wi_label, wi_note = wi_source(c)
    w_i, w_i_note = 0.0, wi_note
    typ = REFS[primary["ref"]]["type"]
    fl = FLOORS.get((qty, typ), 0.01 if typ == "DNS" else 0.02)
    ws = {"w_i": w_i, "w_ii": w_ii, "w_iii": fl, "w_c": c.get("w_c", 0.0)}      # w_c: SPEC section 5, own-data closure
    w = max(ws.values())
    winner = [k for k in ("w_iii", "w_ii", "w_i", "w_c") if ws[k] == w][0]
    out = dict(centre=centre, wi_source=wi_label, w_i=w_i, w_ii=w_ii, w_iii=fl, w_c=ws["w_c"], w=w, w_set=winner, w_i_note=w_i_note,
               unit="absolute (U+)" if qty in ABSOLUTE else "fraction of the centre",
               primary=dict(ref=primary["ref"], cite=REFS[primary["ref"]]["cite"], type=typ, dataset=primary["dataset"], value=centre,
                            param=primary["pm"], is_row_source=primary["own"], run=primary.get("run")),
               matched_independent_references=[dict(ref=m["ref"], cite=REFS[m["ref"]]["cite"], value=m["value"], param=m["pm"], dataset=m["dataset"], run=m.get("run"))
                                               for m in members if not m["own"]],
               near_misses=[dict(ref=e["ref"], param=e["pm"], value=e["value"], distance=round(d, 4)) for d, e in sorted(near_miss, key=lambda t: t[0])[:2]
                            if REFS[e["ref"]]["group"] != own["group"]])
    return out


# ---------------------------------------------------------------------------------------------------------
# calibration flags (section 5.1).  S-A: Spalart & Allmaras 1992/1994 NOT READ (no lawful copy; papers.md).
# k-omega 2006: Wilcox 2008 AIAA J. 46 read in full from the owner's Drive copy.  SST: Menter's AIAA J. 32 (1994) paper not
# obtained; NASA TM-103975 (Menter 1992, NTRS 19930013620) was read as the nearest open source.
CAL_BASIS = {
    "S-A": "source not read: Spalart & Allmaras (1992) AIAA 92-0439 / (1994) La Recherche Aerospatiale 1: no lawful copy found (papers.md); every row is 'source not read', never filled in from memory",
    "k-omega-2006": "Wilcox (2008) AIAA J. 46(11) read in full. It names these data as the basis of closure choices: "
                    "(i) the sand-grain roughness condition omega = u_tau^2 S_R/nu, S_R 'chosen to provide a close match to measured rough-surface "
                    "boundary-layer data of Nikuradse' (Eqs. 14-15), so the Nikuradse rough-pipe rows are 'cal'; "
                    "(ii) the cross-diffusion and sigma values are chosen from free-shear spreading rates (far wake, mixing layer, plane jet, round jet, radial jet; "
                    "Table 1, Figs. 1-2) - F7, not in this row list; "
                    "(iii) the blowing condition omega = u_tau^2 S_B/nu is matched to Andersen, Kays & Moffat boundary-layer velocities (Eqs. 17-18), "
                    "not to the F4 channel DNS, and SU2 does not apply it. "
                    "The paper does not name the wall flows behind beta*, beta_0, kappa and alpha (inherited from the author's earlier papers and book, not read): "
                    "those rows are labelled 'not named in source read (source cited)', which says nothing about the earlier papers (a limit of this reading).",
    "SST": "Menter's AIAA J. 32(8) (1994) paper not obtained, so SST rows are 'source not read' except the Nikuradse rows, which are 'cal (named in source read)' "
           "because the SST roughness option KIND_ROUGHSST_MODEL= WILCOX1998 (design section 6) applies Wilcox's S_R condition, chosen to match Nikuradse (Wilcox 2008, read). "
           "Menter's AIAA J. 32(8) (1994) paper not obtained. Menter (1992) NASA TM-103975 (NTRS 19930013620) read as the nearest open source: constants from Wilcox "
           "(set 1) and Jones-Launder (set 2), a1 = 0.31 from Bradshaw's shear-stress assumption; the model is exercised on a flat-plate ZPG boundary layer, "
           "the Fage-Falkner far wake, a Wygnanski-Fiedler flow, the Liepmann-Laufer mixing layer, Samuel-Joubert and Driver adverse-pressure-gradient "
           "boundary layers, a backward-facing step and an airfoil. None of those is a B1D row in this list; that read is not the 1994 paper, so the label stays 'source not read'.",
}


CAL = "cal (named in source read)"
NOT_NAMED = "not named in source read (source cited)"
NOT_READ = "source not read"


def cal_flags(c):
    """Amendment 2, A2.6.  S-A: source not read.  k-omega 2006: Wilcox 2008 read.  SST: Menter 1994 not read; its roughness option
    (WILCOX1998) uses Wilcox's S_R condition, which Wilcox 2008 says was chosen to match Nikuradse, so the Nikuradse rows are cal."""
    nik = c["qid"] in ("rough_pipe.lambda", "rough_channel.dU")      # Yang: k_s fitted to the Nikuradse asymptote (design section 19, N2)
    return {"S-A": NOT_READ, "k-omega-2006": CAL if nik else NOT_NAMED, "SST": CAL if nik else NOT_READ}


# ---------------------------------------------------------------------------------------------------------
BUILDERS = [build_channel, build_pipe, build_open_channel, build_annulus, build_couette, build_cp, build_rotating_channel,
            build_rotating_pipe, build_curved, build_injection, build_rough, build_compressible, build_sink]


SEEN = ROOT / "reports" / "turbmom_ops" / "b1d" / "seen.json"


def seen_row(c):
    """Per-row seen field (design section 8): whether the row's own data directory is referenced by any committed file in the 5.2 scope
    (tools/b1d_seen.py -> seen.json).  `seen` is conservative: a mention counts."""
    if not SEEN.exists():
        return dict(seen=None, note="seen.json missing: run tools/b1d_seen.py")
    d = json.loads(SEEN.read_text())["by_directory"]
    parts = c["src"].split("/")
    key = parts[1] if parts[0] == "data" else None
    r = d.get(key, {})
    return dict(seen=bool(r.get("n_files")), directory=key, n_files=r.get("n_files", 0))


def run():
    GROUPS.clear()
    EXCLUDED.clear()
    for b in BUILDERS:
        b()
    all_by_qid = {g["qid"]: g["cands"] for g in GROUPS}
    pools = build_pools(all_by_qid)
    rows, thin_logs = [], {}
    for g in GROUPS:
        log = []
        n0 = len(g["cands"])
        cs = step2_duplicates(g["cands"])
        log.append(f"candidates after step 1: {n0}; after step 2 (duplicates): {len(cs)}")
        kept = thin(cs, g["mode"], log, g["pkey"])
        # step 2 / thinning mark the rest as excluded inside the functions; step 3 kept all
        kept = sorted(kept, key=lambda c: c["order"])
        thin_logs[g["qid"]] = log
        for c in kept:
            b = band(c, pools)
            t2 = c["t2"]() if callable(c.get("t2")) else no_t2("no profile")
            wfrac = b["w"] / abs(b["centre"]) if g["unit"] == "abs" else b["w"]       # w is already a fraction unless the band is absolute
            wide = wfrac > 0.25
            if g["qid"] == "couette.Cf" and not b["primary"]["is_row_source"]:      # input and target from one source
                c["inputs"] = dict(Re_c=b["primary"]["param"] * math.sqrt(2.0 / b["centre"]),
                                   note=f"Re_c = h u_c/nu of the primary reference ({b['primary']['ref']}), whose C_f is the centre; "
                                        f"the row's source file is at Re_c = {c['inputs']['Re_c']:.0f}")
            rows.append(dict(
                row_id=c["id"], family=FLOWS[g["flow"]]["family"], flow=g["flow"], quantity=g["qty"], quantity_group=g["qid"],
                quantity_label=g["label"], value_centre=b["centre"], row_source_value=c["value"], value_unit=b["unit"],
                parameters=c["params"], case_inputs=c["inputs"], source_file=c["src"],
                primary_reference=b["primary"], other_references=dict(
                    band_only_directories=FLOWS[g["flow"]]["band_only"], matched_independent=b["matched_independent_references"],
                    nearest_non_matching=b["near_misses"]),
                wi_source=b["wi_source"], w_i=b["w_i"], w_ii=b["w_ii"], w_iii=b["w_iii"], w_c=b["w_c"], w=b["w"], w_set=b["w_set"], w_i_note=b["w_i_note"],
                flag_non_discriminating=bool(wide), digitisation_flag=c.get("digit_flag"), t2=t2, cal=cal_flags(c),
                seen=seen_row(c), notes=c["notes"] + g["notes"]))
    return rows, thin_logs, pools


def build_doc():
    rows, thin_logs, pools = run()
    import b1d_bands
    b1d_bands.apply(rows)                 # SPEC section 5: the bands; band() above still chooses the centre
    flows = {}
    for r in rows:
        f = flows.setdefault(r["flow"], dict(family=r["family"], row_source_directories=FLOWS[r["flow"]]["dirs"],
                                              band_only_directories=FLOWS[r["flow"]]["band_only"], quantities={}))
        f["quantities"].setdefault(r["quantity_group"], []).append(r["row_id"])
    doc = dict(
        version="B1D rows, 2026-12-22, bands as judged (judge/b1d_spec_draft4_gate.md), sink flow amended (SPEC section 12)"
        + (", edition 2 (judge/b1d_target_amendment_gate_final.md)" if b1d_bands.EDITION == 2 else ""),
        design=DESIGN,
        scope_out=["F7 free shear: no rows (own gated plan)", "F5 transitional roughness: no rows (own gated plan)",
                   "F9 homogeneous shear etc.: reported, not rows"],
        floors_amendment_1={f"{k[0]}/{k[1]}": v for k, v in FLOORS.items()},
        cal_basis=CAL_BASIS,
        thinning=thin_logs,
        flows=flows,
        rows=rows,
        excluded=sorted(EXCLUDED, key=lambda e: (e["flow"], e["quantity"], e["id"])),
        counts=dict(rows=len(rows), by_family={fm: sum(1 for r in rows if r["family"] == fm) for fm in sorted({r["family"] for r in rows})},
                    flows=len(flows)),
    )
    return doc


def same_doc(a, b, rtol=1e-9):
    """Structural equality with a relative float tolerance: the row list is rebuilt with numpy (least squares in the
    Couette extrapolation), whose last bits differ between CPU classes (AVX-512 vs AVX2); see nightly_drift.md."""
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(same_doc(a[k], b[k], rtol) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(same_doc(x, y, rtol) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or isinstance(a, bool) or isinstance(b, bool):
            return False
        return abs(a - b) <= rtol * max(abs(a), abs(b))
    return a == b


def main(argv):
    global OUT
    if "--edition1" in argv:                       # rebuild the first edition, for --check only
        import b1d_bands
        if "--check" not in argv:
            raise SystemExit("the first edition is frozen: --edition1 goes with --check")
        b1d_bands.EDITION = 1
        OUT = ROOT / "reports" / "turbmom_ops" / "b1d" / "edition1" / "rows.json"
    doc = build_doc()
    text = json.dumps(doc, indent=1, sort_keys=False)
    if "--check" in argv:
        ok = OUT.exists() and same_doc(json.loads(OUT.read_text()), json.loads(text))
        print("rows.json", "reproduced" if ok else "DIFFERS from the committed file")
        return 0 if ok else 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text + "\n" if False else text)
    c = doc["counts"]
    print(f"wrote {OUT.relative_to(ROOT)}: {c['rows']} rows, {c['flows']} flows, by family {c['by_family']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
