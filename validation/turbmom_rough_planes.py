"""Input uncertainty from the zero plane, for ideas/rough_zero_planes.md.  Set-up numbers of the two sources only; no friction or
velocity result is read and no row is solved.  Effect of an origin e above the source's plane: dU+ = -e/(kappa y)."""
import math

K, BS = 0.401, 8.5
print("pipes: e = share of k_s; dU_b+ = -(e/R)/kappa * 2 [ln(R/k_s) - 1] (area mean of 1/y from y = k_s);")
print("d lambda/lambda = -2 dU_b/U_b with U_b+ = ln(R/k_s)/kappa + Bs - 1.5/kappa (rough log law across the pipe)")
for rk in (15.0, 30.6, 60.0, 126.0, 252.0):
    ub = math.log(rk) / K + BS - 1.5 / K
    out = []
    for e in (0.1, 0.25, 0.5):
        du = -e / rk / K * 2 * (math.log(rk) - 1)
        out.append(f"e {e:.2f}: dU_b+ {du:+.3f} lambda {-200 * du / ub:+.2f}%")
    print(f"  R/k_s {rk:6.1f}: " + "   ".join(out))
print("  diameter taken before instead of after coating, mean plane at 0.5 to 0.76 k: lambda (as D^5) "
      + ", ".join(f"R/k {rk:.0f}: {500 * 0.5 / rk:.1f} to {500 * 0.76 / rk:.1f}%" for rk in (15.0, 60.0, 252.0)))
H, KMD, D, KSH = 1.0, 0.061, 0.092, 0.105
inv = math.log(1.5) / 0.1                                 # mean of 1/y over 0.2 to 0.3
print(f"channel G24: log origin above the mean height by {D - KMD:.3f} H = {(D - KMD) / KSH:.2f} k_s")
print(f"  d uncertain by 5%: {0.05 * D:.4f} H = {0.05 * D / KSH:.3f} k_s, Delta U+ {0.05 * D * inv / K:.3f}")
print(f"  heights taken from the mean height instead of d: Delta U+ {(D - KMD) * inv / K:.2f}")
r = (H - D) / (H - KMD)
print(f"  stress at d over stress at the mean height {r:.3f}; u_tau {100 * (math.sqrt(r) - 1):+.1f}%;"
      f" on a rough U+ of {math.log(0.25 / KSH) / K + BS:.1f} (law, y = 0.25 H): {(1 - math.sqrt(r)) * (math.log(0.25 / KSH) / K + BS):.2f}")
print("diameter against grain size (TM 1292 table headings, text layer), mm: d and loss relative to the finest grain, as a share of 2 dk")
for name, rows in (("nominal 25", ((0.1, 24.74), (0.2, 24.34), (0.4, 24.34), (0.8, 24.12))), ("nominal 50", ((0.1, 49.4), (0.8, 48.7), (1.6, 46.2)))):
    k0, d0 = rows[0]
    print(f"  {name}: " + "  ".join(f"k {k} d {d}" + ("" if k == k0 else f" ({(d0 - d) / (2 * (k - k0)):.2f})") for k, d in rows))
