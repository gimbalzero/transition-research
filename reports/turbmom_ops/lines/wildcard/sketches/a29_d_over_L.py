"""Sketch audition 29 (frozen at 31705ea): d/L with L = k^(3/2)/eps at the stress peak, against the a24 per-station statistic.
Cases with tabulated k and eps only: Xiao 29 (dissipation column), LMK step (k-budget viscous dissipation), Coleman A-C
(eps = nu <w'w'>, declared identity). Screen-grade."""
import numpy as np
import scipy, sys
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
from scipy.stats import spearmanr
import a24_common as C
src = open("a24_h6_wallblock.py").read(); src = src[: src.index("F = C.free_shear()")]
M = {}; exec(compile(src, "a24_h6_wallblock.py", "exec"), M)
A = C.A; ref = M["reference"](0.1)
def stat(y, U, uv, nu):
    c = A.sep_set(y, U, uv, nu, 0.1); rF, rP = M["ratios"](c, ref)
    return float(np.median(rF)) if len(rF) >= 5 else (rP[0] if rP else np.nan)
def alpha_col(y, L, yq):
    g = np.linspace(y[0], y[-1], 600); h = g[1] - g[0]; Lg = np.clip(np.interp(g, y, L), 1e-12, y[-1] - y[0])
    n = len(g); Am = np.zeros((n, n)); b = np.ones(n)
    for i in range(1, n - 1):
        c = Lg[i] ** 2 / h ** 2; Am[i, i - 1] = -c; Am[i, i] = 1 + 2 * c; Am[i, i + 1] = -c
    Am[0, 0] = 1; b[0] = 0; Am[-1, -1] = 1; Am[-1, -2] = -1; b[-1] = 0
    a = np.linalg.solve(Am, b); return float(np.interp(yq, g, a))
def station(cls, case, x, y, U, uv, k, eps, nu):
    o = np.argsort(y); y, U, uv, k, eps = y[o], U[o], uv[o], k[o], eps[o]
    km = int(np.argmax(U)); yt, Ut, uvt = y[: km + 1], U[: km + 1], uv[: km + 1]
    n, dw, ypk = C.raw_points_in_window(yt, Ut, uvt)
    s = stat(yt, Ut, uvt, nu)
    kp = np.interp(ypk, y, k); ep = np.interp(ypk, y, eps); L = kp ** 1.5 / ep; eta = (nu ** 3 / ep) ** 0.25
    d = ypk - y[0]
    Lc = np.where((eps > 0) & (k > 0), np.maximum(k, 0) ** 1.5 / np.maximum(eps, 1e-30), 0.0)
    al = alpha_col(y - y[0], Lc, d)
    return dict(cls=cls, case=case, x=x, s=s, dd=d / dw, dL=d / L, Ld=L / dw, eta_L=eta / L, alpha=al)
rows = []
P = C._imp("periodic_hills_parameterized_xiao2020", "read_phx")
for nm in P.cases():
    r = P.case(nm)
    if "columns" not in r: continue
    for c in r["columns"][1:20]:
        rows.append(station("Xiao", nm, float(np.ravel(c["x"])[0]), c["y"], c["U"], c["uv"], (c["uu"] + c["vv"] + c["ww"]) / 2, np.abs(c["diss"]), 1 / P.RE))
L_ = C._imp("backstep_le_moin_kim1997", "read_lmk")
for nnn in (360, 411):
    p = L_.profile(nnn); b = np.array([[float(v) for v in l.split()] for l in open(C.R + f"backstep_le_moin_kim1997/rskk-{nnn}.dat") if l.strip() and not l.startswith("#")])
    b = b[np.argsort(b[:, 0])]; eps = np.interp(p["y_h"], b[:, 0], -b[:, 5])
    rows.append(station("step", "step DNS", p["x_h"], p["y_h"], p["U"], p["uv"], (p["urms"] ** 2 + p["vrms"] ** 2 + p["wrms"] ** 2) / 2, eps, 1 / 5100))
