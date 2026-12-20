"""Test ladder: a candidate rule beside a textbook baseline it must beat, on the bar's rows, cheapest step first.

    python validation/turbmom_ladder.py                       # pilot: the Principle, steps 2-5 -> turbmom_ladder.log
    python validation/turbmom_ladder.py --rule NAME --step N  # one step for one rule (stdout only)

Rebuilt 2026-12-16 to answer the judge's audit reports/turbmom_ops/judge/ladder_and_error_size_v1_audit.md (item A,
NOT UPHELD as a tier test; required fixes 1-6).  The verdict criterion (VERDICT_RULE below) was committed in its own
commit before this script's first log.

A rule is anything the scorecard accepts (src/turbmom/scorecard.py): a MODELS name, or a spec dict registered in
CANDIDATES below.  Rows, targets, bands and job recipes are the scorecard's (SC.ROWS, SC._job, SC.values); nothing
here re-implements a target.  Solver defaults are unchanged.

Rows: exactly the bar's rows per family (tools/progress.py, reports/turbmom_ops/progress_benchmark.json v5):
  step 2 wall: 23 parallel rows + the 3 Couette-Poiseuille fixed-wall rows (26; the moving-wall rows are not on the bar
         since v3 and are not run here);
  step 3 free shear: all 11 rows (plane jet, round jet, plane wake similarity; marched wake; mixing layers r = 0,
         0.6, 0.9; wall jet S and y_m/y_1/2; the two ratios);
  step 4 boundary layers: all 34 rows (ZPG 9; APG b1n, b2n, m13n, m16n, m18n at x = 600, 1500, 1800, 2100, 2300);
  step 5 separated (5 rows): not run, no 1-D path (listed with the reason).

Rules run in every step:
  candidate   the rule under test, on the scorecard's job recipes;
  textbook    THE BASELINE TO BEAT: a textbook damped mixing length that shares nothing with the candidate
              (src/turbmom/baselines.py, rule "textbook"; constants registered as fitted/chosen in
              reports/turbmom_ops/constants/baseline_textbook.json; nothing imported from principle.CONST or
              sigma.CONST): walls and boundary layers l = min(0.41 y [1 - exp(-y+/26)], 0.09 delta); free shear
              l = lam y_G, constant across the layer, lam 0.125 plane / 0.11 axisymmetric (Launder et al. 1973,
              Table 1); closure 'principle' of sigma.py (nu_t = l^2 |S|) through the option ladder=dict(rule=...).
  floor       bare 0.41 y (rule "floor"), steps 2 and 4 only: a floor, labelled as such, not a baseline to beat.
Fitted references (Principle, S-A, k-omega 2006) are read from the bar (reports/turbmom_ops/error_size.json, built from
the verified Result 113 reading) and printed for scale, not as the criterion.

Grids.  Primary = scorecard full mode, except where full mode is not converged (mixing layers: mix_n 6401 instead of
801; APG: apg_dx 0.005 instead of 0.02).  Every row has two-grid checks, each labelled by the direction it varies
(CHECKS); a row has a value only when every check of the row agrees within 2% (on 1 + error for error rows, the
project's standing rule; for the +-3% and +-5% bands this is two thirds and two fifths of the band half-width).
The ladder's grids are not the bar's (the bar reads Result 106/113 refined values): both values are printed, and a
ladder pass is not a bar pass.

Readings that are NOT part of the verdict (printed as reading only):
  log law     U+ = (1/kappa_eff) ln y+ + B on channel Re_tau 4179: a rule that takes kappa as an input passes any
              band on 1/kappa_eff trivially, so the reading tests nothing the verdict uses.
  inflow      step 4 restarted from a second inflow station (ZPG Re_theta 1007, APG x = 450): the difference mixes
              inflow dependence with inaccuracy (an inaccurate rule restarted from measured data differs from its run
              from the first station), so it is not a test of inflow independence.
"""
import argparse
import json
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
ROOT = HERE.parents[1]

