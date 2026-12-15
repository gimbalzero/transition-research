"""D55 check F1 (assumption test of A63, screen-grade): the Principle's self-similar jets solved with the measured
normal-stress source n imposed (sigma.similarity option ns_src = xi n_hat(xi)), against the frozen-shape estimate of
D55 section 5.4 evaluated on the Principle's own solved profile. Two grids (n 1001, 2001). Not a law test: n is a
data input (A62), not supplied by any rule.
"""
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402


def read_shl31():
    blocks, cur = {}, None
    for ln in (ROOT / "data" / "free_shear_agard" / "SHL31_planejet.dat").read_text().splitlines():
        if ln.startswith("# eta\ty/y_m/2\t"):
            cur = blocks.setdefault(ln.split("\t")[-1].strip(), [])
            continue
        if not ln.strip():
            cur = None
            continue
        if ln.startswith("#") or cur is None:
            continue
        p = ln.split()
        cur.append((float(p[1]), float(p[2])))
    return {k: np.array(v) for k, v in blocks.items()}


def n_sources():
    out = {}
    b = read_shl31()
    xu, xv = b["u'"][:, 0], b["v'"][:, 0]
    xm = min(xu.max(), xv.max())
    out["plane_jet", "GW76"] = (lambda x, b=b, xm=xm: np.where(
        x <= xm, np.interp(x, b["u'"][:, 0], b["u'"][:, 1]) ** 2 - np.interp(x, b["v'"][:, 0], b["v'"][:, 1]) ** 2, 0.0), xm)
    st = {}
    with open(ROOT / "data" / "plane_jet_spatial_stanley2002" / "fig12_13_dns.csv") as fh:
        rd = csv.reader(l for l in fh if not l.startswith("#"))
        next(rd)
        for qn, yy, v, lo, hi in rd:
            st.setdefault(qn, []).append((float(yy), float(v)))
    st = {k: np.array(v) for k, v in st.items()}
    xs = min(st["uu"][:, 0].max(), st["vv"][:, 0].max())
    for lab, fac in (("Stanley DNS", 1.0), ("Stanley DNS v'x0.8", 0.8)):
        out["plane_jet", lab] = (lambda x, fac=fac, xs=xs: np.where(
            x <= xs, np.interp(x, st["uu"][:, 0], st["uu"][:, 1]) ** 2
            - (fac * np.interp(x, st["vv"][:, 0], st["vv"][:, 1])) ** 2, 0.0), xs)
    rows = list(csv.DictReader(open(ROOT / "data" / "round_jet_hcg1994" / "profiles_lda.csv")))
    et = np.array([float(r["eta"]) for r in rows]); Ul = np.array([float(r["U_Uc"]) for r in rows])
    uu, vv, ww = [np.array([float(r[k]) for r in rows]) for k in ("uu_Uc2", "vv_Uc2", "ww_Uc2")]
    xr = et / float(np.interp(0.5, Ul[::-1], et[::-1]))
    integ = np.where(xr > 0, (vv - ww) / np.where(xr > 0, xr, 1.0), 0.0)
    tail = np.array([np.trapezoid(integ[i:], xr[i:]) for i in range(len(xr))])
    nr = uu - vv + tail
    out["round_jet", "HCG LDA"] = (lambda x, xr=xr, nr=nr: np.where(x <= xr.max(), np.interp(x, xr, nr), 0.0), xr.max())
    return out


def frozen_ratio(kind, r, nhat):
    """D55 5.4 formula on the Principle's own solved profile: [int_0^1 sqrt(w)/Lam / int_0^1 sqrt(w + xi n)/Lam]^2"""
    xi, f, xe = r["xi"], r["f"], r["xe"]
    h = xi[1] - xi[0]
    if kind == "plane_jet":
        F = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * h)]); w = f * F / 2
        rb = 1.0
    else:
        I = np.concatenate([[0], np.cumsum(0.5 * (f[1:] * xi[1:] + f[:-1] * xi[:-1]) * h)])
        w = I * f / np.maximum(xi, 1e-12)
        rb = np.clip(xi / xe, 0, 1)
    n = len(xi)
    Lam = SG.length(np.full(n, np.inf), np.ones(n), np.full(n, np.inf), xe + xi, np.maximum(xe - xi, 0.0), 1.0, rb)
    m = (xi > 0) & (xi <= 1.0)
    A0 = np.trapezoid(np.sqrt(w[m]) / Lam[m], xi[m])
    A1 = np.trapezoid(np.sqrt(w[m] + xi[m] * nhat(xi[m])) / Lam[m], xi[m])
    return (A0 / A1) ** 2


src = n_sources()
for kind in ("plane_jet", "round_jet"):
    for n in (1001, 2001):
        r0 = SG.similarity(kind, closure="principle", n=n, iters=1500, init=None)
        print(f"{kind} n {n}: Principle control S = {r0['S']:.4f}  converged {r0['converged']}")
        for (k, lab), (fn, xmax) in src.items():
            if k != kind:
                continue
            xi = np.linspace(0.0, 5.0, n)
            r1 = SG.similarity(kind, closure="principle", n=n, iters=1500, init=None, ns_src=xi * fn(xi))
            fr = frozen_ratio(kind, r0, fn)
            print(f"  n from {lab:20s} (data to xi {xmax:.2f}): re-solved S = {r1['S']:.4f} "
                  f"(ratio {r1['S'] / r0['S']:.3f}, converged {r1['converged']});  frozen-shape ratio {fr:.3f};  "
                  f"re-solved/frozen {r1['S'] / r0['S'] / fr:.3f}")
