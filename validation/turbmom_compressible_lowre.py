"""Result 42: the supersonic low-Reynolds-number error (cold-wall channels and pipes at Re_tau* ~ 145:
drag +8% to +16%, against -3..+2% at Re_tau* >= 335).

PRE-REGISTERED RULE (fixed before the designated case or any held-out case was solved with it):
  intrinsic-compressibility thickening of the stress-gradient buffer layer,
      A_eff = A / (1 + B_M M_tau p*)   for p* < 0   (A unchanged otherwise),
  p*     = d tau / d y*, local, in semi-local units (y* = y+ sqrt(rho^)/mu^); in channel and pipe
           p* = -(1/Re_tau) / (dy*/dy+), which includes the property stretching of the semi-local length;
  M_tau  = u_tau / c_w, the model's own friction Mach number (M_b / u_b+), never the DNS value.
  M_tau = 0 in incompressible flow, so every incompressible result is unchanged by construction.
  ONE new constant, B_M, fixed by zero C_f error on ONE designated case: the M_b = 1.5 channel CH15A
  (Re_tau* 143), step A (DNS density and viscosity). kappa, A, p, q, omega frozen.
  Held out with B_M frozen: CH3, P15A, P3 (Re_tau* ~ 145) and CH15B, CH15C, P15B, P15C (Re_tau* 335-680),
  each in step A and step B (temperature predicted); the supersonic square ducts D15A, D15B, D3; the
  incompressible scorecard (unchanged by construction, checked below).
  Zero-constant comparison, fixed in advance: Hasan, Larsson, Pirozzoli & Pecnik (2023, PRF 8 L112601)
  shift the van Driest constant by intrinsic compressibility, A+ -> A+ + 19.3 M_tau with their A+ = 17;
  transferred here as the same relative thickening, A_eff = A (1 + 19.3 M_tau / 17), Re-independent.
  HOW THE FORM WAS CHOSEN (stated, not hidden): from sections 2 and 3 below. Section 3's drag-matching
  damping constants use all eight supersonic channels and pipes, so the FORM is not blind on those eight;
  only its coefficient is fitted, and only on CH15A. The three ducts were not solved with any variant
  before the rule was fixed: they are the blind test.

    python validation/turbmom_compressible_lowre.py -> .log
"""
import re
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import _numeric_rows, load_all
from turbmom import compressible as CM, principle, rans1d
from turbmom.compressible_duct import solve as duct_solve

K, A0, P0, Q = 0.401, 25.2, 0.639, 0.3524
OMEGA = 0.683
out = []
def say(s=""):
    out.append(s); print(s, flush=True)

D = ROOT / "data" / "compressible_dns"
CASES = [("CH15A", "supchan_CH15A", "channel", 1.5), ("CH15B", "supchan_CH15B", "channel", 1.5),
         ("CH15C", "supchan_CH15C", "channel", 1.5), ("CH3", "supchan_CH3", "channel", 3.0),
         ("P15A", "suppipe_P15A", "pipe", 1.5), ("P15B", "suppipe_P15B", "pipe", 1.5),
         ("P15C", "suppipe_P15C", "pipe", 1.5), ("P3", "suppipe_P3", "pipe", 3.0)]
README_HDR = {"suppipe_P3": (511.0, 10300.0)}          # P3.dat has no text header (values from the README table)


def load_c(fname, geo):
    """As validation/turbmom_compressible.py: channel column 11 is sqrt(rho/rho_w), pipe column 11 is rho/rho_w."""
    a = _numeric_rows(D / f"{fname}.dat")
    eta, U, T, mu = a[:, 0], a[:, 3], a[:, 11], a[:, 12]
    rho = a[:, 10] ** 2 if geo == "channel" else a[:, 10]
    e = np.r_[0.0, eta, 1.0] if eta[0] > 0 else np.r_[eta, 1.0]
    pad = lambda v, w0: (np.r_[w0, v, v[-1]] if eta[0] > 0 else np.r_[v, v[-1]])
    return a, e, pad(U, 0.0), pad(rho, 1.0), pad(mu, 1.0)


