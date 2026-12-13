"""Sketch S8 (screen-grade; declared in STATE.md): KH eigenfunction width vs mixing length, separated and free layers."""
import sys
from pathlib import Path
import numpy as np
import scipy.linalg as sla
from scipy.interpolate import UnivariateSpline

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.meanop import cheb, clenshaw_curtis  # noqa: E402


def kh_mode(Usp, U1sp, y0, y1, alpha, Re, N):
    D, x = cheb(N)
    y = y0 + (y1 - y0) * (x + 1) / 2
    D = D * 2 / (y1 - y0)
    M = N + 1
    I = np.eye(M); Z = np.zeros((M, M))
    U, U1 = Usp(y), U1sp(y)
    L = (D @ D - alpha**2 * I) / Re
    dU = np.diag(1j * alpha * U) - L
    A = np.block([[dU, np.diag(U1), 1j * alpha * I], [Z, dU, D], [1j * alpha * I, D, Z]]).astype(complex)
    B = np.zeros((3 * M, 3 * M), complex)
    B[:M, :M] = 1j * I; B[M:2 * M, M:2 * M] = 1j * I
    for k in range(2):
        for i in (0, N):
            A[k * M + i] = 0; A[k * M + i, k * M + i] = 1; B[k * M + i] = 0
    w, V = sla.eig(A, B)
    ok = np.isfinite(w) & (np.abs(w) < 20) & (w.imag < 2)
    w, V = w[ok], V[:, ok]
    k = int(np.argmax(w.imag))
    E = np.abs(V[:M, k]) ** 2 + np.abs(V[M:2 * M, k]) ** 2
    return w[k], y, E


def width(y, E):
    o = np.argsort(y); y, E = y[o], E[o]
    i = int(np.argmax(E)); half = 0.5 * E[i]
    lo = i
    while lo > 0 and E[lo - 1] >= half: lo -= 1
    hi = i
    while hi < len(y) - 1 and E[hi + 1] >= half: hi += 1
    ylo = y[0] if lo == 0 else np.interp(half, [E[lo - 1], E[lo]], [y[lo - 1], y[lo]])
    yhi = y[-1] if hi == len(y) - 1 else np.interp(half, [E[hi + 1], E[hi]], [y[hi + 1], y[hi]])
    return yhi - ylo, y[i]


def analyse(y, U, uv, y0, y1, Re, N, smooth):
    Usp = UnivariateSpline(y, U, s=smooth, k=4)
    U1sp = Usp.derivative()
    alphas = np.geomspace(0.1, 6.0, 40) / (y1 - y0) * 4
    best = max((kh_mode(Usp, U1sp, y0, y1, a, Re, N) + (a,) for a in alphas), key=lambda r: r[0].imag)
    om, yy, E, a = best
    w, yE = width(yy, E)
    j = int(np.argmax(-uv))
    lm = np.sqrt(-uv[j]) / abs(float(U1sp(y[j])))
    yd = np.linspace(y.min(), y.max(), 2000)
    dw = (U.max() - U.min()) / np.abs(U1sp(yd)).max()
    return dict(alpha=a, om=om, w=w, yE=yE, lm=lm, ypk=y[j], dw=dw)


rows = [l.split(",") for l in (ROOT / "data/backstep_driver1985_profiles/profiles_alpha0.csv").read_text().splitlines()
        if l and not l.startswith("#") and not l.startswith("station")]
A = np.array([[float(v) for v in r] for r in rows])
out = {}
for N, Re, smooth in ((80, 2e4, 1e-4), (120, 2e4, 1e-4), (120, 5e4, 1e-4), (120, 2e4, 3e-4)):
    print(f"-- N {N}, Re {Re:.0e}, spline smoothing {smooth}")
    res = []
    for st in (5, 6, 7, 8, 9, 10, 11, 12, 13):
        m = A[:, 0] == st
        xH, y, U, uv = A[m, 1][0], A[m, 4], A[m, 5], A[m, 9]
        keep = y <= 4.0
        r = analyse(y[keep], U[keep], uv[keep], 0.0, 4.0, Re, N, smooth)
        res.append((xH, r))
        print(f"  x/H {xH:4.1f}: alpha_max {r['alpha']:.2f} omega {r['om'].real:.3f}{r['om'].imag:+.4f}i  w_KH {r['w']:.3f} "
              f"(peak at y {r['yE']:.2f})  delta_omega {r['dw']:.3f}  l_m {r['lm']:.4f} (at y {r['ypk']:.2f})  "
              f"l_m/w_KH {r['lm']/r['w']:.4f}  l_m/delta_w {r['lm']/r['dw']:.4f}")
    q1 = np.array([r['lm'] / r['w'] for _, r in res]); q2 = np.array([r['lm'] / r['dw'] for _, r in res])
    print(f"  l_m/w_KH: mean {q1.mean():.4f}, range {q1.min()/q1.mean():.3f}-{q1.max()/q1.mean():.3f} of mean, max/min {q1.max()/q1.min():.3f}")
    print(f"  l_m/delta_omega: mean {q2.mean():.4f}, max/min {q2.max()/q2.min():.3f}")
    out[(N, Re, smooth)] = q1.mean()

# free layer: Mehta r = 0.5 similarity profile, U* = (U-U2)/dU, -u'v'/dU^2; zeta units
L = [l.split() for l in (ROOT / "data/mixing_layer_mehta1991/SHL02_C01.dat").read_text().splitlines()]
F = np.array([[float(v) for v in l[:6]] for l in L if len(l) >= 6 and l[0].replace(".", "").replace("-", "").isdigit()])
z, Us, uvs = F[:, 0], F[:, 1], F[:, 5]
o = np.argsort(z); z, Us, uvs = z[o], Us[o], uvs[o]
for N, Re, smooth in ((80, 2e4, 1e-4), (120, 2e4, 1e-4), (120, 5e4, 1e-4)):
    r = analyse(z, Us + 1.0, uvs, z.min() - 2.0, z.max() + 2.0, Re, N, smooth)   # r = 0.5: U2 = dU, U1 = 2 dU
    print(f"free layer (Mehta r = 0.5), N {N}, Re {Re:.0e}: w_KH {r['w']:.3f}  delta_omega {r['dw']:.3f}  l_m {r['lm']:.4f}  "
          f"l_m/w_KH {r['lm']/r['w']:.4f}  l_m/delta_w {r['lm']/r['dw']:.4f}  (step mean l_m/w_KH at same settings: "
          f"{out.get((N, Re, smooth), float('nan')):.4f})")