VERDICT_RULE = """\
VERDICT RULE (frozen 2026-12-16, committed before the rebuilt ladder's first log; criterion set by the coordinator):
On each of steps 2, 3 and 4 the candidate BEATS the textbook baseline when both hold:
  (a) it passes strictly more of the step's rows than the textbook baseline, and
  (b) its median |z| over the rows where both it and the textbook baseline have a value is lower than or equal to
      the textbook baseline's median |z| over the same rows.
Anything else, a tie in rows passed included, is "does not beat". If no row has a value for both, (b) fails.
A row passes only inside its band with every two-grid check of the row within 2%; a row with a failed check, a stop
test not met, or no value has no value (z = inf, not passed). The floor (bare kappa y) and the fitted references
(Principle, S-A, k-omega, read from the bar) are printed for scale and take no part in the verdict. A ladder pass is
not a bar pass."""

CONV = 0.02
# Rows scored "no value" for one rule because the harness, not the rule, sets the value (judge audit
# ladder_rebuilt_audit.md, fix 2; added after the first log, the frozen rule unchanged: such a row has no value).
# Evidence is re-run in the log (artefact_check): the value follows the harness floor umin_rel, not the grid.
ARTEFACT = {("textbook", "S:mix0"): "harness artefact: the r = 0 march runs away on the stagnant side, and the value is "
                                    "set by the harness floor umin_rel (sigma.march), not by the textbook length"}

# Ladder v2 (owner decision 2026-12-20; judge/R117_ladder_step3.md, judge/ladder_v2_gate.md). MACHINE rows are scored
# "no value" for EVERY rule (the textbook baseline included) and their value is not printed: a printed value would
# itself differ between machine classes.
# Entry criterion: a row enters when, for at least one rule the ladder runs, on the ladder's own recipe (PRIMARY and the
# row's CHECKS), either (i) its primary value differs by more than CONV (2%) between two tested machine classes, or
# (ii) one of its two-grid marks differs between them. Values from other harnesses (e.g. Result 53's unify inputs) do
# not count. Evidence (per-class values from a committed script) is committed before the entry.
# Tested classes: AVX-512 (numpy X86_V4, OpenBLAS SkylakeX) and AVX2 (numpy X86_V3, OpenBLAS Haswell: GitHub's AMD
# runners, and the emulation in nightly_drift.md). No claim is made for other classes.
# Exit: a row leaves only by a further versioned change, with committed evidence that it meets neither (i) nor (ii)
# for every rule the ladder runs.
# Declared: v2 was adopted after the AVX-512 and AVX2 step-3 outcomes were both known (R117 §15). Its one entry removes
# a row the textbook baseline fails (z 1.93), so it can only hurt a candidate; it turns principle_lea's AVX2 step-3
# reading from BEATS to does not beat and the pilot principle's AVX-512 criterion (b) from yes to no.
LADDER_VERSION = "v2 (2026-12-20: MACHINE rows scored no value for every rule)"
MACHINE = {"ym:wall_jet": "wall-jet y_m/y_1/2: on the ladder recipe its primary value moves 3.4% (principle_lea) and 3.2%"
                          " (principle) between AVX-512 and AVX2, and each rule's wj_dx two-grid mark flips"
                          " (reports/turbmom_ops/nightly_drift/ladder_wj/)"}

# ------------------------------------------------------------------------------------------------
# rules: register a new candidate here (a MODELS name or a spec dict the scorecard accepts)
# ------------------------------------------------------------------------------------------------
CANDIDATES = {
    "principle": "principle",          # fitted constants (6): exercises the ladder only
}
TEXTBOOK = dict(path="sigma", closure="principle", ladder=dict(rule="textbook"))
FLOOR = dict(path="sigma", closure="principle", ladder=dict(rule="floor"))
BASE = "textbook"
FLOOR_LAB = "floor (bare 0.41 y)"
BAR_MODELS = (("Principle", "principle"), ("S-A", "sa"), ("k-w 2006", "komega"))

PRIMARY = dict(SC.FULL, mix_n=6401, apg_dx=0.005, apg=tuple(SC.APG))
STEP_JOBS = {2: [("parallel", c) for c in SC.PAR] + [("kkh", c) for c in SC.KKH],
             3: [("sim", c) for c in ("plane_jet", "round_jet", "plane_wake")] + [("wakemarch", None)]
                + [("mix", r) for r in SC.MIX_R] + [("walljet", None)],
             4: [("zpg", None)] + [("apg", c) for c in SC.APG]}
