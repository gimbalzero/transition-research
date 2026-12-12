"""R108 common code (line cleanslate). Closure-free torque consistency: the stress route of torque_score and the
mean-vorticity route T = U.grad(Omega) - nu lap(Omega) (steady 2-D mean flow), cell by cell. Screen-grade until AUDIT.

Cells: x-edges at columns j and j+2, heights y1..y2.
  stress route  I_T,s = I_N + I_yy - I_xx                  (torque_score._integrals, unchanged)
  vorticity route I_T,v = [F_x]_{x_j}^{x_j+2} (int dy) + [F_y]_{y1}^{y2} (Simpson in x on j, j+1, j+2)
                  with F = Omega U - nu grad(Omega), Omega = V,x - U,y   (x-derivatives: torque_score three-point stencil)
  viscous share = |net viscous flux| / |net convective flux|  (> 0.10 -> cell excluded)
  C per cell    = (sum of |edge fluxes|) / |net|
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TSDIR = os.path.join(HERE, os.pardir, "torque_score")
sys.path.insert(0, TSDIR)
import torque_score as TS  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, *([os.pardir] * 5)))
DATA = os.path.join(ROOT, "data")
VISC_SHARE = 0.10


def exact_closure(ctx):
    return {"N": ctx["uu"] - ctx["vv"], "R12": ctx["uv"]}


def prepare(cols, s=1, ystep=1):
    P = TS.prepare(cols, exact_closure, s, ystep, allow_dns_stresses=True)
    n = len(P)
    for j, d in enumerate(P):
        if s <= j <= n - 1 - s:
            d["Om"] = TS._dx(P, j, "V", d["y"], s) - d["U_y"]
        else:
            d["Om"] = np.full_like(d["y"], np.nan)
        d["Om_y"] = np.gradient(d["Om"], d["y"])
    for j, d in enumerate(P):
        if 2 * s <= j <= n - 1 - 2 * s:
            d["Om_x"] = TS._dx(P, j, "Om", d["y"], s)
        else:
            d["Om_x"] = np.full_like(d["y"], np.nan)
    return P


def identity_cell(P, j, y1, y2, nu, dyi):
    v = TS._v
    yy = np.linspace(y1, y2, max(5, int(np.ceil((y2 - y1) / dyi)) + 1))
    xs = [P[j]["x"], P[j + 1]["x"], P[j + 2]["x"]]

    def xedge(i):
        c = np.trapezoid(v(P[i], "Om", yy) * v(P[i], "U", yy), yy)
        w = np.trapezoid(-nu * v(P[i], "Om_x", yy), yy)
        return c, w

    def yedge(yq):
        c = TS._simpson3([v(P[i], "Om", yq) * v(P[i], "V", yq) for i in (j, j + 1, j + 2)], xs)
        w = TS._simpson3([-nu * v(P[i], "Om_y", yq) for i in (j, j + 1, j + 2)], xs)
        return c, w

    (rc, rw), (lc, lw) = xedge(j + 2), xedge(j)
    (tc, tw), (bc, bw) = yedge(y2), yedge(y1)
    conv = rc - lc + tc - bc
    visc = rw - lw + tw - bw
    net = conv + visc
    absum = abs(rc + rw) + abs(lc + lw) + abs(tc + tw) + abs(bc + bw)
    return net, conv, visc, absum


def stress_cell(P, j, y1, y2, s, dyi):
    return TS._integrals(P, j, y1, y2, s, dyi, "d")[3]


def hill_cells(P, s, h):
    """torque_score's hill region rule with cell height h: lower layer of column j+1 from its first fluid point
    + 0.05 H to the U maximum over the lower half; split at U = 0."""
    out = []
    for j in range(2, 17):
        if j - s < 0 or j + 2 + s > 20:
            continue
        c = P[j + 1]
        y = c["y"]
        low = (y >= y[0] + 0.05) & (y <= y[0] + 0.5 * (y[-1] - y[0]))
        yUm = y[np.where(low)[0][np.argmax(c["U"][low])]]
        y1 = max(P[i]["y"][0] for i in range(max(j - 2, 0), min(j + 5, 21))) + 0.05
        while y1 + h <= yUm:
            y2 = y1 + h
            reg = "recirc" if TS._v(c, "U", 0.5 * (y1 + y2)) < 0 else "shear"
            out.append((j, y1, y2, reg))
            y1 = y2
    return out


def coleman_cells(P, s, frac, xcf, cf, d995):
    """Coleman region rule: layer 0 < y <= delta_99.5(x); cells delta/frac... height = delta(x_c)/frac, x-edges two
    stations apart; regions upstream / recirc / shear / recovery from the C_f zeros (first down, last up)."""
    sg = np.sign(cf)
    down = np.where((sg[:-1] > 0) & (sg[1:] <= 0))[0]
    up = np.where((sg[:-1] < 0) & (sg[1:] >= 0))[0]
    xsep, xre = xcf[down[0]], xcf[up[-1]]
    n = len(P)
    out = []
    for j in range(2 * s, n - 2 - 2 * s):
        c = P[j + 1]
        xc = c["x"]
        dl = float(np.interp(xc, xcf, d995))
        h = dl / frac
        y1 = 0.0
        while y1 + h <= dl + 1e-12:
            y2 = y1 + h
            if xc < xsep:
                reg = "upstream"
            elif xc > xre:
                reg = "recovery"
            else:
                reg = "recirc" if TS._v(c, "U", 0.5 * (y1 + y2)) < 0 else "shear"
            out.append((j, y1, y2, reg))
            y1 = y2
    return out, (xsep, xre)


def evaluate(P, cells, nu, s):
    dyi = float(np.median(np.diff(P[len(P) // 2]["y"])))
    rows = []
    for j, y1, y2, reg in cells:
        Is = stress_cell(P, j, y1, y2, s, dyi)
        net, conv, visc, absum = identity_cell(P, j, y1, y2, nu, dyi)
        ok = np.isfinite(Is) and np.isfinite(net) and abs(conv) > 0 and abs(visc) <= VISC_SHARE * abs(conv)
        rows.append(dict(j=j, y1=y1, y2=y2, reg=reg, Is=Is, Iv=net, conv=conv, visc=visc, absum=absum, ok=bool(ok),
                         xc=P[j + 1]["x"]))
    return rows


def region_stats(rows, reg, min_cells=5, select=None):
    r = [x for x in rows if x["reg"] == reg and (select is None or select(x))]
    if not r:
        return None
    ok = [x for x in r if x["ok"]]
    if len(ok) < min_cells:
        return dict(n=len(r), n_ok=len(ok), coverage=len(ok) / len(r), E=np.nan, C=np.nan)
    a = lambda k: np.array([x[k] for x in ok])
    Is, Iv = a("Is"), a("Iv")
    rms = lambda z: float(np.sqrt(np.mean(z ** 2)))
    return dict(n=len(r), n_ok=len(ok), coverage=len(ok) / len(r), E=rms(Is - Iv) / rms(Is),
                C=rms(a("absum")) / rms(Iv))


def bootstrap_median(values_by_group, nboot=2000, seed=108):
    """values_by_group: dict group -> list of per-case values. Resample groups with replacement; median of the pooled
    case values. Returns (median, lo, hi) of the 95% percentile interval."""
    groups = [g for g, v in values_by_group.items() if len(v)]
    allv = np.concatenate([values_by_group[g] for g in groups]) if groups else np.array([])
    if allv.size == 0:
        return np.nan, np.nan, np.nan
    rng = np.random.default_rng(seed)
    meds = []
    for _ in range(nboot):
        pick = rng.choice(len(groups), size=len(groups), replace=True)
        meds.append(np.median(np.concatenate([values_by_group[groups[i]] for i in pick])))
    return float(np.median(allv)), float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5))


def hill_clusters(names):
    crest = [n for n in names if n.startswith("alph05") and n != "alph05-10071-2024"]
    main = [n for n in names if n not in crest]
    return {"CREST": crest, "MAIN": main}


def hill_group(name):
    a, lx, _ = name.split("-")
    return f"{a}-{lx}"
