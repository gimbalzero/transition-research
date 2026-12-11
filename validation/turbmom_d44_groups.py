"""D44 tests T1 and T3, and the loop gain of E3, from the committed oracle scan (validation/turbmom_d44_oracle.json).
Analysis only: reads the json, runs no solver. Ledger #55 (one beta), #57 (one group), D44 section 6.

  T1: the c = beta/beta_R61 interval that puts each row in its band, per grid; pass if the seven intervals intersect
      (primary grids; then every grid combination).
  E3: g = d ln S / d ln beta near c = 1, the loop gain inferred as g/(2 + g) at fixed Pi, the direct phi/2 and the Pi drift.
  T3: beta_G = (lambda_E/W)_req / G on the oracle solution at the band edges, G in {v_E/u_m (R61), v_E/U_s, u_m/U_s,
      1}; pass for G if the seven beta_G intervals intersect. Mixing layers: the high-speed front (R61 sets each
      front's lambda from its own v_E; the low front is printed).

    python validation/turbmom_d44_groups.py > validation/turbmom_d44_groups.log
"""
import itertools
import json
from pathlib import Path

import numpy as np

J = json.load(open(Path(__file__).with_name("turbmom_d44_oracle.json")))
B = J["beta_R61"]
BAND = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.060, 0.105),
        "ml0.0": (0.06, 0.11), "ml0.6": (0.06, 0.11), "ml0.9": (0.06, 0.11), "wall_jet": (0.073, 0.081)}
ORDER = ["plane_jet", "plane_wake", "round_jet", "ml0.0", "ml0.6", "ml0.9", "wall_jet"]
PASSING = {"plane_jet", "plane_wake"}


def interp_c(cs, Ss, target):
    cs, Ss = np.asarray(cs, float), np.asarray(Ss, float)
    for i in range(len(cs) - 1):
        a, b = Ss[i], Ss[i + 1]
        if (a - target) * (b - target) <= 0 and a != b:
            t = (np.log(target) - np.log(a)) / (np.log(b) - np.log(a))
            return float(np.exp(np.log(cs[i]) + t * (np.log(cs[i + 1]) - np.log(cs[i]))))
    return None


def at(cs, v, c):
    return float(np.interp(np.log(c), np.log(np.asarray(cs, float)), np.asarray(v, float)))


def fmt(v, d=3):
    return "  –  " if v is None else f"{v:.{d}f}"


def internals(key, s):
    """(lambda_E/W, G1 = v_E/u_m, G2 = v_E/U_s, G3 = u_m/U_s, Y_W, Y_h, W/y_1/2, ML low-front lambda/W, v_E/u_m) of
    one oracle solution; Y = nu_t(y_1/2)/(u_m W) and /(u_m y_1/2) (ML: at the stress peak, y_1/2 = half the 10-90
    width)."""
    if key.startswith("ml"):
        dU = s["dU"]
        return (s["lamW_hi"], s["vE_um_hi"], s["vE_hi"] / dU, s["um"] / dU, s["Y_W"], s["Y_h"], s["Y_h"] / s["Y_W"],
                s["lamW_lo"], s["vE_um_lo"])
    if key == "wall_jet":
        return (s["lamW"], s["vE_um"], s["vE_um"] * s["um_Um"], s["um_Um"], s["Y_W"], s["Y_h"], s["W_yh"], None, None)
    return (s["lamE"] / s["x01"], s["vE_um"], s["vE"], s["um"], s["nut1"] / (s["um"] * s["W"]), s["nut1"] / s["um"],
            s["x01"], None, None)


DATA = json.load(open(Path(__file__).with_name("turbmom_d44_data.json")))["rows"]
DKEY = {"plane_jet": "plane jet", "round_jet": "round jet", "plane_wake": "plane wake", "ml0.0": "ml0",
        "ml0.6": "ml0.6", "ml0.9": "ml0.9", "wall_jet": "wall jet"}


