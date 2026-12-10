"""The standard held-out set (session brief; lesson 6), importable: the definitions, targets and pass tests of
validation/turbmom_unify_r61.py (Result 61), unchanged.

    from turbmom import heldout
    out = heldout.run("r61")                      # a scorecard model name or dict on path 'r52'
    print("\\n".join(out["lines"]))                # the held-out block of the Result 61 log, plus convergence lines
    out["flags"]                                  # {a1, a2, a3, b1, b2, c1, d1, d2}
    out["S"], out["prof"], out["ml"]              # the numbers behind them (finest grid)

Tests (targets in reports/turbmom_results/R61.md):
  (a) round-jet profiles vs Hussein, Capp & George 1994 LDA (data/round_jet_hcg1994): a1 U/Uc within 0.05 at the
      measured spreading rate; a2 -uv peak within 15% and its eta within 20% (own S); a3 mean nu_t over eta
      0.02-0.10 within 20% (own S);
  (b) plane wake vs Moser, Rogers & Ewing 1998 (b1: peak -uv/(U0^2 beta) 0.23-0.27 at y/b 0.40-0.50) and
      Wygnanski et al. 1986 (b2: S 0.072-0.103);
  (c) mixing-layer momentum-thickness growth r_m = S delta_m/(y09 - y01) vs Rogers & Moser 1994 (c1: r = 0.9 at
      the finest grid in 0.014-0.022);
  (d) the self-similar axisymmetric wake (unify.symmetric kind 'round_wake') vs Johansson, George & Gourlay 2003
      (d1: S 0.27-0.68; d2: round/plane wake 2.6-9.4).
Every similarity flow is solved on two grids (g1, g2); the flags use g2 (the finest), as Result 61 did.  The
mixing layer uses Result 61's grids (ML_N; r = 0.9 to n 9601) unless ml_n is given; the log also prints the
Richardson value of the two finest grids (order 1, informational: c1 keeps Result 61's definition).

Models: a scorecard model (name in scorecard.MODELS or a dict) on path 'r52', mapped to unify.symmetric /
unify.mixing_layer exactly as scorecard._job maps it.  Other code paths: pass solve_sym(flow, grid) and
solve_ml(r, n) returning unify's result dicts.  row_cache (opt-in, as scorecard.run_many) reuses solves whose
options and code are unchanged; UNIFY_FRESH=1 bypasses it.
"""
from __future__ import annotations

import os
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from . import unify
from . import scorecard as SC

ROOT = Path(__file__).resolve().parents[2]
HCG = ROOT / "data" / "round_jet_hcg1994" / "profiles_lda.csv"
S_HCG = 0.094                                   # measured d r_1/2/dx (LDA), used for "matched half-width"
ETA_U = (0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.2)
FLOWS = (("plane_wake", "plane wake"), ("round_jet", "round jet"), ("round_wake", "round wake"))
GRIDS = {"g1": dict(max_step=2e-3, nxi=6000), "g2": dict(max_step=1e-3, nxi=12000)}
ML_N = {0.0: (1201, 2401, 4801), 0.6: (1201, 2401, 4801), 0.9: (1201, 2401, 4801, 9601)}
MEAS = {"round jet": (0.086, 0.102), "plane wake": (0.060, 0.105), "round wake": (0.27, 0.68)}
TARGETS = dict(a1="max |dU/Uc| (eta <= 0.2, matched S 0.094) <= 0.05",
               a2="-uv peak 0.0209 within 15% at eta 0.065 within 20% (own S)",
               a3="mean nu_t/(Uc(x-x0)) over eta 0.02-0.10 = 0.0029 within 20% (own S)",
               b1="plane-wake peak -uv/(U0^2 beta) 0.23-0.27 at y/b 0.40-0.50 (MRE 1998)",
               b2="plane-wake S 0.072-0.103 (Wygnanski et al. 1986)",
               c1="mixing layer r = 0.9, finest grid: r_m 0.014-0.022 (Rogers & Moser 1994)",
               d1="round wake S 0.27-0.68 (Johansson, George & Gourlay 2003)",
               d2="round/plane wake S 2.6-9.4")


def err(name, S):
    lo, hi = MEAS[name]
    return 0.0 if lo <= S <= hi else 100 * (S / hi - 1 if S > hi else S / lo - 1)


def c7(eta):
    """Johansson, George & Gourlay 2003, eq. C7: axisymmetric-wake deficit, eta = r/delta*."""
    return (1 + 0.049 * eta**2 + 0.128 * eta**4) * np.exp(-0.345 * eta**2 - 0.134 * eta**4)


