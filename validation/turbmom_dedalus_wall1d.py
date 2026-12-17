"""Independent check of the 1-D wall-flow RANS solvers (src/turbmom/sa.py: S-A without ft2; src/turbmom/komega.py
with model="2006", no stress limiter) against Dedalus 3.0.5 spectral solutions of the same continuous equations.

    python validation/turbmom_dedalus_wall1d.py          # -> validation/turbmom_dedalus_wall1d.log

The Dedalus side (tools/dedalus_wall1d.py, its own Python 3.12 environment from tools/dedalus_env.sh; method in
data/dedalus_wall1d/README.md; Burns et al. 2020, Phys. Rev. Research 2, 023068) wrote data/dedalus_wall1d/results.csv.
This script runs only in the project .venv: it reads that CSV, checks that its rows are exactly the channel, pipe,
open-channel and Couette rows of turbmom.data.load_all() (plus the scorecard's channel186), runs our solvers as the
scorecard calls them (scorecard._job / _job_ext 'parallel': sa.solve(geom, Re, yp=rans1d.grid(Re, n=400),
iters=400000); komega.solve(geom, Re, model="2006") on its default grid rans1d.grid(Re, n=400, yp_first=0.05)) and on a
refined grid (n doubled, first point halved), and applies the criteria fixed before the comparison:

  D1  Dedalus self-convergence: the two Dedalus resolutions agree in U_b (U_c for Couette) to 1e-7 relative.
  D2  our solvers at their default grids agree with Dedalus within 0.1% in U_b (U_c) and in C_f (rans1d.drag).
  D3  a row outside 0.1% is traced (grid, wall condition, formulation, convergence) in the report, not here.
Reading (Dedalus only): change of C_f when Wilcox's (2006) stress limiter (C_lim = 7/8) is added to k-omega 2006.
Deterministic: no random numbers, no caches (numerics hooks unset), threads pinned by the caller.
"""
import csv
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import komega, rans1d, sa  # noqa: E402
from turbmom.data import load_all  # noqa: E402

CSV = HERE.parents[1] / "data" / "dedalus_wall1d" / "results.csv"
LOG = HERE.with_suffix(".log")
D1_TOL, D2_TOL = 1e-7, 1e-3
GEOMS = ("channel", "pipe", "open_channel", "couette")


def expected_rows():
    rows = [(p.name, p.geometry, float(p.Re_tau)) for p in load_all() if p.geometry in GEOMS]
    rows += [(f"channel{p.Re_tau:.0f}", "channel", float(p.Re_tau)) for p in load_all(channel_re_from_grid=True)
             if p.geometry == "channel" and p.Re_tau < 200]           # scorecard._parallel_profile('channel186')
    return sorted(rows, key=lambda r: (r[1], r[2]))


def ours(model, geom, Re, refined):
    n, y1 = (800, 0.025) if refined else (400, 0.05)
    yp = rans1d.grid(Re, n=n, yp_first=y1)
    if model == "sa":
        s = sa.solve(geom, Re, yp=yp, iters=400000)
    else:
        s = komega.solve(geom, Re, model="2006", yp=yp)
    return s


def drag(geom, Ub, Uc):
    return rans1d.drag(geom if geom != "open_channel" else "channel", dict(Ub=Ub, Uc=Uc))


