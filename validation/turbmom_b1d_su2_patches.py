"""B1D SU2 patches 0004 (relative-frame Coriolis source) and 0005 (transpiration wall): checks.

Engineering only: no rule of ours and no reference model on a scored row. Every turbulent case is a SMOKE on parameters
that are not rows. Binaries: SU2_PATCHED (patches 0001-0005) and SU2_BASE (0001-0003 only), both built by
tools/su2_build_source.sh (PATCH_UPTO selects the subset). Run from the repository root:
python -I validation/turbmom_b1d_su2_patches.py
"""
import math
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import su2_patch_checks as c  # noqa: E402

W = Path(tempfile.mkdtemp(prefix="su2_patches_"))
OK = True


def verdict(name, val, crit, unit=""):
    global OK
    good = abs(val) <= crit
    OK &= good
    print(f"  {name}: {val:+.3e}{unit} (criterion {crit:g}) {'pass' if good else 'FAIL'}")


def case(name, binary=None, **kw):
    d = W / name
    d.mkdir()
    y, dx, theta = kw.pop("y"), kw.pop("dx"), kw.get("theta", 0.0)
    c.write_mesh(d / "m.su2", y, dx, theta)
    c.write_cfg(d / "run.cfg", mesh="m.su2", dx=dx, **kw)
    rc = c.run(d, binary)
    if rc != 0:
        print(f"  RUN FAILED: {name} (exit {rc}); see {d}/su2.log")
        global OK
        OK = False
    return d


def history_rows(d):
    return (d / "history.csv").read_text()


# ------------------------------------------------------------------------------------------------ 0. defaults off
print("== 0. defaults bit-identical: patched build (0001-0005) against base build (0001-0003), options absent")
h, nu = 1.0, 0.02
y = c.two_wall_nodes(48, h, 1.5)
runs = {
    "laminar Poiseuille slab (PRESSURE_DROP)": dict(model="LAMINAR", nu=nu, dp=0.04 * 2.0, y=y, dx=0.5, iters=400, uinit=1.0),
    "S-A channel (PRESSURE_DROP)": dict(model="SA", nu=1e-4, dp=1.6e-3 * 2.0, y=c.two_wall_nodes(80, h, 3.0), dx=0.5, iters=300, uinit=0.6),
    "SST channel (PRESSURE_DROP)": dict(model="SST", nu=1e-4, dp=1.6e-3 * 2.0, y=c.two_wall_nodes(80, h, 3.0), dx=0.5, iters=300, uinit=0.6),
}
for k, (label, kw) in enumerate(runs.items()):
    a = case(f"id{k}_base", c.SU2_BASE, **dict(kw))
    b = case(f"id{k}_new", c.SU2, **dict(kw))
    same_r = (a / "restart.csv").read_bytes() == (b / "restart.csv").read_bytes()
    same_h = history_rows(a) == history_rows(b)
    OK &= same_r and same_h
    print(f"  {label}: restart bytes identical {same_r}, history identical {same_h}")
# the new options written but switched off must also change nothing
kw = dict(runs["S-A channel (PRESSURE_DROP)"])
b0 = case("id_off_default", c.SU2, **dict(kw))
b1 = case("id_off_explicit", c.SU2, **dict(kw), extra=["INC_CORIOLIS= NO", "INC_CORIOLIS_VECTOR= ( 0.0, 0.0, 3.0 )",
                                                       "INC_CORIOLIS_ABSOLUTE_VORTICITY= YES", "TRANSPIRATION_OMEGA_MASS_TRANSFER= NO"])
same = (b0 / "restart.csv").read_bytes() == (b1 / "restart.csv").read_bytes() and history_rows(b0) == history_rows(b1)
OK &= same
print(f"  options present but OFF (INC_CORIOLIS= NO, vector set, sub-options set): identical to default {same}")
# S-A with the rotation correction and the vector set but Coriolis off: still the unpatched model
kw2 = dict(kw, sa_rot=True)
r0 = case("id_rot_base", c.SU2_BASE, **dict(kw2))
r1 = case("id_rot_new", c.SU2, **dict(kw2), extra=["INC_CORIOLIS= NO", "INC_CORIOLIS_VECTOR= ( 0.0, 0.0, 3.0 )"])
same = (r0 / "restart.csv").read_bytes() == (r1 / "restart.csv").read_bytes()
OK &= same
print(f"  S-A with SA_OPTIONS= ROTATION, Coriolis off: base and patched identical {same}")

