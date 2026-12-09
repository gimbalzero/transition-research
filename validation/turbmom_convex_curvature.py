"""Result 46: an effective rotation number for strong convex curvature (Result 38 rule, a and m frozen).

QUESTION
--------
Result 38's stabilised-side factor G = (1 + a X)^(-m), a = 1.213, m = 1.166 (fitted on 14 rotating-channel
rows), with X = 2 |Omega_s| d / u_tau,w and Omega_s = U/r for curvature, transfers to mild curvature
(r_c/gap >= 20) but under-predicts convex friction by up to 22% at r_c/gap 3-10 and 22-39% at r_c = gap.
Is there a definition of X for curvature, fixed before solving, that (a) is exactly the rotating-channel X,
(b) is Result 38 for mild curvature, and (c) fixes strong convex curvature with a, m frozen?

CANDIDATES (fixed before any strong-curvature solve; at most two; written into the report first)
----------------------------------------------------------------------------------------------
Not taken: (i) a Rayleigh-discriminant / angular-momentum-gradient rate. Locally it carries no new
information: Phi = (2U/r^2) d(rU)/dr = 2 Omega_s (g + 2 Omega_s) with g = dU/dr - U/r, so Phi/g^2 = B(1 + B)
= Bradshaw's Ri exactly, and the rate Omega solving Phi = 2 Omega (g + 2 Omega) is U/r again. Any other
rate built from Phi alone (e.g. sqrt(Phi)/2) depends on the shear in the rotating channel and so is not
the rotating-channel X (requirement a).
C1 "region" (type ii, non-local over the wall's ownership region):
    X = 2 |<Omega_s>_w| d / u_tau,w,   <Omega_s>_w = (1/delta_w) int_0^delta_w Omega_s dy,
    the y-average of U/r over the stress region owned by wall w (wall to zero-stress surface, Result 32).
    Exactly the rotating-channel X (Omega_s uniform). For curvature it is a different weighting from
    Result 38 (larger near the wall, smaller near the zero-stress surface), at any r_c, so requirement (b)
    is only approximate and is tested on the mild sets.
C2 "cap" (type iii):
    X = min(X_local, 12) for streamline curvature only; X_local as in Result 38. 12 is where Result 29
    found the stabilised-side collapse of curved flows break away from that of the rotating channel
    (curved flows recover friction, the rotating channel laminarises). System rotation is not capped
    (the rotating channel continues to its laminar floor, Result 29b), so (a) holds by construction;
    (b) holds exactly wherever X_local < 12, checked on the mild sets.
Everything else is Result 38 unchanged (beta = 2.299, marginal cap with nu_t >= 0, a = 1.213, m = 1.166,
same grid n = 1500, same convergence test). No constant is fitted here.
Data: Brethouwer 2017 rotating channel (32 rows, Ro > 0), Porpora 2026 (25), Soldati 2025 (18),
Moser & Moin 1987 (1), Orlandi 2025 azimuthal annuli (18).

    python validation/turbmom_convex_curvature.py      -> .log
"""
import sys
import time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.rotcurv import solve, A_STAB, M_STAB, X_CAP
from turbmom.data import _numeric_rows
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
MODES = ("local", "region", "cap")


def pct(e):
    return f"{100 * e:+6.1f}%"


def rotating():
    BR = _numeric_rows(DATA / "rotating_channel_dns" / "brethouwer2017_table1.dat")
    return [(Reb, Ro, Ru, Rs) for Reb, Ro, Rt, Ru, Rs in BR if Ro > 0]


def curved_sets():
    PC = []
    for Rn in (40, 20, 10, 6, 3):
        for Re in (5000, 10000, 20000, 40000, 87000):
            arr = _numeric_rows(DATA / "curved_channel_dns" / f"R{Rn}_Re{Re}_stats_out.dat")
            Rc = 40.5 if Rn == 40 else float(Rn)
            PC.append((f"Porpora R{Rc:g} Re{Re}", Rc, Re, abs(arr[0, 9]) / Re, abs(arr[-1, 9]) / Re))
    S = [(f"Soldati R{rc:g} Re{Re:.0f}", rc, Re, (Ri / (Re / 2)) ** 2, (Ro / (Re / 2)) ** 2)
         for rc, Re, Ri, Ro in _numeric_rows(DATA / "curved_channel_dns" / "soldati2025_table1.dat")]
    M = [("Moser-Moin", 39.5, 5200.0, (155 / 2600) ** 2, (180 / 2600) ** 2)]
    O = [(f"Orlandi ri={ri:g}", ri + 0.5, Rb, Ci / 2, Co / 2)
         for ri, al, Rb, Ci, Co in _numeric_rows(DATA / "annulus_dns" / "orlandi2025_azimuthal.dat")]
    return [("porpora", PC), ("soldati", S), ("moser", M), ("orlandi", O)]


def group(set_, Rc, Re):
    """Report groups (as in Result 38)."""
    if set_ == "porpora":
        if Re == 5000 or (Re == 10000 and Rc <= 10):
            return "Porpora low Re (Re_b 5000; 10000 at r_c/gap <= 10)"
        if Rc >= 20:
            return "Porpora r_c/gap 20-40.5, Re_b >= 10000"
        if Rc == 10:
            return "Porpora r_c/gap 10, Re_b >= 20000"
        return "Porpora r_c/gap 3-6, Re_b >= 20000"
    if set_ == "soldati":
        if Rc > 2:
            return "Soldati R40, Re_b >= 7500" if Re >= 7500 else "Soldati R40, Re_b 3000-5000"
        return "Soldati R1 (r_c = gap)"
    if set_ == "moser":
        return "Moser & Moin"
    ri = Rc - 0.5
    if ri >= 40:
        return "Orlandi r_i/gap 40-95.5"
    if ri >= 1.5:
        return "Orlandi r_i/gap 1.5-24.5"
    return "Orlandi r_i/gap <= 1"