def header(fname):
    txt = (D / f"{fname}.dat").read_text()
    m1 = re.search(r"Retau\s*=\s*([\d.Ee+-]+)", txt); m2 = re.search(r"Rebulk\s*=\s*([\d.Ee+-]+)", txt)
    m3 = re.search(r"Friction Coefficient\s*=\s*([\d.Ee+-]+)", txt)
    if m1 is None:
        return README_HDR[fname] + (None,)
    return float(m1.group(1)), float(m2.group(1)), float(m3.group(1))


SUP = {}
for lab, fname, geo, M in CASES:
    a, e, U, rho, mu = load_c(fname, geo)
    Re_t = a[3, 1] / a[3, 0]                              # as in the existing scripts
    m, rb = CM.bulk(e, U, rho, geo); ub = m / rb
    SUP[lab] = dict(fname=fname, geo=geo, M=M, a=a, e=e, U=U, rho=rho, mu=mu, Re_t=Re_t, Re_b=2 * Re_t * m,
                    cf=2 / (rb * ub**2), rb=rb, ub=ub, Mt=M / ub, Res=Re_t * np.sqrt(rho[-1]) / mu[-1])

# ---------------------------------------------------------------- 1. data audit
say("1. DATA AUDIT (done first): Re_tau, bulk Reynolds number and C_f, file header against the profile")
say(f"{'case':6s} {'Re_tau hdr':>10s} {'grid':>8s} {'Re_b hdr':>9s} {'2Re_tau m':>9s} {'diff':>6s} | {'Cf hdr':>8s} {'Cf profile':>10s} | "
    f"{'drag err: profile-consistent':>28s} {'header pair':>12s}")
for lab, c in SUP.items():
    Rh, Rbh, Cfh = header(c["fname"])
    Rb_h = 2 * Rh * CM.bulk(c["e"], c["U"], c["rho"], c["geo"])[0]
    e0 = CM.solve_props(c["Re_b"], c["e"], c["rho"], c["mu"], c["geo"])["Cf"] / c["cf"] - 1
    cf_hp = 8 * (Rh / Rbh) ** 2 * c["rb"]                 # DNS C_f from the header (Re_tau, Re_b) pair
    e1 = CM.solve_props(Rbh, c["e"], c["rho"], c["mu"], c["geo"])["Cf"] / cf_hp - 1
    say(f"{lab:6s} {Rh:10.2f} {c['Re_t']:8.2f} {Rbh:9.0f} {Rb_h:9.0f} {100*(Rb_h/Rbh-1):+5.1f}% | "
        + (f"{Cfh:8.5f}" if Cfh else f"{'-':>8s}") + f" {c['cf']:10.5f} | {100*e0:+27.1f}% {100*e1:+11.1f}%")
say("  Columns are read correctly (rho T = 1 within 1.4%; the van Driest column is reproduced by integrating")
say("  sqrt(rho) dU+ to 0.04%; the channel total stress closes to within 1% in the outer layer).")
say("  Pipes: the profile reproduces the header C_f to 0.1%; P15B, P15C, P3 also reproduce the header Re_b")
say("  (0.0 to -0.3%). P15A's header Re_b = 6000 is nominal (profile and header C_f agree at Re_b = 5897).")
say("  Channels: the header C_f uses another normalisation (it is 0.587 x 8 (Re_tau/Re_b)^2 at both Mach")
say("  numbers) and is not used. The profile mass flux is 1.1-1.4% below the nominal Re_b at EVERY Re (the")
say("  near-wall total stress is also 2-3% below 1 - y/h at y+ 2-6, so the velocity column is slightly low).")
say("  CH15A's y+ column uses Re_tau = 216.9 against the header 215.6 (0.6%).")
say("  Effect: reading the channels with the header (Re_tau, Re_b) pair shifts their drag error by about +2.4")
say("  points at every Re (last column); the pipes do not move. The existing scripts use the profile-consistent")
say("  reading, kept here. Unlike the incompressible Re180 channel (Result 37), the audit finds no misread")
say("  that explains the low-Re error: the CH15A - CH15B gap (6.5 points) and the P15A - P15B gap (12.8")
say("  points) are the same under both readings.")
say("")

