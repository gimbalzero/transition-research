"""Result 93, sanity anchor (not held out): D23's dissipation length (eps_cap = 1) in Result 87's klwidth solver on
channel and pipe, against the D23 anchor log (validation/turbmom_d23_wake_pair_in_ducts.log, D4 stage-1 solver with
the y+ 60 patch). Reports (a) the anchor's own numbers as logged; (b) klwidth D7 and D23 bulk-velocity errors on
grids 800/1600, their difference from the anchor's D23 numbers, and the D23 - D7 shift in both solvers. Also the
D23 channel table E_ch used by the Couette-Poiseuille scripts (reading 'own').
Rule and readings: reports/turbmom_results/R93.md.   python validation/turbmom_r93_anchor.py -> .log"""
import re
import turbmom_r93_common as R
from turbmom import klwidth as K, data as DT

log = R.Log(__file__)
anc = {}
for ln in (R.ROOT / "validation/turbmom_d23_wake_pair_in_ducts.log").read_text().splitlines():
    m = re.match(r"\s+(channel|open_channel|pipe) (\S+)\s+([+-]\d+\.\d+)/([+-]\d+\.\d+)\s+([+-]\d+\.\d+)/([+-]\d+\.\d+)", ln)
    if m:
        anc[m.group(2)] = tuple(float(m.group(i)) for i in range(3, 7))
prof = DT.by_name(DT.load_all())
log("Bulk-velocity error %, friction mode. Anchor = D4 stage-1 solver (y+ 60 patch), grid 800; klwidth = R87 code path")
log("(k to the wall, y* damping), grids 800/1600.")
log("case | anchor D7 D23 shift | klwidth D7 800 1600 | klwidth D23 800 1600 | shift | D23 klwidth - anchor | conv")
worst = 0.0; dshift = 0.0
for nm, p in prof.items():
    if p.geometry not in ("channel", "pipe"):
        continue
    ref = float(p.bulk()); e = {}
    for lab, ec in R.VARIANTS:
        e[lab] = [K.solve(p.geometry, p.Re_tau, "tau", n=n, form="d7", nexp=2.0, eps_cap=ec)["Ub_plus"] for n in R.GRIDS]
    cv = all(R.conv(*e[lab]) for lab in e)
    er = {lab: [100 * (v / ref - 1) for v in e[lab]] for lab in e}
    sh = er["D23"][1] - er["D7"][1]
    if nm in anc:
        a7, a23 = anc[nm][1], anc[nm][3]
        d = er["D23"][1] - a23; worst = max(worst, abs(d)); dshift = max(dshift, abs(sh - (a23 - a7)))
        at = f"{a7:+.2f} {a23:+.2f} {a23 - a7:+.2f}"; dd = f"{d:+.2f}"
    else:
        at, dd = "(not in anchor)", "-"
    log(f"{nm:12s} | {at:20s} | {er['D7'][0]:+.2f} {er['D7'][1]:+.2f} | {er['D23'][0]:+.2f} {er['D23'][1]:+.2f} | {sh:+.2f} | {dd} | {cv}")
log(f"reading (b): largest |klwidth D23 - anchor D23| on the anchor's channel/pipe rows = {worst:.2f} points "
    f"({'within' if worst <= 0.1 else 'NOT within'} 0.1)")
log(f"like-for-like check of the option: largest |shift(klwidth) - shift(anchor)| = {dshift:.2f} points")
log("open channel: not available in klwidth (anchor rows reproduced by the anchor script itself, reading (a))")
log("")
log("E_ch tables (channel 180/550/934/2000/4179), klwidth, grids 800 / 1600:")
for lab, ec in R.VARIANTS:
    a, b = R.channel_errors(ec, 800), R.channel_errors(ec, 1600)
    log(f"  {lab:4s}: " + "  ".join(f"{x[0]:.0f} {x[1]:+.2f}/{y[1]:+.2f}" for x, y in zip(a, b)))
log("  committed D7 table (R89): " + " ".join(f"{v:+.2f}" for v in R.R89._E))
log.save()
