"""Test ladder: a candidate rule from paper to numbers, cheapest step first, beside two throwaway baselines.

    python validation/turbmom_ladder.py                       # pilot: the Principle, steps 2-4 -> turbmom_ladder.log
    python validation/turbmom_ladder.py --rule NAME --step N  # one step for one rule (stdout only)

A rule is anything the scorecard accepts (src/turbmom/scorecard.py): a MODELS name, or a spec dict registered in
CANDIDATES below (a new candidate is one line there).  Rows, targets and bands are the scorecard's (SC.ROWS, SC.values,
SC.table); nothing here re-implements a target.  Solver defaults are unchanged.

Steps
  1  paper (derivation, judge): not a script.
  2  wall flows: channel, pipe, open channel, Couette (SC.PAR) and Couette-Poiseuille (SC.KKH) rows; plus the log-law
     slope 1/kappa_eff and additive constant B that the rule PRODUCES: least-squares U+ = (1/kappa_eff) ln y+ + B over
     30 < y+ < 0.15 Re_tau on the highest channel Re_tau (channel4179), path 'sigma' and 'komega' only.
  3  free shear: the similarity rows (plane jet, round jet, plane wake), the marched mixing layers r = 0, 0.6, 0.9 and
     the two ratios.  (The marched wake and the wall jet are not in this step.)
  4  boundary layers: the ZPG rows (one march, Schlatter & Orlu) and one APG group, Bobke et al. b2n (beta about 2,
     constant: inside the L4 range; every APG case costs the same, about 1 s, so the choice is by representativeness).
     Each march is started from TWO inflow stations: A, the scorecard's own (ZPG Re_theta 677, APG x = 347), and B, a
     later one (ZPG Re_theta 1007, APG x = 450), with the scorecard's inflow recipe at that station.  Inflow
     sensitivity = |C_f(A)/C_f(B) - 1| on each row both starts reach; a row is flagged when it exceeds 2%.  Rows passed
     and z are from start A (the scorecard's), so step 4 reproduces the scorecard; the flag is reported beside them.
     Paths 'sigma' and 'komega' only.
  5  2-D separated rows: NOT built here; they stay with the existing 2-D pipeline (pointer printed).

Baselines, run in every step beside the candidate (src/turbmom/sigma.py length(): const options, absent = unchanged):
  bare          l = kappa min(d_w, H(b-, b+)): kappa y capped by the same edge geometry where an edge exists (edges at
                c x the 1% point, as the principle), no damping (damp False), no stress factor (p 0), no radius factor
                (q 0).  kappa 0.401 and c 1.118 are the principle's (a baseline, not a candidate).
  fixed factor  the bare rule with its outer (edge) argument multiplied by 0.8 (outer_fac 0.8).  In parallel wall flows
                there is no edge, so it equals the bare rule there (step 2).
Both use closure 'principle' (local equilibrium, nu_t = l^2 |S|) on path 'sigma'.

Per row: z = distance beyond the band edge in units of the band half-width (0 inside).  Two resolutions per number:
the published grids (scorecard full mode) and a coarse one (every grid or step about halved, as
validation/turbmom_scorecard_k.py), except where the published grid is not converged (step 3 mixing layers, step 4
APG: finer pairs, see STEP_CFG); they must agree within 2% (error rows on 1 + error).  A value that fails, or has
no value, is marked and counts as no value: not passed, z = inf.
Verdict per step: the candidate beats both baselines on the median |z| AND on rows passed (strictly), or it does not.
"""
import argparse
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import scorecard as SC, sigma as SG, rans1d, komega, bl  # noqa: E402
from turbmom.data import load_all  # noqa: E402

HERE = Path(__file__).resolve()
CONV = 0.02
SENS = 0.02