# two-grid checks: (direction label, cfg overrides of PRIMARY, job kinds it covers)
CHECKS = {2: [("y: wall-normal, n 600 -> 1200 with the first point y+ 0.05 -> 0.025",
               dict(par_n=1200, par_yp1={"sigma": 0.025, "komega": 0.025, "r52": 0.025}), ("parallel",)),
              ("y: wall-normal, kkh_n 1201 -> 2401 (cosine grid: the first point is refined with n)",
               dict(kkh_n=2401), ("kkh",))],
          3: [("y: xi grid, sim_n 1001 -> 2001", dict(sim_n=2001), ("sim",)),
              ("x: streamwise, wm_dx 0.01 -> 0.005", dict(wm_dx=0.005), ("wakemarch",)),
              ("y: cross-stream, wm_y (301, 300) -> (601, 600)", dict(wm_y=(601, 600)), ("wakemarch",)),
              ("y: cross-stream, mix_n 6401 -> 3201", dict(mix_n=3201), ("mix",)),
              ("x: streamwise, mix_dx 0.01 -> 0.005", dict(mix_dx=0.005), ("mix",)),
              ("x: streamwise, wj_dx 0.005 -> 0.0025", dict(wj_dx=0.0025), ("walljet",))],
          4: [("x: streamwise, zpg_dx 0.02 -> 0.01", dict(zpg_dx=0.01), ("zpg",)),
              ("x: streamwise, apg_dx 0.005 -> 0.0025", dict(apg_dx=0.0025), ("apg",)),
              ("y: wall-normal, bl_n 320 -> 640 with the first point 0.3 -> 0.15", dict(bl_n=640, bl_y1=0.15),
               ("zpg", "apg"))]}
NOT_VARIED = {3: "wall jet: the wall-normal grid is fixed inside the harness job (500 points), not varied here"}
GRID_NOTE = {2: "primary = full mode (rans1d.grid n 600, y+ 0.05; kkh_n 1201), the bar's own job recipe",
             3: "primary = full mode except mix_n 6401 (full mode 801 is not converged: R113 F7 has r = 0 not converged)",
             4: "primary = full mode except apg_dx 0.005 (full mode 0.02 is not converged: "
                "validation/turbmom_audit_apg_stepconv.log)"}
ZPG_B, APG_B = 1, 450.0                # second inflow station (reading only): Schlatter & Orlu index 1, Bobke x
SEP_ROWS = ("backward-facing step x_r", "periodic hill x_reat", "NASA hump bubble length", "NACA 4412 x_sep",
            "cylinder Re_D 3900 L_r")


def resolve(name):
    m = CANDIDATES.get(name, name)
    if isinstance(m, str) and m not in SC.MODELS:
        raise SystemExit(f"unknown rule {name!r}: register it in CANDIDATES or use a scorecard MODELS name")
    return SC.resolve(m)


def step_rows(step):
    pre = {2: ("par:", "kkh:"), 3: ("S:plane_jet", "S:round_jet", "S:plane_wake", "S:wake_march", "S:mix",
                                    "S:wall_jet", "ym:wall_jet", "ratio:"),
           4: ("zpg:", "apg:")}[step]
    return [r for r in SC.ROWS if r.key.startswith(pre) and not r.key.endswith(":moving")]


def row_kind(key):
    if key.startswith("par:"):
        return "parallel"
    if key.startswith("kkh:"):
        return "kkh"
    if key.startswith("zpg:"):
        return "zpg"
    if key.startswith("apg:"):
        return "apg"
    if key.startswith("ratio:") or key in ("S:plane_jet", "S:round_jet", "S:plane_wake"):
        return "sim"
    if key == "S:wake_march":
        return "wakemarch"
    if key.startswith("S:mix"):
        return "mix"
    return "walljet"


def bar_cells():
    """{(scorecard model name, row key): (value, passed)} from the committed error-size cells (the bar's reading)."""
    d = json.loads((ROOT / "reports/turbmom_ops/error_size.json").read_text())
    lab = dict(BAR_MODELS)
    return {(lab[c["model"]], c["key"]): (c["value"], bool(c["passed"])) for c in d["cells"] if c["model"] in lab}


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


