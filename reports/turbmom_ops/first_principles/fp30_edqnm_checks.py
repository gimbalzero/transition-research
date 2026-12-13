"""fp30: self-checks 2-4 of EDQNM_SHEAR_FREEZE.md for the three-dimensional transfer of fp29."""
import sys
import time
import numpy as np
import fp29_edqnm_shear as f
import fp28_edqnm_iso as iso

N = int(sys.argv[1]) if len(sys.argv) > 1 else 32
kp = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
lat = f.Lattice(N)
Q = f.isotropic(lat, kp)
k, kmag, P, mask = lat.kvec(0.0)
nu = 0.0097
t0 = time.time()
T, nodes = f.transfer(lat, Q, 0.0, nu)
print(f"N {N}: transfer with {nodes} exponential-sum nodes in {time.time()-t0:.1f} s")
Tii = np.real(T[0, 0] + T[1, 1] + T[2, 2])
cons = abs(Tii.sum()) / np.abs(Tii).sum()
print(f"Self-check 2, energy conservation |sum T_ii| / sum |T_ii| = {cons:.2e} (limit 1e-8): {'PASS' if cons < 1e-8 else 'FAIL'}")
# self-check 3: shell transfer against the one-dimensional kernel on the same spectrum and damping
sh = np.rint(kmag).astype(int)
T3 = np.bincount(sh[mask], weights=Tii[mask] * 1.0, minlength=lat.kc + 2)[:lat.kc + 1]   # dE/dt per shell: sum Re T_ii
Esh = f.shell_spectrum(lat, Q, kmag, mask)[:lat.kc + 1]
kk = np.logspace(np.log10(0.05), np.log10(lat.kc + 0.5), 400)
E1 = kk**4 * np.exp(-2 * (kk / kp)**2)
E1 *= Esh[1:].sum() / np.interp(np.arange(1, lat.kc + 1), kk, E1).sum()
T1 = iso.transfer(kk, E1, f.LAM, nu=nu)
Tc = np.interp(np.arange(lat.kc + 1), kk, T1)
worst = 0.0
print("  shell  E3D       T3D        T1D        ratio")
for s in range(1, lat.kc + 1):
    r = T3[s] / Tc[s] if Tc[s] != 0 else np.nan
    sel = s >= 3 and abs(Tc[s]) > 0.05 * np.abs(Tc).max()
    if sel:
        worst = max(worst, abs(r - 1))
    print(f"  {s:4d}  {Esh[s]:.3e}  {T3[s]:+.3e}  {Tc[s]:+.3e}  {r:.3f}{'  *' if sel else ''}")
print(f"Self-check 3, shells k >= 3 with |T| > 5% of max (*): worst {100*worst:.1f}% (limit 5%): {'PASS' if worst <= 0.05 else 'FAIL'}")
# self-check 4: rapid limit slope of b12 at St = 0
S = 1.0
d = f.rhs(lat, Q, 0.0, S, 0.0, nonlinear=False)
R12dot = np.real(d[0, 1].sum()) / S
q2dot = np.real(d[0, 0] + d[1, 1] + d[2, 2]).sum() / S
slope = R12dot / 1.0 - 0.0 * q2dot
print(f"Self-check 4, d b12 / d(St) at St = 0 (rapid limit) = {slope:.5f} against -2/15 = {-2/15:.5f}: "
      f"{'PASS' if abs(slope / (-2/15) - 1) < 0.01 else 'FAIL'}")