# ---------------------------------------------------------------- 2. a priori
def tl(Up, yp, rho, mu):
    ys = yp * np.sqrt(rho) / mu; dys = np.gradient(ys, yp); dU = np.gradient(Up, yp); dUT = mu * dys * dU
    return ys, np.concatenate([[0], np.cumsum(0.5 * (dUT[1:] + dUT[:-1]) * np.diff(yp))])

INC = {p.name: p for p in load_all(channel_re_from_grid=True)}
ax = _numeric_rows(ROOT / "data" / "rotating_pipe_dns" / "stats_inn_Retau180_N0.dat")
o = np.argsort(ax[:, 1]); Rp180 = 180.099
PIPE180 = dict(yp=ax[o, 1], U=ax[o, 4], Re=Rp180, Re_b=5300.69, lam=0.0369408)   # Xiao et al. 2024, N = 0

say("2. A PRIORI")
say("2a. The principle in semi-local form is exactly Trettel-Larsson-consistent: with S* = mu^ dU+/dy+ =")
say("    dU_TL/dy* and l* = l+ sqrt(rho^)/mu^ = kappa y* D(y* sqrt(tau)) tau^p, the momentum balance")
say("    (mu^ + rho^ l+^2 |S|) S = tau becomes (1 + l*^2 |S*|) S* = tau, the incompressible law. A velocity")
say("    transformation cannot be the missing ingredient; the question is where the DNS departs from TL.")
say("    U_TL at y* = 10, 20, 30, 50, 100 (DNS column 6 / model at the DNS Re_tau with DNS properties):")
YS = (10, 20, 30, 50, 100)
for lab, c in SUP.items():
    a = c["a"]; Re = c["Re_t"]
    eg = CM.grid(2000); r_ = np.interp(eg, c["e"], c["rho"]); m_ = np.interp(eg, c["e"], c["mu"])
    Um = CM.momentum(Re, eg, r_, m_, c["geo"])[0]
    ysm, UTm = tl(Um, eg * Re, r_, m_)
    say(f"    {lab:6s} Re*={c['Res']:4.0f}  DNS " + " ".join(f"{np.interp(y, a[:, 2], a[:, 5]):5.2f}" for y in YS)
        + "   model " + " ".join(f"{np.interp(y, ysm, UTm):5.2f}" for y in YS))
for nm in ("channel186", "open_channel181", "channel547", "pipe496"):
    p = INC[nm]
    say(f"    {nm:15s} DNS U+ " + " ".join(f"{np.interp(y, p.yp, p.U):5.2f}" for y in YS))
say(f"    {'pipe180':15s} DNS U+ " + " ".join(f"{np.interp(y, PIPE180['yp'], PIPE180['U']):5.2f}" for y in YS))
say("    The model's buffer layer in TL units is nearly universal (U_TL(30) 13.2-13.4). The DNS at")
say("    Re_tau* ~ 145 is 1.2-1.8 above it at y* = 30; incompressible channel 186 is 0.6 above.")
say("")
say("2b. Model - DNS (U_TL) at y*/Re*_c = 0.2 (buffer/log) and 1.0 (centre), and the outer gain between them:")
FR = (0.2, 1.0)
def gain_row(name, ysm, UTm, ysd, UTd, Rs):
    d = [np.interp(f * Rs, ysm, UTm) - np.interp(min(f * Rs, ysd[-1]), ysd, UTd) for f in FR]
    say(f"    {name:15s} {d[0]:+5.2f}  {d[1]:+5.2f}   gain {d[1]-d[0]:+5.2f}")
for lab in ("CH15A", "CH3", "CH15B", "P15A", "P3", "P15B"):
    c = SUP[lab]; a = c["a"]; Re = c["Re_t"]
    eg = CM.grid(2000); r_ = np.interp(eg, c["e"], c["rho"]); m_ = np.interp(eg, c["e"], c["mu"])
    ysm, UTm = tl(CM.momentum(Re, eg, r_, m_, c["geo"])[0], eg * Re, r_, m_)
    gain_row(lab, ysm, UTm, a[:, 2], a[:, 5], ysm[-1])
