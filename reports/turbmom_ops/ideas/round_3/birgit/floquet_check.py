"""The two cases floquet.py left open: the narrow band at R = 1 (fine angles) and the axial branch near R = -1/2.
Run: python floquet_check.py"""
import numpy as np

from floquet import rate

for R, lo, hi in ((1.0, 70.0, 80.0), (0.5, 66.0, 76.0)):
    th = np.radians(np.linspace(lo, hi, 2001))
    v = [rate(0.02, R, t) for t in th]
    i = int(np.argmax(v))
    print(f"e/g 0.02  R {R:5.2f}  sigma/e {v[i]:.4f} at {np.degrees(th[i]):.2f} deg")
for e, R in ((0.02, -0.5), (0.63, -0.5), (0.63, -0.75)):
    axial = np.sqrt(max(e * e - (1 + 2 * R) ** 2, 0)) / e
    print(f"e/g {e:4.2f}  R {R:5.2f}  wave along the axis: computed {rate(e, R, 1e-6):.4f}  exact sqrt(e^2-(g+2 Om)^2)/e {axial:.4f}")
