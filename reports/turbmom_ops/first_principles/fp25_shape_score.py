"""fp25: score the eddy-shape measurement frozen in SHAPE_FREEZE.md from the derived table written by fp24."""
import csv
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "..", "..", "data", "channel_spectra_shape")
WINDOW = {(2000, 8), (2000, 9), (2000, 10), (2000, 11), (950, 8), (950, 9), (550, 8)}
rows = list(csv.DictReader(open(os.path.join(D, "shape_measures.csv"))))
R = {(int(r["Re_tau"]), int(r["plane"]), r["quantity"]): r for r in rows}
planes = sorted({(k[0], k[1]) for k in R})

print("fp25: wall-parallel eddy-shape measures from the Hoyas-Jimenez two-dimensional spectra (no model)")
print("a = energy-weighted mean of kx^2/(kx^2+kz^2); m = y times the median wall-parallel wavenumber\n")
print("  Re  pl  y/h    y+   in  |  a_vv   a_uv   a_uu   a_ww  |  m_vv   m_uv   m_uu   m_ww")
for p in planes:
    g = lambda q, c: float(R[p + (q,)][c])
    r0 = R[p + ("vv",)]
    print(f"{p[0]:5d} {p[1]:3d} {float(r0['y_over_h']):6.4f} {float(r0['y_plus']):5.0f}  {'yes' if p in WINDOW else 'no ':3s} | "
          + " ".join(f"{g(q, 'a'):6.3f}" for q in ("vv", "uv", "uu", "ww")) + " | "
          + " ".join(f"{g(q, 'm'):6.2f}" for q in ("vv", "uv", "uu", "ww")))

print("\nSelf-check 1: spectrum sum against the committed profile value (limit 2%)")
worst1 = 0.0
for p in planes:
    e = [float(R[p + (q,)]["spectrum_sum_plus"]) / float(R[p + (q,)]["profile_value"]) - 1 for q in ("uu", "vv", "ww", "uv")]
    if p in WINDOW:
        worst1 = max(worst1, max(abs(x) for x in e))
    print(f"  Re {p[0]} plane {p[1]} {'(window)' if p in WINDOW else '(outside)'}: " + " ".join(f"{q} {100*x:+.2f}%" for q, x in zip(("uu", "vv", "ww", "uv"), e)))
print(f"  worst in window {100*worst1:.2f}%: {'PASS' if worst1 <= 0.02 else 'FAIL'}")

print("\nSelf-check 2: change when the highest quarter of wavenumbers is dropped (limit 2%)")
worst2 = 0.0
for p in planes:
    for q in ("vv", "uv"):
        r = R[p + (q,)]
        worst2 = max(worst2, abs(float(r["a_three_quarter_cut"]) / float(r["a"]) - 1), abs(float(r["m_three_quarter_cut"]) / float(r["m"]) - 1))
print(f"  worst over all planes, a and m of vv and uv: {100*worst2:.2f}%: {'PASS' if worst2 <= 0.02 else 'FAIL'}")

print("\nFrozen criterion: spread (max-min)/mean over the seven window planes; a within 10%, m within 20%")
ok = True
for q in ("vv", "uv", "uu", "ww"):
    for c, lim in (("a", 0.10), ("m", 0.20)):
        v = np.array([float(R[p + (q,)][c]) for p in sorted(WINDOW)])
        s = (v.max() - v.min()) / v.mean()
        scored = q in ("vv", "uv")
        if scored and s > lim:
            ok = False
        print(f"  {c}_{q}: mean {v.mean():.3f}, min {v.min():.3f}, max {v.max():.3f}, spread {100*s:.1f}%"
              + (f" (limit {100*lim:.0f}%): {'pass' if s <= lim else 'FAIL'}" if scored else " (reported, not scored)"))
print("\nTrend at fixed y+ = 100 (Re 550, 950, 2000) and at fixed Re 2000 (y+ 100 to 600):")
for q in ("vv", "uv"):
    print(f"  a_{q} at y+ 100: " + ", ".join(f"{float(R[(re, 8, q)]['a']):.3f}" for re in (550, 950, 2000))
          + f";  m_{q}: " + ", ".join(f"{float(R[(re, 8, q)]['m']):.2f}" for re in (550, 950, 2000)))
    print(f"  a_{q} at Re 2000: " + ", ".join(f"{float(R[(2000, j, q)]['a']):.3f}" for j in range(8, 14))
          + f";  m_{q}: " + ", ".join(f"{float(R[(2000, j, q)]['m']):.2f}" for j in range(8, 14)))
print("\nIsotropic reference for a in a plane: 0.5 for an axisymmetric (about y) spectrum.")
print(f"\nVERDICT: {'the shape function is universal within the frozen limits' if ok and worst1 <= 0.02 and worst2 <= 0.02 else 'FAIL as frozen: not universal within the frozen limits (or a self-check failed)'}")
