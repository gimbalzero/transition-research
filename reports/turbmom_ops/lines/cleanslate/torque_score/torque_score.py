"""A-priori cell-torque score for any 2-D closure on a fixed DNS mean field (line cleanslate; a TOOL, not a claim;
numbers are screen-grade until a claim-lane result uses it). See README.md in this directory.

Torque T = (R11 - R22),12 + R12,22 - R12,11 (= Lap psi_3, PerotMoin1996 eq. 7), R_ij = <u_i'u_j'>; it is the only way
the in-plane stress enters the 2-D mean vorticity equation (A37). Integrated over a cell [x_j, x_{j+2}] x [y1, y2]:
  I_N  = corner sum of N (N = R11 - R22),  I_yy = int [R12,y]_{y1}^{y2} dx (Simpson, columns j, j+1, j+2),
  I_xx = int [R12,x]_{x_j}^{x_j+2} dy (three-point non-uniform x-derivative),  I_T = I_N + I_yy - I_xx.
Region (mean velocity and geometry only): lower layer of column j+1 from its first fluid point + 0.05 H to the
maximum of U over the lower half of the column; cells 0.2 H tall; split at U = 0 into 'shear' (U >= 0) and 'recirc'.

closure(ctx) -> {"N": array, "R12": array} on ctx["y"] (NaN where the closure is undefined); ctx holds the column's
x, y, U, V, U_x, U_y, V_x, V_y (from the DNS mean field) and the DNS stresses uu, vv, uv (for oracle-type closures).
"""
import numpy as np

H_CELL = 0.2


def _x(c):
    return float(np.atleast_1d(c["x"])[0])


def _v(c, f, y):
    return np.interp(y, c["y"], c[f], left=np.nan, right=np.nan)


def _dx(P, j, f, y, s):
    x0, x1, x2 = P[j - s]["x"], P[j]["x"], P[j + s]["x"]
    h0, h1 = x1 - x0, x2 - x1
    return (-h1 / (h0 * (h0 + h1)) * _v(P[j - s], f, y) + (h1 - h0) / (h0 * h1) * _v(P[j], f, y)
            + h0 / (h1 * (h0 + h1)) * _v(P[j + s], f, y))


def _simpson3(g, xs):
    h0, h1 = xs[1] - xs[0], xs[2] - xs[1]
    return (h0 + h1) / 6 * ((2 - h1 / h0) * g[0] + (h0 + h1) ** 2 / (h0 * h1) * g[1] + (2 - h0 / h1) * g[2])


def prepare(cols, closure, s=1, ystep=1):
    """Columns (list of 21 dicts: x, y, U, V, uu, vv, uv) -> working list with data and closure fields."""
    P = []
    for c in cols:
        y = np.asarray(c["y"])[::ystep]
        d = {f: np.asarray(c[f])[::ystep] for f in ("U", "V", "uu", "vv", "uv")}
        d["y"], d["x"] = y, _x(c)
        P.append(d)
    for j, d in enumerate(P):
        d["U_y"] = np.gradient(d["U"], d["y"])
        d["V_y"] = np.gradient(d["V"], d["y"])
        if s <= j <= len(P) - 1 - s:
            d["U_x"] = _dx(P, j, "U", d["y"], s)
            d["V_x"] = _dx(P, j, "V", d["y"], s)
        else:
            d["U_x"] = d["V_x"] = np.full_like(d["y"], np.nan)
    for d in P:
        out = closure(dict(d))
        d["N_d"], d["R_d"] = d["uu"] - d["vv"], d["uv"]
        d["N_c"], d["R_c"] = np.asarray(out["N"], float), np.asarray(out["R12"], float)
        for tag in ("d", "c"):
            d[f"Ry_{tag}"] = np.gradient(d[f"R_{tag}"], d["y"])
    return P


def _integrals(P, j, y1, y2, s, dyi, tag):
    xs = [P[j]["x"], P[j + 1]["x"], P[j + 2]["x"]]
    Iyy = _simpson3([_v(P[i], f"Ry_{tag}", y2) - _v(P[i], f"Ry_{tag}", y1) for i in (j, j + 1, j + 2)], xs)
    yy = np.arange(y1, y2 + 1e-12, dyi)
    Ixx = np.trapezoid(_dx(P, j + 2, f"R_{tag}", yy, s) - _dx(P, j, f"R_{tag}", yy, s), yy)
    N = f"N_{tag}"
    IN = _v(P[j + 2], N, y2) - _v(P[j + 2], N, y1) - _v(P[j], N, y2) + _v(P[j], N, y1)
    return IN, Iyy, Ixx, IN + Iyy - Ixx


