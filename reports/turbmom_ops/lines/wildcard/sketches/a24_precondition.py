"""Audition 24 preconditions (frozen at 0dc586c), run before the scoring script exists: the data rule (raw points within
+-delta_omega of the stress peak, >= 8 to be scorable) for every free-shear station, and the wall-position check
(|y[0] - wall| < 0.01 delta_omega where the reader gives the wall; |U[0]|/U_max printed for information) for every wall-bounded station. No g_sep/g_wall statistic is computed."""
import numpy as np
import a24_common as C

F = C.free_shear()
print("PART 1 data rule (>= 8 raw points within +-delta_omega of the stress peak)")
for name, f in F.items():
    sides = (+1, -1) if f["kind"] != "ml" else (+1,)
    for side in sides:
        ok = []
        for i, s in enumerate(f["stations"]):
            y, U, uv = C.orient(s["y"], s["U"], s["uv"], f["kind"], side)
            n, dw, ypk = C.raw_points_in_window(y, U, uv) if len(y) > 3 else (0, np.nan, np.nan)
            ok.append((s["label"], len(y), n, i in f["primary"]))
        tag = "" if f["kind"] == "ml" else (" +y side" if side > 0 else " -y side (fork)")
        npr = sum(1 for _, _, n, p in ok if p and n >= 8)
        print(f"  {name}{tag} [tier {f['tier']}]: {len(ok)} stations, primary {sum(p for *_, p in ok)}, primary scorable by data rule {npr}; "
              + "; ".join(f"{lb}: {m} pts in segment, {n} in window" for lb, m, n, _ in ok))
print("\nPART 2 wall-position check")
W = C.wall_cases(); tot = 0; bad = []
for case, sts in W.items():
    offs, u0s = [], []
    for st in sts:
        d, dw, ypk = C.d_wall(st)
        if st["y_wall"] is not None: offs.append(abs(st["y"][0] - st["y_wall"]) / dw)
        u0s.append(abs(st["U0"]) / abs(st["Umax"]))
    tot += len(sts)
    mo = max(offs) if offs else float("nan"); mu = max(u0s)
    flag = bool(offs) and mo >= 0.01          # the frozen check; |U0|/Umax is printed for information only
    if flag: bad.append(case)
    if not case.startswith("Xiao") or flag:
        print(f"  {case:22}: {len(sts)} stations; max |y0 - wall|/delta_omega {mo:.4f}; max |U0|/Umax {mu:.4f} (info){'  <-- FAILS the frozen wall check' if flag else ''}")
xi = [c for c in W if c.startswith("Xiao")]
print(f"  Xiao: {len(xi)} cases, {sum(len(W[c]) for c in xi)} stations (listed above only if failing)")
print(f"cases {len(W)}, stations {tot}; cases failing the wall check: {bad if bad else 'none'}")