for nm in ("channel186", "open_channel181", "channel547", "pipe496"):
    p = INC[nm]; geo = "channel" if p.geometry == "open_channel" else p.geometry
    s = rans1d.solve(principle.closure({**principle.CONST, "q": Q}), geo, p.Re_tau)
    gain_row(nm, s["yp"], s["U"], p.yp, p.U, p.Re_tau)
s = rans1d.solve(principle.closure({**principle.CONST, "q": Q}), "pipe", Rp180)
gain_row("pipe180", s["yp"], s["U"], PIPE180["yp"], PIPE180["U"], Rp180)
say("    Result 37 suggested that the outer-layer compensation is absent in semi-local form. It is not: the")
say("    model's outer gain is as large in the supersonic cases (+1.3 in CH15A and CH3) as in the channel at")
say("    186 (+1.05). What differs is the buffer-layer deficit (-1.25 against -0.53), which the same outer")
say("    gain no longer pays back.")
say("")

say("2c. Damping constant fitted to each DNS mixing length over y* 5-30 (kappa, p, q frozen; DNS turbulent")
say("    stress from the mean balance, tau - mu^ dU+/dy+), against two candidate inputs:")
say("    p*  = d tau/d y*, the stress gradient per semi-local length (band mean)")
say("    -2 d(delta_s)/dy+, the growth of the local viscous length delta_s = mu^/sqrt(rho^ tau) (stress AND")
say("        property gradients; equal to p* in incompressible flow near the wall)")
rows = []
def afit(name, geo, eta, yp, U, rho, mu, kind, Mt=0.0):
    tau = 1 - eta
    S = np.gradient(U, yp); tt = tau - mu * S
    l = np.sqrt(np.maximum(tt, 1e-12) / rho) / np.maximum(S, 1e-9)
    ys = yp * np.sqrt(rho) / mu
    F = np.maximum(tau, 1e-9) ** P0 * ((1 - eta) ** Q if geo == "pipe" else 1)
    m = (ys >= 5) & (ys <= 30)
    A = minimize_scalar(lambda A: np.mean(np.log(K * yp[m] * (1 - np.exp(-ys[m] * np.sqrt(tau[m]) / A)) * F[m] / l[m]) ** 2),
                        bounds=(10, 70), method="bounded").x
    pst = CM.semilocal_pstar(yp, ys, np.gradient(tau, yp))
    lam = np.gradient(mu / np.sqrt(rho * np.maximum(tau, 1e-9)), yp)
    rows.append(dict(name=name, kind=kind, A=A, p=float(np.mean(pst[m])), L=float(np.mean(-2 * lam[m])), Mt=Mt))
for nm, p in INC.items():
    if p.geometry == "couette":
        continue
    one = np.ones_like(p.yp); geo = "channel" if p.geometry == "open_channel" else p.geometry
    k = p.eta < 1
    afit(nm, geo, p.eta[k], p.yp[k], p.U[k], one[k], one[k], "inc")
afit("pipe180", "pipe", PIPE180["yp"] / Rp180, PIPE180["yp"], PIPE180["U"], np.ones(len(o)), np.ones(len(o)), "inc")
for lab, c in SUP.items():
    a = c["a"]; k = a[:, 0] > 0; rho = a[:, 10] ** 2 if c["geo"] == "channel" else a[:, 10]
    afit(lab, c["geo"], a[k, 0], a[k, 1], a[k, 3], rho[k], a[k, 12], "sup", c["Mt"])
