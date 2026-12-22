"""Checks and numbers behind reports/turbmom_ops/ideas/v2_rapid_pressure.md. Exact algebra on random single modes, and medians of the held rotating-pipe
simulation (data/rotating_pipe_dns, Re_tau0 1140, r/R 0.3 to 0.7; read as in the inventor's scripts). No model is evaluated, nothing is fitted.
Axes: r, theta, z (pipe axis). Omega = V/r along z; S = dU_z/dr; A = r d(V/r)/dr. n: unit wave vector; u: velocity of the mode, u.n = 0."""
import contextlib
import io
import os
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(1)
R, TH, Z = 0, 1, 2


def rate(u, n, S, A, Om):
    """Exact linear rate of a mode: production, turning of the frame, and rapid pressure."""
    G = np.zeros((3, 3))
    G[Z, R], G[TH, R] = S, A
    cor = 2 * Om * np.array([-u[TH], u[R], 0.0])
    src = -G @ u - cor
    return src + n * (2 * n @ G @ u + n @ cor), src


err = np.zeros(5)
for _ in range(2000):
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    u = rng.normal(size=3)
    u -= n * (n @ u)
    x = np.cross(n, u)
    d, _ = rate(u, n, 0, 0, 1.0)
    err[0] = max(err[0], abs(d + 2 * n[Z] * x).max())                       # Coriolis plus pressure = turning about n at 2 Omega n_z
    full = {(i, j): d[i] * u[j] + d[j] * u[i] for i, j in ((TH, Z), (R, Z), (R, TH))}
    tz = -2 * (n[Z]**2 * u[R] * u[Z] - n[Z] * n[R] * (u[Z]**2 - u[TH]**2) - n[Z] * n[TH] * u[R] * u[TH])
    rz = -2 * (n[Z] * n[TH] * (u[Z]**2 - u[R]**2) + n[Z] * n[R] * u[R] * u[TH] - n[Z]**2 * u[TH] * u[Z])
    err[1], err[2] = max(err[1], abs(full[TH, Z] - tz)), max(err[2], abs(full[R, Z] - rz))
    err[3] = max(err[3], abs(full[R, Z]) - (u @ u))                         # bound: |rotation part of rz| <= Omega |u|^2
    m = np.array([*rng.normal(size=2), 0.0])
    m /= np.linalg.norm(m)
    v = rng.normal(size=3)
    v -= m * (m @ v)
    err[4] = max(err[4], abs(rate(v, m, 0, 0, 1.0)[0]).max())               # no variation along z: rotation does nothing
print("Exact checks on 2000 random modes (largest error)")
print(f"  X1 Coriolis plus its pressure turns the mode about n at 2 Omega n_z:           {err[0]:.1e}")
print(f"  X2 what is left in the u_theta u_z equation, formula of the page:             {err[1]:.1e}")
print(f"  X3 what is left in the u_r u_z equation, formula of the page:                 {err[2]:.1e}")
print(f"  X4 |rotation part of the u_r u_z equation| <= Omega |u|^2; largest excess:     {err[3]:+.1e}")
print(f"  X5 modes with no variation along the axis: total effect of rotation:          {err[4]:.1e}")

INV = ROOT / "reports/turbmom_ops/ideas/inventor/2026-12-22_stabilised_scripts"
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec((INV / "dpipe.py").read_text().replace("/home/user/transition-research/", str(ROOT) + "/"), ns)
load = ns["load"]


def case(N):
    ns["load"] = lambda Re, _n: load(Re, N)
    c = ns["case"](1140, float(N))
    s = (c["y"] >= 0.3) & (c["y"] <= 0.7)
    t = c["k"] / c["eps"]
    med = lambda q: float(np.median(q[s]))
    return dict(S=med(abs(c["dU"]) * t), Om=med(c["Vr"] * t), A=med((c["dV"] - c["Vr"]) * t), rzk=med(abs(c["rz"]) / c["k"]), rr=med(c["rr"] / c["k"]),
                tt=med(c["tt"] / c["k"]), zz=med(c["zz"] / c["k"]), loss=med(abs(c["dU"]) * c["rr"] * t / abs(c["rz"])), rt=med(abs(c["rt"]) / abs(c["rz"])))


base = case("0")
print("\nPipe, Re_tau0 1140, medians over y/R 0.3 to 0.7. Rates times k/eps")
print("N     S     Omega  A     A/Omega | rr/k  tt/k  zz/k  rz/k | loss of rz, extra over N 0 | source of tz (2 Omega + A), per rz | share of the bound the extra loss needs | |rt/rz|")
for N in ("0", "0.25", "0.5", "1", "2", "4"):
    c = case(N)
    extra = c["loss"] - base["loss"]
    need = f"{extra * c['rzk'] / (2 * c['Om']):.2f}" if N != "0" else "-"
    print(f"{N:<5} {c['S']:4.1f}  {c['Om']:5.1f} {c['A']:5.1f}  {c['A'] / c['Om'] if N != '0' else 0:5.2f}  | {c['rr']:.2f}  {c['tt']:.2f}  {c['zz']:.2f}  {c['rzk']:.2f} | {c['loss']:5.1f} {extra:+5.1f}"
          f" | {2 * c['Om'] + c['A']:5.1f} | {need} | {c['rt']:.3f}")
print("bound (X4 summed over modes): 2 Omega k; the share is extra loss times rz over that bound")

print("\nExact local theory as already run in S-V2-1 (committed output; isotropic start, lifetime 0.38 k/eps): cancellation of the u_theta u_z source")
print("cancellation = 1 - |tz/rz| / [0.38 (2 Omega + A) k/eps]; steady balance, <u_r u_theta> = 0, so only the solved-shear rows are exact")
for N, Om, x, tz in ((0.5, 1.7, 1.676, 0.553), (1, 3.4, 2.412, 2.390)):
    print(f"  N {N:<4} A/Omega solved {x:.2f}: {1 - tz / (0.38 * Om * (2 + x)):.2f}")