# ------------------------------------------------------------------------------------------------
# rules: register a new candidate here (a MODELS name or a spec dict the scorecard accepts)
# ------------------------------------------------------------------------------------------------
CANDIDATES = {
    "principle": "principle",          # fitted constants (5): exercises the ladder only
}
BARE = dict(path="sigma", closure="principle", const=dict(p=0.0, q=0.0, damp=False))
BASELINES = {
    "bare": BARE,
    "fixed factor 0.8": dict(BARE, const=dict(BARE["const"], outer_fac=0.8)),
}

PRIMARY = dict(SC.FULL)
COARSE = dict(SC.FULL, par_n=200, kkh_n=601, zpg_dx=0.04, apg_dx=0.04, sim_n=501, mix_n=401, mix_dx=0.02)
# Where the published grids are not converged, the ladder solves finer (scored rows and bands unchanged):
#   step 3 mixing layers: n 801 / 401 differ by 25% at r = 0 (seen, this script's development run); n 6401 / 3201 at
#     mix_dx 0.01 agree within 0.5%.  Only n is varied: n 3201 at mix_dx 0.02 broke down at r = 0 (S 0.013).
#   step 4 APG: dx 0.02 / 0.04 differ by more than 2% (validation/turbmom_audit_apg_stepconv.log: b2n -8.4 at 0.02,
#     -6.3 at 0.005, -6.1 at 0.0025); the ladder uses dx 0.005 / 0.01.  ZPG keeps the published 0.02 / 0.04.
STEP_CFG = {2: ({}, {}), 3: (dict(mix_n=6401), dict(mix_n=3201, mix_dx=0.01)), 4: (dict(apg_dx=0.005), dict(apg_dx=0.01))}


def cfgs(step):
    return dict(PRIMARY, **STEP_CFG[step][0]), dict(COARSE, **STEP_CFG[step][1])
NONE = dict(par=(), kkh=(), zpg=False, apg=(), sim=(), wake_march=False, mix=(), walljet=False)
STEP_JOBS = {2: dict(NONE, par=SC.PAR, kkh=tuple(SC.KKH)),
             3: dict(NONE, sim=("plane_jet", "round_jet", "plane_wake"), mix=SC.MIX_R)}
APG_CASE = "b2n"
ZPG_START = (0, 1)                     # indices into the Schlatter & Orlu stations: Re_theta 677, 1007
APG_START = (347.0, 450.0)


def resolve(name):
    m = CANDIDATES.get(name, name)
    if isinstance(m, str) and m not in SC.MODELS:
        raise SystemExit(f"unknown rule {name!r}: register it in CANDIDATES or use a scorecard MODELS name")
    return SC.resolve(m)


def step_rows(step):
    pre = {2: ("par:", "kkh:"), 3: ("S:plane_jet", "S:round_jet", "S:plane_wake", "S:mix", "ratio:"),
           4: ("zpg:", f"apg:{APG_CASE}:")}[step]
    return [r for r in SC.ROWS if r.key.startswith(pre)]


# ------------------------------------------------------------------------------------------------
# row arithmetic
# ------------------------------------------------------------------------------------------------
def grid_ok(row, a, b):
    if a is None or b is None or not (np.isfinite(a) and np.isfinite(b)):
        return False
    if "error %" in row.quantity:
        return abs((1 + a / 100) / (1 + b / 100) - 1) <= CONV
    return abs(a / b - 1) <= CONV


def zval(row, v):
    w = 0.5 * (row.hi - row.lo)
    return max(0.0, (v - row.hi) / w, (row.lo - v) / w)


def grade(rows, Vp, Vc):
    """Per row: value, coarse value, converged, z (inf when no value), passed (inside the band and converged)."""
    out = {}
    for r in rows:
        a = Vp.get(r.key, (None, ""))[0]; b = Vc.get(r.key, (None, ""))[0]
        ok = grid_ok(r, a, b)
        val = ok and np.isfinite(a)
        z = zval(r, a) if val else float("inf")
        out[r.key] = dict(v=a, vc=b, ok=ok, z=z, passed=bool(val and z == 0.0))
    return out


