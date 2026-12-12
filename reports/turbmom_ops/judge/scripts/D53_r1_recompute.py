# Judge's independent recompute of the D53 delta_omega/s1 joint ratio, with sensitivity forks.
import sys, csv
import numpy as np
from scipy.spatial import Delaunay
from scipy.interpolate import LinearNDInterpolator, griddata
W = sys.argv[1]
sys.path.insert(0, W + "/data/hump_greenblatt2006_2dpiv")
import read_2dpiv as RP

def col(y, U, uv, d, smooth=True, cut_above_umin=True):
    g = np.gradient(U, y)
    if smooth:
        g2 = np.convolve(g, [.25, .5, .25], "same"); g2[0] = g[0]; g2[-1] = g[-1]; g = g2
    kmin = int(np.argmin(U)); kmax = int(np.argmax(U))
    if kmax <= kmin + 3: return None
    DU = U[kmax] - U[kmin]
    ks = kmin + int(np.argmax(g[kmin:kmax + 1])) if cut_above_umin else int(np.argmax(g))
    dw = DU / g[ks]
    kp = int(np.argmax(-uv))
    return dict(DU=DU, lam=DU / (U[kmax] + U[kmin]), dw=dw, s1=-uv[kp] / DU**2, g1=d[kp] / dw,
                lml=np.sqrt(-uv[kp]) / g[kp] / dw, s2=(-uv[kp] / g[kp]) / (DU * dw), dpk=d[kp], ypk=y[kp], kp=kp, n=len(y))

def hump(smooth=True, xs=np.arange(0.70, 1.101, 0.025)):
    out = []
    for st in xs:
        n = 1 if st < 0.73 else (2 if st < 0.95 else 3)
        D = RP.load_region(n)
        xm = np.nanmean(np.where(D["mask"], D["x"], np.nan), 0)
        I = int(np.nanargmin(abs(xm - st))); m = D["mask"][:, I]
        x, y, U, uv = (D[q][:, I][m] for q in ("x", "y", "U", "uv"))
        o = np.argsort(y); x, y, U, uv = x[o], y[o], U[o], uv[o]
        d = y - np.nan_to_num(RP.wall_y(x))
        c = col(y, U, uv, d, smooth)
        if c: c["x"] = float(x.mean()); c["reg"] = n; c["ytop_over_dw"] = (y.max() - c["ypk"]) / c["dw"]; out.append(c)
    return out

def step(smooth=True, ymax=3.0):
    out = []
    for ang in (0, 6):
        rows = [r for r in csv.DictReader(l for l in open(W + f"/data/backstep_driver1985_profiles/profiles_alpha{ang}.csv") if not l.startswith("#"))]
        for s in sorted(set(float(r["x_H"]) for r in rows)):
            if not (1.0 <= s <= 6.0): continue
            a = np.array([[float(r[q]) for q in ("y_H", "U", "uv")] for r in rows if float(r["x_H"]) == s])
            a = a[np.argsort(a[:, 0])]; a = a[a[:, 0] < ymax]
            c = col(a[:, 0], a[:, 1], a[:, 2], a[:, 0], smooth)
            if c: c["x"] = s; c["ang"] = ang; out.append(c)
    return out

def joint(H, S, key="s1", scale="std"):
    G = np.array([[p["g1"], p["lam"]] for p in S]); v = np.array([p[key] for p in S])
    sc = G.std(0) if scale == "std" else (np.ones(2) if scale == "none" else np.array([1.0, 0.1]))
    f = LinearNDInterpolator(G / sc, v)
    res = []
    for h in H:
        sv = f(h["g1"] / sc[0], h["lam"] / sc[1])
        if np.isfinite(sv): res.append((h["x"], h["g1"], h["lam"], h[key], float(sv), h[key] / float(sv)))
    return res

for smooth in (True, False):
    H = hump(smooth); S = step(smooth)
    for key in ("s1", "s2", "lml"):
        for scale in ("std", "none", "lam10"):
            r = joint(H, S, key, scale)
            rr = np.array([t[-1] for t in r])
            print(f"smooth={smooth} {key:3} scale={scale:5}: n {len(rr)} median {np.median(rr):.2f} range {rr.min():.2f}-{rr.max():.2f}  min-based {rr.min():.2f}")
            if key == "s1" and scale == "std" and smooth:
                for t in r: print("    hump x %.3f g1 %.2f lam %.2f s1_h %.4f s1_step_interp %.4f ratio %.2f" % t)
H = hump(); S = step()
print("hump region/top margin:", [(round(h['x'],3), h['reg'], round(h['ytop_over_dw'],2)) for h in H])
print("step l_m/dw:", [round(p['lml'],3) for p in S]); print("hump l_m/dw:", [round(p['lml'],3) for p in H])
# nearest-neighbour alternative (no interpolation): for each hump point, the nearest step point in (ln g1, lam)
r = []
for h in H:
    dd = [np.hypot(np.log(h['g1']/p['g1'])/0.25, (h['lam']-p['lam'])/0.2) for p in S]
    j = int(np.argmin(dd));
    if dd[j] <= 1: r.append(h['s1']/S[j]['s1'])
print("nearest-neighbour within bins s1: n", len(r), "median %.2f range %.2f-%.2f" % (np.median(r), min(r), max(r)))