inc = [r for r in rows if r["kind"] == "inc"]; sup = [r for r in rows if r["kind"] == "sup"]
for key, lab in (("p", "p*"), ("L", "-2 d delta_s/dy+")):
    x = np.array([r[key] for r in inc]); A = np.array([r["A"] for r in inc])
    cc = np.polyfit(x, 1 / A, 1); Ai = 1 / cc[1]; Bf = cc[0] * Ai
    say(f"    fitted on the {len(inc)} incompressible channel/open-channel/pipe profiles, x = {lab}: A = {Ai:.2f}/(1 + {Bf:.1f} x), rms {np.sqrt(np.mean((A - Ai/(1 + Bf*x))**2)):.2f}")
    say("       supersonic (x, A predicted, A fitted): " + "; ".join(
        f"{r['name']} {r[key]:+.4f} {(Ai/(1 + Bf*r[key]) if 1 + Bf*r[key] > 0 else float('nan')):5.1f} {r['A']:5.1f}" for r in sup))
say("    p* collapses the supersonic buffer layers onto the incompressible law for CH15B, CH15C, P15B, P15C and")
say("    (within 1) CH15A: most of the low-Re thickening is the ordinary stress-gradient effect, at the larger")
say("    semi-local gradient |p*| ~ 1/143 (property stretching included). The viscous-length-growth input")
say("    (the property-gradient / semi-local-Re-gradient idea) predicts A = 41-74 or a singular law: rejected.")
x = np.array([r["p"] for r in inc]); A = np.array([r["A"] for r in inc])
cc = np.polyfit(x, 1 / A, 1); Ai = 1 / cc[1]; Bf = cc[0] * Ai
say("    Left over (A fitted - p* law): " + ", ".join(f"{r['name']} {r['A'] - Ai/(1 + Bf*r['p']):+.1f}" for r in rows
                                                  if r["name"] in ("CH15A", "CH3", "P15A", "P3", "channel186", "pipe180")))
say("")

# ---------------------------------------------------------------- 3. drag-matching damping constant
say("3. DRAG-MATCHING DAMPING CONSTANT: the uniform A that zeroes each case's drag error (same solver for all,")
say("   step A for the supersonic cases). This is the drag-relevant buffer thickness, outer layer included.")
def A_needed(Re_b, e, rho, mu, geo, cf_target):
    return brentq(lambda A: CM.solve_props(Re_b, e, rho, mu, geo, const={"A": A})["Cf"] / cf_target - 1, 12, 70, xtol=1e-4)
AN = {}
for nm in ("channel186", "channel547", "open_channel181", "pipe496"):
    p = INC[nm]; geo = "channel" if p.geometry == "open_channel" else p.geometry
    k = p.eta < 1; e = np.r_[p.eta[k], 1.0]; U = np.r_[p.U[k], p.U[k][-1]]; one = np.ones_like(e)
    m, _ = CM.bulk(e, U, one, geo)
    AN[nm] = A_needed(2 * p.Re_tau * m, e, one, one, geo, 2 / m**2)
e = np.r_[0, PIPE180["yp"] / Rp180, 1.0]; one = np.ones_like(e)
AN["pipe180"] = A_needed(PIPE180["Re_b"], e, one, one, "pipe", PIPE180["lam"] / 4)
for lab, c in SUP.items():
    AN[lab] = A_needed(c["Re_b"], c["e"], c["rho"], c["mu"], c["geo"], c["cf"])
REF = {"CH15A": "channel186", "CH3": "channel186", "P15A": "pipe180", "P3": "pipe180",
       "CH15B": "channel547", "CH15C": "channel547", "P15B": "pipe496", "P15C": "pipe496"}
for nm in ("channel186", "open_channel181", "channel547", "pipe180", "pipe496"):
    say(f"   {nm:15s} A_needed {AN[nm]:5.2f}")
say(f"   {'case':6s} {'Re*':>4s} {'M_tau':>6s} {'A_needed':>8s} {'incompressible ref':>19s} {'excess':>7s} {'excess/M_tau':>12s}")
for lab, c in SUP.items():
    ex = AN[lab] - AN[REF[lab]]
    say(f"   {lab:6s} {c['Res']:4.0f} {c['Mt']:6.3f} {AN[lab]:8.2f} {REF[lab]:>15s} {AN[REF[lab]]:5.2f} {ex:+6.2f} {ex/c['Mt']:12.0f}")