def tally(G):
    zs = [g["z"] for g in G.values()]
    return dict(passed=sum(g["passed"] for g in G.values()), n=len(G), novalue=sum(not g["ok"] for g in G.values()),
                medz=float(np.median(zs)) if zs else float("nan"))


def verdict(step, cand, T):
    c = T[cand]
    beats = [all((c["medz"] < T[b]["medz"], c["passed"] > T[b]["passed"])) for b in BASELINES]
    why = "; ".join(f"vs {b}: median |z| {c['medz']:.3g} vs {T[b]['medz']:.3g}, passed {c['passed']} vs {T[b]['passed']}"
                    for b in BASELINES)
    word = "BEATS both baselines" if all(beats) else "does NOT beat both baselines"
    return f"VERDICT step {step}: candidate '{cand}' {word} ({why})"


def fz(z):
    return "inf" if not np.isfinite(z) else f"{z:.2f}"


def cell(row, g):
    if g["v"] is None:
        return "–"
    s = SC._fmt(row, g["v"]) + ("" if g["ok"] else "†")
    return f"{s} z {fz(g['z'])}" + (" ✓" if g["passed"] else " ✗")


def table(P, rows, G, labs, extra=None):
    P("| Row | Quantity | Band | " + " | ".join(labs) + " |")
    P("|---|---|---|" + "---|" * len(labs))
    for r in rows:
        P(f"| {r.flow}, {r.case} | {r.quantity} | {r.lo:g} to {r.hi:g} | "
          + " | ".join(cell(r, G[lab][r.key]) + ((extra or {}).get(lab, {}).get(r.key, "")) for lab in labs) + " |")


def summary(P, step, labs, cand, G):
    T = {lab: tally(G[lab]) for lab in labs}
    P("")
    P("| Rule | rows passed (converged) | rows with no value (not converged or none) | median z |")
    P("|---|---|---|---|")
    for lab in labs:
        P(f"| {lab} | {T[lab]['passed']}/{T[lab]['n']} | {T[lab]['novalue']} | {fz(T[lab]['medz'])} |")
    P("")
    P(verdict(step, cand, T))
    return T


# ------------------------------------------------------------------------------------------------
# steps 2 and 3: the scorecard's own jobs
# ------------------------------------------------------------------------------------------------
def score_step(step, models, jobs):
    rows = step_rows(step)
    V = {}
    for tag, base in zip("pc", cfgs(step)):
        R, _ = SC.run_many(models, mode="full", processes=jobs, cfg=dict(base, **STEP_JOBS[step]))
        V[tag] = {lab: SC.values(R[lab]) for lab in models}
    return rows, {lab: grade(rows, V["p"][lab], V["c"][lab]) for lab in models}


def _loglaw_one(m, n):
    p = SC._parallel_profile("channel4179")
    yp = rans1d.grid(p.Re_tau, n=n)
    if m["path"] == "komega":
        s = komega.solve(p.geometry, p.Re_tau, model="2006", yp=yp); U = s["U"]
    else:
        tau = 1 - yp / p.Re_tau
        U = SG.parallel(yp, tau, 1.0, "symmetry", None, **SC._sig_kw(m))["U"]
    k = (yp > 30) & (yp < 0.15 * p.Re_tau)
    a, B = np.polyfit(np.log(yp[k]), U[k], 1)
    return dict(Re_tau=float(p.Re_tau), inv_kappa=float(a), B=float(B), npts=int(k.sum()))


def loglaw(m):
    if m["path"] not in ("sigma", "komega"):
        return None
    return _loglaw_one(m, 600), _loglaw_one(m, 200)     # rans1d.grid default n (published), coarse n 200


