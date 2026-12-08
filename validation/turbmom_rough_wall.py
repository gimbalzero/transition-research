"""Result 39: rough walls. Does the principle's outer part (tau^p, stress-region ownership, (r/R)^q)
carry over unchanged once the near-wall part is given a roughness description?

Rule (fixed before any solve, `principle.length(..., roughness=...)`):
    l+ = kappa (y+ + d0 k_s+) (1 - exp(-(y+ + d0 k_s+) sqrt(tau)/A)) tau^p (r/R)^q
i.e. the eddies see the wall displaced by d0 k_s below the nominal wall (Rotta's shifted origin),
in both the wall distance and the damping; tau and r/R stay functions of the true y.
One constant, d0 = d0/k_s, fixed on ONE designated case: Nikuradse r/k = 60 at its highest
Reynolds number (log Re = 5.962, fully rough). Everything else is held out:
  A. Nikuradse friction factor, six r/k (507 ... 15), Re 4e3 ... 1e6 (324 rows),
     hydraulically smooth, transitional and fully rough.
  B. Outer similarity in the same rows: (U_max - u_b)/v* from the printed u_b/U_max.
  C. DNS profiles over an irregular surface (Yang et al. 2022, G24, k+ = 25 ... 100, channel).
References (not tuned): Colebrook (1939); the Cebeci-Chang (1978) published shift
dy+ = 0.9 (sqrt(ks+) - ks+ exp(-ks+/6)) inserted in the same principle.

    python validation/turbmom_rough_wall.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import rans1d, principle

ROOT = Path(__file__).resolve().parents[1]
C = dict(principle.CONST, q=0.352)                # frozen (scorecard: q from pipe 1132)
out = []
say = lambda s="": (print(s), out.append(s))

# ---------------------------------------------------------------- data
N = np.loadtxt(ROOT / "data/rough_wall/nikuradse_friction.dat")
rk_all, logRe, lam = N[:, 0], N[:, 1], 10 ** N[:, 2] / 100
ksp_data = 10 ** N[:, 3]
uU = N[:, 4]
Re = 10 ** logRe
Re_tau_data = Re * np.sqrt(lam / 8) / 2
RKS = sorted(set(rk_all), reverse=True)


def cebeci_chang(ksp):
    dy = max(0.9 * (np.sqrt(ksp) - ksp * np.exp(-ksp / 6.0)), 0.0)
    return dict(ks_plus=ksp, d0=dy / ksp)


def pipe_curve(rk, rough, Re_tau_grid):
    """lambda(Re_b) and (Uc-Ub)+ along a Re_tau sweep for one r/k. rough(ksp) -> roughness dict or None."""
    Reb, lamm, defect = [], [], []
    for rt in Re_tau_grid:
        ksp = rt / rk                              # k_s/R = 1/(r/k)
        f = principle.closure(C, rough(ksp))
        s = rans1d.solve(f, "pipe", rt, yp=rans1d.grid(rt, n=500))
        Reb.append(2 * s["Ub"] * rt); lamm.append(8 / s["Ub"] ** 2); defect.append(s["Uc"] - s["Ub"])
    return np.array(Reb), np.array(lamm), np.array(defect)


def model_at(rk, rough, Re_q, n=36):
    grid = np.geomspace(60, 40000, n)
    Reb, lamm, dfc = pipe_curve(rk, rough, grid)
    lr = np.log(Re_q)
    return (np.exp(np.interp(lr, np.log(Reb), np.log(lamm))), np.interp(lr, np.log(Reb), dfc))


def colebrook(Re_, rk):
    x = 0.02
    for _ in range(100):
        x = (-2 * np.log10(1 / (2 * rk) / 3.7 + 2.51 / (Re_ * np.sqrt(x)))) ** -2
    return x


def prandtl_smooth(Re_):
    x = 0.02
    for _ in range(100):
        x = (2.0 * np.log10(Re_ * np.sqrt(x)) - 0.8) ** -2
    return x


# ---------------------------------------------------------------- fix d0 on the designated case
m60 = rk_all == 60.0
i0 = np.where(m60)[0][np.argmax(logRe[m60])]
say(f"Designated case: Nikuradse r/k = 60, log Re = {logRe[i0]:.3f}, lambda = {lam[i0]:.5f}, k_s+ = {ksp_data[i0]:.0f}")


def lam_single(d0, dD):
    rough = lambda rt: dict(ks_plus=rt / 60, d0=d0, dD=d0 if dD is None else dD)
    sol = lambda rt: rans1d.solve(principle.closure(C, rough(rt)), "pipe", rt, yp=rans1d.grid(rt, n=500))
    rt = np.exp(brentq(lambda lr: 2 * sol(np.exp(lr))["Ub"] * np.exp(lr) - Re[i0], np.log(1e3), np.log(5e4)))
    return 8 / sol(rt)["Ub"] ** 2


# Rule 1 (declared first): one displaced origin for wall distance and damping (dD = d0).
D0 = brentq(lambda d: lam_single(d, None) / lam[i0] - 1, 0.005, 0.2, xtol=1e-6)
say(f"Rule 1, d0 in length and damping:  d0/k_s = {D0:.4f} (= k_s/{1 / D0:.1f}; z0 = k_s/30 would be 0.0333)")
# Rule 2 (declared after rule 1 failed on the held-out rows, before rule 2 was solved anywhere but the
# designated case): the damping sees the full sand height (dD = 1: no viscous damping above the grain
# tops), the length the displaced origin d0 k_s; d0 refitted on the same single case.
D2 = brentq(lambda d: lam_single(d, 1.0) / lam[i0] - 1, 0.005, 0.2, xtol=1e-6)
say(f"Rule 2, damping shifted by k_s:    d0/k_s = {D2:.4f} (= k_s/{1 / D2:.1f})")
say("")

R1 = "rule 1: origin d0 = %.4f k_s (length+damping)" % D0
R2 = "rule 2: d0 = %.4f k_s, damping shifted by k_s" % D2
RULES = {"smooth principle (no roughness)": lambda ksp: None,
         R1: lambda ksp: dict(ks_plus=ksp, d0=D0),
         R2: lambda ksp: dict(ks_plus=ksp, d0=D2, dD=1.0),
         "Cebeci-Chang published dy+(ks+)": cebeci_chang}

# ---------------------------------------------------------------- A, B: Nikuradse
pred = {name: (np.zeros_like(lam), np.zeros_like(lam)) for name in RULES}
for name, rule in RULES.items():
    for rk in RKS:
        m = rk_all == rk
        L, D = model_at(rk, rule, Re[m])
        pred[name][0][m], pred[name][1][m] = L, D
colb = np.array([colebrook(r, k) for r, k in zip(Re, rk_all)])
prs = np.array([prandtl_smooth(r) for r in Re])

held = np.ones_like(lam, bool); held[i0] = False
regimes = [("smooth   ks+ < 5", ksp_data < 5), ("transit. 5-70", (ksp_data >= 5) & (ksp_data < 70)),
           ("fully r. ks+ >= 70", ksp_data >= 70)]


def stats(err, m):
    e = 100 * err[m & held]
    return f"{np.mean(e):+6.1f}% [{np.min(e):+6.1f},{np.max(e):+6.1f}] rms {np.sqrt(np.mean(e**2)):5.1f}" if e.size else "-"


say("A. Nikuradse friction factor, held out (323 rows): lambda_model/lambda_data - 1, mean [min,max] rms")
cols = list(RULES) + ["Colebrook (reference)"]
allpred = {**{k: v[0] for k, v in pred.items()}, "Colebrook (reference)": colb}
for name in cols:
    say(f"  {name}")
    for lab, m in regimes:
        say(f"     {lab:20s} n={np.sum(m & held):3d}  {stats(allpred[name] / lam - 1, m)}")
say("")
say("   by r/k: mean [min,max] rms of the lambda error, rule 1 / rule 2 / Colebrook")
for rk in RKS:
    m = rk_all == rk
    say(f"     r/k = {rk:5.1f}  k_s+ {ksp_data[m].min():6.1f}-{ksp_data[m].max():6.0f}  n={np.sum(m & held):3d}")
    for nm, L in ((R1, pred[R1][0]), (R2, pred[R2][0]), ("Colebrook", colb)):
        say(f"        {nm[:7]:9s} {stats(L / lam - 1, m)}   fully rough only: {stats(L / lam - 1, m & (ksp_data >= 70))}")
say("")


# roughness function Delta U+ = U_b+ of a smooth pipe (Prandtl's law) - U_b+ rough, at the same Re_tau
def delta_U(Re_, lams):
    out_ = []
    for R_, l in zip(Re_, lams):
        rt = R_ * np.sqrt(l / 8) / 2
        Rs = brentq(lambda R: R * np.sqrt(prandtl_smooth(R) / 8) / 2 - rt, 300, 1e9)
        out_.append(np.sqrt(8 / prandtl_smooth(Rs)) - np.sqrt(8 / l))
    return np.array(out_)


dUd = delta_U(Re, lam)
dUr = {nm: delta_U(Re, pred[nm][0]) for nm in (R1, R2, "Cebeci-Chang published dy+(ks+)")}
dUcb = delta_U(Re, colb)
say("   Roughness function Delta U+ = U_b+(smooth, Prandtl law) - U_b+ at the same Re_tau, mean per k_s+ bin")
say("   (k_s+ binned on the data value; the model's own Re_tau is used for its smooth reference)")
say(f"     {'k_s+ bin':>10s} {'n':>4s} {'data':>6s} {'rule1':>6s} {'rule2':>6s} {'Ceb-Ch':>6s} {'Colebr':>6s}")
for a, b in [(1, 3), (3, 5), (5, 8), (8, 12), (12, 20), (20, 35), (35, 70), (70, 150), (150, 400), (400, 3000)]:
    m = (ksp_data >= a) & (ksp_data < b) & held
    if m.any():
        say(f"     {a:4d}-{b:<5d} {m.sum():4d} {np.mean(dUd[m]):6.2f} {np.mean(dUr[R1][m]):6.2f} {np.mean(dUr[R2][m]):6.2f}"
            f" {np.mean(dUr['Cebeci-Chang published dy+(ks+)'][m]):6.2f} {np.mean(dUcb[m]):6.2f}")
say("")

# B. outer similarity
ok = np.isfinite(uU) & held
defect_data = (1 / uU - 1) * np.sqrt(8 / lam)
S0 = list(RULES)[0]
say("B. Outer similarity: (U_max - u_b)/v*, data from Nikuradse's printed u_b/U_max. For reference, smooth-pipe DNS")
say("   (Pirozzoli, Re_tau 496-12055) gives 4.4-4.8 and the smooth principle 5.9-6.05 (its known centreline excess).")
say("   The test is whether the value moves with k_s+ (outer similarity), in the data and in the rules.")
say(f"     {'':20s} {'n':>4s} {'data':>6s} {'smooth':>7s} {'rule1':>6s} {'rule2':>6s}")
for lab, m in regimes + [(f"r/k = {rk:5.1f}", rk_all == rk) for rk in RKS]:
    mm = m & ok
    say(f"     {lab:20s} {mm.sum():4d} {np.mean(defect_data[mm]):6.2f} {np.mean(pred[S0][1][mm]):7.2f} "
        f"{np.mean(pred[R1][1][mm]):6.2f} {np.mean(pred[R2][1][mm]):6.2f}")
say("")

# ---------------------------------------------------------------- C. DNS, G24 channel
G = np.loadtxt(ROOT / "data/rough_wall/yang2022_G24_profiles.dat")
say("C. DNS, irregular Gaussian roughness G24 (Yang et al. 2022), channel. k_s = 1.05 k as given by the authors")
say("   (their fit to the fully rough asymptote); channel half-height h+ = (H - d)+ = last DNS point; d/k = 0.92.")
say("   DNS Delta U+ is relative to 2.5 ln y+ + 5.2; the model's is relative to the smooth principle at the same h+")
say("   (log layer), which removes the principle's own smooth-wall intercept; [rule 2 relative to 2.5 ln y+ + 5.2].")
say(f"   {'Re_tau':>6s} {'ks+':>6s} | {'dU+ DNS':>7s} {'rule1':>6s} {'rule2':>6s} {'Ceb-Ch':>6s} | U+ rms above crest: rule1 rule2 | Uc+ DNS rule2")
CCN = "Cebeci-Chang published dy+(ks+)"
for rt in sorted(set(G[:, 0])):
    g = G[G[:, 0] == rt]
    ksp, dU_dns = g[0, 2], g[0, 3]
    yd, U = g[:, 4], g[:, 5]
    hp = yd.max()
    yp = rans1d.grid(hp, n=500)
    sols = {nm: rans1d.solve(principle.closure(C, RULES[nm](ksp)), "channel", hp, yp=yp) for nm in (S0, R1, R2, CCN)}
    band = (yp > max(30, 0.5 * ksp)) & (yp < 0.3 * hp) if hp > 300 else (yp > 0.5 * ksp) & (yp < 0.5 * hp)
    ll = np.log(yp[band]) / 0.4 + 5.2
    dU = {nm: np.mean(sols[S0]["U"][band] - s["U"][band]) for nm, s in sols.items()}
    dUll = np.mean(ll - sols[R2]["U"][band])
    above = yd > 0.08 * ksp / 1.05                 # above the roughness crest (k - d = 0.08 k)
    rms = {nm: np.sqrt(np.mean((np.interp(yd[above], yp, sols[nm]["U"]) - U[above]) ** 2)) for nm in (R1, R2)}
    say(f"   {rt:6.0f} {ksp:6.1f} | {dU_dns:7.2f} {dU[R1]:6.2f} {dU[R2]:6.2f} {dU[CCN]:6.2f} |"
        f" [{dUll:5.2f}]           {rms[R1]:5.2f} {rms[R2]:5.2f} | {U[-1]:6.2f} {sols[R2]['U'][-1]:6.2f}")
    s2, s0 = sols[R2], sols[S0]
    say("          defect (Uc-U)+ at y/h = 0.1, 0.2, 0.5:  DNS " + " ".join(f"{U[-1] - np.interp(e * hp, yd, U):5.2f}" for e in (0.1, 0.2, 0.5))
        + " | rule 2 " + " ".join(f"{s2['U'][-1] - np.interp(e * hp, yp, s2['U']):5.2f}" for e in (0.1, 0.2, 0.5))
        + " | smooth principle " + " ".join(f"{s0['U'][-1] - np.interp(e * hp, yp, s0['U']):5.2f}" for e in (0.1, 0.2, 0.5)))
say("")
say("Smooth-pipe baseline at the same Re (smooth principle vs Prandtl's smooth law), r/k = 507 rows with ks+ < 5:")
m = (rk_all == 507) & (ksp_data < 5)
L0 = model_at(507, lambda k: None, Re[m])[0]
say(f"   model/Prandtl - 1: {100 * np.mean(L0 / prs[m] - 1):+.1f}% [{100 * np.min(L0 / prs[m] - 1):+.1f},{100 * np.max(L0 / prs[m] - 1):+.1f}]")
say(f"   Nikuradse data/Prandtl - 1 on the same rows: {100 * np.mean(lam[m] / prs[m] - 1):+.1f}% "
    f"[{100 * np.min(lam[m] / prs[m] - 1):+.1f},{100 * np.max(lam[m] / prs[m] - 1):+.1f}]")

(Path(__file__).with_suffix(".log")).write_text("\n".join(out) + "\n")