def hcg_data():
    return np.genfromtxt(HCG, delimiter=",", names=True)


# ------------------------------------------------------------------------------------------------
# profiles of one similarity solve (identical to turbmom_unify_r61.profiles)
# ------------------------------------------------------------------------------------------------
def profiles(flow, r):
    xi, f, ws, lam, S = r["xi"], r["f"], r["ws"], r["lam"], r["S"]
    fp = np.gradient(f, xi)
    if flow == "round_jet":
        d = hcg_data()
        e = d["eta"]; m = (e >= 0.02) & (e <= 0.10) & np.isfinite(d["nut_over_Uc_x"])
        out = {}
        for tag, s in (("own", S), ("matched", S_HCG)):
            eta = s * xi
            uv = s * ws; nut = s * lam**2 * np.abs(fp)
            k = int(np.argmax(uv))
            out[tag] = dict(S_used=s, U=[float(np.interp(x, eta, f)) for x in ETA_U],
                            dU=float(np.max(np.abs(np.interp(e[e <= 0.2], eta, f) - d["U_Uc"][e <= 0.2]))),
                            uv_peak=float(uv[k]), eta_peak=float(eta[k]),
                            nut_mean=float(np.mean(np.interp(e[m], eta, nut))),
                            nut=[float(np.interp(x, eta, nut)) for x in (0.02, 0.04, 0.06, 0.08, 0.10)],
                            uv=[float(np.interp(x, eta, uv)) for x in (0.02, 0.04, 0.065, 0.08, 0.10, 0.15)])
        return out
    if flow == "plane_wake":
        g = ws / 2.0; k = int(np.argmax(g))
        return dict(peak=float(g[k]), y_b=float(xi[k] / 2.0))
    if flow == "round_wake":
        # matched half-width: data f(xi) = C7(1.375 xi) (r_1/2/delta* = 1.375 for the fit)
        q = xi <= 2.5
        return dict(dfmax=float(np.max(np.abs(f[q] - c7(1.375 * xi[q])))),
                    f=[float(np.interp(x, xi, f)) for x in (0.5, 1.0, 1.5, 2.0, 2.5)],
                    fdata=[float(c7(1.375 * x)) for x in (0.5, 1.0, 1.5, 2.0, 2.5)],
                    uv_peak=float(S * ws.max()))
    return {}


def ml_metrics(m, rr):
    """Momentum-thickness growth of one mixing-layer solve (turbmom_unify_r61 job 'ml')."""
    g = (m["u"] - rr) / (1 - rr); eta = m["eta"]
    dm = float(np.trapezoid(g * (1 - g), eta))
    D = float(np.interp(0.9, g, eta) - np.interp(0.1, g, eta))
    dw = 1.0 / float(np.max(np.gradient(g, eta)))
    out = dict(S=float(m["S"]), dm_D=dm / D, dw_dm=dw / dm, rm=float(m["S"]) * dm / D, iters=int(m["iters"]),
               converged=bool(m["converged"]))
    last = np.asarray(m.get("S_last", []), dtype=float)
    if not out["converged"] and last.size:
        out.update(S_min=float(last.min()), S_max=float(last.max()))
    return out


# ------------------------------------------------------------------------------------------------
# the four tests (pure functions of the solved numbers)
# ------------------------------------------------------------------------------------------------
def test_a(pj):
    a1 = bool(pj["matched"]["dU"] <= 0.05)
    a2 = bool(abs(pj["own"]["uv_peak"] / 0.0209 - 1) <= 0.15 and abs(pj["own"]["eta_peak"] / 0.065 - 1) <= 0.20)
    a3 = bool(abs(pj["own"]["nut_mean"] / 0.0029 - 1) <= 0.20)
    return dict(a1=a1, a2=a2, a3=a3)


def test_b(pw, S_pw):
    return dict(b1=bool(0.23 <= pw["peak"] <= 0.27 and 0.40 <= pw["y_b"] <= 0.50), b2=bool(0.072 <= S_pw <= 0.103))


def test_c(rm9):
    return dict(c1=bool(0.014 <= rm9 <= 0.022))


def test_d(S_rw, S_pw):
    return dict(d1=bool(0.27 <= S_rw <= 0.68), d2=bool(2.6 <= S_rw / S_pw <= 9.4))