def grade(step, rows, V, lab=None):
    """V[(variant index or 'P')] = SC.values output.  Per row: value, check results, has value, z, passed."""
    out = {}
    for r in rows:
        a, note = V["P"].get(r.key, (None, "not run"))
        kind = row_kind(r.key)
        chk = []
        for i, (clab, _, kinds) in enumerate(CHECKS[step]):
            if kind in kinds:
                b = V[i].get(r.key, (None, ""))[0]
                chk.append((clab.split(":")[0], b, grid_ok(r, a, b)))
        stop_ok = "stop test not met" not in note and "ERROR" not in note
        has = bool(chk) and all(c[2] for c in chk) and stop_ok and a is not None and np.isfinite(a)
        art = ARTEFACT.get((lab, r.key))
        if art:
            has = False
        mach = MACHINE.get(r.key)
        if mach:
            has = False
        z = zval(r, a) if has else float("inf")
        out[r.key] = dict(v=a, note=note, chk=chk, has=has, z=z, passed=bool(has and z == 0.0), stop_ok=stop_ok,
                          art=art, mach=mach)
    return out


def med(zs):
    return float(np.median(zs)) if zs else float("nan")


def verdict(step, cand, G):
    c, t = G[cand], G[BASE]
    pc, pt = sum(g["passed"] for g in c.values()), sum(g["passed"] for g in t.values())
    both = [k for k in c if c[k]["has"] and t[k]["has"]]
    mc, mt = med([c[k]["z"] for k in both]), med([t[k]["z"] for k in both])
    a = pc > pt
    b = bool(both) and mc <= mt
    word = "BEATS the textbook baseline" if a and b else "does NOT beat the textbook baseline"
    return (f"VERDICT step {step}: candidate '{cand}' {word} ((a) rows passed {pc} vs {pt}: "
            f"{'yes' if a else 'no'}; (b) median |z| on the {len(both)} rows both have: {mc:.3g} vs {mt:.3g}: "
            f"{'yes' if b else 'no'})")


def fz(z):
    return "inf" if not np.isfinite(z) else f"{z:.2f}"


def fmt(row, v):
    if v is None or not np.isfinite(v):
        return "–"
    return SC._fmt(row, v)


def cell(row, g):
    if g.get("mach"):
        return "§ z inf ✗"          # value withheld: not reproducible across machine classes (MACHINE)
    if g["v"] is None:
        return "–"
    bad = [d for d, _, ok in g["chk"] if not ok]
    mark = "" if g["has"] else ("‡" if g.get("art") else
                                ("†" + ",".join(bad) if bad else ("*" if not g["stop_ok"] else "†")))
    return f"{fmt(row, g['v'])}{mark} z {fz(g['z'])}" + (" ✓" if g["passed"] else " ✗")


def bar_cell(row, model, BAR):
    if model is None:
        return "not on the bar"
    v = BAR.get((model, row.key))
    if v is None or v[0] is None:
        return "–"
    return fmt(row, v[0]) + (" ✓" if v[1] else " ✗")


def table(P, rows, G, labs, cand_bar, BAR, extra=None):
    hdr = [f"{lab} (ladder)" for lab in labs] + [f"{lab} (bar)" for lab, _ in
                                                  [("candidate", cand_bar)] + [(b, m) for b, m in BAR_MODELS]]
    P("| Row | Quantity | Band | " + " | ".join(hdr) + " |")
    P("|---|---|---|" + "---|" * len(hdr))
    for r in rows:
        cs = [cell(r, G[lab][r.key]) + (extra or {}).get(lab, {}).get(r.key, "") for lab in labs]
        cs += [bar_cell(r, cand_bar, BAR)] + [bar_cell(r, m, BAR) for _, m in BAR_MODELS]
        P(f"| {r.flow}, {r.case} | {r.quantity} | {r.lo:g} to {r.hi:g} | " + " | ".join(cs) + " |")


def summary(P, step, labs, cand, G, cand_bar, BAR, rows):
    P("")
    P("| Rule | rows passed on the ladder (every check within 2%) | rows with no value | median z (no value = inf) "
      "| rows passed on the bar |")
    P("|---|---|---|---|---|")
    for lab in labs:
        g = G[lab]
        bar = "not on the bar"
        if lab == cand and cand_bar:
            bar = f"{sum(BAR.get((cand_bar, r.key), (None, False))[1] for r in rows)}/{len(rows)}"
        P(f"| {lab} | {sum(x['passed'] for x in g.values())}/{len(g)} | {sum(not x['has'] for x in g.values())} | "
          f"{fz(med([x['z'] for x in g.values()]))} | {bar} |")
    for b, m in BAR_MODELS:
        P(f"| {b} (fitted reference, not run here) | | | | "
          f"{sum(BAR.get((m, r.key), (None, False))[1] for r in rows)}/{len(rows)} |")
    P("")
    P(verdict(step, cand, G))


