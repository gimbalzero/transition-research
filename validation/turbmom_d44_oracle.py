"""D44 assumption test T1/T3 (oracle; diagnostic, never evidence for a law): how far must Result 61's front constant
beta move, row by row, for each free-shear row to reach its band, and does one beta (or one beta under another
reading of the front displacement, lambda_E / W = beta * G) serve every row?

Ledger assumptions named: #55 (one beta for every front-owned region; R61's lambda_E = beta v_E W / u_m) and #57
(the required front displacement is a function of one mean-flow group G). See reports/turbmom_derivations.md, D44.

What is run: Result 61's own solvers exactly as the scorecard calls them for model 'r61' (src/turbmom/scorecard.py),
with the single input beta replaced by c * beta_R61 (c a scan factor). Nothing in the rule, its constants or any
default is changed; no new law is solved. beta_R61 = 0.390604 is fixed on the ZPG boundary layer (R52/R61).
  similarity rows   unify.symmetric(kind, c beta, tau_ref 'work', r60, geometric W, axis 'production');
                    scan on g1 (max_step 2e-3, nxi 6000), check on g2 (1e-3, 12000) at two c.
                    plane jet relax 0.5, plane wake and round jet relax 0.2, 300 iterates (the scorecard's); the
                    round jet has no fixed point (R61 grid check: period-4 cycle), so the last iterate is reported
                    with the min-max of the last 10 iterates as its numerical spread.
  mixing layers     unify.mixing_layer(c beta, r, tau_ref 'work', n, r60=False) (Result 52's layer = R61's),
                    n 2401 / 4801 / 9601; first-order Richardson limit 2 S(9601) - S(4801) as the grid estimate.
  wall jet          walljet.march as the scorecard's r61 job on the resolved outer grid (274 points below y = 2000,
                    1801 / 3601 points above), dx_frac 0.005 (validation/turbmom_r61_gridcheck_common.py).

Declared before computing (D44 section 6):
  T1 pass (one beta serves R61's own statement): the intersection over the seven rows (plane jet, round jet, plane
     wake, mixing layer r = 0 / 0.6 / 0.9, wall jet S) of the c-intervals that put each row inside its band is
     non-empty, on both grids of each row.
  T3 pass for a group G: the intersection over the seven rows of the beta_G-intervals is non-empty, where
     beta_G = (lambda_E / W)_req / G evaluated on the oracle solution at the band edges.

    python validation/turbmom_d44_oracle.py > validation/turbmom_d44_oracle.log
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402  (also puts src/ on the path)
from turbmom import unify, walljet  # noqa: E402

B = C.BETA
G = {"g1": (2e-3, 6000), "g2": (1e-3, 12000)}
C_SYM = (0.85, 0.95, 1.00, 1.05, 1.10, 1.20, 1.35, 1.50)
C_SYM_G2 = (1.00, 1.10)
C_ML = (0.95, 1.00, 1.03, 1.06, 1.10, 1.15, 1.20, 1.30)
ML_R, ML_N = (0.0, 0.6, 0.9), (2401, 4801, 9601)
C_WJ = (1.00, 1.15, 1.30, 1.50, 1.75)
WJ_N = (1801, 3601)
BAND = {"plane_jet": (0.100, 0.110), "round_jet": (0.086, 0.102), "plane_wake": (0.060, 0.105),
        "ml": (0.06, 0.11), "wall_jet": (0.073, 0.081)}
RELAX = {"plane_jet": (0.5, 300), "plane_wake": (0.2, 300), "round_jet": (0.2, 300)}


def sym_job(kind, c, g):
    relax, iters = RELAX[kind]
    r = unify.symmetric(kind, c * B, tau_ref="work", relax=relax, iters=iters, r60=True, W_measure="geometric",
                        axis="production", max_step=G[g][0], nxi=G[g][1])
    hist = np.array(r["S_last"])
    xi, f, ws = r["xi"], r["f"], r["ws"]
    fp = np.gradient(f, xi)
    S = float(r["S"])
    um = float(np.sqrt(S * r["w_max"]))
    out = dict(kind=kind, c=c, g=g, S=S, conv=bool(r["converged"]), it=int(r["iters"]), Smin=float(hist.min()),
               Smax=float(hist.max()), x01=float(r["x01"]), lamE=float(r["lamE"]), Yv=float(r["Yv"]),
               vE=float(r["vE"]), um=um, vE_um=float(r["vE_um"]), w_max=float(r["w_max"]), W=float(r["W"]),
               xi_star=float(r["xi_star"]))
    # half-width quantities (xi = 1): w(1), |f'(1)|, l(1), nu_t(1) in U_s y_1/2 units
    w1, fp1 = float(np.interp(1.0, xi, ws)), float(abs(np.interp(1.0, xi, fp)))
    out.update(w1=w1, fp1=fp1, l1=float(np.sqrt(S * w1) / fp1), nut1=float(S * w1 / fp1))
    # axisymmetric stretching ratio at the half-width, |V/r| / |dU/dr| (exact similarity continuity; 0 if planar)
    if kind == "round_jet":
        Gint = float(np.interp(1.0, xi, np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] * xi[1:] + f[:-1] * xi[:-1])
                                                                          * np.diff(xi))])))
        out["stretch"] = float(S * abs(Gint - float(np.interp(1.0, xi, f))) / fp1)
    else:
        out["stretch"] = 0.0
    return out


def ml_job(r, c, n):
    q = unify.mixing_layer(c * B, r, tau_ref="work", n=n, r60=False)
    eta, u = q["eta"], q["u"]
    g = (u - r) / (1 - r)
    du = np.gradient(u, eta)
    F = np.concatenate([[0], np.cumsum(0.5 * (u[1:] + u[:-1]) * np.diff(eta))])
    F -= F[n // 2]
    tau = np.abs(-np.concatenate([[0], np.cumsum(0.5 * (F[1:] * du[1:] + F[:-1] * du[:-1]) * np.diff(eta))]))
    lo1, hi1 = np.interp(0.01, g, eta), np.interp(0.99, g, eta)
    inside = (eta > lo1) & (eta < hi1)
    tmax = float(tau[inside].max())
    um = np.sqrt(tmax)
    vE_hi, vE_lo = float(np.interp(hi1, eta, F)), -float(np.interp(lo1, eta, F))
    W = hi1 - lo1
    y01, y09 = np.interp(0.1, g, eta), np.interp(0.9, g, eta)
    kp = int(np.argmax(np.where(inside, tau, 0.0)))
    nut_c = float(tau[kp] / max(du[kp], 1e-30))          # nu_t at the stress peak (exact balance stress / shear)
    return dict(kind="ml", r=r, c=c, n=n, S=float(q["S"]), conv=bool(q["converged"]), it=int(q["iters"]),
                Y_W=nut_c / (float(um) * float(W)), Y_h=nut_c / (float(um) * 0.5 * float(y09 - y01)),
                lamW_hi=float(q["lamE_hi"]), lamW_lo=float(q["lamE_lo"]), vE_um_hi=float(q["vE_um_hi"]),
                vE_um_lo=float(q["vE_um_lo"]), vE_hi=vE_hi, vE_lo=vE_lo, um=float(um), W=float(W),
                W_y=float(W / (y09 - y01)), dU=1 - r)


def wj_job(c, n_out):
    y = C.grid(274, n_out)
    h, fin = walljet.march(y, C.inflow(y), 6e5, dx_frac=0.005, nrec=80, r52_beta=c * B, ufloor=1e-2,
                           r60=True, r60_geometric=True)
    x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
    u, nut = fin["u"], fin["nut"]
    um_vel = float(u.max())
    im = int(np.argmax(u))
    st = np.abs(nut * np.gradient(u, y))
    tmax_out = float(st[im:].max())
    yh1 = walljet.edge(y, u, 0.5)[0]
    nut_h = float(np.interp(yh1, y, nut))
    return dict(kind="wall_jet", c=c, n_out=n_out, S=float(np.polyfit(x[k], yh[k], 1)[0]),
                ym=float(h[-1]["ym"] / h[-1]["yh"]), lamW=float(h[-1]["lamE"] / h[-1]["W"]),
                vE_um=float(h[-1]["vE_um"]), guard=bool(h[-1]["guard"]), W_yh=float(h[-1]["W"] / h[-1]["yh"]),
                um_Um=float(np.sqrt(tmax_out) / um_vel),
                Y_W=nut_h / (np.sqrt(tmax_out) * float(h[-1]["W"])), Y_h=nut_h / (np.sqrt(tmax_out) * yh1))


def job(*a):
    if a[0] == "sym":
        return sym_job(*a[1:])
    if a[0] == "ml":
        return ml_job(*a[1:])
    return wj_job(*a[1:])


JOBS = ([("wj", c, n) for c in C_WJ for n in WJ_N]
        + [("sym", k, c, "g1") for k in ("round_jet", "plane_wake", "plane_jet") for c in C_SYM]
        + [("sym", k, c, "g2") for k in ("round_jet", "plane_wake", "plane_jet") for c in C_SYM_G2]
        + [("ml", r, c, n) for n in (9601, 4801, 2401) for r in ML_R for c in C_ML])


def interp_c(cs, Ss, target):
    """c at which S reaches target, linear in (ln c, ln S) between the bracketing scan points; None if not bracketed.
    Requires S increasing with c over the bracket (checked)."""
    cs, Ss = np.asarray(cs, float), np.asarray(Ss, float)
    for i in range(len(cs) - 1):
        a, b = Ss[i], Ss[i + 1]
        if (a - target) * (b - target) <= 0 and a != b:
            t = (np.log(target) - np.log(a)) / (np.log(b) - np.log(a))
            return float(np.exp(np.log(cs[i]) + t * (np.log(cs[i + 1]) - np.log(cs[i]))))
    return None


def interp_at(cs, vals, c):
    return float(np.interp(np.log(c), np.log(np.asarray(cs, float)), np.asarray(vals, float)))


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    out = C.pool_map(job, JOBS, procs=4)
    R = {j: o for j, o in zip(JOBS, out)}
    res = {"beta_R61": B, "rows": {}}
    print("D44 oracle: Result 61's solvers with beta -> c * beta_R61 (beta_R61 = %.6f, fixed on the ZPG layer)" % B)
    print("Assumption test (diagnostic). Ledger #55 (one beta), #57 (one group). No law is solved.\n")

    rows = {}
    # ---- similarity rows ----
    for k in ("plane_jet", "round_jet", "plane_wake"):
        print(f"== {k}  band {BAND[k][0]:.3f}-{BAND[k][1]:.3f}")
        print("   c      S(g1)    [min-max of last 10]  conv  x01    lamE/x01  vE/um   um/Us   vE/Us   nut(1)/(Us y½)  l(1)/y½")
        sc = []
        for c in C_SYM:
            o = R[("sym", k, c, "g1")]
            sc.append(o)
            print(f"   {c:4.2f}  {o['S']:.5f}  [{o['Smin']:.5f}-{o['Smax']:.5f}]  {str(o['conv'])[0]}  {o['x01']:.4f}  "
                  f"{o['lamE'] / o['x01']:.4f}   {o['vE_um']:.4f}  {o['um']:.4f}  {o['vE']:.5f}  {o['nut1']:.5f}        {o['l1']:.4f}")
        for c in C_SYM_G2:
            o2, o1 = R[("sym", k, c, "g2")], R[("sym", k, c, "g1")]
            print(f"   g2 check c {c:4.2f}: S g2 {o2['S']:.5f} vs g1 {o1['S']:.5f} ({100 * (o2['S'] / o1['S'] - 1):+.2f}%)")
        rows[k] = dict(c=list(C_SYM), S=[o["S"] for o in sc], sol=sc)
    # ---- mixing layers ----
    for r in ML_R:
        print(f"== mixing layer r = {r}  band 0.06-0.11 (S = (U_c/dU) d(y0.9 - y0.1)/dx)")
        print("   c      S n2401  S n4801  S n9601  Richardson(2*9601-4801)  conv(9601)  lamE/W hi  vE/um hi (9601)")
        Sr = {n: [R[("ml", r, c, n)]["S"] for c in C_ML] for n in ML_N}
        rich = [2 * a - b for a, b in zip(Sr[9601], Sr[4801])]
        for i, c in enumerate(C_ML):
            o = R[("ml", r, c, 9601)]
            print(f"   {c:4.2f}  {Sr[2401][i]:.5f}  {Sr[4801][i]:.5f}  {Sr[9601][i]:.5f}  {rich[i]:.5f}"
                  f"                  {str(o['conv'])[0]}           {o['lamW_hi']:.4f}     {o['vE_um_hi']:.4f}")
        rows[f"ml{r}"] = dict(c=list(C_ML), S=Sr[9601], S4801=Sr[4801], S2401=Sr[2401], Srich=rich,
                              sol=[R[("ml", r, c, 9601)] for c in C_ML])
    # ---- wall jet ----
    print("== wall jet  band S 0.073-0.081 (y_m/y½ 0.13-0.17)")
    print("   c      S n1801  S n3601  y_m/y½(3601)  lamE/W  vE/um   guard")
    Sw = {n: [R[("wj", c, n)]["S"] for c in C_WJ] for n in WJ_N}
    for i, c in enumerate(C_WJ):
        o = R[("wj", c, 3601)]
        print(f"   {c:4.2f}  {Sw[1801][i]:.5f}  {Sw[3601][i]:.5f}  {o['ym']:.3f}         {o['lamW']:.4f}  {o['vE_um']:.4f}  {o['guard']}")
    rows["wall_jet"] = dict(c=list(C_WJ), S=Sw[3601], S1801=Sw[1801], sol=[R[("wj", c, 3601)] for c in C_WJ])

    # ---- T1: c-intervals ----
    print("\n== T1: the c = beta/beta_R61 interval that puts each row in its band (primary grid; other grid; ML Richardson)")
    T1 = {}
    for key, row in rows.items():
        band = BAND["ml"] if key.startswith("ml") else BAND[key]
        alts = {"primary": row["S"]}
        if key.startswith("ml"):
            alts.update({"n4801": row["S4801"], "richardson": row["Srich"]})
        elif key == "wall_jet":
            alts.update({"n1801": row["S1801"]})
        iv = {}
        for nm, S in alts.items():
            mono = bool(np.all(np.diff(S) > 0))
            iv[nm] = (interp_c(row["c"], S, band[0]), interp_c(row["c"], S, band[1]), mono)
        T1[key] = iv
        txt = "; ".join(f"{nm} [{'<scan' if a is None else f'{a:.3f}'}, {'>scan' if b is None else f'{b:.3f}'}]"
                        f"{'' if m else ' (S not monotone in c)'}" for nm, (a, b, m) in iv.items())
        print(f"   {key:10s} {txt}")
    res["rows"] = {k: dict(c=v["c"], S=v["S"]) for k, v in rows.items()}
    res["extra"] = {k: {nm: v[nm] for nm in ("S4801", "S2401", "Srich", "S1801") if nm in v} for k, v in rows.items()}
    res["T1"] = {k: {nm: list(v) for nm, v in iv.items()} for k, iv in T1.items()}
    json.dump(dict(res, sol={k: v["sol"] for k, v in rows.items()}),
              open(Path(__file__).with_suffix(".json"), "w"), indent=1, default=float)
