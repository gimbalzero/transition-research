"""Audition 32 (frozen at 12f4607): K2 on near-pure-strain cells from independent geometries (Coleman A-C, curved step,
hump). Stress-strain misalignment Delta in reliable cells with r = |Omega|/|S| < 0.2; statistic = median over geometries
of per-geometry median |Delta| (>= 5 cells per geometry, >= 3 geometries)."""
import os, sys
import numpy as np
import scipy
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(os.path.join(HERE, "../../../../../data"))
def imp(sub, mod):
    sys.path.insert(0, os.path.join(D, sub)); return __import__(mod)
def ang(N, R12, s, t):
    d = np.arctan2(R12, N / 2) - np.arctan2(-t, -s); return (d + np.pi) % (2 * np.pi) - np.pi
def dx3(xs, fs):
    (x0, x1, x2), (f0, f1, f2) = xs, fs; h0, h1 = x1 - x0, x2 - x1
    return -h1 / (h0 * (h0 + h1)) * f0 + (h1 - h0) / (h0 * h1) * f1 + h0 / (h1 * (h0 + h1)) * f2
def geometry(name, cols, xs_sep, x_reat, ywall, Uref, extra=None):
    """cols: dict x -> dict(y, U, V, uu, vv, uv[, Omega_z]); ywall(x, col) -> wall y."""
    Lb = x_reat - xs_sep; keys = np.array(sorted(cols)); h = 0.05 * Lb
    dom = [k for k in keys if xs_sep - 0.5 * Lb <= k <= x_reat + 0.5 * Lb]
    pts = []
    for j in range(1, len(keys) - 1):
        k = keys[j]
        if k not in dom: continue
        cm, c0, cp = cols[keys[j - 1]], cols[k], cols[keys[j + 1]]
        y = np.asarray(c0["y"]); o = np.argsort(y); y = y[o]
        f = {q: np.asarray(c0[q])[o] for q in ("U", "V", "uu", "vv", "uv")}
        nb = [{q: np.interp(y, np.sort(c["y"]), np.asarray(c[q])[np.argsort(c["y"])], left=np.nan, right=np.nan) for q in ("U", "V")} for c in (cm, cp)]
        xs3 = (float(keys[j - 1]), float(k), float(keys[j + 1]))
        Ux = dx3(xs3, (nb[0]["U"], f["U"], nb[1]["U"])); Vx = dx3(xs3, (nb[0]["V"], f["V"], nb[1]["V"]))
        Uy = np.gradient(f["U"], y); Vy = np.gradient(f["V"], y)
        Oz = np.asarray(c0["Omega_z"])[o] if "Omega_z" in c0 else None
        yw = ywall(k, c0); low = (y >= yw) & (y <= yw + 0.5 * (y[-1] - yw)); yUm = y[low][np.argmax(f["U"][low])]
        for excl in (True, False):
            y1 = yw + (0.05 * Lb if excl else 0.0)
            while y1 + h <= yUm:
                m = (y >= y1) & (y < y1 + h)
                if m.sum() >= 1:
                    av = lambda a: float(np.nanmean(a[m]))
                    p = dict(x=float(k), yc=y1 + h / 2, excl=excl, Ux=av(Ux), Uy=av(Uy), Vx=av(Vx), Vy=av(Vy), N=av(f["uu"] - f["vv"]), R12=av(f["uv"]),
                             U=av(f["U"]), Oz=av(Oz) if Oz is not None else np.nan)
                    pts.append(p)
                y1 += h
    P = [p for p in pts if all(np.isfinite([p["Ux"], p["Uy"], p["Vx"], p["Vy"], p["N"], p["R12"]]))]
    res = np.median([abs(p["Ux"] + p["Vy"]) for p in P if p["excl"]])
    Sfloor = max(0.4 * Uref / Lb, 5 * res)
    out = {}
    for excl in (True, False):
        R = []
        for p in P:
            if p["excl"] != excl: continue
            s, t, w = p["Ux"], 0.5 * (p["Uy"] + p["Vx"]), 0.5 * (p["Uy"] - p["Vx"])
            S = 2 * np.hypot(s, t); amag = np.hypot(p["N"] / 2, p["R12"])
            if S < Sfloor or amag < 0.001 * Uref ** 2: continue
            d2 = ang(p["N"], p["R12"], s, t)
            R.append(dict(r=2 * abs(w) / S, d=abs(np.degrees(d2 / 2)), recirc=p["U"] < 0, oz_err=abs((p["Vx"] - p["Uy"]) - p["Oz"]) / max(abs(p["Oz"]), 1e-12) if np.isfinite(p["Oz"]) else np.nan))
        out[excl] = R
    print(f"\n{name}: L_b {Lb:.3f}, domain columns {len(dom)}, cell height {h:.4f}; median continuity residual {res:.4f} -> |S| floor {Sfloor:.4f} "
          f"(scaled {Sfloor * Lb / Uref:.3f}; {'raised by the noise rule' if 5 * res > 0.4 * Uref / Lb else 'base floor'})")
    if any(np.isfinite(x["oz_err"]) for x in out[True]):
        print(f"   Coleman check: median |omega_computed - Omega_z|/|Omega_z| over reliable cells {np.nanmedian([x['oz_err'] for x in out[True]]):.3f}")
    return out
