"""Station profiles of the separated flows, loaded as in the inventor screens (2026-12-19_separated_growth_rate_screens).
SCREEN-GRADE. Each flow: dict(kind, xs, xr, nu, sparse, stations=[(x, yw, y, U, uv)]) with y from the data,
yw the wall height, profiles cut at the station's U-maximum (as in screens.py).
"""
from __future__ import annotations
import csv, importlib.util
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parents[4]; D = R / "data"


def _mod(p):
    s = importlib.util.spec_from_file_location(p.stem + "_m", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def _cut(y, U, uv):
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    im = int(np.argmax(U)); return y[:im + 1], U[:im + 1], uv[:im + 1]


def load(include_xiao=True, field_n=12):
    F = {}
    def add(name, kind, xs, xr, nu, recs, sparse=False):
        recs = sorted(recs, key=lambda r: r[0])
        F[name] = dict(kind=kind, xs=xs, xr=xr, Lb=xr - xs, nu=nu, sparse=sparse, stations=recs)
    # D&S (Re_H = U_ref H / nu = 44.2 m/s * 0.0127 m / 1.5e-5 m2/s ~ 3.7e4; lower wall at y_H = 0)
    for a, Lb in ((0, 6.26), (6, 8.30)):
        rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv") if not l.startswith("#"))]
        recs = []
        for x in sorted(set(float(r["x_H"]) for r in rows)):
            if x <= 0: continue
            rr = [r for r in rows if float(r["x_H"]) == x]; g = lambda k: np.array([float(r[k]) for r in rr])
            y, U, uv = _cut(g("y_H"), g("U"), g("uv")); recs.append((x, 0.0, y, U, uv))
        add(f"D&S a{a}", "sharp", 0.0, Lb, 1 / 37400, recs, sparse=True)
    rows = [r for r in csv.DictReader(l for l in open(D / "hump_greenblatt2006" / "profiles_piv.csv") if not l.startswith("#"))]
    recs = []
    for st in sorted(set(r["station"] for r in rows), key=float):
        rr = [r for r in rows if r["station"] == st]; g = lambda k: np.array([float(r[k]) for r in rr])
        y, U, uv = _cut(g("y_c"), g("U"), g("uv")); recs.append((float(np.mean(g("x_c"))), None, y, U, uv))
    add("hump PIV", "smooth", 0.665, 1.11, 1 / 936000, recs)
    rows = list(csv.DictReader(open(D / "curvedstep_bentaleb2012_les" / "columns.csv")))
    recs = []
    for xt in sorted(set(float(r["x_target"]) for r in rows)):
        if xt <= 0.812 or xt >= 4.348: continue
        rr = [r for r in rows if float(r["x_target"]) == xt]; g = lambda k: np.array([float(r[k]) for r in rr])
        y, U, uv = _cut(g("y"), g("U"), g("uv")); recs.append((float(np.mean(g("x"))), None, y, U, uv))
    add("curved step", "smooth", 0.812, 4.348, 1 / 13700, recs)
    for re, xs, xr in ((10595, 0.195, 4.508), (5600, 0.156, 5.031)):
        recs = []
        for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
            A = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat") if l.strip() and not l.startswith("%")])
            m = A[:, 0] < 2.0
            if xs < x < xr:
                y, U, uv = _cut(A[m, 0], A[m, 1], A[m, 7]); recs.append((x, None, y, U, uv))
        add(f"Krank hill {re}", "smooth", xs, xr, 1 / re, recs)
    cf = np.array([[float(v) for v in l.split()] for l in open(D / "hump_uzun2017_wrles" / "WallHump-Cf-Retheta5000.dat") if l.strip() and l.strip()[0] in "-0123456789"])
    z = [cf[i, 0] for i in np.where(np.diff(np.sign(cf[:, 1])) != 0)[0] if 0.5 < cf[i, 0] < 1.4]
    xs_u, xr_u = z[0], z[-1]
    rows = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
    recs = []
    for xt in np.unique(rows[:, 0]):
        A = rows[rows[:, 0] == xt]
        if not (xs_u < xt < xr_u): continue
        y = A[:, 3] - A[:, 2]; im = int(np.argmax(A[:, 5])); m = y <= y[im]
        if m.sum() < 10: continue
        yy, U, uv = _cut(y[m], A[m, 5], A[m, 11]); recs.append((float(A[0, 1]), 0.0, yy, U, uv))
    add("hump Uzun", "smooth", xs_u, xr_u, 1 / 936000, recs)
    crs = _mod(D / "separation_bubble_coleman2018" / "read_crs.py")
    for c, (xs, xr) in {"A": (-0.849, 0.423), "B": (-1.198, 0.217), "C": (-1.439, 0.399)}.items():
        recs = []
        for xt, d in crs.columns(c).items():
            if not (xs < xt < xr): continue
            y, U, uv = _cut(d["y"], d["U"], d["uv"]); recs.append((float(np.mean(d["x"])), 0.0, y, U, uv))
        add(f"Coleman {c}", "thin", xs, xr, crs.nu(c), recs)
    def field(name, kind, X, Y, U, uv, xs, xr, nu, n=field_n, stride=None):
        xcol = X[:, 0]; recs = []
        if stride:
            idx = range(0, X.shape[0], stride)
        else:
            idx = sorted({int(np.argmin(np.abs(xcol - (xs + (k + 1) * (xr - xs) / n)))) for k in range(n)})
        for i in idx:
            y = Y[i]; m = y <= y[int(np.argmax(U[i]))]
            if m.sum() > 10:
                yy, UU, vv = _cut(y[m], U[i][m], uv[i][m]); recs.append((float(xcol[i]), float(Y[i][0]), yy, UU, vv))
        add(name, kind, xs, xr, nu, recs)
    B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz")
    C = np.load(D / "convdiv_channel_laval_dns" / "convdiv_lower.npz")
    H = np.load(D / "periodic_hill_balakumar2015_dns" / "hill_field.npz")
    F["_fields"] = dict(B=B, C=C, H=H, field=field)
    field("Gaussian bump", "thin", B["x"], B["y"], B["U"], B["uv"], 0.102, 0.423, 1 / 2e6)
    field("conv-div", "thin", C["x"], C["y"], C["U"], C["uv"], 5.763, 6.600, 1 / 12600)
    field("Balakumar hill", "smooth", H["x"], H["y"], H["U"], -H["minus_uv"], 0.233, 0.233 + 5.267, 1 / 2800)
    if include_xiao:
        phx = _mod(D / "periodic_hills_parameterized_xiao2020" / "read_phx.py")
        for nm in phx.cases():
            c = phx.case(nm); xs, xr = c["x_sep"], c["x_reat"]
            if xr - xs < 2: continue           # the 8 alpha-0.5 crest bubbles (excluded by the inventor)
            recs = []
            for col in c["columns"]:
                y, U = col["y"], col["U"]
                if len(y) < 20: continue
                im = int(np.argmax(U)); m = y <= y[im]
                if m.sum() < 10: continue
                yy, UU, vv = _cut(y[m], U[m], col["uv"][m]); recs.append((float(np.mean(col["x"])), None, yy, UU, vv))
            add("X " + nm, "smooth", xs, xr, 1 / 5600, recs)
    F.pop("_fields")
    return F
