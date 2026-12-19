"""Shared helpers for Result 105 (reports/turbmom_results/R105.md): wall-jet march convergence re-check. Not a script.

Every frozen definition of the reservation (R105.md, "Frozen definitions", "Frozen implementation", "Frozen runs",
"Frozen readings") is coded here once; the run scripts only choose which runs to make. Nothing in the rule, its
constants, the scorer or any band is changed: the r61 wall-jet job is scorecard.py's r52-path walljet job
(walljet.march(..., r52_beta=beta, r60=True, r60_geometric=True, ufloor=1e-2, nrec=80), wj_x 6e5, fit window
x > x_end/2) with the Result 105 options of src/turbmom/walljet.py switched on as each run says.

Log conventions (tools/verify_logs.py): iteration counts, site-change counts and residuals are solver-path numbers and
follow the words `iters` or `dvel`; physical numbers and yes/no tests are compared.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard, sigma as SG, walljet  # noqa: E402

M61 = scorecard.MODELS["r61"]
X_END = scorecard.FULL["wj_x"]            # 6e5
NREC = 80
X_POP = 1e5                               # step population: steps with x >= 1e5 for a march from the inflow
X_RESTART = 3e5                           # restart point: the first step at or past x = 3e5
WINDOWS = ((1.5e5, 3e5), (3e5, 6e5), (6e5, 12e5))

# schemes (R105.md "Frozen definitions" and "Frozen runs"): cap 40 = the defaults; cap 1000 = picard 1000, ptol 1e-9
SCHEMES = {
    "cap40": dict(),
    "P": dict(picard=1000, ptol=1e-9),
    "Cb": dict(picard=1000, ptol=1e-9, site="frozen"),
    "Ca": dict(picard=1000, ptol=1e-9, relax=0.25),
    "Cc": dict(picard=1000, ptol=1e-9, site="smooth"),
}
SCHEME_NAME = {"cap40": "cap 40 (defaults)", "P": "P plain cap 1000", "Cb": "Cb cap 1000 frozen site",
               "Ca": "Ca cap 1000 under-relaxed 0.75/0.25", "Cc": "Cc cap 1000 smooth site (control)"}


def grid(N=None):
    """N None: grid G0 (the scorecard's), [0] U geomspace(0.2, 4e6, 499). Otherwise G(N):
    [0] U geomspace(0.2, 2000, 274) U geomspace(2000, 4e6, N+1)[1:]."""
    if N is None:
        return np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    return np.concatenate([[0.0], np.geomspace(0.2, 2000.0, 274), np.geomspace(2000.0, 4e6, N + 1)[1:]])


def grid_name(N):
    return "G0" if N is None else f"G({N})"


def inflow(y, seed=None):
    """scorecard.py's r52 wall-jet inflow; with a seed, scaled by 1 + 1e-13 N(0,1) (run F)."""
    u0 = np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.exp(-np.log(2) * ((y - 800.0) / (5e3 - 800.0)) ** 2))
    if seed is not None:
        u0 = u0 * (1.0 + 1e-13 * np.random.default_rng(seed).standard_normal(len(y)))
    return u0


def march(N, dx, scheme, seed=None, state_in=None, state_out=True, lamE_hist=None):
    """One r61 wall-jet march with the given scheme. Returns (hist, final) of walljet.march with diag=True."""
    y = grid(N)
    return walljet.march(y, inflow(y, seed), X_END, dx_frac=dx, nrec=NREC, r52_beta=M61["beta"], ufloor=1e-2,
                         r60=bool(M61.get("r60")), r60_geometric=bool(M61.get("geometric")),
                         nut_region=M61.get("nut") == "region", diag=True,
                         state_out_x=(X_RESTART if state_out else None), state_in=state_in, lamE_hist=lamE_hist,
                         **SCHEMES[scheme])


def rec_state(de_yh):
    """State of a record: sharp if de/y_1/2 < 2.0, soft if > 2.1, intermediate otherwise."""
    return "sharp" if de_yh < 2.0 else ("soft" if de_yh > 2.1 else "intermediate")


def agree(a, b, tol=0.02):
    """Agreement within 2%: |a - b| <= 0.02 (a + b)/2."""
    return bool(abs(a - b) <= tol * (a + b) / 2)