say("   - Pipe minus channel at Re ~ 145-186 is the same in incompressible and supersonic flow (~+2.5): it is")
say("     the incompressible pipe's own low-Re offset (pipe 180: +5.8%), not compressibility.")
say("   - At Re* ~ 145 the supersonic excess over the incompressible reference is the same in channel and pipe")
say("     and proportional to M_tau (excess/M_tau ~ 40 at M_b 1.5 and 3). CH15A and CH3 have the same Re* and")
say("     the same p*, so the excess is not a pure Re* or stress-gradient effect.")
say("   - At Re* >= 335 the excess is ~0: an Re-independent M_tau shift (Hasan et al.) is not what the drag needs.")
say("   - So the excess behaves as M_tau x |p*|: intrinsic compressibility acting on the stress-gradient")
say("     thickening of the buffer layer. This fixes the form of the pre-registered rule (header).")
say("")

# ---------------------------------------------------------------- 4. designated case
c = SUP["CH15A"]
cfA = lambda c, BM: CM.solve_props(c["Re_b"], c["e"], c["rho"], c["mu"], c["geo"], const={"BM": BM}, M_b=c["M"])
BM = brentq(lambda B: cfA(c, B)["Cf"] / c["cf"] - 1, 0, 2000, xtol=1e-6)
say(f"4. DESIGNATED CASE CH15A (step A): B_M = {BM:.1f}  (model M_tau {cfA(c, BM)['Mt']:.4f}, DNS {c['Mt']:.4f})")
say("")

# ---------------------------------------------------------------- 5. held out: channels and pipes
def hasan_A(Mt):
    return A0 * (1 + 19.3 * Mt / 17.0)
def solveA_hasan(c):
    Mt = c["M"] / c["ub"]
    for _ in range(30):
        r = CM.solve_props(c["Re_b"], c["e"], c["rho"], c["mu"], c["geo"], const={"A": hasan_A(Mt)})
        Mn = c["M"] / r["ub"]
        if abs(Mn - Mt) < 1e-9:
            break
        Mt = Mn
    return r
def solveB(c, const=None):
    return CM.solve_full(c["Re_b"], c["M"], c["geo"], omega=OMEGA, const=const)
def solveB_hasan(c):
    Mt = c["M"] / c["ub"]
    for _ in range(30):
        r = CM.solve_full(c["Re_b"], c["M"], c["geo"], omega=OMEGA, const={"A": hasan_A(Mt)})
        if abs(r["Mt"] - Mt) < 1e-8:
            break
        Mt = r["Mt"]
    return r
say("5. HELD OUT (B_M frozen): supersonic channels and pipes, C_f error at the DNS Re_b")
say(f"{'case':6s} {'Re*':>4s} | {'step A: base':>12s} {'rule':>7s} {'Hasan':>7s} | {'step B: base':>12s} {'rule':>7s} {'Hasan':>7s} | {'T_c/T_w DNS':>11s} {'base':>6s} {'rule':>6s}")
RES = {}
for lab, c in SUP.items():
    eA = [CM.solve_props(c["Re_b"], c["e"], c["rho"], c["mu"], c["geo"])["Cf"], cfA(c, BM)["Cf"], solveA_hasan(c)["Cf"]]
    b0, b1, bh = solveB(c), solveB(c, {"BM": BM}), solveB_hasan(c)
    eA = [x / c["cf"] - 1 for x in eA]; eB = [r["Cf"] / c["cf"] - 1 for r in (b0, b1, bh)]
    RES[lab] = (eA, eB)
    tag = " (designated)" if lab == "CH15A" else ""
    say(f"{lab:6s} {c['Res']:4.0f} | " + " ".join(f"{100*x:+6.1f}%" for x in eA) + "    | " + " ".join(f"{100*x:+6.1f}%" for x in eB)
        + f"     | {c['a'][-1, 11]:11.3f} {b0['T'][-1]:6.3f} {b1['T'][-1]:6.3f}{tag}")
def rng(keys, i, j):
    v = [100 * RES[k][i][j] for k in keys]; return f"{min(v):+.1f}..{max(v):+.1f}%"
