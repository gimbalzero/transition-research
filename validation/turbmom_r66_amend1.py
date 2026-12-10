"""Result 66, Amendment 1 (post hoc, declared in R66.md before this script was run; the decisive verdict stays FAIL).

R65's closed-form integral similarity screen with measured shapes, with v'^2 as the transport state:
  form B-v : -uv = B v'^2      -> R65 form A with a1 = B phi per flow, phi = integral v'^2/k over R (measured input)
  form C_v : nu_t = C_v v'^2 k/eps -> constant C_mu = C_v phi per flow; S m^ = C_mu C q,
             k budget q^3 g^/C = S (a^ q^2 + b^)  (mixing layer: S (b^ - a^ q^2))
  B, C_v fixed on the plane wake (S = 0.085); C = plane-wake L_eps/L (R65's C_A).

    .venv/bin/python validation/turbmom_r66_amend1.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r65_cmu_state as R65  # noqa: E402
import turbmom_r66_vprime as R66  # noqa: E402

LOG, OUT = [], {}
TARGET = dict(wj=(0.55, 1.05), pj=(0.100, 0.110), rj=(0.086, 0.102), ml=(0.014, 0.022))
trap = R66.trap


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def ml_hats(n):
    """Mixing-layer hats in R64's convention on the Bell & Mehta shapes (full layer, xi = coordinate of SHL01)."""
    z, U, dU, uv, k, v2 = R66.mixing_layer(n)
    Uc = np.clip(U, 0, 1)
    dm = trap(Uc * (1 - Uc), z)
    S = R66.R_BM * (1 - R66.LAM) / (0.5 * (1 + R66.LAM)) / dm
    q = float(np.sqrt(k.max()))
    kh = k / k.max()
    P = trap(uv * np.abs(dU), z)
    m = uv >= R66.MASK * uv.max()
    nut = uv / np.maximum(np.abs(dU), 1e-12)
    h = dict(q=q, m=float(np.median((nut / S / np.sqrt(np.maximum(kh, 1e-12)))[m])),
             a=trap((R66.LAM / (1 - R66.LAM) + U) * kh, z), b=P / S, g=trap(kh ** 1.5, z))
    return h, S, dm


def phis(nw, nj):
    rows = R66.free_shear(nw, nj)
    return {fl: rows[fl]["v2k_int"] for fl in ("plane wake", "plane jet", "round jet", "mixing layer")}, rows


def S_Bv(h, C, a1, sign):
    """Production-branch S for constant a1. sign +1: decaying (eps = P + A); -1: growing layer (eps = P - A)."""
    if sign > 0:
        r = R65.roots(h, C, "A", a1)
        if not r:
            return np.nan, np.nan
        x, a, q, S = max(r)
        return S, x
    Pi = R65.Pi(h)
    # a1 Pi a^ q^2 + (g^/C) q - a1 Pi b^ = 0
    A_, B_, C_ = a1 * Pi * h["a"], h["g"] / C, -a1 * Pi * h["b"]
    q = (-B_ + np.sqrt(B_ ** 2 - 4 * A_ * C_)) / (2 * A_)
    S = a1 * q * q * Pi
    return S, S * h["b"] / (q ** 3 * h["g"] / C)


def S_Cv(h, C, cmu, sign):
    num = cmu * C * h["b"] / h["m"]
    den = h["g"] / C - sign * cmu * C * h["a"] / h["m"]
    if den <= 0:
        return np.nan, np.nan
    q = np.sqrt(num / den)
    S = cmu * C * q / h["m"]
    return S, S * h["b"] / (q ** 3 * h["g"] / C)


def screen(nw, nj, verbose):
    F = R65.flows(nw, nj)
    ph, rows = phis(nw, nj)
    hml, Sml, dm = ml_hats(nj)
    H = {fl: F[fl][0]["hat"] for fl in ("plane wake", "plane jet", "round jet")}
    H["mixing layer"] = hml
    sign = {"plane wake": 1, "plane jet": 1, "round jet": 1, "mixing layer": -1}
    hp = H["plane wake"]
    a1p = 0.085 / (hp["q"] ** 2 * R65.Pi(hp))
    Cp = F["plane wake"][0]["Leps_over_L"]
    B = a1p / ph["plane wake"]
    cmup = 0.085 * hp["m"] / (Cp * hp["q"])
    Cv = cmup / ph["plane wake"]
    res = dict(B=B, Cv=Cv, a1p=a1p, Cp=Cp, cmup=cmup, phi=ph, Sml_meas=Sml, dm=dm)
    if verbose:
        emit(f"calibration (plane wake S = 0.085): a1_pw {a1p:.4f}, C {Cp:.4f}, phi_pw {ph['plane wake']:.4f} -> "
             f"B {B:.4f}; C_mu,pw {cmup:.4f} -> C_v {Cv:.4f}")
        emit("phi = v'^2/k (integral over R): " + ", ".join(f"{fl} {v:.4f}" for fl, v in ph.items()))
        for fl, h in H.items():
            emit(f"  hats {fl:13s} q {h['q']:.4f} m^ {h['m']:.4f} a^ {h['a']:.4f} b^ {h['b']:.4f} g^ {h['g']:.4f}")
        emit(f"  mixing layer measured S = {Sml:.5f} (delta_m,xi {dm:.4f}; r = {R66.R_BM})")
    for form in ("Bv", "Cv"):
        for fac in (0.9, 1.0, 1.1):
            C = Cp * fac
            out = {}
            for fl, h in H.items():
                if form == "Bv":
                    out[fl] = S_Bv(h, C, B * ph[fl], sign[fl])
                else:
                    out[fl] = S_Cv(h, C, Cv * ph[fl], sign[fl])
            r = dict(Spw=out["plane wake"][0], Spj=out["plane jet"][0], Srj=out["round jet"][0],
                     r_ml=2 * out["mixing layer"][0] * dm, Peps={fl: v[1] for fl, v in out.items()})
            r["wj"] = r["Spw"] / r["Spj"]
            res[(form, fac)] = r
            if verbose:
                emit(f"[{form}] C x{fac}: plane wake S {r['Spw']:.4f}; plane jet S {r['Spj']:.4f}; round jet S "
                     f"{r['Srj']:.4f}; wake/plane jet {r['wj']:.3f}; mixing layer r {r['r_ml']:.4f}   "
                     "P/eps " + ", ".join(f"{fl.split()[0]}{fl.split()[1][0]} {x:.3f}" for fl, x in r["Peps"].items()))
    return res, rows


