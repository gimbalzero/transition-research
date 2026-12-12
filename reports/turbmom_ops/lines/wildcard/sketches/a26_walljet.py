"""Audition 26: the frozen ninth test (STATE.md 8510473; GO 18:14Z): plane wall jet (ERCOFTAC C055, Eriksson, Karlsson &
Persson 1998 LDV). Outer free-shear layer (jet-oriented half-profile from U max) and inner wall layer (wall to U max), read
by the unchanged a24 code path. Rows without uv (near-wall single-component LDV rows) are not used: U and uv must sit at
the same y (the a24 data rule)."""
import importlib.util
import numpy as np
import a24_common as C
src = open("a24_h6_wallblock.py").read(); src = src[: src.index("F = C.free_shear()")]
M = {}; exec(compile(src, "a24_h6_wallblock.py", "exec"), M)
A = C.A; NU = 1.041e-6
def station(n):
    rows = [l.split() for l in open(C.R + f"wall_jet_ercoftac/table{n}.dat") if l.strip() and not l.startswith("#")]
    xb = [l for l in open(C.R + f"wall_jet_ercoftac/table{n}.dat") if "x/b" in l][0].split("=")[1].strip()
    a = np.array([[float(v) for v in r] for r in rows if len(r) == 6])
    if a.size == 0: return None                     # x/b = 0 (table1) has no uv column: excluded (fix after a load crash, before any statistic)
    return xb, a[:, 0] * 1e-3, a[:, 1], a[:, 5]
ST = [s for s in (station(n) for n in range(1, 10)) if s is not None]
PRIMARY = {"40", "70", "100", "150", "200"}
res = {}
for wf in (0.1, 0.05, 0.2):
    ref = M["reference"](wf)
    print(f"\n========== window {wf}{' (primary)' if wf == 0.1 else ''} ==========")
    for layer in ("outer", "inner"):
        for sel in ("primary", "x/b 20", "near nozzle 0-10"):
            cs = []; info = []
            for xb, y, U, uv in ST:
                if (sel == "primary" and xb not in PRIMARY) or (sel == "x/b 20" and xb != "20") or (sel == "near nozzle 0-10" and xb not in ("0", "5", "10")): continue
                if layer == "outer":
                    yy, UU, vv = C.orient(y, U, uv, "jet", +1)
                else:
                    km = int(np.argmax(U)); yy, UU, vv = y[: km + 1], U[: km + 1], uv[: km + 1]
                if len(yy) < 4: info.append(f"x/b {xb}: {len(yy)} pts (skip)"); continue
                n, dw, ypk = C.raw_points_in_window(yy, UU, vv)
                if n < 8: info.append(f"x/b {xb}: {n} pts in window (data rule fails)"); continue
                info.append(f"x/b {xb}: {n} pts"); cs.append(A.sep_set(yy, UU, vv, NU, wf))
            st, npt, how = M["flow_stat"](cs, ref) if cs else (np.nan, 0, "-")
            if sel == "primary": res[(layer, wf)] = st
            print(f"  {layer:5} {sel:17}: statistic {st:5.2f} ({how}, {npt} pts, {len(cs)} stations)   [{'; '.join(info)}]")
o, i = res[("outer", 0.1)], res[("inner", 0.1)]
vo = "INCONCLUSIVE (unscorable)" if not np.isfinite(o) else ("SUPPORTED (>= 1.4)" if o >= 1.4 else ("REFUTED (<= 1.1; R5 favoured)" if o <= 1.1 else "undecided (1.1-1.4)"))
vi = "INCONCLUSIVE (unscorable)" if not np.isfinite(i) else ("SUPPORTED (<= 1.2)" if i <= 1.2 else ("REFUTED (>= 1.4)" if i >= 1.4 else "undecided (1.2-1.4)"))
print(f"\nFROZEN-RULE REPORT (window 0.1, primary x/b 40-200): outer {o:.2f} -> free-shear default {vo}; inner {i:.2f} -> wall-layer prediction {vi}")
print("forks: " + ", ".join(f"{l} w{w}: {res[(l, w)]:.2f}" for l in ("outer", "inner") for w in (0.05, 0.2)))