if __name__ == "__main__":
    rows, sol = J["rows"], J["sol"]
    print("D44 T1 / T3 / E3 from the oracle scan (validation/turbmom_d44_oracle.json); beta_R61 = %.6f" % B)
    print("Diagnostic (ledger #55, #57). Intervals: the c (or beta_G) that puts the row inside its band.\n")

    # ---- grids available per row ----
    grids = {}
    for k in ORDER:
        r = rows[k]
        if k.startswith("ml"):
            grids[k] = {"n9601": r["S"], "n4801": J["extra"][k]["S4801"], "richardson": J["extra"][k]["Srich"],
                        "n2401": J["extra"][k]["S2401"]}
        elif k == "wall_jet":
            grids[k] = {"n3601": r["S"], "n1801": J["extra"][k]["S1801"]}
        else:
            grids[k] = {"g1": r["S"]}

    print("== T1: c-interval per row and grid (c = beta / beta_R61; S rises with c on every scan unless marked)")
    T1 = {}
    for k in ORDER:
        cs = rows[k]["c"]
        T1[k] = {}
        parts = []
        for g, S in grids[k].items():
            lo, hi = interp_c(cs, S, BAND[k][0]), interp_c(cs, S, BAND[k][1])
            mono = bool(np.all(np.diff(S) > 0))
            T1[k][g] = (lo, hi)
            parts.append(f"{g} [{fmt(lo)}, {fmt(hi)}]{'' if mono else ' (not monotone)'}")
        S1 = at(cs, grids[k][list(grids[k])[0]], 1.0)
        print(f"   {k:10s} S(c=1) {S1:.4f}  " + "; ".join(parts))

    def intersect(choice):
        lo = max((T1[k][g][0] if T1[k][g][0] is not None else -np.inf) for k, g in choice.items())
        hi = min((T1[k][g][1] if T1[k][g][1] is not None else np.inf) for k, g in choice.items())
        return lo, hi
    prim = {k: list(grids[k])[0] for k in ORDER}
    lo, hi = intersect(prim)
    print(f"\n   primary grids (g1; ML n 9601; wall jet 3601): intersection [{lo:.3f}, {hi:.3f}] -> "
          f"{'NON-EMPTY' if lo <= hi else 'EMPTY'}")
    combos = [dict(zip(ORDER, gs)) for gs in itertools.product(*[list(grids[k]) for k in ORDER])]
    res = [(c, *intersect(c)) for c in combos]
    nonempty = [r for r in res if r[1] <= r[2]]
    print(f"   all grid combinations ({len(res)}): non-empty in {len(nonempty)}")
    for c, a, b in res:
        if any(c[k] in ("richardson", "n4801") for k in ORDER if k.startswith("ml")) and c["wall_jet"] == "n3601":
            ml = "/".join(c[k] for k in ORDER if k.startswith("ml"))
            if len(set(c[k] for k in ORDER if k.startswith("ml"))) == 1:
                print(f"     ML {ml.split('/')[0]:10s}, wall jet n3601: [{a:.3f}, {b:.3f}] {'non-empty' if a <= b else 'EMPTY'}")
    # which rows bind
    lows = sorted(((T1[k][prim[k]][0] or -np.inf), k) for k in ORDER)
    highs = sorted(((T1[k][prim[k]][1] or np.inf), k) for k in ORDER)
    print(f"   binding rows (primary): highest lower bound {lows[-1][1]} ({lows[-1][0]:.3f}), "
          f"lowest upper bound {highs[0][1]} ({highs[0][0]:.3f})")
    print(f"   T1 PASS on the passing rows alone (plane jet, plane wake): "
          f"[{max(T1[k][prim[k]][0] for k in PASSING):.3f}, {min(T1[k][prim[k]][1] for k in PASSING):.3f}]")

    print("\n== E3: g = d ln S / d ln beta near c = 1; the loop gain is INFERRED as g/(2 + g) (exact only at fixed Pi);")
    print("   direct phi/2 = (1/2) d ln S / d ln(lambda_E/W) on the same scan points; Pi drift d ln Pi / d ln beta with")
    print("   Pi = (lambda_E/W) / (c beta_R61 sqrt(S)). Wall jet: no exact similarity (E1), so E3 is not exact there;")
    print("   its scan starts at c = 1, so its difference is one-sided (c 1.00-1.15); the others are centred on the neighbouring scan points")
    E3 = {}
    for k in ORDER:
        cs = np.array(rows[k]["c"], float); S = np.array(grids[k][prim[k]], float)
        lam = np.array([internals(k, s_)[0] for s_ in sol[k]], float)
        i = int(np.argmin(np.abs(cs - 1.0)))
        j0, j1 = max(i - 1, 0), min(i + 1, len(cs) - 1)
        g = float(np.log(S[j1] / S[j0]) / np.log(cs[j1] / cs[j0]))
        phi2 = float(0.5 * np.log(S[j1] / S[j0]) / np.log(lam[j1] / lam[j0]))
        Pi = lam / (cs * B * np.sqrt(S))
        dPi = float(np.log(Pi[j1] / Pi[j0]) / np.log(cs[j1] / cs[j0]))
        side = "one-sided" if j0 == i else "centred"
        gtop = float(np.log(S[-1] / S[-2]) / np.log(cs[-1] / cs[-2]))
        E3[k] = dict(g=g, inferred=g / (2 + g), direct=phi2, dlnPi=dPi, g_top=gtop)
        print(f"   {k:10s} g {g:5.2f} ({side}, c {cs[j0]:.2f}-{cs[j1]:.2f})  inferred phi/2 {g / (2 + g):.2f}  "
              f"direct phi/2 {phi2:.3f}  d ln Pi/d ln beta {dPi:+.3f}  top of scan (c {cs[-2]:.2f}-{cs[-1]:.2f}) g {gtop:.3f}")

    print("\n== R61's own internals at c = 1 (primary grid)")
    print("   row         lambda_E/W  v_E/u_m  v_E/U_s  u_m/U_s  W/y_1/2  Y_W      Y_h      (ML: low front lambda/W, v_E/u_m)")
    for k in ORDER:
        cs = rows[k]["c"]; i = int(np.argmin(np.abs(np.array(cs) - 1.0)))
        v = internals(k, sol[k][i])
        print(f"   {k:10s}  {v[0]:.4f}      {v[1]:.4f}   {v[2]:.4f}   {v[3]:.4f}   {v[6]:.3f}    {v[4]:.4f}   {v[5]:.4f}"
              + (f"   (low {v[7]:.4f}, {v[8]:.4f})" if v[7] is not None else ""))

    print("\n== Term by term at matched S: R61 (oracle solution at the band edge) / data (committed shapes, same S;")
    print("   wall jet: mean of the three EKP stations). A ratio 1 means the term is right at that rate.")
    print("   row         S edge  W/y_1/2      v_E/U_s      u_m/U_s      v_E/u_m      Y_h = nu_t(y_1/2)/(u_m y_1/2)")
    TERMS = {}
    for k in ORDER:
        cs = rows[k]["c"]; S = grids[k][prim[k]]
        vals = [internals(k, s) for s in sol[k]]
        d = DATA[DKEY[k]]
        for e, tgt in enumerate(BAND[k]):
            c = interp_c(cs, S, tgt)
            if c is None:
                print(f"   {k:10s}  {tgt:.3f}  (band edge outside the scan)")
                continue
            m = {nm: at(cs, [v[i] for v in vals], c) for nm, i in (("W", 6), ("vE", 2), ("um", 3), ("G1", 1), ("Yh", 5))}
            if k == "wall_jet":
                dd = {nm: float(np.mean([q[key] for q in d])) for nm, key in (("W", "W"), ("vE", "vE"), ("um", "um"),
                                                                               ("G1", "G1"), ("Yh", "Y_h"))}
            else:
                q = d[0] if e == 0 else d[2]
                dd = dict(W=q["W"], vE=q["vE"], um=q["um"], G1=q["G1"], Yh=q["Y_h"])
            rr = {nm: m[nm] / dd[nm] for nm in m}
            TERMS[f"{k}@{tgt}"] = rr
            print(f"   {k:10s}  {tgt:.3f}  " + "  ".join(f"{m[nm]:.3f}/{dd[nm]:.3f}={rr[nm]:.2f}" for nm in
                                                   ("W", "vE", "um", "G1", "Yh")))

    print("\n== T3: beta_G = (lambda_E/W)_req / G at the band edges (oracle solution), primary grids")
    T3 = {}
    for gi, gname in ((1, "G1 = v_E/u_m (R61)"), (2, "G2 = v_E/U_s"), (3, "G3 = u_m/U_s"), (None, "G = 1 (lambda_E = beta W)")):
        ivs = {}
        for k in ORDER:
            cs = rows[k]["c"]; S = grids[k][prim[k]]
            vals = [internals(k, s) for s in sol[k]]
            bG = [v[0] / (v[gi] if gi else 1.0) for v in vals]
            ends = []
            for tgt in BAND[k]:
                c = interp_c(cs, S, tgt)
                ends.append(None if c is None else at(cs, bG, c))
            ivs[k] = ends
        lo = max(e[0] for e in ivs.values() if e[0] is not None)
        hi = min(e[1] for e in ivs.values() if e[1] is not None)
        missing = [k for k, e in ivs.items() if e[0] is None or e[1] is None]
        T3[gname] = dict(iv=ivs, lo=lo, hi=hi)
        print(f"   {gname:28s} " + "  ".join(f"{k} [{fmt(e[0])}, {fmt(e[1])}]" for k, e in ivs.items()))
        print(f"   {'':28s} intersection [{lo:.3f}, {hi:.3f}] -> {'NON-EMPTY' if lo <= hi else 'EMPTY'}"
              + (f" (band edge outside the scan for: {', '.join(missing)})" if missing else ""))
    json.dump(dict(T1={k: {g: list(v) for g, v in d.items()} for k, d in T1.items()}, E3=E3, TERMS=TERMS,
                   T3={k: dict(lo=v["lo"], hi=v["hi"]) for k, v in T3.items()}),
              open(Path(__file__).with_suffix(".json"), "w"), indent=1, default=float)