def cells(P, s=1):
    dyi = float(np.median(np.diff(P[len(P) // 2]["y"])))
    rows = []
    for j in range(2, 17):
        if j - s < 0 or j + 2 + s > 20:
            continue
        c = P[j + 1]
        y = c["y"]
        low = (y >= y[0] + 0.05) & (y <= y[0] + 0.5 * (y[-1] - y[0]))
        yUm = y[np.where(low)[0][np.argmax(c["U"][low])]]
        y1 = max(P[i]["y"][0] for i in range(max(j - 2, 0), min(j + 5, 21))) + 0.05
        while y1 + H_CELL <= yUm:
            y2 = y1 + H_CELL
            d = _integrals(P, j, y1, y2, s, dyi, "d")
            k = _integrals(P, j, y1, y2, s, dyi, "c")
            if np.all(np.isfinite(d)):
                rows.append(dict(reg="recirc" if _v(c, "U", 0.5 * (y1 + y2)) < 0 else "shear",
                                 IN=d[0], Iyy=d[1], Ixx=d[2], IT=d[3], ITc=k[3] if np.all(np.isfinite(k)) else np.nan,
                                 j=j, y1=y1, y2=y2, xa=P[j]["x"], xb=P[j + 2]["x"]))
            y1 = y2
    return rows


def case_stats(rows, reg, min_cells=5):
    r = [x for x in rows if x["reg"] == reg]
    if len(r) < min_cells:
        return None
    g = lambda k: np.array([x[k] for x in r], float)
    IN, Iyy, Ixx, IT, ITc = g("IN"), g("Iyy"), g("Ixx"), g("IT"), g("ITc")
    rms = lambda z: float(np.sqrt(np.mean(z ** 2)))
    m = np.isfinite(ITc)
    res = dict(F_N=rms(IN) / rms(Iyy), F_x=rms(Ixx) / rms(Iyy), n=len(r), nc=int(m.sum()),
               E=np.nan, ratio=np.nan, corr=np.nan)
    if m.sum() >= min_cells:
        res.update(E=rms(ITc[m] - IT[m]) / rms(IT[m]), ratio=rms(ITc[m]) / rms(IT[m]),
                   corr=float(np.corrcoef(ITc[m], IT[m])[0, 1]))
    return res


def score(cases, closure, s=1, ystep=1):
    """cases: iterable of (name, columns). Returns per-region medians over cases and the per-case list."""
    per = {"shear": [], "recirc": []}
    for name, cols in cases:
        rows = cells(prepare(cols, closure, s, ystep), s)
        for reg in per:
            st = case_stats(rows, reg)
            if st is not None:
                per[reg].append((name, st))
    med = {}
    for reg, lst in per.items():
        out = {}
        for k in ("F_N", "F_x", "E", "ratio", "corr"):
            a = np.array([st[k] for _, st in lst], float)
            out[k] = float(np.nanmedian(a)) if np.isfinite(a).any() else np.nan
        out["cases"] = len(lst)
        out["cases_scored"] = int(sum(np.isfinite(st["E"]) for _, st in lst))
        med[reg] = out
    return med, per


def _grade(E, e_pass, e_fail):
    if not np.isfinite(E):
        return None
    if abs(E - e_pass) <= 0.08 * e_pass or abs(E - e_fail) <= 0.08 * e_fail:
        return "NEAR"
    return "PASS" if E <= e_pass else ("FAIL" if E >= e_fail else "PARTIAL")


def graded(cases, closure, e_pass=0.30, e_fail=0.70):
    """Score with two resolution variants (x: s = 2; y: every other point). Each of base, x-variant and y-variant is
    graded against the screen lines (E <= 0.30 pass, >= 0.70 fail; within 8% of a line = near). The verdict is that
    grade if all three agree, else INCONCLUSIVE (resolution); a shared NEAR grade gives INCONCLUSIVE (near a line).
    (Rule set by the manufactured-field validation: an exact closure's x-variant floor is up to E ~ 0.12, so a fixed
    absolute tolerance would make every good closure inconclusive.) Screen lines are not physical constants."""
    cases = list(cases)
    base, per = score(cases, closure, 1, 1)
    xr, _ = score(cases, closure, 2, 1)
    yr, _ = score(cases, closure, 1, 2)
    verdict = {}
    for reg in base:
        b = base[reg]
        g = [_grade(d[reg]["E"], e_pass, e_fail) for d in (base, xr, yr)]
        if b["cases_scored"] < 5 or g[0] is None:
            v = "NOT EVALUATED"
        elif len(set(g)) > 1:
            v = "INCONCLUSIVE (resolution)"
        elif g[0] == "NEAR":
            v = "INCONCLUSIVE (near a line)"
        else:
            v = g[0]
        verdict[reg] = dict(base=b, xres=xr[reg], yres=yr[reg], grades=g, verdict=v)
    return verdict, per


def boussinesq_oracle(ctx, mask_frac=0.1):
    """Scalar eddy viscosity with nu_t from the DNS's own R12 and strain (isolates the N-R12 relation); NaN where
    |U,y + V,x| < mask_frac x its maximum over the column's lower half."""
    y = ctx["y"]
    sh = ctx["U_y"] + ctx["V_x"]
    low = (y >= y[0] + 0.05) & (y <= y[0] + 0.5 * (y[-1] - y[0]))
    thr = mask_frac * np.nanmax(np.abs(sh[low])) if np.isfinite(sh[low]).any() else np.inf
    nut = np.where(np.abs(sh) >= thr, -ctx["uv"] / np.where(sh == 0, np.nan, sh), np.nan)
    return {"N": -4 * nut * ctx["U_x"], "R12": ctx["uv"]}
