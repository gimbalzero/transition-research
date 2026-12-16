"""D76 rev 2: can the D76 outer factor be separated from its baselines on the SEEN Rkein profiles?

Data reading only (no solver, no held-out data). Every input is SEEN by D41 and D65-D76:
  data/apg_bl_dns_rkein2023 (13 APG DNS stations), data/bl_zpg_les_eitelamor2014 (ZPG LES reference).

For each Rkein station and eta = 0.3, 0.5, 0.7:
  R(eta)    = l(eta)/l_ZPG(eta), l = sqrt(-uv)/(dU/dy) in delta99 units, by the estimator of
              turbmom_highre_wall_targets.py (quadratic in eta, window 0.05); l_ZPG linearly interpolated in Re_tau
              between the Eitel-Amor LES profiles.
  y_m       = the one definition of D76 rev 2: height of the global maximum of the total stress
              tau+ = dU+/dy+ - uv+ over 0 < y <= delta99 (lowest y on a tie). A station is AMBIGUOUS if another local
              maximum lies more than 0.1 delta99 away and reaches 95% of the global maximum.
  G_D76     = H(z, Phi (1 - z))/H(z, 1 - z), z = eta/c, Phi = 1 - y_m/(c delta99).
  G_const   = 0.80, the midpoint of L4 (requirements.md: 15-25% shorter at beta 2-3); fixed before this script.
  G_Clauser = Mellor's outer form l = K U_e delta*/sqrt(tau) relative to ZPG at matched eta and Re_tau
              (K cancels): [U_e+ (delta*/delta) / sqrt(tau+(eta))]_APG / [same]_ZPG.
"""
import csv
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, "data", *p)
C, ETAS, W = 1.118, (0.3, 0.5, 0.7), 0.05
CONST = 0.80
MARGIN = 0.03      # a "win" needs the error to be smaller by more than the ZPG-reference spread (3% in l)


def load(path):
    with open(path) as f:
        r = csv.reader(f); h = next(r)
        a = np.array([[float(x) for x in row] for row in r])
    return {k: a[:, i] for i, k in enumerate(h)}


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def fit(eta, q, e0, w=W):
    m = np.abs(eta - e0) <= w
    c = np.polyfit(eta[m] - e0, q[m], 2)
    return c[2], c[1]


def state(p):
    eta, U, uv, yp = p["y_over_d99"], p["U_plus"], p["uv_plus"], p["y_plus"]
    S = p["dUdy_plus"] if "dUdy_plus" in p else np.gradient(U, yp)
    tau = S - uv
    out = {}
    for e in ETAS:
        _, dU = fit(eta, U, e)
        t, _ = fit(eta, -uv, e)
        tt, _ = fit(eta, tau, e)
        out[e] = (np.sqrt(max(t, 0.0)) / dU, max(tt, 1e-12))
    m = (eta > 0) & (eta <= 1.0)
    e_m, t_m = eta[m], tau[m]
    i = int(np.argmax(t_m))                       # first index of the maximum: lowest y on a tie
    loc = [j for j in range(1, len(t_m) - 1) if t_m[j] >= t_m[j - 1] and t_m[j] >= t_m[j + 1]]
    amb = any(abs(e_m[j] - e_m[i]) > 0.1 and t_m[j] >= 0.95 * t_m[i] for j in loc)
    return out, float(e_m[i]), amb


def G_d76(e, ym):
    z, phi = e / C, 1.0 - ym / C
    return (phi * (1 - z) / (z + phi * (1 - z))) / (1 - z)


# ZPG reference: Eitel-Amor LES, interpolated in Re_tau
zref = []
for c in rows(D("bl_zpg_les_eitelamor2014", "cases.csv")):
    Ret = float(c["Re_tau"])
    p = load(D("bl_zpg_les_eitelamor2014", "profile_ReTau_%04d.csv" % round(Ret)))
    st, _, _ = state(p)
    Uep = np.sqrt(2.0 / float(c["c_f"]))
    dsd = float(c["Re_delta_star"]) / (Ret * Uep)
    zref.append((Ret, st, Uep * dsd))
zref.sort(key=lambda r: r[0])
zR = np.array([r[0] for r in zref])


def zpg(Ret, e):
    l = np.interp(Ret, zR, [r[1][e][0] for r in zref])
    q = np.interp(Ret, zR, [r[2] / np.sqrt(r[1][e][1]) for r in zref])
    return l, q


print("D76 rev 2 baselines on the SEEN Rkein stations (data reading; not evidence for any law)")
print(f"ZPG reference: Eitel-Amor LES, Re_tau {zR.min():.0f}-{zR.max():.0f}, interpolated; constant baseline {CONST}; "
      f"win margin {MARGIN}")
print(f"{'x':>4} {'beta':>5} {'eta_m':>6} amb {'R.3':>6} {'R.5':>6} {'R.7':>6} | {'D76 .3/.5/.7':>17} | "
      f"{'Clauser .3/.5/.7':>17} | {'maxerr D76 const Cl':>20}")
tally = dict(n=0, d76=0, const=0, cl=0, beat_const=0, lose_const=0, beat_cl=0, lose_cl=0)
for c in rows(D("apg_bl_dns_rkein2023", "cases.csv")):
    beta = float(c["beta"]); Ret = float(c["Re_tau"])
    p = load(D("apg_bl_dns_rkein2023", c["file"]))
    st, ym, amb = state(p)
    Uep = float(c["Ue"]) / float(c["u_tau"]); dsd = float(c["delta1"]) / float(c["delta99"])
    R, Gd, Gc = [], [], []
    for e in ETAS:
        lz, qz = zpg(Ret, e)
        R.append(st[e][0] / lz)
        Gd.append(G_d76(e, ym))
        Gc.append((Uep * dsd / np.sqrt(st[e][1])) / qz)
    ed = max(abs(R[i] - Gd[i]) for i in range(3))
    ek = max(abs(R[i] - CONST) for i in range(3))
    ec = max(abs(R[i] - Gc[i]) for i in range(3))
    x = float(c["X"])
    print(f"{x:4.0f} {beta:5.2f} {ym:6.3f} {'yes' if amb else ' no'} {R[0]:6.3f} {R[1]:6.3f} {R[2]:6.3f} | "
          f"{Gd[0]:5.3f} {Gd[1]:5.3f} {Gd[2]:5.3f} | {Gc[0]:5.3f} {Gc[1]:5.3f} {Gc[2]:5.3f} | "
          f"{ed:6.3f} {ek:6.3f} {ec:6.3f}")
    if beta >= 2.5 and not amb:
        tally["n"] += 1
        tally["d76"] += ed <= 0.12; tally["const"] += ek <= 0.12; tally["cl"] += ec <= 0.12
        tally["beat_const"] += ed < ek - MARGIN; tally["lose_const"] += ek < ed - MARGIN
        tally["beat_cl"] += ed < ec - MARGIN; tally["lose_cl"] += ec < ed - MARGIN
print(f"beta >= 2.5, not ambiguous: n = {tally['n']}")
print(f"max |R - G| <= 0.12 at all three heights: D76 {tally['d76']}, constant {tally['const']}, Clauser {tally['cl']}")
print(f"D76 against constant: D76 better by > margin at {tally['beat_const']}, constant better at {tally['lose_const']}, "
      f"tied at {tally['n'] - tally['beat_const'] - tally['lose_const']}")
print(f"D76 against Clauser: D76 better by > margin at {tally['beat_cl']}, Clauser better at {tally['lose_cl']}, "
      f"tied at {tally['n'] - tally['beat_cl'] - tally['lose_cl']}")