def analyse(hist, fin, scheme, restarted=False, label=""):
    """Every logged quantity of a run (R105.md, end of "Frozen runs"), from its own records and steps."""
    x = np.array([b["x"] for b in hist]); yh = np.array([b["yh"] for b in hist])
    M = np.array([b["M"] for b in hist])
    st = fin["steps"]
    sx = np.array([s[0] for s in st]); it = np.array([s[1] for s in st]); r = np.array([s[2] for s in st])
    sc = np.array([s[3] for s in st]); rt = np.array([s[4] for s in st]); e2 = np.array([s[5] for s in st])
    pop = np.ones(len(st), bool) if restarted else (sx >= X_POP)
    frac = float(np.mean(r[pop] < 1e-8)) if pop.any() else float("nan")
    maxr = float(r[pop].max()) if pop.any() else float("nan")
    converged = bool(pop.any() and frac >= 0.99 and np.all(r[pop] < 1e-5))
    if restarted:      # the scorer's momentum test on every post-restart record, none skipped [gate3 1]
        ok = bool(np.all(M[1:] - M[:-1] < 1e-3 * M[:-1]))
    else:              # scorecard.py: ok = all(diff(M[5:]) < 1e-3 M[5:-1])
        ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))
    k = x > X_END / 2
    S_raw = float(np.polyfit(x[k], yh[k], 1)[0]) if k.sum() >= 2 else float("nan")
    loc = []
    for lo, hi in WINDOWS:
        kk = (x >= lo) & (x <= hi)
        loc.append(float(np.polyfit(x[kk], yh[kk], 1)[0]) if kk.sum() >= 2 else None)
    deh = [float(b["de"] / b["yh"]) for b in hist]
    states = [rec_state(d) for d in deh]
    late = [s for b, s in zip(hist, states) if b["x"] >= 0.75 * X_END]
    run_state = (late[0] if late and all(s == late[0] for s in late) else "mixed")
    out = dict(label=label, restarted=restarted, n_steps=int(pop.sum()), frac=frac, maxr=maxr, converged=converged,
               scheme=scheme, cap_hits=int(np.sum(it[pop] >= SCHEMES[scheme].get("picard", 40))), it_max=int(it.max()),
               site_changes=int(sc[pop].sum()), site_steps=int(np.sum(sc[pop] > 0)),
               retakes=int(rt[pop].sum()), retake2_steps=int(np.sum(rt[pop] >= 2)), exit2=int(e2[pop].sum()),
               flagged=not ok, S_raw=S_raw, S_scorer=(S_raw if ok else float("nan")), S_loc=loc,
               ym_node=float(hist[-1]["ym"] / hist[-1]["yh"]), ym_interp=float(hist[-1]["ymi"] / hist[-1]["yh"]),
               x=x.tolist(), yh=yh.tolist(), deh=deh, states=states, state=run_state,
               lamE=[float(b.get("lamE", np.nan)) for b in hist], guard=[bool(b.get("guard", False)) for b in hist])
    out["ym_scorer"] = out["ym_node"] if ok else float("nan")
    return out


def fmt(v, f="{:.5f}"):
    return "n/a" if v is None or (isinstance(v, float) and not np.isfinite(v)) else f.format(v)


def report(a, cap=None, records=True):
    """Log lines for one run (physical numbers compared; solver-path numbers after `iters` / `dvel`).
    records=False leaves out the per-record de/y_1/2 lines (kept in the run's json): the edge trajectory is chaotic at
    rounding level (run F), so those lines differ between AVX-512 and AVX2 machines (nightly_drift.md, P6)."""
    L = [f"run {a['label']}"]
    L.append(f"  steps in population iters {a['n_steps']}; fraction with r < 1e-8 {a['frac']:.4f}; max r dvel {a['maxr']:.2e}; "
             f"steps at the cap iters {a['cap_hits']} (largest count iters {a['it_max']})")
    L.append(f"  site changes iters {a['site_changes']} in steps iters {a['site_steps']}; frozen-site retakes iters {a['retakes']}, "
             f"second exits held after a retake iters {a['exit2']}")
    L.append(f"  converged run: {'yes' if a['converged'] else 'no'}; flagged (momentum test fails): {'yes' if a['flagged'] else 'no'}")
    L.append(f"  S raw fit {fmt(a['S_raw'])}; S as the scorer reports it {fmt(a['S_scorer'])}; local S "
             + ", ".join(f"[{lo/1e5:g},{hi/1e5:g}]e5 {fmt(s)}" for (lo, hi), s in zip(WINDOWS, a["S_loc"])))
    L.append(f"  y_m/y_1/2 node {a['ym_node']:.5f}, interpolated {a['ym_interp']:.5f}; scorer node value {fmt(a['ym_scorer'])}")
    L.append(f"  state of the run (records x >= 0.75 x_end): {a['state']}; final de/y_1/2 {a['deh'][-1]:.4f}")
    d = a["deh"] if records else []
    if not records:
        L.append(f"  de/y_1/2 per record: {len(a['deh'])} records in the json (not printed: rounding-sensitive trajectory)")
    for i in range(0, len(d), 10):
        L.append(f"  de/y_1/2 records {i + 1}-{min(i + 10, len(d))}: " + " ".join(f"{v:.3f}" for v in d[i:i + 10]))
    return L


