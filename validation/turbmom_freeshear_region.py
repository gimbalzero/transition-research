"""Result 36: free-shear eddy length stated on the stress region (one sign of shear stress)
instead of edge to edge (Result 18).  src/turbmom/freeshear.py (lam_rule, symmetric_rule,
mixing_layer_rule) and src/turbmom/walljet.py (option outer=...).

Rules, fixed before solving (lam = l / y_1/2; W = width of the free stress region: centre plane
or axis -> turbulent edge for jets and wakes, edge -> edge for the mixing layer, zero-stress
height y0 -> edge for the wall-jet outer layer; edges at c = 1.118 x the 1% point; H(a, b) =
d_a d_b/(d_a + d_b); round jet keeps the pipe axis factor (r/R_edge)^0.352, also shown without):
  edges    kappa H(two turbulent edges)                        Result 18 baseline
  region   kappa H(the region's own two boundaries)            eddies do not cross a zero-stress surface
  cap      kappa min(H(edges), W/4)                            no eddy larger than the largest harmonic
                                                               eddy its stress region holds
  uniform  (kappa/4) W                                         Prandtl's uniform length, at the cap value
  stress   kappa H(edges) (tau/tau_max,region)^p, p = 0.639    the wall flows' stress factor, normalised
                                                               by the region's own peak stress
Zero new constants: kappa = 0.401, c = 1.118, p = 0.639, q = 0.352 frozen from wall flows.
One-constant variant: each rule's overall factor fitted on ONE designated case, the mixing layer
at U2/U1 = 0.6, S = 0.069 (Bell & Mehta), designated before any other case was solved.  The
similarity equations depend only on sqrt(S)/lambda, so for the free flows the fitted factor
rescales every S exactly by the same number; the wall jet (whose inner layer is unchanged) is
re-marched with the fitted constant.

Measured S: plane jet 0.10-0.11, round jet 0.086-0.102, plane wake 0.075-0.103 (body dependent),
mixing layer 0.06-0.11 (0.069 at r = 0.6), wall jet 0.073-0.081 with y_m/y_1/2 = 0.13-0.17.
    python validation/turbmom_freeshear_region.py -> .log  (about 10 minutes on 4 cores)
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.freeshear import symmetric_rule, mixing_layer_rule, KAPPA
from turbmom import walljet

RULES = ["edges", "region", "cap", "uniform", "stress"]
FLOWS = [("plane_jet", 0.0, "plane jet"), ("round_jet", 0.352, "round jet (q=0.352)"),
         ("round_jet", 0.0, "round jet (q=0)"), ("plane_wake", 0.0, "plane wake")]
MEAS = {"plane jet": (0.10, 0.11), "round jet (q=0.352)": (0.086, 0.102), "round jet (q=0)": (0.086, 0.102),
        "plane wake": (0.075, 0.103), "mixing layer r=0.6": (0.06, 0.11), "wall jet": (0.073, 0.081)}
S_DESIGNATED = 0.069


def err(name, S):
    lo, hi = MEAS[name]
    return 0.0 if lo <= S <= hi else 100 * (S / hi - 1 if S > hi else S / lo - 1)


def job_sym(a):
    rule, kind, q = a
    return a, symmetric_rule(kind, rule, q=q)["S"]


def job_ml(a):
    rule, r = a
    return a, mixing_layer_rule(rule, r)["S"]


def job_wj(a):
    outer, alpha, dxf = a
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
    h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80, outer=outer, alpha=alpha)
    x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
    M = np.array([b["M"] for b in h])
    ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))      # momentum must not grow (march sane)
    return a, dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=h[-1]["ym"] / h[-1]["yh"], ok=ok)


if __name__ == "__main__":
    lines = []
    def emit(s=""):
        lines.append(s); print(s, flush=True)
    with Pool(4) as pool:
        sym = dict(pool.map(job_sym, [(r, k, q) for r in RULES for k, q, _ in FLOWS]))
        ml = dict(pool.map(job_ml, [(r, rr) for r in RULES for rr in (0.0, 0.6, 0.9)]))
    S = {r: {lab: sym[(r, k, q)] for k, q, lab in FLOWS} for r in RULES}
    for r in RULES:
        S[r]["mixing layer r=0.6"] = ml[(r, 0.6)]
    fac2 = {r: S_DESIGNATED / S[r]["mixing layer r=0.6"] for r in RULES}

    # wall jet: zero-constant and mixing-layer-fitted constants
    kf = {r: KAPPA * np.sqrt(fac2[r]) for r in RULES}
    wj_cases = [(None, None), ("region", None), ("cap", None), ("uniform", None), ("stress", None),
                ("region", kf["region"]), ("cap", kf["cap"]), ("uniform", KAPPA / 4 * np.sqrt(fac2["uniform"])),
                ("stress", kf["stress"])]
    with Pool(4) as pool:
        wj = dict(pool.map(job_wj, [(o, a, d) for o, a in wj_cases for d in (0.01, 0.005)]))

    names = [lab for _, _, lab in FLOWS] + ["mixing layer r=0.6", "wall jet"]
    def wjS(o, a):
        w = wj[(o, a, 0.005)]
        return w["S"] if w["ok"] else np.nan

    emit("Mixing layer S at U2/U1 = 0 / 0.6 / 0.9 (independence of the velocity ratio):")
    for r in RULES:
        emit(f"  {r:8s} " + " / ".join(f"{ml[(r, rr)]:.4f}" for rr in (0.0, 0.6, 0.9)))
    for title, scale, wjc in (("ZERO NEW CONSTANTS (kappa, c, p, q frozen from wall flows)", {r: 1.0 for r in RULES},
                               {"edges": (None, None), **{r: (r, None) for r in RULES[1:]}}),
                              (f"ONE CONSTANT, fitted on the mixing layer r = 0.6 (S = {S_DESIGNATED})", fac2,
                               {"edges": None, "region": ("region", kf["region"]), "cap": ("cap", kf["cap"]),
                                "uniform": ("uniform", KAPPA / 4 * np.sqrt(fac2["uniform"])),
                                "stress": ("stress", kf["stress"])})):
        emit(); emit(title)
        emit("predicted S (error outside the measured range)")
        emit(f"{'flow':22s}{'measured':>12s}" + "".join(f"{r:>17s}" for r in RULES))
        for n in names:
            row = f"{n:22s}{MEAS[n][0]:.3f}-{MEAS[n][1]:.3f}"
            for r in RULES:
                if n == "wall jet":
                    c = wjc[r]
                    if c is None:
                        row += f"{'not run':>17s}"; continue
                    s = wjS(*c)
                else:
                    s = S[r][n] * scale[r]
                row += f"{'march fails':>17s}" if not np.isfinite(s) else f"{s:9.4f} ({err(n, s):+5.0f}%)"
            emit(row)
        if title.startswith("ONE"):
            emit("fitted factor on the length: " + ", ".join(f"{r} {np.sqrt(fac2[r]):.3f}" for r in RULES))

    emit(); emit("Length factor each flow needs, sqrt(S_measured_mid / S_predicted), zero-constant rules")
    emit("(a single-constant rule works only if this column is the same number for every flow):")
    emit(f"{'flow':22s}" + "".join(f"{r:>9s}" for r in RULES))
    for n in names:
        mid = 0.5 * sum(MEAS[n]); row = f"{n:22s}"
        for r in RULES:
            s = wjS(*({"edges": (None, None)}.get(r, (r, None)))) if n == "wall jet" else S[r][n]
            row += f"{np.sqrt(mid / s):9.2f}" if np.isfinite(s) else f"{'fail':>9s}"
        emit(row)
    emit(); emit("Rule-independent ratios (measured: wake/plane jet 0.71-0.98, round/plane jet 0.82-1.0):")
    for r in RULES:
        emit(f"  {r:8s} wake/plane jet {S[r]['plane wake'] / S[r]['plane jet']:.2f}   round/plane jet "
             f"{S[r]['round jet (q=0.352)'] / S[r]['plane jet']:.2f} (q=0.352), {S[r]['round jet (q=0)'] / S[r]['plane jet']:.2f} (q=0)")
    emit(); emit("Wall jet march detail (S = dy_1/2/dx; y_m/y_1/2 measured 0.13-0.17; 'ok' = momentum not growing):")
    emit(f"{'outer rule':10s} {'const':>7s}   dx=0.01: S     y_m/y_1/2 ok   dx=0.005: S    y_m/y_1/2 ok")
    for o, a in wj_cases:
        w1, w2 = wj[(o, a, 0.01)], wj[(o, a, 0.005)]
        emit(f"{str(o or 'principle'):10s} {('%.4f' % a) if a else 'frozen':>7s}   {w1['S']:8.4f}   {w1['ym']:.3f}   {str(w1['ok'])[0]}"
             f"     {w2['S']:8.4f}   {w2['ym']:.3f}   {str(w2['ok'])[0]}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
