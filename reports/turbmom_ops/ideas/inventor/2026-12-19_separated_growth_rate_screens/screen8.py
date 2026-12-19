"""Follow-up (1): C5 on the Uzun hump with column pressure. Usage: python -I screen8.py <repo>. Screen-grade."""
import sys, io, contextlib, runpy
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent; D = Path(sys.argv[1]) / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
xs, xr = g["xs_u"], g["xr_u"]
A = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
cpu = np.array([[float(v) for v in l.split()] for l in open(D / "hump_uzun2017_wrles" / "WallHump-Cp-Retheta5000.dat") if l.strip() and l.strip()[0] in "-0123456789"])
xt = np.unique(A[:, 0]); xc, pw, st = [], [], []
for t in xt:
    a = A[A[:, 0] == t]; y = a[:, 3] - a[:, 2]; o = np.argsort(y); a, y = a[o], y[o]
    xc.append(a[0, 1]); pw.append(a[0, 7])
    m = y <= y[int(np.argmax(a[:, 5]))]
    if m.sum() > 10:
        i = int(np.argmax(-a[m, 11])); U = a[m, 5]; jlo = int(np.argmin(U[:i + 1])); jhi = i + int(np.argmax(U[i:]))
        st.append((a[0, 1], y[m][i], -a[m, 11][i], U[jhi] - U[jlo]))
    else: st.append(None)
xc, pw = np.array(xc), np.array(pw)
cpw = np.interp(xc, cpu[:, 0], cpu[:, 1])
k, c0 = np.polyfit(cpw, pw, 1)            # p_col = k*Cp + c0  ->  P_kin = p_col/(2k) up to a constant
r = np.corrcoef(cpw, pw)[0, 1]
P = pw / (2 * k)
print(f"uzun hump: x_s {xs:.4f} x_r {xr:.4f}; column wall p vs wall C_p: slope {k:.5f} r {r:.4f} (P = p/(2*slope))")
gP = np.gradient(P, xc); gC = np.gradient(0.5 * cpw, xc)
sig_col, sig_wall = [], []
for j, s in enumerate(st):
    if s is None: continue
    x, h, tau, dU = s
    if not (0.1 <= (x - xs) / (xr - xs) <= 0.75): continue
    sig_col.append(h * gP[j] / dU ** 2); sig_wall.append(h * gC[j] / dU ** 2)
    print(f"  x {x:.3f} xi/Lb {(x-xs)/(xr-xs):.2f} h {h:.4f} dP/dx col {gP[j]:+.4f} wall {gC[j]:+.4f} sigma_p col {sig_col[-1]:+.5f}")
print(f"median sigma_p: column pressure {np.median(sig_col):+.5f}; wall C_p (same stations) {np.median(sig_wall):+.5f}")
print("C5 verdict (frozen: dead if <= 0.002):", "DEAD" if np.median(sig_col) <= 0.002 else "ALIVE")