def strip(a):
    """json-safe copy (no arrays)."""
    return {k: v for k, v in a.items()}


# ---- run E (sigma path; scorecard configuration of the Principle and k-omega 2006) ----
def sigma_wj(model, cap1000=False):
    m = scorecard.MODELS[model]
    y = grid(None)
    xi = (y - 800.0) / (5e3 - 800.0)
    u0 = np.where(y < 800.0, (y / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xi, 0) / 2.27) ** 1.5, 0, None) ** 2)
    kw = dict(closure="komega") if m["path"] == "komega" else scorecard._sig_kw(m)
    if cap1000:
        kw.update(picard=1000, ptol=1e-9)
    h, fin = SG.march(y, u0, X_END, "wall", 0.0, dx_frac=scorecard.FULL["wj_dx"], umin_rel=1e-2, diag=True, **kw)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); k = x > x[-1] / 2
    st = fin["steps"]
    sx = np.array([s[0] for s in st]); it = np.array([s[1] for s in st]); r = np.array([s[2] for s in st])
    pop = sx >= X_POP
    frac = float(np.mean(r[pop] < 1e-8)); maxr = float(r[pop].max())
    loc = []
    for lo, hi in WINDOWS:
        kk = (x >= lo) & (x <= hi)
        loc.append(float(np.polyfit(x[kk], yh[kk], 1)[0]) if kk.sum() >= 2 else None)
    deh = [float(b["de"] / b["yh"]) for b in h]
    late = [rec_state(d) for b, d in zip(h, deh) if b["x"] >= 0.75 * X_END]
    return dict(model=model, cap1000=cap1000, n_steps=int(pop.sum()), frac=frac, maxr=maxr,
                converged=bool(frac >= 0.99 and np.all(r[pop] < 1e-5)),
                cap_hits=int(np.sum(it[pop] >= (1000 if cap1000 else 50))), it_max=int(it.max()),
                S=float(np.polyfit(x[k], yh[k], 1)[0]), S_loc=loc,
                ym_node=float(h[-1]["ym"] / h[-1]["yh"]), ym_interp=float(h[-1]["ymi"] / h[-1]["yh"]),
                deh=deh, state=(late[0] if late and all(s == late[0] for s in late) else "mixed"), n_rec=len(h),
                de_late=[min(d for b, d in zip(h, deh) if b["x"] >= 0.75 * X_END), max(d for b, d in zip(h, deh) if b["x"] >= 0.75 * X_END)])


def job(spec):
    """One run from a spec dict: N, dx, scheme, label, and optionally seed, state_in (restart), lamE_hist, keep
    (return the restart state, the final field and the raw records as well)."""
    h, fin = march(spec["N"], spec["dx"], spec["scheme"], seed=spec.get("seed"), state_in=spec.get("state_in"),
                   state_out=spec.get("state_in") is None, lamE_hist=spec.get("lamE_hist"))
    a = analyse(h, fin, spec["scheme"], restarted=spec.get("state_in") is not None, label=spec["label"])
    extra = dict(state=fin.get("state"), u=fin["u"], hist=h) if spec.get("keep") else {}
    return a, extra


def pool(specs, procs=4):
    """Run specs in a process pool (TURBMOM_PROCS overrides the size; results do not depend on it, each run is
    single-threaded and independent). Progress goes to stderr only."""
    import os
    procs = int(os.environ.get("TURBMOM_PROCS", procs))
    from multiprocessing import Pool
    with Pool(max(1, min(procs, len(specs)))) as p:
        out = p.map(job, specs)
    print("done", len(specs), "runs", file=sys.stderr)
    return out


def same_bits(e1, e2, post_only_from=None):
    """Bit-for-bit comparison of two runs: the final field and every record (x, y_1/2, y_m, U_m, M, de, lambda_E).
    post_only_from: compare e1's records from this index on with all of e2's (a restart records only its own)."""
    h1 = e1["hist"][post_only_from:] if post_only_from is not None else e1["hist"]
    h2 = e2["hist"]
    if len(h1) != len(h2) or not np.array_equal(e1["u"], e2["u"]):
        return False
    keys = ("x", "yh", "ym", "um", "M", "de", "lamE", "ymi")
    return all(all(a[k] == b[k] for k in keys) for a, b in zip(h1, h2))


def save_json(path, obj):
    import json
    Path(path).write_text(json.dumps(obj, indent=1, default=float) + "\n")


def load_json(name):
    import json
    return json.loads((ROOT / "validation" / name).read_text())