lo = ["CH3", "P15A", "P3"]; hi = ["CH15B", "CH15C", "P15B", "P15C"]
for j, nm in enumerate(("base", "rule", "Hasan")):
    say(f"   {nm:6s}: held-out low Re*  A {rng(lo, 0, j)}  B {rng(lo, 1, j)};   Re* >= 335  A {rng(hi, 0, j)}  B {rng(hi, 1, j)}")
say("")

# ---------------------------------------------------------------- 6. supersonic duct (blind)
say("6. HELD OUT, BLIND: supersonic square ducts (Modesti, Pirozzoli & Grasso 2019), as validation/turbmom_supersonic_duct.py")
DD = ROOT / "data" / "supduct_dns"
DCASES = [("D15A", 1.5, 228, 64), ("D15B", 1.5, 507, 128), ("D3", 3.0, 483, 128)]
say(f"{'case':5s} {'Re*_tau DNS':>11s} | {'C_f err: base':>13s} {'rule':>7s} {'Hasan':>7s} | {'model M_tau':>11s} | n")
for name, M, Ret, N in DCASES:
    a = _numeric_rows(DD / f"{name}.dat")
    y = a[:N, 0]; z = a[::N, 1]
    rho = a[:, 2].reshape(N, N); u = a[:, 3].reshape(N, N)
    ye = np.concatenate([[0], y + 1, [1]]); ze = np.concatenate([[0], z + 1, [1]])
    def ext(f, wallval):
        g = np.pad(f, 1, mode="edge"); g[0, :] = wallval; g[:, 0] = wallval
        return g
    R_ = ext(rho, 1.0); U_ = ext(u, 0.0)
    avg = lambda f: np.trapezoid(np.trapezoid(f, ye, axis=1), ze)
    m = avg(R_ * U_); rb = avg(R_); ub = m / rb
    Re_b = 2 * Ret * m; cfd = 2 / (rb * ub**2)
    for n in (100, 140):
        r0 = duct_solve(Re_b, M, 0.95 * Ret, n=n)
        r1 = duct_solve(Re_b, M, 0.95 * Ret, n=n, const={"BM": BM})
        Mt = M / r0["ub"]
        for _ in range(10):
            rh = duct_solve(Re_b, M, 0.95 * Ret, n=n, const={"A": hasan_A(Mt)})
            if abs(M / rh["ub"] - Mt) < 1e-6:
                break
            Mt = M / rh["ub"]
        say(f"{name:5s} {Ret:11d} | {100*(r0['Cf']/cfd-1):+12.1f}% {100*(r1['Cf']/cfd-1):+6.1f}% {100*(rh['Cf']/cfd-1):+6.1f}% | {M/r1['ub']:11.4f} | {n}")
say("   Reference: the duct's isotropic-eddy-viscosity ceiling is about -7% (Results 19, 27).")
say("")

# ---------------------------------------------------------------- 7. incompressible scorecard
say("7. INCOMPRESSIBLE SCORECARD: M_tau = 0, so the rule is inactive by construction. Check: the variable-property")
say("   solver with rho = mu = 1 and the rule switched on (M_b = 0) reproduces the default exactly:")
mx = 0.0
for nm, p in INC.items():
    if p.geometry == "couette":
        continue
    geo = "channel" if p.geometry == "open_channel" else p.geometry
    k = p.eta < 1; e = np.r_[p.eta[k], 1.0]; U = np.r_[p.U[k], p.U[k][-1]]; one = np.ones_like(e)
    m, _ = CM.bulk(e, U, one, geo); Reb = 2 * p.Re_tau * m
    c0 = CM.solve_props(Reb, e, one, one, geo)["Cf"]; c1 = CM.solve_props(Reb, e, one, one, geo, const={"BM": BM}, M_b=0.0)["Cf"]
    mx = max(mx, abs(c1 / c0 - 1))
say(f"   largest relative change in C_f over {sum(1 for p in INC.values() if p.geometry != 'couette')} channel, open-channel and pipe profiles: {mx:.1e}")
say("   Couette, boundary layers and every other incompressible flow: unchanged (M_tau = 0; principle.py untouched).")
Path(__file__).with_suffix(".log").write_text("\n".join(out) + "\n")
