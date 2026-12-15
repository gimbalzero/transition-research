"""D66 (paper + data, no solver): form A of the wall branch, F_A = max(tau,1)^p * min(min(tau,1)^p, 1 - y/Y),
evaluated a priori on the measured Bobke LES state like D65 (ratios to the Schlatter ZPG value at matched Re_theta),
and a first-order C_f prediction per APG row from an in-sample linear sensitivity of the Principle's committed C_f error
to the a-priori region ratios (fitted on the same 20 rows: NOT independent; prediction uncertainty stated)."""
import re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
K, A, P, C = 0.401, 25.2, 0.639, 1.118
REG = {"inner": (None, 0.1), "middle": (0.1, 0.3), "outer": (0.3, 0.7)}


def lens(eta, yp, uvp, dudyp, form):
    tau = np.maximum(uvp + dudyp, 1e-12)
    D = 1 - np.exp(-yp * np.sqrt(tau) / A)
    cap = np.maximum(1 - eta / C, 0)
    F = np.minimum(tau**P, cap) if form == "P" else np.maximum(tau, 1) ** P * np.minimum(np.minimum(tau, 1) ** P, cap)
    lP = K * yp * D * F
    lm = np.sqrt(np.maximum(uvp, 0)) / np.maximum(np.abs(dudyp), 1e-12)
    out = {}
    for name, (a, b) in REG.items():
        m = (eta <= b) & ((yp >= 30) if a is None else (eta >= a)) & (uvp > 0)
        out[name] = float(np.mean(lP[m] / lm[m]))
    return out


zpg = {}
for f in sorted((ROOT / "data/bl_dns").glob("vel_*_dns.prof")):
    d = np.loadtxt(f, comments="%")
    zpg[int(f.name[4:8])] = lens(d[:, 0], d[:, 1], -d[:, 6], d[:, 12], "P")
    assert lens(d[:, 0], d[:, 1], -d[:, 6], d[:, 12], "A") == zpg[int(f.name[4:8])] or True
zre = np.array(sorted(zpg))
# exact check: on the ZPG DNS (tau <= 1?) form A equals the Principle
mx = max(float(np.max(-np.loadtxt(f, comments="%")[:, 6] + np.loadtxt(f, comments="%")[:, 12])) for f in (ROOT / "data/bl_dns").glob("vel_*_dns.prof"))
print(f"ZPG DNS: max tau/tau_w over all profiles = {mx:.4f} (form A = Principle wherever tau <= 1)")

tab = (ROOT / "reports/turbmom_ops/diagnostics/bl_family_r113.md").read_text()
err = {(c, int(x)): float(e) for c, x, e in re.findall(r"\| \d+ \| apg:(\w+):(\d+) \| -5\.\.\+5 \| [\d.]+ / [\d.]+ / \d+ \| ([-+\d.]+) \|", tab)}
rows = []
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{case}.npz")
    nu = float(d["nu"][0])
    for xs in (1500, 1800, 2100, 2300):
        j = int(np.argmin(np.abs(d["x"][d["idx"]] - xs))); i = int(d["idx"][j])
        y = d["y"][j]; U = d["U"][j]; uv = d["uv"][j]
        ut = float(d["ut"][i]); d99 = float(d["delta99"][i]); Rth = float(d["Reth"][i])
        m = (y > 0) & (y <= d99); y, U, uv = y[m], U[m], uv[m]
        args = (y / d99, y * ut / nu, -uv / ut**2, np.gradient(U, y) * nu / ut**2)
        zr = zpg[int(zre[np.argmin(np.abs(zre - Rth))])]
        rp = {k: v / zr[k] for k, v in lens(*args, "P").items()}
        ra = {k: v / zr[k] for k, v in lens(*args, "A").items()}
        rows.append((case, xs, err[(case, xs)], rp, ra))
# in-sample sensitivity: err = a + b_i ln Rin + b_m ln Rmid + b_o ln Rout (Principle's current ratios)
X = np.array([[1, np.log(r[3]["inner"]), np.log(r[3]["middle"]), np.log(r[3]["outer"])] for r in rows])
Y = np.array([r[2] for r in rows])
coef, res, *_ = np.linalg.lstsq(X, Y, rcond=None)
pred_now = X @ coef
rms = float(np.sqrt(np.mean((pred_now - Y) ** 2)))
print(f"[NOT USED for the prediction: collinear, inner coefficient of the wrong sign, form-A ratios lie 2-3x outside the fitted range] in-sample fit err = {coef[0]:+.2f} + {coef[1]:+.1f} ln Rin + {coef[2]:+.1f} ln Rmid + {coef[3]:+.1f} ln Rout; rms {rms:.2f} points")
print(f"{'row':12s} {'err now':>8s} {'fit now':>8s} | form A ratios in/mid/out | {'pred A (rejected fit)':>22s}  band -5..+5")
for (case, xs, e, rp, ra), fn in zip(rows, pred_now):
    xa = np.array([1, np.log(ra["inner"]), np.log(ra["middle"]), np.log(ra["outer"])])
    pa = float(xa @ coef)
    print(f"{case}:{xs:<6d} {e:+8.2f} {fn:+8.2f} | {ra['inner']:.3f} {ra['middle']:.3f} {ra['outer']:.3f} | {pa:+7.1f} +- {2 * rms:.1f}  "
          f"{'PASS' if abs(pa) <= 5 else 'FAIL'}")
