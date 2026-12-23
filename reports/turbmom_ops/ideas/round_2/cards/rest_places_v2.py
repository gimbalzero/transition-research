"""Idea "rest_places", second round: every number on rest_places_v2.md.  Screen grade.  All channel and pipe solves go through starter.py.
Run from the repository root:  python reports/turbmom_ops/ideas/round_2/cards/rest_places_v2.py
"""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import erfc, i0e, k0e

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import AT, ROOT, forced, solve, table  # noqa: E402
from b1d_row_guard import NearRow  # noqa: E402

A, T, REF = 27.82, 100.0, 5186
M = (AT >= 10)
# the packet's table by height: ratios to channel 5186
CH = {109: ([1.01, 1.06, 1.12, 1.18, 1.19, 1.15, 1.12], [0.71, 0.72, 0.72, 0.71, 0.71, 0.72, 0.70]),
      150: ([1.01, 1.03, 1.07, 1.10, 1.09, 1.07, 1.06], [0.80, 0.81, 0.82, 0.82, 0.82, 0.83, 0.80])}
c = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
at = lambda y, f: np.interp(np.log(AT), np.log(y[1:]), f[1:])
S0 = at(c[:, 1], c[:, 3])
T0 = 1 - AT / 5185.9 - S0
s0 = S0 / (S0 + T0)
obs = table(show=False)
fmt = lambda v: " ".join(f"{x:+.3f}" for x in v)


# ---- 1. inversion: share = 1 - (T/tau)/(T0/tau0), no law
def inv(S, Tt):
    return 1 - (Tt / (S + Tt)) / (1 - s0)


print("1. share needed x Re_tau at y+", AT.astype(int))
for R, (sr, lr) in CH.items():
    S = S0 * sr
    Tl = T0 * (np.array(sr) * np.array(lr)) ** 2          # -uv from the measured length and shear
    Tb = 1 - AT / R - S                                   # -uv from the momentum balance
    for name, tt in (("from l", Tl), ("from balance", Tb)):
        p = inv(S, tt)
        print(f"  channel {R} {name:13s}", np.round(p * R, 0), " share", np.round(p, 3))
        if name == "from l":
            print(f"    -ln(1 - share) x Re at y+ 5: {-np.log(1 - p[0]) * R:.0f}")
for k, R in (("pipe 181", 181.1), ("pipe 361", 361.2), ("pipe 550", 550.1), ("pipe 999", 999.0)):
    dl, dS = obs[k]
    S = S0 * np.exp(dS)
    Tt = T0 * np.exp(2 * (dS - dl))
    print(f"  {k:12s}            ", np.round(inv(S, Tt) * R, 0), f"  -ln(1 - share) x Re at y+ 5: {-np.log(1 - inv(S, Tt)[0]) * R:.0f}")
# pipe 181: what 4 to 8% of length is in share
dl, dS = obs["pipe 181"]
S, Tt = S0 * np.exp(dS), T0 * np.exp(2 * (dS - dl))
l = np.sqrt(Tt) / S
for f in (1.04, 1.08):
    lc = l * f
    Sc = 2 * (S + Tt) / (1 + np.sqrt(1 + 4 * lc**2 * (S + Tt)))
    d = inv(S, Tt) - inv(Sc, S + Tt - Sc)
    print(f"  l longer by {f}: share changes by", fmt(d), " as a fraction", np.round(d / inv(S, Tt), 2))


# ---- the law and its variants
def busy(y, tau, h, a=A):
    le = np.minimum(0.4 * y, 0.14 * h) * -np.expm1(-y / a)
    return 2 * tau / (1 + np.sqrt(1 + 4 * le**2 * tau))


def W_exp(y, t):
    if t == 0:
        return 0.0 * y
    return np.exp(-y / np.sqrt(t))


def W_pareto(y, t, al=2.5):
    """reach weight when rest lives are Lomax(al) with mean t (the tail index borrowed from the deductible card)"""
    ys = np.concatenate([[0], np.geomspace(0.05, 2000, 120)])
    w = [1.0] + [quad(lambda a: erfc(v / (2 * np.sqrt(a))) * (1 + a / ((al - 1) * t)) ** -al / t, 0, np.inf, limit=200)[0] for v in ys[1:]]
    return np.interp(y, ys, w)


def brk(y_unused, g, Rc):
    """life = depth^2 at which depth x velocity difference across the resting layer reaches Rc"""
    z = np.linspace(0, 60, 6001)
    du = np.concatenate([[0], np.cumsum(np.diff(z) * (lambda f: (f[1:] + f[:-1]) / 2)(1 - g * z - busy(z, 1 - g * z, 1e9, 26.0)))])
    d = np.interp(Rc, z * du, z)
    return d * d


