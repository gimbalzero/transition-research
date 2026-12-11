"""Sketch S5 of line `nonlocal` (SCREEN-GRADE). Scale-free Hilbert closure, a-priori on channel and pipe DNS.
-u'v' = (2 kappa/pi)^2 H[U] |H[U]|, U mirrored evenly through each wall (and the pipe axis), periodic conjugate function."""
import sys, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all  # noqa: E402

KAP = 0.40
C2 = (2 * KAP / np.pi) ** 2


def hilbert_even(y, U, h, n=2 ** 18):
    """U on [0, h] (wall at 0, symmetry plane at h). Even extension about 0 and h -> period 2h. Returns H on y."""
    yy = np.linspace(0, 2 * h, n, endpoint=False)
    yr = np.where(yy <= h, yy, 2 * h - yy)                 # reflect about h
    # even about 0 is implied by periodicity 2h of the reflected sequence: values at -y = values at 2h - y = U(y)
    Uu = np.interp(yr, y, U)
    k = np.fft.fftfreq(n)
    Hh = np.real(np.fft.ifft(-1j * np.sign(k) * np.fft.fft(Uu)))
    return np.interp(y, yy[: n // 2 + 1], Hh[: n // 2 + 1])


# sanity: log profile on a large box
h = 1.0; y = np.linspace(1e-7, 1, 200001); U = np.log(y)
Hs = hilbert_even(y, U, h)
print("check: H[ln y] at y = 1e-4, 1e-3, 1e-2:", " ".join("%.4f" % np.interp(v, y, Hs) for v in (1e-4, 1e-3, 1e-2)),
      " (pi/2 = %.4f in magnitude expected near the wall of a large box)" % (np.pi / 2))

etas = [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
print("\nratio model/DNS of -u'v'+ (C = (2 kappa/pi)^2, kappa 0.40), at y/h; and at y+ 50, 100, 200")
print("%-13s" % "case", " ".join("%6.2f" % e for e in etas), " | y+50  100   200")
for p in load_all():
    if p.geometry not in ("channel", "pipe") or p.Re_tau < 500:
        continue
    hh = p.Re_tau
    yp = np.r_[0.0, p.yp] if p.yp[0] > 0 else p.yp
    U = np.r_[0.0, p.U] if p.yp[0] > 0 else p.U
    H = hilbert_even(yp, U, hh)
    dU = np.gradient(U, yp)
    uv = (1 - yp / hh) - dU
    sgn = np.sign(np.interp(100, yp, H))
    mod = C2 * (sgn * H) * np.abs(H)
    r = lambda yy: np.interp(yy, yp, mod) / np.interp(yy, yp, uv)
    print("%-13s" % p.name, " ".join("%6.2f" % r(e * hh) for e in etas), " | " + " ".join("%5.2f" % r(v) for v in (50, 100, 200)))