# ------------------------------------------------------------------------------------------------
# running: every (rule, grid, job) of a step in one pool, through the scorecard's own job function
# ------------------------------------------------------------------------------------------------
def _run(lab, var, m, kind, case, cfg):
    warnings.filterwarnings("ignore")
    return (lab, var, kind, case), SC._call(m, kind, case, cfg)[1]


def score_step(step, models, jobs):
    todo = [(lab, "P", m, k, c, PRIMARY) for lab, m in models.items() for k, c in STEP_JOBS[step]]
    for i, (_, over, kinds) in enumerate(CHECKS[step]):
        cfg = dict(PRIMARY, **over)
        todo += [(lab, i, m, k, c, cfg) for lab, m in models.items() for k, c in STEP_JOBS[step] if k in kinds]
    order = {"wakemarch": 0, "mix": 1, "apg": 2, "zpg": 3, "walljet": 4, "sim": 5, "kkh": 6, "parallel": 7}
    todo.sort(key=lambda t: order[t[3]])
    with Pool(jobs) as pl:
        out = dict(pl.starmap(_run, todo))
    rows = step_rows(step)
    G = {}
    for lab in models:
        V = {}
        for var in ["P"] + list(range(len(CHECKS[step]))):
            raw = {(k, c): r for (l_, v_, k, c), r in out.items() if l_ == lab and v_ == var}
            V[var] = SC.values(raw)
        G[lab] = grade(step, rows, V, lab)
    return rows, G


def artefact_check(P, G):
    """Fix 2 of ladder_rebuilt_audit.md: the textbook r = 0 mixing layer with the harness floor changed."""
    P("")
    P("Textbook r = 0 mixing layer, scored no value (‡): " + ARTEFACT[("textbook", "S:mix0")] + ". Check, primary grid:")
    m = SC.resolve(TEXTBOOK)
    for u in (1e-2, 1e-3):
        r = SC._job(m, "mix", 0.0, dict(PRIMARY, umin_rel=u))
        P(f"   umin_rel {u:g}: S = {r['S']:.4f}")
    r3 = SC._job(m, "mix", 0.3, PRIMARY)
    P(f"   r = 0.3 at the harness floor: S = {r3['S']:.4f}; r = 0.6 and 0.9 above: "
      f"{G['textbook']['S:mix0.6']['v']:.4f}, {G['textbook']['S:mix0.9']['v']:.4f} (inside 0.06-0.11)")
    P("   Effect on step 3: the textbook baseline passes 3/11 with the row scored no value, so a candidate needs >= 4;")
    P("   had the baseline passed r = 0, as its r > 0 values suggest it would without the artefact, it would need >= 5.")
    P("   The row also leaves the 'rows both have' set of (b). The two-grid checks cannot catch an artefact that does")
    P("   not depend on the grid.")


def bar_grid_reading(P, models, jobs, rows, BAR):
    """Fix 3 of ladder_rebuilt_audit.md: step-4 counts at the bar's own grid (full mode), reading only."""
    cfg = dict(SC.FULL, apg=tuple(SC.APG))
    todo = [(lab, "F", m, k, c, cfg) for lab, m in models.items() if lab != FLOOR_LAB for k, c in STEP_JOBS[4]]
    with Pool(jobs) as pl:
        out = dict(pl.starmap(_run, todo))
    P("")
    P("Step-4 counts depend on the grid (READING ONLY, not part of the verdict): rows inside the band at the bar's own")
    P("full-mode grid (apg_dx 0.02, zpg_dx 0.02, bl_n 320; no two-grid check):")
    for lab in models:
        if lab == FLOOR_LAB:
            continue
        V = SC.values({(k, c): r for (l_, _, k, c), r in out.items() if l_ == lab})
        n = sum(1 for r in rows if r.key in V and np.isfinite(V[r.key][0]) and zval(r, V[r.key][0]) == 0.0)
        P(f"   {lab:22s} {n}/{len(rows)} at the bar's grid")
    best = max((sum(BAR.get((m, r.key), (None, False))[1] for r in rows), b) for b, m in BAR_MODELS)
    P(f"   On the bar no fitted reference reaches 23/34 (best: {best[1]} {best[0]}/34), so on this step the textbook"
      " baseline at the ladder's grids sets a threshold (>= 23) above every fitted reference; the ladder's 22 and the")
    P("   bar's counts are not like-for-like (different grids).")