def main():
    emit("Result 66 Amendment 1 (post hoc; decisive verdict stays FAIL): closed-form screen with v'^2 as the state")
    emit("(declared in R66.md, 8c8a5d8). Round wake: not testable (no v' data).")
    res, rows = screen(4001, 400, True)
    emit("")
    emit("== Criteria at central C (targets: wake/plane jet 0.55-1.05, plane jet 0.100-0.110, round jet 0.086-0.102, "
         "mixing layer r 0.014-0.022) ==")
    verdict = {}
    for form in ("Bv", "Cv"):
        r = res[(form, 1.0)]
        c = dict(wj=TARGET["wj"][0] <= r["wj"] <= TARGET["wj"][1], pj=TARGET["pj"][0] <= r["Spj"] <= TARGET["pj"][1],
                 rj=TARGET["rj"][0] <= r["Srj"] <= TARGET["rj"][1], ml=TARGET["ml"][0] <= r["r_ml"] <= TARGET["ml"][1])
        verdict[form] = c
        emit(f"{form}: wake/plane jet {r['wj']:.3f} {c['wj']}; plane jet {r['Spj']:.4f} {c['pj']}; round jet "
             f"{r['Srj']:.4f} {c['rj']}; mixing layer r {r['r_ml']:.4f} {c['ml']}")

    emit("Control (form-A structure, not B): each jet with its OWN measured integral a1 = S/(q^2 Pi), C = C_A:")
    F = R65.flows(4001, 400)
    for fl, Sm in (("plane jet", 0.100), ("round jet", 0.094)):
        h = F[fl][0]["hat"]
        a1own = Sm / (h["q"] ** 2 * R65.Pi(h))
        emit(f"  {fl}: own a1 {a1own:.4f} -> S {S_Bv(h, res['Cp'], a1own, 1)[0]:.4f} (measured {Sm}); "
             f"own L_eps/L {F[fl][0]['Leps_over_L']:.4f} vs C_A {res['Cp']:.4f}")
    emit("")
    emit("== Channel: does the higher B line up with the lower v'^2/k (wall blocking)? ==")
    fs = ("plane wake", "plane jet", "round jet")
    for form, B, ph in (("integral", "B_int", "v2k_int"), ("peak", "B_pk", "v2k_pk")):
        Bf = np.mean([rows[f][B] for f in fs])
        pf = np.mean([rows[f][ph] for f in fs])
        for chn in ("channel Re950", "channel Re2000", "channel Re4200"):
            d = R66.channel_rows()[chn] if chn not in rows else rows[chn]
            emit(f"  {form:8s} {chn}: B_ch/B_fs {d[B] / Bf:.3f}; phi_fs/phi_ch {pf / d[ph]:.3f}; "
                 f"a1_ch/a1_fs {d[B] * d[ph] / (Bf * pf):.3f}  (B_fs {Bf:.3f}, phi_fs {pf:.3f})")
    ch = R66.channel_rows()
    Bf = np.mean([rows[f]["B_int"] for f in fs])
    pf = np.mean([rows[f]["v2k_int"] for f in fs])
    for chn, d in ch.items():
        emit(f"  log region {chn}: B_ch/B_fs {d['B_logmed'] / Bf:.3f}; phi_fs/phi_ch {pf / d['v2k_logmed']:.3f}")

    emit("")
    emit("== Resolution check (wake 4001 -> 2001, jets/ML 400 -> 800) ==")
    r2, _ = screen(2001, 800, False)
    worst = 0.0
    for key in [k for k in res if isinstance(k, tuple)]:
        for q in ("wj", "Spj", "Srj", "r_ml"):
            a, b = res[key][q], r2[key][q]
            if np.isfinite(a) and np.isfinite(b):
                worst = max(worst, abs(b / a - 1))
    emit(f"largest relative change of the screened quantities: {100 * worst:.2f}% (criterion 2%) -> "
         f"{'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")
    OUT.update(verdict=verdict, resolution_worst=worst,
               screen={f"{k[0]}|{k[1]}": v for k, v in res.items() if isinstance(k, tuple)},
               calibration={k: v for k, v in res.items() if not isinstance(k, tuple)})


if __name__ == "__main__":
    main()
    base = Path(__file__).with_suffix("")
    base.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    base.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))