zz = np.linspace(0, 10, 1001)
RC = 10 * np.trapezoid(1 - busy(zz, np.ones_like(zz), 1e9, 26.0), zz)


def law(kind="F1s", t=T, g=None):
    def shear(y, tau, h):
        gw = 1 / h if g is None else g
        Sb = busy(y, tau, h)
        tt = brk(None, gw, RC) if kind == "F6" else t
        W = W_pareto(y, tt) if kind == "F8" else W_exp(y, tt)
        x = gw * tt * W
        if kind != "F1s+-":
            x = np.maximum(x, 0)
        phi = -np.expm1(-x)
        if kind == "F5p":                                # carried form in a round pipe: cylindrical Laplacian
            r = np.maximum(h - y, 0) / np.sqrt(tt)
            phi = -np.expm1(-gw * tt * i0e(r) / i0e(h / np.sqrt(tt)) * np.exp(r - h / np.sqrt(tt)))
        return np.maximum(Sb + phi * (tau - Sb), 0)
    return shear


def prof(flow, R, sh):
    try:
        y, S, U, Ub = solve(flow, R, sh)
    except NearRow:                                  # the guard stops the outcome: nothing of it is used or printed
        return np.full(AT.size, np.nan), np.nan
    return np.interp(np.log(AT), np.log(y[1:]), S[1:]), Ub


def lmix(S, R):
    return np.sqrt(np.maximum(1 - AT / R - S, 1e-12)) / S


FREE = [("channel", 109), ("channel", 150), ("pipe", 181), ("pipe", 361), ("pipe", 550), ("pipe", 999)]
RAD = {181: 181.1, 361: 361.2, 550: 550.1, 999: 999.0}
ref = {}
for kind in ("F1s", "off", "F6", "F8"):
    ref[kind] = prof("channel", REF, law("F1s" if kind == "off" else kind, t=0.0 if kind == "off" else T))[0]
print(f"\nRe_c of the breaking clock (life 100 at zero slope): {RC:.1f};  life at slope 1/109, 1/150, 1/181, 1/361:",
      [round(float(brk(None, 1 / r, RC))) for r in (109, 150, 181, 361)])
print("W(y) exp | Pareto at y+", AT.astype(int), "\n ", np.round(W_exp(AT, T), 3), "\n ", np.round(W_pareto(AT, T), 3))

print("\n2. forms: mean ln(S/S_ref) 10..40 | mean -ln(l/l_ref) 5..40 | U_b+ ;  'off' = the law with no rests")
data_rise = {("channel", R): np.log(np.array(CH[R][0]))[M].mean() for R in CH}
data_len = {("channel", R): -np.log(CH[R][1]).mean() for R in CH}
for f, R in FREE[2:]:
    dl, dS = obs[f"pipe {R}"]
    data_rise[f, R], data_len[f, R] = dS[M].mean(), dl.mean()
for kind in ("data", "off", "F1s", "F6", "F8", "F5p"):
    out = []
    for f, R in FREE:
        if kind == "data":
            out.append(f"{data_rise[f, R]:+.3f}|{data_len[f, R]:+.3f}")
            continue
        if kind == "F5p" and f == "channel":
            out.append("   -   ")
            continue
        Re = RAD.get(R, R)
        sh = law("F1s", t=0.0) if kind == "off" else law(kind)
        S, Ub = prof(f, Re, sh)
        rf = ref["F1s" if kind == "F5p" else kind]
        out.append(f"{np.log(S / rf)[M].mean():+.3f}|{-np.log(lmix(S, Re) / lmix(rf, REF)).mean():+.3f}|{Ub:.2f}")
    print(f"  {kind:5s}", "  ".join(out))

print("\n3. evenness: -ln(l/l_ref) by height, data then F1s, F8")
for f, R in FREE[:5]:
    Re = RAD.get(R, R)
    d = -np.log(CH[R][1]) if f == "channel" else obs[f"pipe {R}"][0]
    print(f"  {f} {R}\n    data", fmt(d))
    for kind in ("F1s", "F8"):
        S, _ = prof(f, Re, law(kind))
        print(f"    {kind:4s}", fmt(-np.log(lmix(S, Re) / lmix(ref[kind], REF))))
    S, _ = prof(f, Re, law("F1s"))
    print("    ln S data", fmt(np.log(CH[R][0]) if f == "channel" else obs[f"pipe {R}"][1]), "\n    ln S F1s ", fmt(np.log(S / ref["F1s"])))

print("\n4. converging wall, carried form, pipe: length F5p over F1s, minus 1, by height")
for R in (181.1, 361.2):
    a, b = prof("pipe", R, law("F5p"))[0], prof("pipe", R, law("F1s"))[0]
    print(f"  pipe {R}:", fmt(lmix(a, R) / lmix(b, R) - 1))

