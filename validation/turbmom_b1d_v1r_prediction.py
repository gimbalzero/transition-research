"""Off-row basis of the prediction for the seven fully rough rows of principle-c1r (reports/turbmom_ops/b1d/v1r_freeze.md).

No row is solved: every solve goes through tools/b1d_row_guard.py and lies at least 5% from every row in roughness ratio
(pipe) or Re_tau (channel); the row's condition is reached by a line through its two neighbours.  No row centre is read.
Nikuradse's own fully rough law and Yang et al.'s eq. 2.9 stand in for the measurements.
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import b1d_rough as R  # noqa: E402

guard = RowGuard("v1r prediction", log=lambda *a: None)
K, B0 = R.V.KAPPA, R.canonical()[2]


def pipe(rk, Re=2.2e6):
    with guard.solve("rough_pipe", Re_b=Re, ks_over_R=1 / rk) as s:
        lam = R.solve(dict(flow="rough_pipe", Re_b=Re, ks=1 / rk, utau=0.07, row_flow="rough_wall"), 3200)[0]["lambda"]
        s.result(Re_b=Re, ks_over_R=1 / rk)
    return math.sqrt(8 / lam)


def dU(Re, rel):
    with guard.solve("rough_channel", Re_tau=Re, ks_over_h=rel) as s:
        v = R.roughness_function(dict(flow="rough_channel", Re_tau=Re, ks=rel, row_flow="rough_wall"), 3200)
        s.result(Re_tau=Re, ks_over_h=rel)
    return v


print("pipe: U_b+ at R/k_s 7% either side and Re 2.2e6; line in ln(R/k_s) to the middle; law 1/sqrt(lambda) = 2 log10(R/k_s) + 1.74")
for rk in (15.0, 30.6, 60.0, 126.0, 252.0):
    lo, hi = pipe(rk / 1.07), pipe(rk * 1.07)
    mid, law = 0.5 * (lo + hi), math.sqrt(8) * (2 * math.log10(rk) + 1.74)
    print(f"  R/k_s {rk:6.1f}: U_b+ {lo:.4f} {hi:.4f}, middle {mid:.4f}; defect 8.5 + ln(R/k_s)/kappa - U_b+ = "
          f"{math.log(rk) / K + 8.5 - mid:.3f}; law {law:.4f}; lambda over the law's {100 * ((law / mid) ** 2 - 1):+.2f}%")
print("Reynolds number, R/k_s 40 and 230: change of lambda from Re 1.05e6 to 2.2e6")
for rk in (40.0, 230.0):
    print(f"  {100 * ((pipe(rk, 1.05e6) / pipe(rk)) ** -2 - 1):+.2f}%")
print("channel: Delta U+ over 0.2-0.3 h, k_s/h 0.105, Re_tau 8% either side of 750 and 1000")
for Re in (750.0, 1000.0):
    mid = 0.5 * (dU(Re * 0.92, 0.105) + dU(Re * 1.08, 0.105))
    k = 0.105 * Re
    law = math.log(k) / 0.4 + 5.2 - 8.48
    low = [math.log(y) / 0.4 + 5.2 - math.log(y) / 0.384 - 4.27 for y in (0.2 * Re, 0.3 * Re)]
    print(f"  Re_tau {Re:.0f}: rule {mid:.3f} (input {math.log(k) / K + B0 - 8.5:.3f}); source's eq. 2.9 {law:.3f}; smooth DNS log fit "
          f"(kappa 0.384, B 4.27) below the law the source subtracts from: {low[0]:.2f} to {low[1]:.2f}")
guard.close()
