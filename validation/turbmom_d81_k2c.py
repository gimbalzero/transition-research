"""D81 K2c decision (reports/turbmom_derivations.md, D81 §10-§10.4; judged SOUND WITH LIMITS, judge/D81_derivation_rev11.md).

Reads the job files data/d81_k2c/<job>.npz written by tools/d81_k2c_run.py and applies the frozen procedure of §10.2
as amended by §10.3, with the reporting duties of §10.4. Written and committed before any job finished. Prints
"PENDING" for missing jobs and draws no verdict until all are present.

Rows: Couette Re_tau 509.5 (x = e, band [-3, +3] %), channel Re_tau 2000 (x = Delta = e - e_1D, band [-1, +1] point).
Per row, D81 jobs J0 (R2, seed a, dt0), Jh (R2, a, dt0/2), Jb (R2, b, dt0), Jg (R1, a, dt0).
  x* = x(Jh); E_t = |x(J0) - x(Jh)|; U = 2 SE(Jh) + E_t; tol(p, q) = 0.02 max(|x_p|, |x_q|, 1) + 2 sqrt(SE_p^2 + SE_q^2).
  1. any job bad -> NO VERDICT;
  2. |x(Jb) - x(J0)| <= tol and |x(Jg) - x(J0)| <= tol: x* outside the band by more than U -> FAIL; inside by more than
     U -> PASS; else NO VERDICT (band edge);
  3. otherwise: all four outside on the same side by more than 2 SE_j + E_t -> FAIL ("KILL at R2; grid test failed"
     when the grid test failed); else NO VERDICT.
Decision: any row FAIL -> KILL; both PASS -> SURVIVES K2c (2D-3C, screen-grade); else no verdict.
Control (C0, R2, seed a): |x - x_1D| <= 0.02 point (x_1D = e_1D for Couette, 0 for the channel) and e_1D within 0.5
point of fact 62 (-11.52 %, +3.49 %); otherwise STOP. C1 and the readings carry no criterion.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
DATA = HERE.parents[1] / "data" / "d81_k2c"
ROWS = ("couette", "channel")
BAND = {"couette": (-3.0, 3.0), "channel": (-1.0, 1.0)}
FACT62 = {"couette": -11.52, "channel": 3.49}
JOBS = {"J0": "D81_R2_a", "Jh": "D81_R2_a_h", "Jb": "D81_R2_b", "Jg": "D81_R1_a"}


def load(name):
    p = DATA / f"{name}.npz"
    if not p.exists():
        return None
    with np.load(p) as d:
        r = json.loads(str(d["result"]))
        if "Espec" in d.files:
            n = max(int(d["Espec_n"][0]), 1)
            E = d["Espec"] / n
            r["m_peak"] = int(np.argmax(E[1:]) + 1) if E[1:].max() > 0 else 0
    return r


def tol(p, q):
    return 0.02 * max(abs(p["x"]), abs(q["x"]), 1.0) + 2.0 * np.hypot(p["se"], q["se"])


def out_by(x, band):
    """Positive distance outside the band (negative inside), and the side."""
    lo, hi = band
    if x < lo:
        return lo - x, "below"
    if x > hi:
        return x - hi, "above"
    return -min(x - lo, hi - x), "inside"


def row_outcome(geo, J):
    band = BAND[geo]
    bad = {k: j["bad"] for k, j in J.items() if j.get("bad")}
    if bad:
        return "NO VERDICT", f"bad job(s): {bad}", None
    x0, xh = J["J0"]["x"], J["Jh"]["x"]
    Et = abs(x0 - xh)
    U = 2.0 * J["Jh"]["se"] + Et
    seed_ok = abs(J["Jb"]["x"] - x0) <= tol(J["Jb"], J["J0"])
    grid_ok = abs(J["Jg"]["x"] - x0) <= tol(J["Jg"], J["J0"])
    info = dict(x_star=xh, E_t=Et, U=U, seed_ok=seed_ok, grid_ok=grid_ok,
                seed_diff=J["Jb"]["x"] - x0, seed_tol=tol(J["Jb"], J["J0"]),
                grid_diff=J["Jg"]["x"] - x0, grid_tol=tol(J["Jg"], J["J0"]))
    if seed_ok and grid_ok:
        d, side = out_by(xh, band)
        if d > U:
            return "FAIL", f"rule 2: x* {xh:+.3f} outside the band ({side}) by {d:.3f} > U {U:.3f}", info
        if -d > U:
            return "PASS", f"rule 2: x* {xh:+.3f} inside the band by {-d:.3f} > U {U:.3f}", info
        return "NO VERDICT", f"rule 2: band edge (x* {xh:+.3f}, U {U:.3f})", info
    sides = []
    for k, j in J.items():
        d, side = out_by(j["x"], band)
        sides.append((side, d > 2.0 * j["se"] + Et))
    if all(s[1] for s in sides) and len({s[0] for s in sides}) == 1 and sides[0][0] != "inside":
        note = "KILL at R2; grid test failed" if not grid_ok else "seed test failed"
        return "FAIL", f"rule 3: all four outside ({sides[0][0]}) by more than 2 SE + E_t ({note})", info
    return "NO VERDICT", "rule 3: agreement failed and not all four outside on one side", info


def main():
    print("D81 K2c decision (validation/turbmom_d81_k2c.py; frozen in D81 §10.2-§10.4)")
    allres = {}
    missing = []
    for geo in ROWS:
        for tag in list(JOBS.values()) + ["C1_R1_a", "C0_R2_a"]:
            name = f"{geo}_{tag}"
            r = load(name)
            if r is None:
                missing.append(name)
            allres[name] = r
    print("| job | x | SE | a_v | STEADY | t end | resets | max nu_t/nu_imp | clips | bad | m peak | min eig R/2k | e_1D |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for name, r in allres.items():
        if r is None:
            print(f"| {name} | PENDING |||||||||||| ")
            continue
        g = lambda k, f="{:+.4f}": f.format(r[k]) if isinstance(r.get(k), (int, float)) else str(r.get(k, ""))  # noqa: E731
        print(f"| {name} | {g('x')} | {g('se', '{:.4f}')} | {g('av', '{:.4f}')} | {r.get('steady', '')} | "
              f"{g('t', '{:.1f}')} | {r.get('resets', '')} | {g('max_ratio', '{:.3f}')} | {r.get('clips', '')} | "
              f"{r.get('bad', '')} | {r.get('m_peak', '')} | {g('min_eig_R2k', '{:+.3f}')} | {g('e1d', '{:+.4f}')} |")
    if missing:
        print(f"PENDING: {len(missing)} job(s) missing: {', '.join(missing)}")
        print("No verdict is drawn until every job is present.")
        return 0
    # control
    stop = []
    for geo in ROWS:
        c0 = allres[f"{geo}_C0_R2_a"]
        if c0.get("bad"):
            stop.append(f"{geo} C0 bad: {c0['bad']}")
            continue
        ref = c0["e1d"] if geo == "couette" else 0.0
        ok1 = abs(c0["x"] - ref) <= 0.02
        ok2 = abs(c0["e1d"] - FACT62[geo]) <= 0.5
        print(f"Control C0 {geo}: x {c0['x']:+.4f} vs {ref:+.4f} (|diff| {abs(c0['x'] - ref):.4f} <= 0.02: {ok1}); "
              f"e_1D {c0['e1d']:+.4f} vs fact 62 {FACT62[geo]:+.2f} (within 0.5: {ok2})")
        if not (ok1 and ok2):
            stop.append(f"{geo} C0 control failed")
    if stop:
        print("STOP: " + "; ".join(stop))
        return 1
    outcomes = {}
    for geo in ROWS:
        J = {k: allres[f"{geo}_{v}"] for k, v in JOBS.items()}
        o, why, info = row_outcome(geo, J)
        outcomes[geo] = o
        print(f"Row {geo}: {o}: {why}")
        if info:
            print(f"   x* {info['x_star']:+.4f}, E_t {info['E_t']:.4f}, U {info['U']:.4f}; seed test "
                  f"{info['seed_diff']:+.4f} vs tol {info['seed_tol']:.4f} ({info['seed_ok']}); grid test (R1 - R2) "
                  f"{info['grid_diff']:+.4f} vs tol {info['grid_tol']:.4f} ({info['grid_ok']})")
        av = {k: J[k].get("av") for k in J}
        print(f"   reading a_v (ROLL if >= 0.01): " + ", ".join(f"{k} {v:.4f}" if isinstance(v, float) else f"{k} {v}"
                                                             for k, v in av.items()))
        if geo == "couette" and o == "FAIL" and any(isinstance(v, float) and v < 0.01 for v in av.values()):
            print("   note (§10.4): a_v < 0.01 in this row: the KILL is not read as roll physics; a numerical loss of"
                  " the rolls is possible")
        c1 = allres[f"{geo}_C1_R1_a"]
        print(f"   reading C1 (QCR, fitted reference, R1): x {c1.get('x', float('nan')):+.4f}, a_v {c1.get('av')}, "
              f"bad '{c1.get('bad', '')}'")
    if "FAIL" in outcomes.values():
        verdict = "KILL (" + ", ".join(g for g, o in outcomes.items() if o == "FAIL") + ")"
    elif all(o == "PASS" for o in outcomes.values()):
        verdict = "SURVIVES K2c (2D-3C, screen-grade)"
    else:
        verdict = "NO VERDICT"
    print(f"VERDICT: {verdict}")
    print("Claims limited as in D81 §10.1-§10.4: 2D-3C only; agreement within 2% + 2 SE; time error estimated, not"
          " bounded; grid error not in U; no stability, uniqueness, 3D or law claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
