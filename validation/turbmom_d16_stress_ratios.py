"""D16: which energy does the shear stress follow?  Data only (no model).
Pointwise ratios of the measured shear stress to (a) the kinetic energy k, (b) the cross-stream energy v2,
(c) their geometric mean, in wall-flow DNS and in the free-shear profiles held in the repository.
Run: python validation/turbmom_d16_stress_ratios.py   (writes the .log next to this file)"""
import csv
import glob
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
from turbmom_d5_width_length import rows  # noqa: E402

D = str(ROOT / "data") + "/"
LOG = open(pathlib.Path(__file__).with_suffix(".log"), "w")
ACC = {}


def out(s=""):
    print(s)
    LOG.write(s + "\n")


def show(fam, name, eta, uu, vv, ww, uv, pts=(.1, .3, .5, .7), keep=True):
    k = .5 * (uu + vv + ww)
    uv = np.abs(uv)
    with np.errstate(all="ignore"):
        q = dict(a1=uv / k, b=uv / vv, g=uv / np.sqrt(k * vv), vk=vv / k)
    s = f"{name:16s}"
    for key in ("a1", "b", "g", "vk"):
        v = [float(np.interp(e, eta, q[key])) for e in pts]
        s += " | " + " ".join(f"{x:.3f}" for x in v)
        if keep:
            ACC.setdefault((fam, key), []).append(v)
    out(s)


def comp(path):
    d = {}
    for r in csv.reader(ln for ln in open(path) if not ln.startswith("#")):
        if r[0] in ("component", "panel"):
            continue
        d.setdefault(tuple(r[:-2]), []).append((float(r[-2]), float(r[-1])))
    return {k: np.array(sorted(v)) for k, v in d.items()}


out("A. Wall flows (DNS), Re_tau >= 900.  stress/k | stress/v2 | stress/sqrt(k v2) | v2/k   at y/delta = .1 .3 .5 .7")
for f in sorted(glob.glob(D + "channel_dns/*.prof")):
    a = rows(f)
    if a[-1, 1] > 900:
        show("channel", "channel %d" % a[-1, 1], a[:, 0], a[:, 3]**2, a[:, 4]**2, a[:, 5]**2, a[:, 10])
for f in sorted(glob.glob(D + "pipe_dns/Pipe_profiles*.dat")):
    b = rows(f)
    if b[-1, 0] > 900:
        show("pipe", "pipe %d" % b[-1, 0], b[:, 0] / b[-1, 0], b[:, 3], b[:, 4], b[:, 5], b[:, 6])
for f in sorted(glob.glob(D + "open_channel_dns/*profiles.dat")):
    b = rows(f)
    if b[-1, 0] > 900:
        show("open channel", "open ch %d" % b[-1, 0], b[:, 0] / b[-1, 0], b[:, 2], b[:, 3], b[:, 4], b[:, 5])
for f in sorted(glob.glob(D + "couette_dns/Cou*.txt")) + sorted(glob.glob(D + "couette_dns/coue*.dat")):
    b = rows(f)
    b = b[b[:, 0] <= 1.0001]
    if b[-1, 1] > 900:
        show("couette", "couette %d" % b[-1, 1], b[:, 0], b[:, 3]**2, b[:, 4]**2, b[:, 5]**2, b[:, 6])
for f in sorted(glob.glob(D + "bl_dns/*.prof")):
    b = rows(f)
    if int(f[-13:-9]) >= 2000:
        show("boundary layer", "BL " + f[-13:-9], b[:, 0], b[:, 3]**2, b[:, 4]**2, b[:, 5]**2, b[:, 6])

out("\nB. Range over the cases of each family (min-max)")
for key, lab in (("a1", "stress/k"), ("b", "stress/v2"), ("g", "stress/sqrt(k v2)"), ("vk", "v2/k")):
    out(f"  {lab}")
    lo_all, hi_all = [], []
    for fam in ("channel", "pipe", "open channel", "couette", "boundary layer"):
        v = np.array(ACC[(fam, key)])
        out(f"    {fam:15s} " + "  ".join(f"{v[:, j].min():.3f}-{v[:, j].max():.3f}" for j in range(4)))
        lo_all.append(v.min(0))
        hi_all.append(v.max(0))
    lo, hi = np.min(lo_all, 0), np.max(hi_all, 0)
    out("    all, max/min    " + "  ".join(f"{h / l:11.2f}" for l, h in zip(lo, hi)))

out("\nC. Free shear, pointwise")
r = list(csv.DictReader(open(D + "round_jet_hcg1994/profiles_lda.csv")))
g = lambda c: np.array([float(x[c]) for x in r])  # noqa: E731
out("round jet (Hussein, Capp & George LDA), r/x = .03 .06 .094 (half-width) .13")
show("jet", "round jet", g("eta"), g("uu_Uc2"), g("vv_Uc2"), g("ww_Uc2"), g("uv_Uc2"), pts=(.03, .06, .094, .13), keep=False)
pj = comp(D + "plane_jet_temporal/vrh2014_fig4.csv")
out("plane jet (van Reeuwijk & Holzner DNS; only k is published): stress/k at y/b = .5 .7 .9 1.1 1.3")
out("  " + " ".join(f"{np.interp(y, *pj[('c',)].T) / np.interp(y, *pj[('e',)].T)**2:.3f}" for y in (.5, .7, .9, 1.1, 1.3)))
w = comp(D + "plane_wake_moser1998/fig5_normal_stresses.csv")
out("plane wake (Moser, Rogers & Ewing), normal stresses at the stress peak y/b = 0.45, with the peak stress from their table")
for case, uvp, nm in (("unf", .029, "DNS unforced"), ("wf", .054, "DNS weakly forced"), ("wm", .043, "experiment W&M")):
    u, v, ww = [np.interp(0.45, *w[(c, case)].T) for c in ("u2", "v2", "w2")]
    k = .5 * (u + v + ww)
    out(f"  {nm:18s} stress/k {uvp / k:.3f}  stress/v2 {uvp / v:.3f}  stress/sqrt(k v2) {uvp / np.sqrt(k * v):.3f}  v2/k {v / k:.3f}")
LOG.close()