G = {}
S_ = imp("separation_bubble_coleman2018", "read_crs")
for case, xs, lb in (("A", -0.849, 1.272), ("B", -1.198, 1.415), ("C", -1.439, 1.838)):
    G[f"Coleman {case}"] = geometry(f"Coleman {case}", S_.columns(case), xs, xs + lb, lambda x, c: 0.0, 1.0)
B_ = imp("curvedstep_bentaleb2012_les", "read_cbfs")
G["curved step"] = geometry("curved step", B_.columns(), 0.812, 4.348, lambda x, c: float(np.asarray(c["y"])[0] - np.asarray(c["d"])[0]), 1.0)
U_ = imp("hump_uzun2017_wrles", "read_uzun"); xc, cf = U_.surface("Cf"); o = np.argsort(xc); xc, cf = xc[o], cf[o]
xr = np.nan
for i in np.where((xc > 0.665) & (cf > 0))[0]:
    if cf[i - 1] < 0 and np.all(cf[(xc >= xc[i]) & (xc <= xc[i] + 0.02)] > 0): xr = float(xc[i]); break
print(f"hump reattachment by rule: x/c {xr:.4f}")
HC = U_.columns(); HC2 = {k: dict(y=v["y_c"], U=v["U"], V=v["V"], uu=v["uu"], vv=v["vv"], uv=v["uv"], yw=float(v["y_wall_c"][0])) for k, v in HC.items()}
G["hump WRLES"] = geometry("hump WRLES", HC2, 0.665, xr, lambda x, c: c["yw"], 1.0)
for excl in (True, False):
    print(f"\n=== {'PRIMARY (wall exclusion 0.05 L_b)' if excl else 'reported (no wall exclusion)'} ===")
    meds = []; fams = set()
    for g, out in G.items():
        K = [x for x in out[excl] if x["r"] < 0.2]
        rel = len(out[excl])
        if K:
            dd = np.array([x["d"] for x in K]); rr = np.array([x["r"] for x in K]); rm = np.median(rr)
            bound = np.degrees(0.5 * np.arctan(1.33 * rm))
            print(f"   {g:12} reliable {rel:4d}; K2 cells {len(K):3d} (recirc {sum(x['recirc'] for x in K)}); r median {rm:.3f} (range {rr.min():.3f}-{rr.max():.3f}); "
                  f"|Delta| median {np.median(dd):.1f} deg (IQR {np.percentile(dd, 25):.1f}-{np.percentile(dd, 75):.1f}); class bound at median r {bound:.1f} deg{'  [counts]' if len(K) >= 5 else '  [< 5 cells: does not count]'}")
            if len(K) >= 5: meds.append(np.median(dd)); fams.add("Coleman" if g.startswith("Coleman") else g)
        else:
            print(f"   {g:12} reliable {rel:4d}; K2 cells 0")
    if len(meds) < 3: v = f"NOT EVALUATED ({len(meds)} counting geometries < 3)"
    else:
        mm = float(np.median(meds)); v = ((f"class KILL (median of per-geometry medians {mm:.1f} deg >= 15, {len(meds)} geometries, families {sorted(fams)})" if len(fams) >= 2
                                           else f"one family: observation only (median of per-geometry medians {mm:.1f} deg >= 15, {len(meds)} geometries, families {sorted(fams)})") if mm >= 15
                                          else f"class not killed (median of per-geometry medians {mm:.1f} deg < 15, {len(meds)} geometries, families {sorted(fams)})")
    print(f"   -> {v}")
    if excl: VERD = v
print(f"\nFROZEN-RULE REPORT (primary, wall exclusion 0.05 L_b): {VERD}  [applies to 2-D S,Omega closures with b2/b1 bounded at Omega = 0]")