if __name__ == "__main__":
    t0 = time.time()
    C = (A_STAB, M_STAB)
    L = ["Result 46: effective rotation number for curvature (rule fixed in advance: see docstring).",
         f"a = {A_STAB}, m = {M_STAB} frozen (Result 38). X_cap = {X_CAP} (curvature only).",
         "Errors in wall friction tau_w, model/DNS - 1. Modes: local = Result 38; region = C1; cap = C2.", ""]

    # 1. rotating channel: all three modes must agree
    L += ["== Brethouwer 2017 rotating channel, Ro > 0 (32 rows): unstable / stable wall error per mode",
          "Re_b   Ro   | local: unst  stab | region: unst  stab | cap: unst  stab | max |diff| vs local"]
    rot_dmax = 0.0
    rot_err = {m: [] for m in MODES}
    for Reb, Ro, Ru, Rs in rotating():
        row = {}
        for m in MODES:
            tu, ts, cv = solve(("rot", Ro), Reb, "R38", C, x_mode=m)
            row[m] = (tu * Reb**2 / Ru**2 - 1, ts * Reb**2 / Rs**2 - 1)
            rot_err[m].append(row[m])
        dm = max(abs(row[m][k] - row["local"][k]) for m in MODES for k in (0, 1))
        rot_dmax = max(rot_dmax, dm)
        L.append(f"{Reb:6.0f} {Ro:4.2f} | " + " | ".join(f"{pct(row[m][0])} {pct(row[m][1])}" for m in MODES)
                 + f" | {dm:.1e}")
        print(L[-1], flush=True)
    L.append(f"max |difference| from Result 38 over all rotating rows and both walls: {rot_dmax:.2e}")

    # 2. curved sets
    stats = {}
    groups = {}
    for set_, cases in curved_sets():
        L += ["", f"== {set_}",
              "case                  | convex: local  region  cap   B0 | concave: local  region  cap   B0 | "
              "max X_local(stab) | conv"]
        for name, Rc, Re, ti, to in cases:
            res = {}
            conv = True
            for m in MODES:
                i, o, cv, p = solve(("curv", Rc), Re, "R38", C, x_mode=m, return_profile=True)
                res[m] = (i / ti - 1, o / to - 1)
                conv &= cv
                if m == "local":
                    Xmax = p["X"][p["stab"]].max() if p["stab"].any() else 0.0
            i, o, cv = solve(("curv", Rc), Re, "B0", C)
            res["B0"] = (i / ti - 1, o / to - 1)
            g = group(set_, Rc, Re)
            for m in res:
                for k, w in ((0, "convex"), (1, "concave")):
                    stats.setdefault((set_, w, m), []).append(res[m][k])
                    groups.setdefault((g, w, m), []).append(res[m][k])
            groups.setdefault((g, "Xmax", ""), []).append(Xmax)
            L.append(f"{name:21s} | " + " ".join(pct(res[m][0]) for m in (*MODES, "B0")) + " | "
                     + " ".join(pct(res[m][1]) for m in (*MODES, "B0")) + f" | {Xmax:6.1f} | "
                     + ("ok" if conv else "NOT CONVERGED (>0.5% cycle)"))
            print(L[-1], flush=True)

    L += ["", "== GROUPS: range of tau_w error (min to max), per mode",
          "group | wall | local | region (C1) | cap (C2) | B0 | max X_local"]
    seen = []
    for (g, w, m) in groups:
        if g not in seen and w != "Xmax":
            seen.append(g)
    for g in seen:
        n = len(groups[(g, "convex", "local")])
        for w in ("convex", "concave"):
            rng = lambda v: f"{100*min(v):+5.1f}% to {100*max(v):+5.1f}%"
            L.append(f"{g} ({n}) | {w} | " + " | ".join(rng(groups[(g, w, m)]) for m in (*MODES, "B0"))
                     + f" | {max(groups[(g, 'Xmax', '')]):.1f}")
    L += ["", "== SUMMARY: median |err| / max |err| / n within +-10%"]
    f = lambda e: (f"{100*np.median(np.abs(e)):5.1f}% / {100*np.max(np.abs(e)):5.1f}% / "
                   f"{int(np.sum(np.abs(np.array(e)) <= 0.10)):2d} of {len(e)}")
    for m in MODES:
        e = np.array(rot_err[m])
        L.append(f"rotating  unstable {m:6s}: {f(e[:, 0])}")
        L.append(f"rotating  stable   {m:6s}: {f(e[:, 1])}")
    for set_ in ("porpora", "soldati", "moser", "orlandi"):
        for w in ("convex", "concave"):
            for m in (*MODES, "B0"):
                L.append(f"{set_:8s} {w:8s} {m:6s}: {f(stats[(set_, w, m)])}")
    L.append(f"(run time {time.time() - t0:.0f} s)")
    print("\n".join(L[-40:]))
    Path(__file__).with_suffix(".log").write_text("\n".join(L) + "\n")