# ------------------------------------------------------------------------------------------------ 1. Coriolis, channel
print("\n== 1. laminar spanwise-rotating channel at fixed flow rate (Omega along z, flow along x, walls at y = 0, 2h)")
h, nu, Ub, Om = 1.0, 0.02, 1.0, 0.5
y = c.two_wall_nodes(128, h, 1.0)


def exact_U(s):
    return 1.5 * Ub * (1.0 - ((s - h) / h) ** 2)


def exact_p(s):   # p(s) - p(0) with dp/dn = -2 Om U (rho = 1); n = y here
    return -3.0 * Om * Ub * (s - ((s - h) ** 3 + h ** 3) / (3.0 * h * h))


common = dict(model="LAMINAR", nu=nu, massflow=Ub * 2 * h, y=y, dx=0.5, iters=20000, uinit=Ub, cfl=1000)
d0 = case("cor_Ro0", **dict(common))
d1 = case("cor_Ro", **dict(common, coriolis=Om))
p0, p1 = c.profile(d0 / "restart.csv"), c.profile(d1 / "restart.csv")
ue = exact_U(p1["s"])
Ubn = np.trapezoid(p1["u"], p1["s"]) / (2 * h)
verdict("U_b (SU2, rotating) against the imposed flow rate, relative", Ubn / Ub - 1.0, 1e-3)
verdict("max |U - exact parabola| / u_max, rotating", np.abs(p1["u"] - ue).max() / ue.max(), 1e-3)
verdict("max |U(Omega) - U(0)| / u_max (Coriolis must not change U; limited by the solver's residual floor)", np.abs(p1["u"] - p0["u"]).max() / ue.max(), 1e-4)
dp = p1["p"] - p1["p"][0]
pe = exact_p(p1["s"])
verdict("max |(p - p_wall) - exact| / range(exact), wall-normal pressure from -2 Omega U", np.abs(dp - pe).max() / np.ptp(pe), 1e-3)
dp0 = p0["p"] - p0["p"][0]
verdict("max |p(0) - p_wall(0)| without rotation (must be 0 to solver tolerance)", np.abs(dp0).max(), 1e-6)
ratio = (np.gradient(p1["p"], p1["s"])[8:-8] / (-2 * Om * p1["u"][8:-8]))
verdict("interior dp/dy / (-2 Omega U) - 1 (pointwise)", np.abs(ratio - 1.0).max(), 1e-3)

# ------------------------------------------------------------------------------------------------ 2. Coriolis, 2-D
print("\n== 2. 2-D case where Coriolis matters: channel inclined by 30 degrees in the (x, y) plane (both velocity components")
print("      and both momentum rows carry the Coriolis term; exact solution derived in reports/turbmom_ops/b1d/patches_STATE.md)")
th = math.radians(30.0)
G = 0.08   # force per volume along the channel
errU, errP = [], []
for ny in (32, 64, 128):
    yy = c.two_wall_nodes(ny, h, 0.0)
    dx = 2 * h / 16   # streamwise cell width fixed (the coarse-grid cell is square); period L = 4 dx
    d = case(f"inc_{ny}", model="LAMINAR", nu=nu, dp=G * 4 * dx, y=yy, dx=dx, theta=th, coriolis=Om,
             iters=20000, uinit=0.5, cfl=1000)
    p = c.profile(d / "restart.csv", th)
    Ue = G / (2 * nu) * p["s"] * (2 * h - p["s"])
    Pe = -2.0 * Om * G / (2 * nu) * (h * p["s"] ** 2 - p["s"] ** 3 / 3.0)
    dpn = p["p"] - p["p"][0]
    errU.append(np.abs(p["u"] - Ue).max() / Ue.max())
    errP.append(np.abs(dpn - Pe).max() / np.ptp(Pe))
    print(f"  ny {ny:3d}: max|U-exact|/umax {errU[-1]:.3e}, max|dp-exact|/range {errP[-1]:.3e}, max|v_n| {np.abs(p['n']).max():.2e}")
ou, op = c.order(errU), c.order(errP)
print(f"  observed order: U {ou[0]:.2f}, {ou[1]:.2f}; p {op[0]:.2f}, {op[1]:.2f}")
verdict("finest-grid U error", errU[-1], 1e-3)
verdict("finest-grid p error", errP[-1], 1e-3)
OK &= min(ou) > 1.7 and min(op) > 1.7
print(f"  order > 1.7 on both pairs, both quantities: {min(ou) > 1.7 and min(op) > 1.7}")