def _loglaw_one(m, n, y1):
    p = SC._parallel_profile("channel4179")
    yp = rans1d.grid(p.Re_tau, n=n, yp_first=y1)
    if m["path"] == "komega":
        U = komega.solve(p.geometry, p.Re_tau, model="2006", yp=yp)["U"]
    else:
        U = SG.parallel(yp, 1 - yp / p.Re_tau, 1.0, "symmetry", None, **SC._sig_kw(m))["U"]
    k = (yp > 30) & (yp < 0.15 * p.Re_tau)
    a, B = np.polyfit(np.log(yp[k]), U[k], 1)
    return dict(inv_kappa=float(a), B=float(B), npts=int(k.sum()))


# step 4 second inflow station (reading only): the scorecard's inflow recipe at a later station
def _zpg_inflow_at(i):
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


def _apg_inflow_at(case, xs):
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


def _kw(m, s0, l0):
    if m["path"] == "komega":
        return dict(closure="komega")
    return dict(SC._sig_kw(m), **SC._inflow_kw(m, s0, l0))


def inflow_job(lab, m, kind, case):
    warnings.filterwarnings("ignore")
    cfg = PRIMARY
    if kind == "zpg":
        B, y, u0, s0, l0 = _zpg_inflow_at(ZPG_B)
        st = [q for q in B[ZPG_B + 1:] if q.meta["Re_theta"] < cfg["zpg_end"]]
        h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=cfg["zpg_dx"],
                        stop=lambda r: r is not None and r["theta"] > cfg["zpg_end"], **_kw(m, s0, l0))
        Rt = np.array([r["theta"] for r in h]); cf = np.array([2 * r["tw"] for r in h])
        res = dict(Re_theta=[q.meta["Re_theta"] for q in st],
                   err=[float(np.interp(q.meta["Re_theta"], Rt, cf) / q.meta["cf"] - 1) for q in st])
    else:
        d, nu, x, x0, ue, ya, ua, sa, la = _apg_inflow_at(case, APG_B)
        X1 = max(cfg["apg_x"])
        h, _ = SG.march(ya, ua, (X1 - x0) / nu, "wall", ue, dx_frac=cfg["apg_dx"], **_kw(m, sa, la))
        xm = x0 + np.array([r["x"] for r in h]) * nu
        cf = np.array([2 * r["tw"] / r["ue"] ** 2 for r in h])
        xs = [xx for xx in cfg["apg_x"] if xx > x0]
        res = dict(x=xs, err=[float(np.interp(xx, xm, cf) / np.interp(xx, x, d["Cf"]) - 1) for xx in xs], x0=x0)
    return (lab, kind, case), res


def inflow_reading(models, jobs, G):
    todo = [(lab, m, "zpg", None) for lab, m in models.items()] + \
           [(lab, m, "apg", c) for lab, m in models.items() for c in SC.APG]
    with Pool(jobs) as pl:
        out = dict(pl.starmap(inflow_job, todo))
    R = {}
    for lab in models:
        VB = SC.values({(k, c): r for (l_, k, c), r in out.items() if l_ == lab})
        q = {}
        for key, (b, _) in VB.items():
            a = G[lab][key]["v"]
            if a is not None and np.isfinite(a) and np.isfinite(b):
                q[key] = abs((1 + a / 100) / (1 + b / 100) - 1)
        R[lab] = q
    x0 = {c: out[(next(iter(models)), "apg", c)]["x0"] for c in SC.APG}
    return R, x0


