"""D55 revision 2: the ratio a = (u'^2 - v'^2)/|u'v'| in every committed wall-flow profile set, by one fixed-window rule
(not blind: several values were already known): mean over the outer window 0.2 <= y/L <= 0.7 (L = h for channels, delta_99 for boundary layers), and
for the jets over 0.5 <= y/y_1/2 <= 1.0 (the stress-bearing bulk). Data readings only (observations)."""
import csv
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def win(y, a, lo, hi):
    m = (y >= lo) & (y <= hi)
    return a[m].mean(), a[m].min(), a[m].max()


rows = []
for Re in (180, 550, 950, 2000):
    d = np.loadtxt(ROOT / "data/channel_dns" / f"hoyas_jimenez_Re{Re}.prof", comments="%")
    rows.append((f"channel Hoyas-Jimenez Re_tau {Re}", *win(d[:, 0], (d[:, 3]**2 - d[:, 4]**2) / np.maximum(np.abs(d[:, 10]), 1e-30), 0.2, 0.7)))
d = np.loadtxt(ROOT / "data/channel_dns/lozano_jimenez_Re4200.prof", comments="%")
rows.append(("channel Lozano-Jimenez Re_tau 4200", *win(d[:, 0], (d[:, 3]**2 - d[:, 4]**2) / np.maximum(np.abs(d[:, 10]), 1e-30), 0.2, 0.7)))
for p in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
    d = np.loadtxt(p, comments="%")
    rows.append((f"boundary layer Re_theta {int(p.name[4:8])}", *win(d[:, 0], (d[:, 3]**2 - d[:, 4]**2) / np.maximum(np.abs(d[:, 6]), 1e-30), 0.2, 0.7)))
for p in sorted((ROOT / "data/bl_zpg_sillero2013").glob("profile_ReTheta_*.csv")):
    r = list(csv.DictReader(open(p)))
    y = np.array([float(x["y_over_d99"]) for x in r]); uu = np.array([float(x["uu_plus"]) for x in r])
    vv = np.array([float(x["vv_plus"]) for x in r]); uv = np.array([float(x["uv_plus"]) for x in r])
    rows.append((f"boundary layer Sillero Re_theta {p.stem.split('_')[-1]}", *win(y, (uu - vv) / np.maximum(np.abs(uv), 1e-30), 0.2, 0.7)))
# jets
blocks, cur = {}, None
for ln in (ROOT / "data/free_shear_agard/SHL31_planejet.dat").read_text().splitlines():
    if ln.startswith("# eta\ty/y_m/2\t"):
        cur = blocks.setdefault(ln.split("\t")[-1].strip(), []); continue
    if not ln.strip():
        cur = None; continue
    if ln.startswith("#") or cur is None:
        continue
    q = ln.split(); cur.append((float(q[1]), float(q[2])))
b = {k: np.array(v) for k, v in blocks.items()}
x = np.linspace(0.5, 1.0, 51)
a = (np.interp(x, *b["u'"].T) ** 2 - np.interp(x, *b["v'"].T) ** 2) / np.abs(np.interp(x, *b["u'v'"].T))
rows.append(("plane jet GW76 (u^2 - v^2)", a.mean(), a.min(), a.max()))
st = {}
with open(ROOT / "data/plane_jet_spatial_stanley2002/fig12_13_dns.csv") as fh:
    rd = csv.reader(l for l in fh if not l.startswith("#")); next(rd)
    for qn, yy, v, lo, hi in rd:
        st.setdefault(qn, []).append((float(yy), float(v)))
st = {k: np.array(v) for k, v in st.items()}
a = (np.interp(x, *st["uu"].T) ** 2 - np.interp(x, *st["vv"].T) ** 2) / np.abs(np.interp(x, *st["uv"].T))
rows.append(("plane jet Stanley DNS (u^2 - v^2)", a.mean(), a.min(), a.max()))
r = list(csv.DictReader(open(ROOT / "data/round_jet_hcg1994/profiles_lda.csv")))
et = np.array([float(z["eta"]) for z in r]); U = np.array([float(z["U_Uc"]) for z in r])
uu, vv, ww, uv = [np.array([float(z[k]) for z in r]) for k in ("uu_Uc2", "vv_Uc2", "ww_Uc2", "uv_Uc2")]
xr = et / float(np.interp(0.5, U[::-1], et[::-1]))
integ = np.where(xr > 0, (vv - ww) / np.where(xr > 0, xr, 1.0), 0.0)
tail = np.array([np.trapezoid(integ[i:], xr[i:]) for i in range(len(xr))])
a = (uu - vv + tail) / np.maximum(np.abs(uv), 1e-30)
rows.append(("round jet HCG LDA (full combination)", *win(xr, a, 0.5, 1.0)))
a2 = (uu - vv) / np.maximum(np.abs(uv), 1e-30)
rows.append(("round jet HCG LDA (u^2 - v^2 only)", *win(xr, a2, 0.5, 1.0)))
for name, m, lo, hi in rows:
    print(f"observation {name:42s} a mean {m:.3f}  range {lo:.3f}-{hi:.3f}")
