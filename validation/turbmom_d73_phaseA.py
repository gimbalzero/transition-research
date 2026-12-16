"""D73 Phase A (DIAGNOSTIC, never evidence; SEEN data; screen-grade): the region split of the frozen-stress equilibrium
shift dU = U_e,eq+ - U_e+ = sum_r int_r (S_eq+ - S_meas+) dy+ (reading B, D73 §7), for the Principle (P) and the D72
rule rev 2.1 (72), on Bobke et al. 2017 (5 cases, x 600/1500/1800/2100/2300) and Rkein & Laval 2023 (11 profiles,
x 54-693), against the pooled ZPG reference (Schlatter-Orlu DNS, Eitel-Amor LES; Re_tau-matched; u_ref from the
Re_theta-matched value).  Regions: I y+ <= 100; M y+ > 100 and eta <= 0.5; O 0.5 < eta <= 1 (eta = y/delta99).
S_eq+ = 2 tau+/(1 + sqrt(1 + 4 l+^2 tau+)), tau+ = S_meas+ - uv+ clipped at 0, S_meas+ = np.gradient(U+, y+).
W = 100 [(1 + dU/U_e+)^-2 - 1].  Two resolutions: full and 2:1 (even indices, wall point kept); u_num = |full - 2:1|.
    python validation/turbmom_d73_phaseA.py   -> .log
"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402
from turbmom.data import load_all  # noqa: E402

K = SG.CONST


def lengths(yp, tau, deltap, beta):
    Yp = K["c"] * deltap
    t = np.maximum(tau, 1e-30)
    lP = SG.length(yp, tau, yp, yp, np.maximum(Yp - yp, 0.0))
    D = 1.0 - np.exp(-yp * np.sqrt(t) / K["A"])
    ys = 0.15 * deltap * (1.0 + (max(beta, 0.0) / 6.2) ** 4) ** -0.25
    Hy = yp * np.maximum(Yp - yp, 0.0) / Yp
    l72 = np.maximum(lP, np.where((yp <= ys) & (t > 1.0), D * K["kappa"] * Hy * np.sqrt(t), 0.0))
    return lP, l72


def split(yp, Up, uvp, Uep, deltap, beta):
    S = np.gradient(Up, yp); tau = np.maximum(S - uvp, 0.0)
    lP, l72 = lengths(yp, tau, deltap, beta)
    eta = yp / deltap
    regs = {"I": yp <= 100.0, "M": (yp > 100.0) & (eta <= 0.5), "O": (eta > 0.5) & (eta <= 1.0)}
    out = {}
    for k, l in (("P", lP), ("72", l72)):
        f = 2.0 * tau / (1.0 + np.sqrt(1.0 + 4.0 * l ** 2 * tau)) - S
        dr = {}
        for r, m in regs.items():
            # trapezoid over the region's own points plus the shared boundary point, so the regions tile [0, delta]
            idx = np.where(m)[0]
            if len(idx) == 0:
                dr[r] = 0.0; continue
            lo, hi = idx[0], idx[-1]
            if lo > 0:
                lo -= 1
            dr[r] = float(np.trapezoid(f[lo:hi + 1], yp[lo:hi + 1]))
        dU = sum(dr.values())
        out[k] = dict(dr, dU=dU, W=100.0 * ((1.0 + dU / Uep) ** -2 - 1.0))
    return out


def both(yp, Up, uvp, Uep, deltap, beta):
    a = split(yp, Up, uvp, Uep, deltap, beta); b = split(yp[::2], Up[::2], uvp[::2], Uep, deltap, beta)
    un = {k: {q: abs(a[k][q] - b[k][q]) for q in a[k]} for k in a}
    return a, un


def wall(yp, Up, uvp):
    if yp[0] > 0:
        return np.concatenate([[0.0], yp]), np.concatenate([[0.0], Up]), np.concatenate([[0.0], uvp])
    return yp, Up, uvp


# ------------------------------------------------------------------ ZPG reference
ZPG = []
for q in [q for q in load_all(include_bl=True) if q.geometry == "bl"]:
    yp, Up, uvp = wall(np.asarray(q.yp, float), np.asarray(q.U, float), np.asarray(q.uv, float))
    Ue = float(np.interp(q.Re_tau, yp, Up))
    a, un = both(yp, Up, uvp, Ue, float(q.Re_tau), 0.0)
    ZPG.append(dict(src="DNS", Ret=float(q.Re_tau), Reth=float(q.meta["Re_theta"]), a=a, un=un))
E = ROOT / "data" / "bl_zpg_les_eitelamor2014"
cs = np.genfromtxt(E / "cases.csv", delimiter=",", names=True, dtype=None, encoding="utf-8-sig")
for k in range(len(cs)):
    f = E / f"profile_ReTau_{int(round(float(cs['Re_tau'][k]))):04d}.csv"
    if not f.exists():
        continue
    pr = np.genfromtxt(f, delimiter=",", names=True)
    yp, Up, uvp = wall(pr["y_plus"], pr["U_plus"], pr["uv_plus"])
    Ret = float(cs["Re_tau"][k]); Ue = float(np.interp(Ret, yp, Up))
    a, un = both(yp, Up, uvp, Ue, Ret, 0.0)
    ZPG.append(dict(src="LES", Ret=Ret, Reth=float(cs["Re_theta"][k]), a=a, un=un))


def fmt(d):
    return f"I {d['I']:+6.2f} M {d['M']:+6.2f} O {d['O']:+6.2f} | dU {d['dU']:+6.2f} W {d['W']:+6.1f}"


print("ZPG reference (Principle; dU regions in U+ units; W in points)")
for z in ZPG:
    print(f"  {z['src']} Re_tau {z['Ret']:6.0f} Re_theta {z['Reth']:6.0f}: {fmt(z['a']['P'])}  u_num(dU) {z['un']['P']['dU']:.2f}")


def ref(Ret, Reth):
    a = min(ZPG, key=lambda z: abs(z["Ret"] - Ret)); b = min(ZPG, key=lambda z: abs(z["Reth"] - Reth))
    return a, b


rows = []
for c in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(ROOT / "data" / "apg_bl_dns" / f"bobke2017_{c}.npz")
    nu = float(d["nu"][0]); xs = d["x"][d["idx"]]
    for xt in (600, 1500, 1800, 2100, 2300):
        j = int(np.argmin(np.abs(xs - xt))); i = int(d["idx"][j]); ut = float(d["ut"][i])
        yp, Up, uvp = wall(d["y"][j] / nu * ut, d["U"][j] / ut, d["uv"][j] / ut ** 2)
        dp = float(d["delta99"][i]) * ut / nu
        rows.append((f"Bobke {c} x {d['x'][i]:7.1f}", float(d["beta"][i]), dp, float(d["Reth"][i]),
                     both(yp, Up, uvp, float(d["Ue"][i]) / ut, dp, float(d["beta"][i]))))
RK = ROOT / "data" / "apg_bl_dns_rkein2023"
rc = np.genfromtxt(RK / "cases.csv", delimiter=",", names=True, dtype=None, encoding="utf-8-sig")
for k in range(len(rc)):
    x = float(rc["X"][k])
    if x < 50 or abs(float(rc["Re_theta"][k]) - 7826.4) < 1:
        continue
    pr = np.genfromtxt(RK / str(rc["file_"][k]), delimiter=",", names=True)
    ut = float(rc["u_tau"][k]); dp = float(rc["delta99"][k]) * ut * 2000.0
    yp, Up, uvp = wall(pr["y_plus"], pr["U_plus"], pr["uv_plus"])
    rows.append((f"Rkein x {x:7.3f}", float(rc["beta"][k]), dp, float(rc["Re_theta"][k]),
                 both(yp, Up, uvp, float(rc["Ue"][k]) / ut, dp, float(rc["beta"][k]))))

print("\nAPG stations: Principle (P) and D72 rule (72); dU_r and excess over the Re_tau-matched ZPG reference "
      "(dU_r - dU_r,ref); u_num and u_ref in U+ units")
for name, beta, dp, Reth, (a, un) in rows:
    za, zb = ref(dp, Reth)
    print(f"  {name:22s} beta {beta:5.2f} Re_tau {dp:6.0f}")
    for k in ("P", "72"):
        ex = {r: a[k][r] - za["a"]["P"][r] for r in ("I", "M", "O", "dU")}
        ur = {r: abs(za["a"]["P"][r] - zb["a"]["P"][r]) for r in ("I", "M", "O", "dU")}
        flag = "UNRESOLVED" if un[k]["W"] > 2.0 else ""
        print(f"     {k:2s} {fmt(a[k])} | excess I {ex['I']:+6.2f} M {ex['M']:+6.2f} O {ex['O']:+6.2f} M+O {ex['M'] + ex['O']:+6.2f} "
              f"| u_num I {un[k]['I']:.2f} M {un[k]['M']:.2f} O {un[k]['O']:.2f} W {un[k]['W']:.2f} | u_ref M+O {ur['M'] + ur['O']:.2f} {flag}")
