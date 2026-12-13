"""fpB2: blocked eddies of every size superposed, as frozen in LOOPB2_FREEZE.md (d5202ae).

Owner sandbox, line B, 2026-12-13. Screen-grade. Exits non-zero unless both scored parts pass.
"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import CubicSpline
from fpB1_wall_modes import trajectories, renewal, trap, S_COUP, DATA, NAMES

BASE, FINE = (28, 56, 1600, 24), (42, 84, 2400, 36)


def home(cstar, res):
    traj = trajectories(cstar, *res[:3])
    Rhat = np.array([1 / 3, 1 / 3, 1 / 3, 0.0])
    for _ in range(400):
        lam, new, _ = renewal("coupling", S_COUP, Rhat, *traj)
        done = np.max(np.abs(new - Rhat)) < 1e-6
        Rhat = 0.5 * Rhat + 0.5 * new
        if done:
            break
    return lam, Rhat


def rho_at(args):
    c, cstar, res, lam, Rhat = args
    beta, wt, r, basis = trajectories(c, *res[:3])
    q = 3 * S_COUP * (basis @ Rhat.astype(np.float32)).astype(np.float64)
    Lam = np.zeros_like(q)
    Lam[1:] = np.cumsum(0.5 * (q[1:] + q[:-1]), 0) * (beta[1] - beta[0])
    surv = np.exp(-Lam) * wt[None, :]
    w = np.exp(-lam * beta)
    return np.array([trap(np.sum(surv * r[:, :, j], 1) * w, beta) for j in range(4)])


def rho_table(cstar, res, ex):
    lam, Rhat = home(cstar, res)
    cs = np.concatenate([np.geomspace(1e-3, cstar, res[3]), cstar * np.geomspace(1, 2, 5)[1:]])
    rho = np.array(list(ex.map(rho_at, [(c, cstar, res, lam, Rhat) for c in cs])))
    return cs, rho, lam, Rhat


def profiles(cs, rho, cstar, yd, top=1.0):
    sp = CubicSpline(np.log(cs), rho)
    hi = np.log(top * cstar)
    Z = sp.integrate(np.log(cs[0]), hi)[3]
    return np.array([sp.integrate(np.log(cstar * y), hi) for y in yd]) / Z, sp(np.log(cs[0])) / Z


def slope(yd, f):
    return float(np.polyfit(np.log(yd), f, 1)[0])


if __name__ == "__main__":
    f = np.array([[float(t) for t in ln.split()] for ln in open(os.path.join(
        DATA, "wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_vel_fluc_prof.dat")) if ln.strip() and not ln.lstrip().startswith("%")])
    sel = (f[:, 1] > 3 * np.sqrt(5200.0)) & (f[:, 1] < 0.15 * 5200.0)
    yd = f[sel, 1] / 5200.0
    meas = np.c_[f[sel, 2], f[sel, 3], f[sel, 4], -f[sel, 5]]
    CSTAR = 1.648
    with ProcessPoolExecutor(4) as ex:
        tabs = {key: rho_table(cst, res, ex) for key, cst, res in
                (("base", CSTAR, BASE), ("fine", CSTAR, FINE), ("c1.18", 1.18, BASE), ("c3.0", 3.0, BASE))}
    ok = True
    cs, rho, lam, Rhat = tabs["base"]
    i0 = int(np.argmin(np.abs(cs - CSTAR)))
    at_home = rho[i0] / rho[i0, :3].sum()
    s1 = np.max(np.abs(at_home - Rhat)) < 1e-3
    s2 = rho[0, 1] < 1e-4 * rho[0, 0] and abs(rho[0, 3]) < 1e-4 * rho[0, 0]
    print(f"self-check: rho(c*) ratios {', '.join(f'{v:.4f}' for v in at_home)} against the home fixed point "
          f"{', '.join(f'{v:.4f}' for v in Rhat)} (lambda/2 = {lam/2:.4f}): {'PASS' if s1 else 'FAIL'}")
    print(f"self-check: at c = 1e-3, rho_vv/rho_uu = {rho[0,1]/rho[0,0]:.1e}, rho_uv/rho_uu = {rho[0,3]/rho[0,0]:.1e}: {'PASS' if s2 else 'FAIL'}")
    ok &= bool(s1 and s2)
    print("rho(c), normalised by rho_uu at home (diagnostic):   c    uu     vv     ww    -uv")
    for c, r in zip(cs, rho):
        print(f"   {c:8.4f}  " + "  ".join(f"{v:6.3f}" for v in r / rho[i0, 0]))

    def numbers(key, cst, top=1.0):
        cs_, rho_ = tabs[key][0], tabs[key][1]
        prof, asym = profiles(cs_, rho_, cst, yd, top)
        return dict(su=slope(yd, prof[:, 0]), sw=slope(yd, prof[:, 2]), prof=prof, asym=asym)

    m = dict(su=slope(yd, meas[:, 0]), sw=slope(yd, meas[:, 2]))
    b, fi = numbers("base", CSTAR), numbers("fine", CSTAR)
    conv = max(abs(fi["su"] / b["su"] - 1), abs(fi["sw"] / b["sw"] - 1))
    ok &= conv < 0.02
    print(f"self-check: refinement changes the two slopes by at most {conv:.1e}: {'PASS' if conv < 0.02 else 'FAIL'}")
    print(f"measured, channel 5200, {len(yd)} points, y/delta {yd[0]:.3f} to {yd[-1]:.3f}: d(uu+)/dln y = {m['su']:.3f}, d(ww+)/dln y = {m['sw']:.3f}, ratio {m['sw']/m['su']:.3f}")
    print(f"model (c* = {CSTAR}):                                   d(uu+)/dln y = {b['su']:.3f}, d(ww+)/dln y = {b['sw']:.3f}, ratio {b['sw']/b['su']:.3f}")
    ratio_err = (b["sw"] / b["su"]) / (m["sw"] / m["su"]) - 1
    pa = bool(ok and abs(ratio_err) <= 0.30 and b["su"] < 0 and b["sw"] < 0)
    eu, ew = b["su"] / m["su"] - 1, b["sw"] / m["sw"] - 1
    pb = bool(ok and abs(eu) <= 0.40 and abs(ew) <= 0.40)
    print(f"B2-a slope ratio: error {ratio_err:+.0%} (limit 30%), both model slopes negative: {b['su'] < 0 and b['sw'] < 0}")
    print(f"B2-b slopes: uu {eu:+.0%}, ww {ew:+.0%} (limit 40%)")
    print("reported, not scored:")
    print(f"   asymptotic slopes (y/delta -> 0): uu {-b['asym'][0]:.3f}, ww {-b['asym'][2]:.3f}, ratio {b['asym'][2]/b['asym'][0]:.3f}; wall-free LOOP4 ww/uu = 0.60")
    t2 = numbers("base", CSTAR, top=2.0)
    print(f"   envelope extended to 2 c*: slopes uu {t2['su']:.3f}, ww {t2['sw']:.3f}, ratio {t2['sw']/t2['su']:.3f}")
    for key, cst in (("c1.18", 1.18), ("c3.0", 3.0)):
        v = numbers(key, cst)
        print(f"   c* = {cst}: slopes uu {v['su']:.3f}, ww {v['sw']:.3f}, ratio {v['sw']/v['su']:.3f}; asymptotic uu {-v['asym'][0]:.3f}, ww {-v['asym'][2]:.3f}")
    pm, mm = np.median(b["prof"], 0), np.median(meas, 0)
    print("   window medians in wall units, model: " + ", ".join(f"{n[:-3]}+ {v:.3f}" for n, v in zip(NAMES, pm)))
    print("   window medians in wall units, measured: " + ", ".join(f"{n[:-3]}+ {v:.3f}" for n, v in zip(NAMES, mm)))
    q = b["prof"][:, :3].sum(1)
    rm = np.median(b["prof"] / q[:, None], 0)
    print("   ratios over q2 at the window medians, model: " + ", ".join(f"{n} {v:.3f}" for n, v in zip(NAMES, rm)) + "  (measured, seen: 0.604, 0.151, 0.245, 0.111)")
    print(f"   -uv/vv in the window: model {np.median(b['prof'][:,3]/b['prof'][:,1]):.3f}, measured {np.median(meas[:,3]/meas[:,1]):.3f}")
    print("VERDICT B2-a (slope ratio): " + ("PASS" if pa else "FAIL"))
    print("VERDICT B2-b (slopes): " + ("PASS" if pb else "FAIL"))
    sys.exit(0 if (pa and pb) else 1)