# ------------------------------------------------------------------------------------------------
# step 4: boundary layers from two inflow stations (the scorecard's inflow recipe at any station)
# ------------------------------------------------------------------------------------------------
def _zpg_inflow(i):
    """SC._zpg_inflow at station i (i = 0 is the scorecard's, Re_theta 677)."""
    B = [p for p in load_all(include_bl=True) if p.geometry == "bl"]
    p0 = B[i]; ut = np.sqrt(p0.meta["cf"] / 2)
    y = bl.make_grid(); yp = y * ut
    u0 = np.interp(yp, p0.yp, p0.U, right=p0.U[-1]) * ut; u0 /= u0[-1]
    lm, up = SC._mixing_length(p0.U, p0.uv, p0.yp)
    s0 = np.interp(yp, p0.yp, up, right=0) * ut**2
    l0 = np.interp(yp, p0.yp, lm, right=0) / ut
    cut = y > 1.3 * p0.Re_tau / ut
    s0[cut] = 0.0; l0[cut] = 0.0
    return B, y, u0, s0, l0


def _apg_inflow(case, xs):
    """SC._apg_inflow (no clip) at the station nearest xs (xs = 347 is the scorecard's)."""
    d = np.load(SC.ROOT / "data" / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nu = float(d["nu"][0]); x = d["x"]
    j = int(np.argmin(np.abs(x[d["idx"]] - xs))); i0 = int(d["idx"][j]); x0 = float(x[i0])
    Ue = d["Ue"]
    ue = lambda s, x=x, x0=x0, nu=nu, Ue=Ue: float(np.interp(x0 + s * nu, x, Ue))
    ya = bl.make_grid(ymax=4.0e5)
    yd = d["y"][j].astype(float) / nu; Ud = d["U"][j].astype(float); uvd = d["uv"][j].astype(float)
    lm, up = SC._mixing_length(Ud, uvd, yd)
    ua = np.interp(ya, yd, Ud, right=Ud[-1]); ua[-1] = ue(0.0)
    sa = np.interp(ya, yd, up, right=0.0); la = np.interp(ya, yd, lm, right=0.0)
    cut = ya > 1.3 * d["delta99"][i0] / nu
    sa[cut] = 0.0; la[cut] = 0.0
    return d, nu, x, x0, ue, ya, ua, sa, la


def _kw(m, cfg, s0, l0):
    if m["path"] == "komega":
        return dict(closure="komega", **SC._kwf(cfg))
    return dict(SC._sig_kw(m), **SC._inflow_kw(m, s0, l0))


def bl_job(m, kind, start, cfg):
    warnings.filterwarnings("ignore")
    if kind == "zpg":
        B, y, u0, s0, l0 = _zpg_inflow(start)
        st = [q for q in B[start + 1:] if q.meta["Re_theta"] < cfg["zpg_end"]]
        h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=cfg["zpg_dx"],
                        stop=lambda r: r is not None and r["theta"] > cfg["zpg_end"], **_kw(m, cfg, s0, l0))
        Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
        return dict(Re_theta=[q.meta["Re_theta"] for q in st],
                    err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in st])
    d, nu, x, x0, ue, ya, ua, sa, la = _apg_inflow(APG_CASE, start)
    X1 = max(cfg["apg_x"])
    h, _ = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, dx_frac=cfg["apg_dx"], **_kw(m, cfg, sa, la))
    xm = x0 + np.array([r["x"] for r in h]) * nu
    cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
    xs = [xx for xx in cfg["apg_x"] if xx > x0]
    return dict(x=xs, err=[float(np.interp(xx, xm, cf) / np.interp(xx, x, d["Cf"]) - 1) for xx in xs], x0=x0)


def _bl_call(lab, m, kind, start, tag, cfg):
    return (lab, kind, start, tag), bl_job(m, kind, start, cfg)