print("\n5. thought experiments: mean ln(S / S of the same law in channel 5186) 10..40;  E3 at y+ 15, 25")
rm = lambda y, S, rf: np.log(np.interp(AT, y, S) / rf)[M].mean()
for kind in ("off", "F1s", "F6", "F8"):
    sh = lambda g: law("F1s", t=0.0, g=g) if kind == "off" else law(kind, g=g)
    y, tau, S = forced("E1", sh(0.0))
    e1 = rm(y, S, ref[kind])
    y, tau, S = forced("E2", sh(2 / 140))
    e2 = rm(y, S, ref[kind])
    y, tau, S = forced("E3", sh(1 / 1400))
    y4, S4, _, _ = solve("channel", 1400, sh(1 / 1400))
    e3 = [float(np.log(np.interp(v, y, S) / np.interp(v, y4, S4))) for v in (15, 25)]
    print(f"  {kind:4s} E1 {e1:+.3f}  E2 {e2:+.3f}  E3 {e3[0]:+.3f} {e3[1]:+.3f}")

print("\n6. stress rising outward, tau = 1 + y/181 up to y 60 (signed form F1s+-), and thin cylinder tau = R/(R+y)")
yy = np.linspace(0, 60, 6001)
for kind in ("off", "F1s", "F1s+-"):
    sh = law("F1s", t=0.0, g=-1 / 181) if kind == "off" else law(kind, g=-1 / 181)
    S = sh(yy, 1 + yy / 181, 181.0)
    base = busy(yy, np.ones_like(yy), 181.0)
    print(f"  {kind:5s} mean ln(S/S at constant stress) 10..40: {np.log(np.interp(AT, yy, S / base))[M].mean():+.3f}")
for Rc in (21.0, 43.0):
    tau = Rc / (Rc + yy)
    S = law("F1s", g=1 / Rc)(yy, tau, 1e4)
    Sr = law("F1s", g=0.0)(yy, np.ones_like(yy), 1e4)
    lr = np.sqrt(np.maximum(tau - S, 1e-12)) / S / (np.sqrt(np.maximum(1 - Sr, 1e-12)) / Sr)
    Sb = busy(yy, tau, 1e4)
    lo = np.sqrt(np.maximum(tau - Sb, 1e-12)) / Sb / (np.sqrt(np.maximum(1 - Sr, 1e-12)) / Sr)
    print(f"  cylinder R {Rc:.0f}: -ln(l/l const) at y+ 15, 20, 30:", fmt(-np.log(np.interp([15, 20, 30], yy, lr))), " without rests:", fmt(-np.log(np.interp([15, 20, 30], yy, lo))))

    # carried form on the outside of a cylinder: decaying solution K0 of the radial equation
    lam = np.sqrt(T)
    xx = T / Rc * np.exp(-yy / lam) * k0e((Rc + yy) / lam) / k0e(Rc / lam)
    S = busy(yy, tau, 1e4) + -np.expm1(-xx) * (tau - busy(yy, tau, 1e4))
    lr = np.sqrt(np.maximum(tau - S, 1e-12)) / S / (np.sqrt(np.maximum(1 - Sr, 1e-12)) / Sr)
    print(f"    carried form on the cylinder F5c:        ", fmt(-np.log(np.interp([15, 20, 30], yy, lr))))

print("\n7. life refitted on the four pipes (ln S at y+ 5..40), each reach weight")
PIPES = [(181.1, "pipe 181"), (361.2, "pipe 361"), (550.1, "pipe 550"), (999.0, "pipe 999")]
for kind in ("F1s", "F8"):
    def cost(t):
        rf = prof("channel", REF, law(kind, t=t))[0]
        return np.sqrt(np.mean([(np.log(prof("pipe", R, law(kind, t=t))[0] / rf) - obs[k][1]) ** 2 for R, k in PIPES]))
    o = minimize_scalar(cost, bounds=(30, 150), method="bounded", options=dict(xatol=0.5))
    rf = prof("channel", REF, law(kind, t=o.x))[0]
    ch = [np.log(prof("channel", R, law(kind, t=o.x))[0] / rf)[M].mean() for R in (109,)]
    print(f"  {kind}: t = {o.x:.1f}, pipe rms {o.fun:.4f}, channel 109 rise {ch[0]:+.3f} (data +0.141), evaluations {o.nfev}")
    S, _ = prof("pipe", 181.1, law(kind, t=o.x))
    print("      pipe 181 -ln l", fmt(-np.log(lmix(S, 181.1) / lmix(rf, REF))))

print("\nplate, U+ and rise unchanged from the first card (the wall slope is 0, no rests)")