def main():
    t0 = time.time()
    out = []
    say = out.append
    with open(CSV) as fh:
        recs = list(csv.DictReader(fh))
    say(f"Dedalus results: {CSV.relative_to(HERE.parents[1])} ({len(recs)} records)")
    say(f"Dedalus N per element: {sorted({(r['N_lo'], r['N_hi']) for r in recs})}")

    # ---- rows: the CSV must hold exactly the benchmark's wall rows, at the Re_tau load_all() gives
    exp = expected_rows()
    got = sorted({(r["row"], r["geometry"], float(r["Re_tau"])) for r in recs}, key=lambda r: (r[1], r[2]))
    say(f"rows expected {len(exp)}, in CSV {len(got)}: " + ("MATCH" if exp == got else f"MISMATCH {set(exp) ^ set(got)}"))
    if exp != got:
        raise SystemExit("\n".join(out))
    say("rows: " + ", ".join(f"{n} ({Re:g})" for n, _, Re in exp))

    by = {(r["row"], r["model"]): r for r in recs}
    say("")
    say("Differences are ours/Dedalus - 1 in percent, signed (U = U_b, or U_c for Couette; C_f from rans1d.drag).")
    say("def = scorecard grid (n 400, y1+ 0.05); ref = n 800, y1+ 0.025. D1 = Dedalus |U(N_hi)/U(N_lo) - 1|.")
    hdr = (f"{'row':17s} {'model':10s} {'U Dedalus':>16s} {'D1':>9s} {'dU def %':>10s} {'dCf def %':>10s} "
           f"{'dU ref %':>10s} {'dCf ref %':>10s} {'def/ref':>8s}  D2")
    allres = []
    for model, label in (("sa", "S-A"), ("komega2006", "k-omega 2006 (no limiter)")):
        say("")
        say(f"== {label}")
        say(hdr)
        for name, geom, Re in exp:
            r = by[(name, model)]
            key = "Uc" if geom == "couette" else "Ub"
            Ud = float(r[f"{key}_hi"])
            d1 = abs(float(r[f"{key}_hi"]) / float(r[f"{key}_lo"]) - 1)
            cf_d = drag(geom, float(r["Ub_hi"]), float(r["Uc_hi"]))
            res = dict(row=name, geom=geom, model=model, d1=d1)
            for tag, refined in (("def", False), ("ref", True)):
                s = ours("sa" if model == "sa" else "kw", geom, Re, refined)
                res[f"dU_{tag}"] = 100 * (s[key] / Ud - 1)
                res[f"dCf_{tag}"] = 100 * (drag(geom, s["Ub"], s["Uc"]) / cf_d - 1)
            ratio = res["dU_def"] / res["dU_ref"] if res["dU_ref"] != 0 else float("inf")
            ok_d1 = d1 <= D1_TOL
            ok_d2 = abs(res["dU_def"]) <= 100 * D2_TOL and abs(res["dCf_def"]) <= 100 * D2_TOL
            res.update(ok_d1=ok_d1, ok_d2=ok_d2, ratio=ratio)
            allres.append(res)
            say(f"{name:17s} {model:10s} {Ud:16.10f} {d1:9.1e} {res['dU_def']:+10.4g} {res['dCf_def']:+10.4g} "
                f"{res['dU_ref']:+10.4g} {res['dCf_ref']:+10.4g} {ratio:8.3g}  "
                f"{'PASS' if ok_d2 else 'FAIL'}{'' if ok_d1 else ' (D1 FAIL)'}")

    say("")
    say("== summary (|difference| at the default grid, percent)")
    for model in ("sa", "komega2006"):
        rs = [x for x in allres if x["model"] == model]
        for q in ("dU_def", "dCf_def", "dU_ref", "dCf_ref"):
            v = np.abs([x[q] for x in rs])
            say(f"{model:10s} {q:8s} max {v.max():.4g}  median {np.median(v):.4g}")
        say(f"{model:10s} D1 max {max(x['d1'] for x in rs):.1e} (criterion {D1_TOL:g}): "
            f"{'PASS' if all(x['ok_d1'] for x in rs) else 'FAIL'}; "
            f"D2 (0.1%): {sum(x['ok_d2'] for x in rs)}/{len(rs)} rows pass")
        fails = [x["row"] for x in rs if not x["ok_d2"]]
        say(f"{model:10s} D2 failures: {', '.join(fails) if fails else 'none'}")

    # ---- reading: Wilcox stress limiter (Dedalus only)
    say("")
    say("== reading: k-omega 2006 with the stress limiter (C_lim = 7/8), Dedalus only; C_f(limiter)/C_f(none) - 1")
    say(f"{'row':17s} {'max C_lim S/(sqrt(b*) w)':>26s} {'dCf limiter %':>14s}  note")
    cls = {}
    for name, geom, Re in exp:
        r = by[(name, "komega2006")]
        if not r["Ub_lim"]:
            say(f"{name:17s} {float(r['limiter_ratio_max']):26.6f} {'n/a':>14s}  {r['lim_note']}")
            continue
        cf0 = drag(geom, float(r["Ub_hi"]), float(r["Uc_hi"]))
        cf1 = drag(geom, float(r["Ub_lim"]), float(r["Uc_lim"]))
        d = 100 * (cf1 / cf0 - 1)
        cls.setdefault(geom, []).append(d)
        say(f"{name:17s} {float(r['limiter_ratio_max']):26.6f} {d:+14.4g}  {r['lim_note']}")
    for g, v in cls.items():
        say(f"  {g:13s} dCf limiter: min {min(v):+.4g}%  max {max(v):+.4g}%  ({len(v)} rows)")
    say("")
    say(f"run time {time.time() - t0:.0f} s")
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    LOG.write_text(text)


if __name__ == "__main__":
    main()
