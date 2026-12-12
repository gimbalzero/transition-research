"""Numerics-audit input (screen-grade): which term of the k-omega similarity stop test fails.
Stop test (sigma.py, similarity): |S/S_old - 1| < tol(1e-7) and |xe_new - xe| < 1e-6 and dN < 1e-5.
verbose=True prints (it, S, xe, dN) every 50 iterations; from consecutive prints over the last 500 iterations we report
max |dS/S| per iteration (change over 50 / 50), max |dxe| between prints (a lower bound on the per-iteration term's
amplitude only if xe oscillates slowly; the range is reported too) and the range of dN.
Usage: python s10_stoptest_audit.py KIND ITERS"""
import sys, io, pathlib, contextlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[5]; sys.path.insert(0, str(ROOT / "src"))
from turbmom.sigma import similarity
kind, iters = sys.argv[1], int(sys.argv[2])
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    r = similarity(kind, closure="komega", n=1001, iters=iters, verbose=True)
rows = np.array([[float(v) for v in l.split()] for l in buf.getvalue().splitlines() if l.strip() and l.split()[0].isdigit()])
last = rows[rows[:, 0] >= rows[-1, 0] - 500]
dS = np.abs(np.diff(last[:, 1]) / last[:-1, 1]) / 50
dxe = np.abs(np.diff(last[:, 2]))
print("%-10s n 1001 iters %d: converged %s, S %.7f | last 500 its: max|dS/S| per it %.1e (tol 1e-7) %s | "
      "xe range %.2e, max step between prints %.1e (tol 1e-6) %s | dN %.1e-%.1e (tol 1e-5) %s"
      % (kind, r["iters"], r["converged"], r["S"], dS.max(), "pass" if dS.max() < 1e-7 else "FAIL",
         np.ptp(last[:, 2]), dxe.max(), "pass" if np.ptp(last[:, 2]) < 1e-6 else "FAIL",
         last[:, 3].min(), last[:, 3].max(), "pass" if last[:, 3].max() < 1e-5 else "FAIL"), flush=True)