def score_bl(models, jobs):
    for lab, m in models.items():
        if callable(m) or m["path"] not in ("sigma", "komega"):
            raise SystemExit(f"step 4: rule {lab!r} is on path {m.get('path')!r}; the two-inflow march is built for "
                             "paths 'sigma' and 'komega' only")
    todo = [(lab, m, kind, s, tag, cfg) for lab, m in models.items()
            for kind, starts in (("zpg", ZPG_START), ("apg", APG_START)) for s in starts
            for tag, cfg in zip("pc", cfgs(4))]
    todo += [(lab, m, kind, s, "pub", PRIMARY) for lab, m in models.items()
             for kind, s in (("zpg", ZPG_START[0]), ("apg", APG_START[0]))]       # for the reproduction check
    with Pool(jobs) as pl:
        out = dict(pl.starmap(_bl_call, todo))
    rows = step_rows(4)
    G, SENSI, START = {}, {}, {}
    for lab in models:
        V = {}
        for tag in ("p", "c"):
            for s in (0, 1):
                raw = {("zpg", None): out[(lab, "zpg", ZPG_START[s], tag)], ("apg", APG_CASE): out[(lab, "apg", APG_START[s], tag)]}
                V[(tag, s)] = SC.values(raw)
        G[lab] = grade(rows, V[("p", 0)], V[("c", 0)])
        GB = grade(rows, V[("p", 1)], V[("c", 1)])
        SENSI[lab] = {}
        for r in rows:
            if r.key in V[("p", 1)]:
                a, b = V[("p", 0)][r.key][0], V[("p", 1)][r.key][0]
                ac, bc = V[("c", 0)][r.key][0], V[("c", 1)][r.key][0]
                sp = abs((1 + a / 100) / (1 + b / 100) - 1); sc = abs((1 + ac / 100) / (1 + bc / 100) - 1)
                SENSI[lab][r.key] = dict(s=sp, sc=sc, flag=sp > SENS, ok=G[lab][r.key]["ok"] and GB[r.key]["ok"])
        START[lab] = out[(lab, "apg", APG_START[1], "p")]["x0"]
    return rows, G, SENSI, START, out


def reproduction(cand_lab, m, out):
    """Start A at the published steps must reproduce the scorecard's own zpg and apg jobs exactly (the same recipe)."""
    zs = SC._job(m, "zpg", None, PRIMARY); ap = SC._job(m, "apg", APG_CASE, PRIMARY)
    za = out[(cand_lab, "zpg", ZPG_START[0], "pub")]; aa = out[(cand_lab, "apg", APG_START[0], "pub")]
    return za["err"] == zs["err"] and aa["err"] == ap["err"]


