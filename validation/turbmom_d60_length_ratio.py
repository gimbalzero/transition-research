"""D60: what sets the jet/wake mixing-length ratio. Data readings from committed logs only (no model is solved).
(1) exact similarity: l_m/y_1/2 = sqrt(S w)/|f'| at the stress peak (plane jet sech^2: w = F f/2; plane wake
    Gaussian: w = xi f), for the measured S bands.
(2) exact pointwise identity l_m = a1^{3/2} L_k/(P/eps), L_k = k^{3/2}/eps, applied to the stress-peak values of
    validation/turbmom_d30_{jets,wake}_energy_integral.log (Lam = C_D L_k, so L_k = Lam/C_D)."""
import re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CD = 0.8371
al = np.arcsinh(1.0)
xi = np.linspace(1e-4, 3, 300001)
fj = 1 / np.cosh(al * xi) ** 2; Fj = np.tanh(al * xi) / al; wj = fj * Fj / 2; fpj = -2 * al * np.tanh(al * xi) * fj
fw = np.exp(-np.log(2) * xi**2); ww = xi * fw; fpw = -2 * np.log(2) * xi * fw
ij, iw = int(np.argmax(wj)), int(np.argmax(ww))
print(f"stress peak: plane jet xi {xi[ij]:.3f} (w {wj[ij]:.4f}, f' {fpj[ij]:.4f}); wake xi {xi[iw]:.3f} (w {ww[iw]:.4f}, f' {fpw[iw]:.4f})")
for name, i, w, fp, Ss in (("plane jet", ij, wj, fpj, (0.100, 0.105, 0.110)), ("plane wake", iw, ww, fpw, (0.060, 0.0715, 0.085, 0.105))):
    print(f"exact l_m/y_1/2 at the stress peak, {name}: " + ", ".join(f"S {s}: {np.sqrt(s * w[i]) / abs(fp[i]):.3f}" for s in Ss))
lj = (ROOT / "validation/turbmom_d30_jets_energy_integral.log").read_text()
lw = (ROOT / "validation/turbmom_d30_wake_energy_integral.log").read_text()
rows = []
m = re.search(r"plane jet G&W \(0.18\)\s+([\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([\d.]+)\s+([\d.]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+([\d.]+)\s+[\d.]+\s+([\d.]+)", lj)
rows.append(("spatial plane jet (GW76)", float(m.group(6)), float(m.group(7)), float(m.group(8))))
m = re.search(r"round jet HCG LDA \(0.25\)\s+([\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([\d.]+)\s+([\d.]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+([\d.]+)\s+[\d.]+\s+([\d.]+)", lj)
rows.append(("round jet (HCG LDA)", float(m.group(6)), float(m.group(7)), float(m.group(8))))
Ty = 0.699 * 2      # wake T/y_1/2 (Gaussian T/b 0.699, b = 2 y_1/2)
for lab, key in (("wake DNS unforced", "wake DNS unforced"), ("wake exp. Weygandt-Mehta", "wake exp. Weygandt-Mehta")):
    m = re.search(re.escape(key) + r"\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", lw)
    rows.append((lab, float(m.group(4)), float(m.group(7)) * Ty, float(m.group(9))))
print(f"{'flow':28s} {'a1':>6s} {'Lam/y½':>8s} {'P/e_pk':>7s} {'l_m/y½ = a1^1.5 (Lam/CD)/(P/e)':>32s}")
for lab, a1, Lam, pe in rows:
    print(f"{lab:28s} {a1:6.3f} {Lam:8.3f} {pe:7.3f} {a1**1.5 * (Lam / CD) / pe:32.3f}")
j = rows[0]
for w_ in rows[2:]:
    fa = (j[1] / w_[1]) ** 1.5; fL = j[2] / w_[2]; fP = w_[3] / j[3]
    print(f"jet/{w_[0]}: a1^1.5 factor {fa:.3f} x L_k factor {fL:.3f} x 1/(P/eps) factor {fP:.3f} = {fa * fL * fP:.3f}")