# ------------------------------------------------------------------------------------------------
# solving
# ------------------------------------------------------------------------------------------------
def unify_kwargs(model):
    """(beta, symmetric kwargs, mixing_layer kwargs) of a scorecard model on path 'r52' (as scorecard._job)."""
    m = SC.resolve(model)
    if callable(m) or m.get("path") != "r52":
        raise NotImplementedError("heldout.run solves path 'r52' models; pass solve_sym/solve_ml for other paths")
    sym = dict(tau_ref="work", r60=bool(m.get("r60")), W_measure=("geometric" if m.get("geometric") else "stress"),
               axis=m.get("axis", "owner"))
    ml = dict(tau_ref="work", r60=bool(m.get("r60")) and not m.get("geometric"))
    if m.get("nut", "local") != "local":                  # Result 63's option, passed only when set
        sym["nut"] = ml["nut"] = m["nut"]
    return m["beta"], sym, ml


def _sym_job(a):
    beta, kw, flow, g = a
    t = time.time()
    r = unify.symmetric(flow, beta, relax=(0.5 if flow == "plane_jet" else 0.2), iters=900, **kw, **GRIDS[g])
    last = np.asarray(r["S_last"])
    out = dict(S=float(r["S"]), iters=int(r["iters"]), converged=bool(r["converged"]),
               spread=float(np.ptp(last) / r["S"]), S_min=float(last.min()), S_max=float(last.max()),
               n_last=int(last.size), x01=float(r["x01"]), prof=profiles(flow, r))
    out["_sec"] = round(time.time() - t, 1)
    return a, out


def _ml_job(a):
    beta, kw, rr, n = a
    t = time.time()
    out = ml_metrics(unify.mixing_layer(beta, rr, n=n, **kw), rr)
    out["_sec"] = round(time.time() - t, 1)
    return a, out


def _ext_sym(fn):
    def job(a):
        _, _, flow, g = a
        r = fn(flow, g); last = np.asarray(r.get("S_last", [r["S"]]))
        return a, dict(S=float(r["S"]), iters=int(r.get("iters", 0)), converged=bool(r.get("converged", True)),
                       spread=float(np.ptp(last) / r["S"]), S_min=float(last.min()), S_max=float(last.max()),
                       n_last=int(last.size), x01=float(r.get("x01", np.nan)), prof=profiles(flow, r))
    return job


def _cache_key(kind, a):
    import json
    beta, kw = a[0], a[1]
    fp = SC.code_fingerprint("r52", "sim" if kind == "sym" else "mix")
    # the axis option acts only through q, which is 0 in planar flows (as scorecard.relevant_options)
    kw = {k: v for k, v in kw.items() if not (k == "axis" and kind == "sym" and a[2] not in unify.AXI)}
    grid = GRIDS[a[3]] if kind == "sym" else a[3]
    return json.dumps(["heldout", kind, beta, kw, a[2], grid, fp], sort_keys=True, default=str)


def solve(model, grids=("g1", "g2"), ml_n=None, processes=4, row_cache=None, solve_sym=None, solve_ml=None,
          beta=None):
    """Every solve of the held-out set, in one pool.  Returns (sym {(flow, grid): dict}, ml {(r, n): dict}, timing)."""
    t0 = time.time()
    ml_n = ML_N if ml_n is None else ml_n
    if solve_sym is None:
        b, skw, mkw = unify_kwargs(model)
        b = b if beta is None else beta
    else:
        b, skw, mkw = beta, {}, {}
    J = [("ml", (b, mkw, rr, n)) for rr, ns in ml_n.items() for n in ns]
    J += [("sym", (b, skw, f, g)) for f, _ in FLOWS for g in grids]
    J.sort(key=lambda j: -j[1][3] if j[0] == "ml" else -1000)     # longest first
    rp = SC._row_cache_path(row_cache) if solve_sym is None else None
    store = SC._load_rows(rp) if rp else {}
    done, todo, reused, saved = {}, [], 0, 0.0
    for kind, a in J:
        k = _cache_key(kind, a) if rp else None
        if k in store:
            done[(kind, a[2], a[3])] = dict(store[k], _cached=True); reused += 1; saved += store[k].get("_sec", 0.0)
        else:
            todo.append((kind, a, k))
    fs = _ext_sym(solve_sym) if solve_sym else _sym_job
    fm = (lambda a: (a, ml_metrics(solve_ml(a[2], a[3]), a[2]))) if solve_ml else _ml_job
    calls = [(fs if kind == "sym" else fm, a) for kind, a, _ in todo]
    if processes == 1 or solve_sym or solve_ml:
        out = [f(a) for f, a in calls]
    else:
        with Pool(processes) as pl:
            out = pl.map(_dispatch, calls)
    new = {}
    for (kind, a, k), (_, r) in zip(todo, out):
        done[(kind, a[2], a[3])] = r
        if k is not None:
            new[k] = r
    if rp and new:
        SC._save_rows(rp, new)
    sym = {(f, g): done[("sym", f, g)] for f, _ in FLOWS for g in grids}
    ml = {(rr, n): done[("ml", rr, n)] for rr, ns in ml_n.items() for n in ns}
    return sym, ml, dict(solves=len(J), run=len(todo), reused=reused, saved_sec=round(saved, 1),
                         wall_sec=round(time.time() - t0, 1))