# ------------------------------------------------------------------------------------------------
def run(rule, steps, jobs, P):
    cand = resolve(rule)
    models = {rule: cand, **{b: SC.resolve(s) for b, s in BASELINES.items()}}
    labs = list(models)
    P(f"Test ladder (validation/turbmom_ladder.py): candidate '{rule}' beside the baselines {', '.join(BASELINES)}")
    for lab in labs:
        P(f"  {lab:18s} = {models[lab]}")
    P("primary: scorecard full mode (the published grids); coarse: " +
      ", ".join(f"{k} {COARSE[k]}" for k in ("par_n", "kkh_n", "zpg_dx", "sim_n")) + "; finer where the published grid"
      " is not converged: step 3 mixing layers mix_n 6401 / 3201 (mix_dx 0.01 both), step 4 APG apg_dx 0.005 / 0.01")
    P("cell: value, † = primary and coarse differ by more than 2% (counts as no value), z = beyond the band edge in band"
      " half-widths (inf = no value), ✓/✗ = passed/not")
    if rule == "principle":
        P("NOTE: the Principle has 5 fitted constants; this run exercises the ladder only and is no evidence.")
    for step in steps:
        t0 = time.time()
        P("")
        if step == 2:
            P("## Step 2: wall flows (channel, pipe, open channel, Couette, Couette-Poiseuille)")
            P("")
            rows, G = score_step(2, models, jobs)
            table(P, rows, G, labs)
            summary(P, 2, labs, rule, G)
            P("")
            P("Log law the rule produces: U+ = (1/kappa_eff) ln y+ + B, least squares over 30 < y+ < 0.15 Re_tau,"
              " channel Re_tau 4179 (primary n 600 / coarse n 200)")
            P("| Rule | 1/kappa_eff | kappa_eff | B | points | primary vs coarse |")
            P("|---|---|---|---|---|---|")
            for lab in labs:
                q = loglaw(models[lab])
                if q is None:
                    P(f"| {lab} | n/a (no profile hook for path {models[lab]['path']!r}) | | | | |")
                    continue
                a, c = q
                ok = abs(a["inv_kappa"] / c["inv_kappa"] - 1) <= CONV and abs(a["B"] / c["B"] - 1) <= CONV
                mk = "" if ok else "†"
                P(f"| {lab} | {a['inv_kappa']:.3f}{mk} | {1 / a['inv_kappa']:.4f}{mk} | {a['B']:.3f}{mk} | {a['npts']} |"
                  " " + ("agree within 2%" if ok else "DIFFER > 2% (no value): coarse %.3f, %.3f" % (c["inv_kappa"], c["B"])) + " |")
            P("(fixed factor 0.8 = bare on every step-2 row: a parallel flow has no edge, so the outer argument it scales"
              " is inert there.)")
        elif step == 3:
            P("## Step 3: free shear (similarity jets and wake, marched mixing layers, ratios)")
            P("")
            rows, G = score_step(3, models, jobs)
            table(P, rows, G, labs)
            summary(P, 3, labs, rule, G)
            P("(bare = the principle's free-shear length except the round jet's radius factor: with no wall the"
              " principle has no damping and no stress factor.)")
        elif step == 4:
            P(f"## Step 4: boundary layers (ZPG rows; APG group {APG_CASE}), two inflow stations")
            P("")
            rows, G, SN, ST, out = score_bl(models, jobs)
            P(f"start A: ZPG Re_theta 677, APG x = 347 (the scorecard's); start B: ZPG Re_theta 1007, APG x = {ST[rule]:.1f}")
            extra = {lab: {k: f" (inflow {100 * q['s']:.1f}%{' FLAG' if q['flag'] else ''}{'' if q['ok'] else ' †'})"
                           for k, q in SN[lab].items()} for lab in labs}
            P("cell: start A value, z, pass; (inflow = |C_f(A)/C_f(B) - 1| at the primary resolution, FLAG > 2%,"
              " † = one start not grid-converged)")
            P("")
            table(P, rows, G, labs, extra)
            summary(P, 4, labs, rule, G)
            P("")
            P("Inflow sensitivity: rows flagged (> 2%) / rows both starts reach; largest; same count at the coarse resolution")
            for lab in labs:
                q = SN[lab]
                fl = [k for k in q if q[k]["flag"]]
                mx = max(q, key=lambda k: q[k]["s"])
                P(f"   {lab:18s} {len(fl)}/{len(q)} flagged; largest {100 * q[mx]['s']:.1f}% at {mx};"
                  f" coarse: {sum(v['sc'] > SENS for v in q.values())}/{len(q)}")
            P("   start A at the published steps (zpg_dx, apg_dx 0.02) reproduces the scorecard's own zpg and apg jobs exactly: "
              + ("yes" if reproduction(rule, models[rule], out) else "NO"))
        elif step == 5:
            P("## Step 5: 2-D separated rows: not built in the ladder. They stay with the existing pipeline"
              " (src/turbmom/rans2d.py, rans2d_curv.py; e.g. validation/turbmom_rans2d_backstep.py; reports/turbmom_ops/coverage.md).")
        print(f"[ladder] step {step}: {time.time() - t0:.0f} s", file=sys.stderr, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rule", default=None)
    ap.add_argument("--step", type=int, action="append", choices=(2, 3, 4, 5))
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    warnings.filterwarnings("ignore")
    pilot = a.rule is None and a.step is None
    L = []

    def P(s=""):
        print(s, flush=True); L.append(s)
    run(a.rule or "principle", a.step or [2, 3, 4, 5], a.jobs, P)
    if pilot:
        HERE.with_suffix(".log").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