# ------------------------------------------------------------------------------------------------ 3. transpiration
print("\n== 3. laminar channel, uniform injection at y = 0 and equal suction at y = 2h (v = +vw everywhere)")
nu, vw, Gf = 0.05, 0.05, 0.1
a = vw / nu


def inj_exact(s):
    B = -(Gf / vw) * 2 * h / math.expm1(2 * h * a)
    return (Gf / vw) * s + B * np.expm1(a * s), B


Ub_ex = inj_exact(np.linspace(0, 2 * h, 200001))[0].mean()
B = inj_exact(0.0)[1]
tau_lo_ex = nu * ((Gf / vw) + B * a)
tau_hi_ex = nu * ((Gf / vw) + B * a * math.exp(2 * h * a))   # du/dy at y = 2h; the wall drag on the fluid is -nu u'
eU, eL, eH = [], [], []
for ny in (16, 32, 64, 128):
    yy = c.two_wall_nodes(ny, h, 0.0)
    d = case(f"inj_{ny}", model="LAMINAR", nu=nu, dp=Gf * 4 * 0.25, y=yy, dx=0.25, transp={"lo": vw, "hi": -vw},
             iters=20000, uinit=0.8, cfl=1000)
    p = c.profile(d / "restart.csv")
    Ubn = np.trapezoid(p["u"], p["s"]) / (2 * h)
    tl = nu * c.quad_wall_slope(p["s"], p["u"], "lo")
    th_ = nu * c.quad_wall_slope(p["s"], p["u"], "hi")     # n into the fluid: = -du/dy at the upper wall
    eU.append(Ubn / Ub_ex - 1.0)
    eL.append(tl / tau_lo_ex - 1.0)
    eH.append(-th_ / tau_hi_ex - 1.0)
    print(f"  ny {ny:3d}: U_b {Ubn:.8f} (exact {Ub_ex:.8f}) err {eU[-1]:+.2e}; tau_lo err {eL[-1]:+.2e}; tau_hi err {eH[-1]:+.2e};"
          f" v_mid {p['n'][len(p['n']) // 2]:.8f}")
for nm, e in (("U_b", eU), ("tau lower wall", eL), ("tau upper wall", eH)):
    o = c.order([abs(v) for v in e])
    print(f"  observed order {nm}: " + ", ".join(f"{v:.2f}" for v in o))
    verdict(f"finest-grid {nm} error (relative)", e[-1], 1e-3)
    OK &= min(o[-2:]) > 1.7
print("  order > 1.7 on the two finest pairs for all three quantities")

# ------------------------------------------------------------------------------------------------ 4. asymptotic suction
print("\n== 4. asymptotic suction profile: wall y = 0 with suction vs, velocity inlet (U_inf, -vs) at y = H")
nu, vs, Uinf = 0.01, 0.05, 1.0
Hh = 3.0   # = 15 nu / vs: the truncation error exp(-15) is 3e-7
eT, eP = [], []
for ny in (40, 80, 160):
    yy = c.geometric_nodes(ny, Hh, 3.0)
    d = case(f"asy_{ny}", model="LAMINAR", nu=nu, y=yy, dx=0.25, transp={"lo": -vs}, walls=("lo",),
             inlet_top=("hi", Uinf, -vs), iters=20000, uinit=Uinf, cfl=1000)
    p = c.profile(d / "restart.csv")
    ue = Uinf * (1.0 - np.exp(-vs * p["s"] / nu))
    tau = nu * c.quad_wall_slope(p["s"], p["u"], "lo")
    eT.append(tau / (vs * Uinf) - 1.0)
    eP.append(np.abs(p["u"] - ue).max() / Uinf)
    print(f"  ny {ny:3d}: wall shear {tau:.8f} (exact vs*U_inf = {vs * Uinf:.8f}) err {eT[-1]:+.2e}; max|u-exact|/U_inf {eP[-1]:.2e}")
o = c.order(eP)
print(f"  observed order (profile): {o[0]:.2f}, {o[1]:.2f}")
verdict("finest-grid wall-shear error (relative)", eT[-1], 1e-3)
verdict("finest-grid profile error / U_inf", eP[-1], 1e-3)
OK &= min(o) > 1.7

print()
print("ALL CHECKS PASS" if OK else "CHECK FAILED")
shutil.rmtree(W, ignore_errors=True)
sys.exit(0 if OK else 1)
