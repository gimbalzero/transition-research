"""Audition 28 (frozen at 404a8d2): common-density control. Every passing DNS/LES case is re-gridded to the same in-window
point density (N_c = smallest per-case median of raw points within +-delta_omega; and N_c/2) and re-read by the a27 path."""
import numpy as np
import scipy, sys
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
import a24_common as C
import a27_common as R
W = C.wall_cases(); F = C.free_shear()
CASES = ["Coleman A", "Coleman B", "Coleman C", "step DNS", "hill 5600", "hill 10595", "hump WRLES", "curved step"]
ST = {c: [(s["y"], s["U"], s["uv"], s["nu"]) for s in W[c]] for c in CASES}
fl = F["RM94 SHL05 case2"]
ST["RM94 SHL05 case2"] = [C.orient(fl["stations"][i]["y"], fl["stations"][i]["U"], fl["stations"][i]["uv"], "ml", +1) + (fl["stations"][i]["nu"],) for i in fl["primary"]]
print("native in-window points per station (raw points within +-delta_omega of the stress peak):")
med = {}
for c, sts in ST.items():
    n = [C.raw_points_in_window(np.asarray(y), np.asarray(U), np.asarray(uv))[0] for y, U, uv, nu in sts]
    med[c] = float(np.median(n)); print(f"   {c:18} stations {len(n):3d}  min {min(n):4d}  median {med[c]:6.1f}  max {max(n):4d}")
Nc = int(min(med[c] for c in CASES)); print(f"N_c = {Nc} (sparsest case: {min(CASES, key=lambda c: med[c])}); N_c/2 = {Nc // 2}")
def regrid(st, N):
    y, U, uv, nu = np.asarray(st[0]), np.asarray(st[1]), np.asarray(st[2]), st[3]
    n, dw, ypk = C.raw_points_in_window(y, U, uv); h = 2 * dw / N
    g = np.arange(y.min(), y.max() + 1e-12, h)
    return (g, np.interp(g, y, U), np.interp(g, y, uv), nu)
verdicts = {}
for N in (Nc, Nc // 2):
    print(f"\n===== common density N = {N} points across +-delta_omega =====")
    res = {}
    for c, sts in ST.items():
        r = R.read([regrid(s, N) for s in sts]); p, f = R.rrel(r); res[c] = (r[0.1][0], p)
        print(f"   {c:18} " + " ".join(f"{r[w][0]:6.2f}" for w in R.WINDOWS) + f"   max/min {f:6.2f}  R-rel {'PASS' if p else 'fail'}  stations {r[0.1][2]}")
    fails = []
    for c in ("Coleman A", "Coleman B", "Coleman C"):
        if not (res[c][1] and res[c][0] <= 0.9): fails.append(c)
    if not (res["step DNS"][1] and res["step DNS"][0] <= 1.2): fails.append("step DNS")
    for c in ("hill 5600", "hill 10595", "hump WRLES", "curved step"):
        if not (res[c][1] and res[c][0] >= 1.3): fails.append(c)
    verdicts[N] = fails
    print(f"   rule at N = {N}: " + ("CONTRAST SURVIVES" if not fails else f"SAMPLING ARTEFACT (failing: {fails})"))
print(f"\nFROZEN-RULE REPORT (at N_c = {Nc}): " + ("contrast SURVIVES" if not verdicts[Nc] else f"ordering is a SAMPLING ARTEFACT; failing {verdicts[Nc]}")
      + f"; stress test N_c/2 = {Nc // 2}: " + ("survives" if not verdicts[Nc // 2] else f"fails {verdicts[Nc // 2]}"))