S = C._imp("separation_bubble_coleman2018", "read_crs")
for case, xs, lb in (("C", -1.439, 1.838), ("A", -0.849, 1.272), ("B", -1.198, 1.415)):
    Cc = S.columns(case); keys = np.array(sorted(Cc)); nu = S.nu(case)
    for x in [float(keys[np.argmin(abs(keys - (xs + k * lb / 20)))]) for k in range(1, 20)]:
        c = Cc[x]; rows.append(station("Coleman", f"Coleman {case}", x, c["y"], c["U"], c["uv"], (c["uu"] + c["vv"] + c["ww"]) / 2, nu * c["omega2"], nu))
print("Coleman eps = nu <w'w'> (declared identity, accepted by the coordinator 18:55Z): it equals the pseudo-dissipation only up to the inhomogeneous term nu d2<u_i u_j>/dx_i dx_j, negligible away from walls at high Re but NOT checked here.")
print("control: no case with a tabulated eps also tabulates vorticity variance (Xiao: U, V, uu, vv, ww, uv, dissipation; LMK: profiles and budgets, no vorticity), so the eps / nu<w'w'> ratio cannot be checked on these data.")
print("change from the one-page proposal: the decisive pair Coleman C vs curved step is replaced by Coleman vs Xiao at matched d/delta_omega 0.5-0.8 (the curved step has no eps).")
print(f"nu used: Coleman A {S.nu('A'):.3e}, B {S.nu('B'):.3e}, C {S.nu('C'):.3e}")
ok = [r for r in rows if np.isfinite(r["s"]) and np.isfinite(r["dL"])]
print(f"stations scored: {len(ok)} of {len(rows)}")
for cls in ("Coleman", "step", "Xiao"):
    v = [r for r in ok if r["cls"] == cls]
    q = lambda key: f"{np.median([r[key] for r in v]):.3f}"
    print(f"{cls:8} n {len(v):4d}  median: statistic {q('s')}  d/delta_omega {q('dd')}  d/L {q('dL')}  L/delta_omega {q('Ld')}  alpha(1-D) {q('alpha')}  eta/L {q('eta_L')}")
m = [r for r in ok if 0.5 <= r["dd"] <= 0.8]
mx = np.median([r["dL"] for r in m if r["cls"] == "Xiao"]); mc = np.median([r["dL"] for r in m if r["cls"] == "Coleman"])
lx = np.median([r["Ld"] for r in m if r["cls"] == "Xiao"]); lc = np.median([r["Ld"] for r in m if r["cls"] == "Coleman"])
print(f"matched d/delta_omega 0.5-0.8: Xiao n {sum(r['cls'] == 'Xiao' for r in m)} median d/L {mx:.3f} (L/delta_omega {lx:.3f}); Coleman n {sum(r['cls'] == 'Coleman' for r in m)} median d/L {mc:.3f} (L/delta_omega {lc:.3f}); ratio {mx / mc:.2f}")
S1 = mx >= 2 * mc
med = {cls: np.median([r["dL"] for r in ok if r["cls"] == cls]) for cls in ("Coleman", "step", "Xiao")}
S2 = med["Coleman"] < med["step"] < med["Xiao"]
print(f"S1 (Xiao >= 2x Coleman at matched d/delta_omega): {'PASS' if S1 else 'FAIL'};  S2 (Coleman < step < Xiao in d/L medians {med['Coleman']:.3f}, {med['step']:.3f}, {med['Xiao']:.3f}): {'PASS' if S2 else 'FAIL'}")
print(f"reported: pooled rho(d/L, statistic) {spearmanr([r['dL'] for r in ok], [r['s'] for r in ok]).correlation:+.2f}; within Xiao {spearmanr([r['dL'] for r in ok if r['cls'] == 'Xiao'], [r['s'] for r in ok if r['cls'] == 'Xiao']).correlation:+.2f}; "
      f"pooled rho(alpha, statistic) {spearmanr([r['alpha'] for r in ok], [r['s'] for r in ok]).correlation:+.2f}")
print("VERDICT (frozen): " + ("d/L-type field NOT dead on first contact (S1 and S2 pass); read as: L decouples from delta_omega between classes" if (S1 and S2) else "d/L-type field DEAD on first contact"))