def _dispatch(fa):
    f, a = fa
    return f(a)


def run(model, grids=("g1", "g2"), ml_n=None, processes=4, row_cache=None, solve_sym=None, solve_ml=None, beta=None):
    """Solve and score the held-out set.  Returns dict(flags, S, prof, ml, sym, lines, timing, targets)."""
    ml_n = ML_N if ml_n is None else ml_n
    sym, ml, timing = solve(model, grids, ml_n, processes, row_cache, solve_sym, solve_ml, beta)
    fine = grids[-1]
    S = {lab: sym[(f, fine)]["S"] for f, lab in FLOWS}
    P = {lab: sym[(f, fine)]["prof"] for f, lab in FLOWS}
    r9 = 0.9 if 0.9 in ml_n else max(ml_n)
    rm9 = ml[(r9, ml_n[r9][-1])]["rm"]
    flags = {**test_a(P["round jet"]), **test_b(P["plane wake"], S["plane wake"]), **test_c(rm9),
             **test_d(S["round wake"], S["plane wake"])}
    L = []
    emit = L.append
    # convergence (two grids; min/max of the last iterates of every solve that did not meet its stop test)
    emit("HELD-OUT SOLVES: S on " + "/".join(grids) + " (g1 = ODE max step 2e-3 / 6000 samples, g2 = 1e-3 / 12000)")
    for f, lab in FLOWS:
        q = [sym[(f, g)] for g in grids]
        s = f"  {lab:11s} " + "  ".join(f"{g} {x['S']:.4f}{'' if x['converged'] else '*'}" for g, x in zip(grids, q))
        if len(q) > 1:
            d = q[-1]["S"] / q[-2]["S"] - 1
            s += f"  (finest two {d:+.1e}; {'agree' if abs(d) <= 0.02 else 'DIFFER'} within 2%)"
        s += f"  err {err(lab, q[-1]['S']):+.0f}%"
        emit(s)
        for g, x in zip(grids, q):
            if not x["converged"]:
                emit(f"    {g}: stop test not met after {x['iters']} iterations; last {x.get('n_last', 10)} iterates S {x['S_min']:.5f}"
                     f" to {x['S_max']:.5f} (spread {x['spread']:.1e})")
    for rr, ns in ml_n.items():
        for n in ns:
            x = ml[(rr, n)]
            if not x["converged"]:
                b = (f"; last iterates S {x['S_min']:.5f} to {x['S_max']:.5f}" if "S_min" in x else "")
                emit(f"    mixing layer r={rr:g} n{n}: pseudo-time residual cap ({x['iters']} steps){b}")
    emit("")
    # (a)
    emit("HELD-OUT (a): ROUND JET PROFILES vs Hussein, Capp & George 1994 LDA (eta = r/(x - x0))")
    d = hcg_data()
    emit("  eta          " + " ".join(f"{x:7.3f}" for x in ETA_U))
    emit("  U/Uc data    " + " ".join(f"{float(np.interp(x, d['eta'], d['U_Uc'])):7.3f}" for x in ETA_U))
    pj = P["round jet"]
    for tag in ("own", "matched"):
        q = pj[tag]
        emit(f"  U/Uc {tag:7s} " + " ".join(f"{v:7.3f}" for v in q["U"]) + f"   (S used {q['S_used']:.4f}; max |dU/Uc| eta<=0.2: {q['dU']:.3f})")
    emit("  -uv/Uc^2 at eta 0.02/0.04/0.065/0.08/0.10/0.15:  data " +
         " ".join(f"{float(np.interp(x, d['eta'], d['uv_Uc2'])):.4f}" for x in (0.02, 0.04, 0.065, 0.08, 0.10, 0.15)))
    for tag in ("own", "matched"):
        q = pj[tag]
        emit(f"     {tag:7s} " + " ".join(f"{v:.4f}" for v in q["uv"]) + f"   peak {q['uv_peak']:.4f} at eta {q['eta_peak']:.3f}"
             f" (data 0.0209 at 0.065; {100*(q['uv_peak']/0.0209-1):+.0f}%, eta {100*(q['eta_peak']/0.065-1):+.0f}%)")
    emit("  nu_t/(Uc(x-x0)) at eta 0.02/0.04/0.06/0.08/0.10:  data " +
         " ".join(f"{float(np.interp(x, d['eta'], d['nut_over_Uc_x'])):.5f}" for x in (0.02, 0.04, 0.06, 0.08, 0.10)))
    for tag in ("own", "matched"):
        q = pj[tag]
        emit(f"     {tag:7s} " + " ".join(f"{v:.5f}" for v in q["nut"]) + f"   mean eta 0.02-0.10 {q['nut_mean']:.5f}"
             f" (data 0.00292; {100*(q['nut_mean']/0.00292-1):+.0f}%)")
    emit(f"  a1 (U/Uc within 0.05, matched): {flags['a1']}   a2 (peak within 15%, eta within 20%, own S): {flags['a2']}"
         f"   a3 (nu_t mean within 20%, own S): {flags['a3']}")
    # (b)
    emit(""); emit("HELD-OUT (b): PLANE WAKE vs Moser, Rogers & Ewing 1998 and Wygnanski et al. 1986")
    pw = P["plane wake"]
    emit(f"  peak -uv/(U0^2 beta) = {pw['peak']:.3f} at y/b = {pw['y_b']:.3f} (data 0.24-0.26 at ~0.45): b1 {flags['b1']}")
    emit(f"  S = {S['plane wake']:.4f}; Wygnanski unforced generators 0.072-0.103 (strip 0.072 ... airfoil 0.103); "
         f"Moser DNS 0.060 unforced / 0.105 weakly forced: b2 {flags['b2']}")
    # (c)
    emit(""); emit("HELD-OUT (c): MIXING LAYER momentum-thickness growth r_m = (Uc/dU) d delta_m/dx = S delta_m/(y09 - y01)"
                   " vs Rogers & Moser 1994 (0.014 DNS; 0.014-0.022 experiments)")
    rich = {}
    for rr, ns in ml_n.items():
        emit(f"  r={rr:<3g} " + "  ".join(f"n{n}: r_m {ml[(rr, n)]['rm']:.4f}" for n in ns) +
             f"   delta_m/(y09-y01) {ml[(rr, ns[-1])]['dm_D']:.3f}  delta_w/delta_m {ml[(rr, ns[-1])]['dw_dm']:.2f} (DNS 4.8, erf 4.44)")
        if len(ns) >= 2:
            c, f_ = ml[(rr, ns[-2])], ml[(rr, ns[-1])]
            k = (ns[-1] - 1) / (ns[-2] - 1) - 1.0                # spacing ratio - 1 (order 1)
            rich[rr] = dict(S=f_["S"] + (f_["S"] - c["S"]) / k, rm=f_["rm"] + (f_["rm"] - c["rm"]) / k, n=(ns[-2], ns[-1]))
    emit(f"  c1 (r = {r9:g}, finest n {ml_n[r9][-1]}: r_m {rm9:.4f} in 0.014-0.022): {flags['c1']}")
    if rich:
        emit("  Richardson (order 1, two finest grids; informational, not c1): " + "  ".join(
            f"r={rr:g} n{v['n'][0]}/{v['n'][1]}: S {v['S']:.4f} r_m {v['rm']:.4f}" for rr, v in rich.items()))
    # (d)
    emit(""); emit("HELD-OUT (d): AXISYMMETRIC WAKE vs Johansson, George & Gourlay 2003 (disk S 0.68, DNS S 0.27)")
    rw = P["round wake"]
    rat = S["round wake"] / S["plane wake"]
    emit(f"  S = {S['round wake']:.4f} ({err('round wake', S['round wake']):+.0f}% outside 0.27-0.68): d1 {flags['d1']}")
    emit(f"  round/plane wake = {rat:.3f} (measured ranges 2.6-9.4): d2 {flags['d2']}")
    emit("  deficit f at xi 0.5/1/1.5/2/2.5: model " + " ".join(f"{v:.3f}" for v in rw["f"]) +
         "   data (C7) " + " ".join(f"{v:.3f}" for v in rw["fdata"]) + f"   max |df| xi<=2.5: {rw['dfmax']:.3f}")
    emit(f"  peak -uv/u0^2 = {rw['uv_peak']:.4f}")
    emit("")
    emit("held-out flags: " + " ".join(f"{k} {v}" for k, v in flags.items()) + f"  ({sum(flags.values())}/{len(flags)} pass)")
    return dict(flags=flags, S=S, prof=P, ml={f"{k[0]}|{k[1]}": v for k, v in ml.items()},
                sym={f"{k[0]}|{k[1]}": {kk: vv for kk, vv in v.items() if kk != "prof"} for k, v in sym.items()},
                richardson=rich, lines=L, timing=timing, targets=TARGETS)
