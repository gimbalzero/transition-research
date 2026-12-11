"""D34 test (criterion fixed in D34 before this script was run): does the outer cap lose its Re trend and come
together across channel, pipe and boundary layer when the energy in the dissipation length is the wall-normal
(active) part, k_v = 1.5 v^2, instead of k?

Lambda_v = C_D k_v^1.5/eps.  Log-layer reference: a_v y with a_v = 2.86 (1.5 v2/k)^1.5 evaluated in each flow at
y/delta = 0.1-0.2 is NOT used (it would fit per case); instead a_v = 2.86 * (1.5 * 0.30)^1.5 with v2/k = 0.30, the
high-Re log-layer value of D28 (committed).  L_c,v from 1/Lambda_v^2 = 1/(a_v y)^2 + 1/L_c,v^2, mid-layer
(y/delta 0.4-0.6 mean).
Success (D34): internal-flow trend below 0.02 per e-fold of Re_tau AND channel/boundary layer ratio below 1.15 at
Re_tau about 2000.  Same data and dissipation as validation/turbmom_wall_budget_dns.py.
"""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_wall_budget_dns as M

CD = 0.8371
AV = 2.86 * (1.5 * 0.30) ** 1.5
PTS = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
DB = M.BUDGET


def caps(eta, yplus, v2, k, beta, eps):
    retau = M.friction_reynolds(eta, yplus)
    v2, k = np.interp(PTS, eta, v2), np.interp(PTS, eta, k)
    e = np.interp(PTS, beta, eps)
    y = PTS * retau
    out = {}
    for tag, en, a in (("k", k, 2.86), ("kv", 1.5 * v2, AV)):
        lam = CD * en**1.5 / e
        v = 1 / lam**2 - 1 / (a * y)**2
        lc = np.where(v > 0, 1 / np.sqrt(np.maximum(v, 1e-30)), np.inf) / retau
        out[tag] = float(np.mean(lc[3:6]))
    out["v2k"] = float(np.mean((v2 / k)[3:6]))
    return retau, out


rows = []
# boundary layer, Schlatter-Orlu
for (name, mean, bud), bp in zip(M.schlatter_cases(), sorted((DB / "zpg").glob("bud_*_dns_k.prof"))):
    label = bp.name.split("_")[1]
    prof = np.loadtxt(M.DATA / "bl_dns" / f"vel_{label}_dns.prof", comments="%")
    rows.append(("boundary layer", name) + caps(mean[0], mean[1], prof[:, 4]**2, mean[2], bud[0], bud[1]))
for (name, mean, bud), pp in zip(M.sillero_cases(), sorted((DB / "zpg_sillero").glob("*.prof"))):
    prof = np.loadtxt(pp, comments="%")
    rows.append(("boundary layer", name) + caps(mean[0], mean[1], prof[:, 3]**2, mean[2], bud[0], bud[1]))
for name, mean, bud in M.lee_moser_cases():
    lab = name.split()[-1]
    st = np.loadtxt(DB / "channel_lee_moser" / f"LM_Channel_{lab}_vel_fluc_prof.dat", comments="%")
    rows.append(("channel", name) + caps(mean[0], mean[1], st[:, 3], mean[2], bud[0], bud[1]))
for name, mean, bud in M.pirozzoli_pipe_cases(1):
    lab = int(name.split()[-1])
    prof = np.loadtxt(DB / "pipe_pirozzoli2021" / f"Pipe_profiles_Retau{lab}.dat", comments="%")
    yplus, vv = prof[:, 0], prof[:, 4]
    v2 = np.interp(mean[1], np.concatenate(([0.0], yplus)), np.concatenate(([0.0], vv)))
    rows.append(("pipe", name) + caps(mean[0], mean[1], v2, mean[2], bud[0], bud[1]))

print("mid-layer (y/delta 0.4-0.6) outer cap, in delta / h / R;  a_v = %.3f" % AV)
print("%-15s %-24s %7s %8s %8s %6s" % ("family", "case", "Re_tau", "Lc(k)", "Lc(kv)", "v2/k"))
for fam, name, rt, o in rows:
    print("%-15s %-24s %7.0f %8.3f %8.3f %6.3f" % (fam, name, rt, o["k"], o["kv"], o["v2k"]))
print()
for tag in ("k", "kv"):
    for fam in ("channel", "pipe", "boundary layer"):
        r = [(np.log(rt), o[tag]) for f, n, rt, o in rows if f == fam and rt > 450 and np.isfinite(o[tag])]
        if len(r) > 1:
            x, yv = np.array(r).T
            print("%-3s %-15s trend per e-fold %+.3f  (Re_tau > 450, %d cases)" % (tag, fam, np.polyfit(x, yv, 1)[0], len(r)))
    ch = [o[tag] for f, n, rt, o in rows if f == "channel" and 900 < rt < 1100]
    bl = [o[tag] for f, n, rt, o in rows if f == "boundary layer" and rt > 1800]
    pi = [o[tag] for f, n, rt, o in rows if f == "pipe" and 1800 < rt < 2200]
    print("%-3s pipe(2000)/boundary layer(1990) = %.3f;  channel(1000)/boundary layer(1990) = %.3f" % (
        tag, np.mean(pi) / np.mean(bl), np.mean(ch) / np.mean(bl)))