# ------------------------------------------------------------------------------------------------
def run(rule, steps, jobs, P):
    cand = resolve(rule)
    cand_bar = rule if rule in {m for _, m in BAR_MODELS} else None      # the candidate's own bar column, if any
    BAR = bar_cells()
    P(f"Test ladder (validation/turbmom_ladder.py): candidate '{rule}' beside the textbook baseline (the baseline to "
      "beat) and the bare kappa y floor")
    P(f"LADDER VERSION {LADDER_VERSION}; the verdict rule text below is unchanged since 2026-12-16")
    P("")
    for ln in VERDICT_RULE.splitlines():
        P(ln)
    P("")
    P(f"  {rule:20s} = {cand}")
    P(f"  {BASE:20s} = {TEXTBOOK}  (src/turbmom/baselines.py TEXTBOOK; registry constants/baseline_textbook.json)")
    P(f"  {FLOOR_LAB:20s} = {FLOOR}  (steps 2 and 4 only)")
    P("Baseline sources: Van Driest damping, A+ 26, and kappa 0.41 as given in the Georgia Tech AE turbulence-modelling")
    P("  notes (algebraic models, part 2); free shear lam 0.125 plane / 0.11 axisymmetric and the width y_G from Launder,")
    P("  Morse, Rodi & Spalding 1973, NASA SP-321, Table 1, p. 408 (NTRS 19730019433). The outer cap 0.09 delta")
    P("  (Escudier 1966, as quoted in Launder & Spalding 1972 and Wilcox): a textbook value cited from memory by the")
    P("  coordinator, primary source not read; registered fitted. The step-4 threshold rests on it.")
    P("  Chosen by the ladder (registered 'chosen'): delta per flow (half-height, radius, depth, half-gap, delta99), the")
    P("  wall-jet composition of the Van Driest branch with Launder's two regions, and the 10%/90% and 99% points.")
    P("  The remesh trigger of sigma.march (grid stretching when an edge passes 75% of the domain) reads sigma's edge")
    P("  position (c x the 1% point): it moves grid nodes, not the length; the two-grid checks cover it.")
    P("  Seen before the verdict rule was frozen: smoke-test values of the textbook baseline on single jobs (no table),")
    P("  including mixing-layer values with and without a cut of the length beyond the layer (baselines.py docstring);")
    P("  that cut check is NOT committed (scratch runs only).")
    P("Condition (b) is 'lower or equal', where the first ladder (2026-12-16, withdrawn) used a strict 'lower': the")
    P("  coordinator's brief for the rebuild set it so. A strict (b) fails whenever both medians are 0 (half the")
    P("  rows inside the band), so it could block a candidate that passes more rows; (a) stays strict, so a tie in")
    P("  rows passed still does not beat. The change was made before this ladder's first log, after the first's.")
    P("‡ = scored no value for this rule because the harness sets the value (ARTEFACT; reason under the step). The")
    P("  ARTEFACT override was added after this ladder's first log (judge audit ladder_rebuilt_audit.md, fix 2) and")
    P("  covers the textbook baseline only: no candidate row whose value the harness floor sets is flagged (the")
    P("  candidate's r = 0 row shows no value here only because its own two-grid check fails).")
    if rule == "principle":
        P("NOTE: the Principle has 6 fitted constants; this run exercises the ladder only and is no evidence.")
    P("§ = no value for every rule, value withheld: the row is not reproducible across machine classes (MACHINE,")
    P("  ladder v2, adopted 2026-12-20 after the AVX-512 and AVX2 step-3 outcomes were both known; judge/ladder_v2_gate.md).")
    P("  " + "; ".join(MACHINE.values()) + ". Per-class values are recorded there, not in this log. The entry")
    P("  removes a row the textbook baseline fails, so it can only hurt a candidate.")
    P("cell: ladder value; † + direction (x/y) = that two-grid check differs by more than 2% (no value); * = stop test not"
      " met (no value); z = beyond the band edge in band half-widths (inf = no value); ✓/✗ = passed/not.")
    P("bar columns: the bar's value and mark (Result 113 reading via reports/turbmom_ops/error_size.json); – = no value"
      " on the bar. A ladder pass is not a bar pass: the grids differ (see each step).")
    for step in steps:
        t0 = time.time()
        P("")
        if step in (2, 3, 4):
            models = {rule: cand, BASE: SC.resolve(TEXTBOOK)}
            if step in (2, 4):
                models[FLOOR_LAB] = SC.resolve(FLOOR)
            labs = list(models)
            title = {2: "wall flows (channel, pipe, open channel, plane Couette, Couette-Poiseuille fixed wall): 26 bar rows",
                     3: "free shear (similarity jets and wake, marched wake, mixing layers, wall jet, ratios): 11 bar rows",
                     4: "boundary layers (ZPG; APG b1n, b2n, m13n, m16n, m18n): 34 bar rows"}[step]
            P(f"## Step {step}: {title}")
            P("")
            P(GRID_NOTE[step])
            P("two-grid checks (direction: what is varied):")
            for lab, _, kinds in CHECKS[step]:
                P(f"  - {lab}  [{', '.join(kinds)}]")
            if step in NOT_VARIED:
                P(f"  - not varied: {NOT_VARIED[step]}")
            if step == 3:
                P("the floor is not run here: a bare kappa y length needs a wall; in free shear only the textbook baseline"
                  " is the comparison.")
            P("")
            rows, G = score_step(step, models, jobs)
            extra = None
            if step == 4:
                IR, x0 = inflow_reading(models, jobs, G)
                extra = {lab: {k: f" (inflow {100 * s:.1f}%)" for k, s in IR[lab].items()} for lab in labs}
            table(P, rows, G, labs, cand_bar, BAR, extra)
            summary(P, step, labs, rule, G, cand_bar, BAR, rows)
            if step == 3:
                artefact_check(P, G)
            if step == 4:
                bar_grid_reading(P, models, jobs, rows, BAR)
            if step == 2:
                P("")
                P("Log law, READING ONLY, not part of the verdict (a rule given kappa as an input reproduces the slope"
                  " trivially): U+ = (1/kappa_eff) ln y+ + B, least squares over 30 < y+ < 0.15 Re_tau, channel Re_tau"
                  " 4179, primary grid (n 600, y+ 0.05) and the step's y check (n 1200, y+ 0.025)")
                P("| Rule | 1/kappa_eff | kappa_eff | B | points | primary vs check |")
                P("|---|---|---|---|---|---|")
                for lab in labs:
                    m = models[lab]
                    if callable(m) or m["path"] not in ("sigma", "komega"):
                        P(f"| {lab} | n/a (no profile hook for this path) | | | | |")
                        continue
                    a, c = _loglaw_one(m, 600, 0.05), _loglaw_one(m, 1200, 0.025)
                    ok = abs(a["inv_kappa"] / c["inv_kappa"] - 1) <= CONV and abs(a["B"] / c["B"] - 1) <= CONV
                    P(f"| {lab} | {a['inv_kappa']:.3f} | {1 / a['inv_kappa']:.4f} | {a['B']:.3f} | {a['npts']} | "
                      + ("agree within 2%" if ok else f"DIFFER > 2%: check {c['inv_kappa']:.3f}, {c['B']:.3f}") + " |")
            if step == 4:
                P("")
                P("Inflow, READING ONLY, not part of the verdict (it mixes inflow dependence with inaccuracy): "
                  "|C_f(A)/C_f(B) - 1| at the primary grid, A = the scorecard's start (ZPG Re_theta 677, APG x = 347),"
                  " B = ZPG Re_theta 1007, APG x = " + ", ".join(f"{c} {x0[c]:.1f}" for c in SC.APG))
                for lab in labs:
                    q = IR[lab]
                    mx = max(q, key=q.get) if q else None
                    P(f"   {lab:22s} rows both starts reach {len(q)}; above 2%: {sum(v > 0.02 for v in q.values())};"
                      + (f" largest {100 * q[mx]:.1f}% at {mx}" if mx else ""))
        elif step == 5:
            P("## Step 5: 2-D separated rows (5 bar rows): NOT RUN. No 1-D path can run them, and the 2-D pipeline")
            P("(src/turbmom/rans2d.py, rans2d_curv.py) has no Principle or textbook solver; they count as failed on the bar")
            P("for every rule (reports/turbmom_ops/coverage.md). Rows not run: " + "; ".join(SEP_ROWS) + ".")
        print(f"[ladder] step {step}: {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    P("")
    P("Bar rows the ladder cannot run: the 5 separated rows (step 5). Every other bar row (26 + 11 + 34) is run for every"
      " rule above; a rule whose path has no solver for a row shows – (no value).")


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
